#!/usr/bin/env python3
"""Independent Post-Quantum Verification Tool for Lastelle AI Research Publications.

Zero third-party Python dependencies (Python 3 standard library + stock OpenSSL >= 3.5 / 4.x).
Verifies NIST FIPS 202 (SHA3-512) artifact digests and pure NIST FIPS 204 (ML-DSA-87)
detached signatures with explicit domain-separated context strings.

Usage:
  Verify a single publication release against an out-of-band pinned public key fingerprint:
    python3 verify_release.py \
      --release-dir research/compound-reliability/releases/1.0.0 \
      --pub-key research/keys/lastelle-research-2026-mldsa87.pub.pem \
      --trusted-key-sha3-512 <128-hex-spki-or-raw-sha3-512> \
      [--catalog research/catalog.json]

  Verify an entire research catalog (freshness index + all current releases):
    python3 verify_release.py \
      --research-root research \
      --pub-key research/keys/lastelle-research-2026-mldsa87.pub.pem \
      --trusted-key-sha3-512 <128-hex-spki-or-raw-sha3-512>
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

MANIFEST_SCHEMA = "lastelle.research.manifest.v1"
CATALOG_SCHEMA = "lastelle.research.catalog.v1"
MANIFEST_CONTEXT = "lastelle.research.manifest.v1"
CATALOG_CONTEXT = "lastelle.research.catalog.v1"
EXPECTED_DIGEST_ALG = "SHA3-512"
EXPECTED_SIG_ALG = "ML-DSA-87-FIPS204"
MLDSA87_RAW_PK_BYTES = 2592
MLDSA87_SIG_BYTES = 4627
HEX128_RE = re.compile(r"^[0-9a-f]{128}$")


class VerificationError(Exception):
    pass


def sha3_512_bytes(data: bytes) -> str:
    return hashlib.sha3_512(data).hexdigest()


def sha3_512_file(path: str) -> tuple[str, int]:
    if os.path.islink(path):
        raise VerificationError(f"Symlink prohibited: {path}")
    if not os.path.isfile(path):
        raise VerificationError(f"Missing regular file: {path}")
    h = hashlib.sha3_512()
    total = 0
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            h.update(chunk)
            total += len(chunk)
    return h.hexdigest(), total


def _no_duplicate_keys_hook(pairs):
    obj = {}
    for k, v in pairs:
        if k in obj:
            raise VerificationError(f"Duplicate JSON key rejected: {k!r}")
        obj[k] = v
    return obj


def _reject_nonfinite_constant(val):
    raise VerificationError(f"Non-standard JSON numeric constant rejected: {val!r}")


def load_strict_json_bytes(raw: bytes, label: str) -> dict:
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise VerificationError(f"{label}: invalid UTF-8: {exc}") from exc
    try:
        data = json.loads(
            text,
            object_pairs_hook=_no_duplicate_keys_hook,
            parse_constant=_reject_nonfinite_constant,
        )
    except VerificationError:
        raise
    except Exception as exc:
        raise VerificationError(f"{label}: invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise VerificationError(f"{label}: top-level JSON must be an object")
    return data


def validate_rel_path(rel_path: str) -> str:
    if not isinstance(rel_path, str) or not rel_path:
        raise VerificationError("Empty or non-string artifact path")
    if "\x00" in rel_path or "\\" in rel_path:
        raise VerificationError(f"Disallowed characters in artifact path: {rel_path!r}")
    if rel_path.startswith("/") or rel_path.startswith("./"):
        raise VerificationError(f"Non-canonical artifact path: {rel_path!r}")
    parts = rel_path.split("/")
    for part in parts:
        if part in ("", ".", ".."):
            raise VerificationError(f"Path traversal or empty segment rejected: {rel_path!r}")
    if rel_path in ("manifest.json", "manifest.json.sig"):
        raise VerificationError(f"Manifest/signature cannot self-list as artifact: {rel_path!r}")
    return rel_path


def inspect_public_key(pub_key_path: str, openssl_bin: str) -> tuple[str, str]:
    """Return (spki_der_sha3_512, raw_pk_sha3_512) for an ML-DSA-87 SPKI PEM key."""
    if os.path.islink(pub_key_path) or not os.path.isfile(pub_key_path):
        raise VerificationError(f"Public key file invalid or missing: {pub_key_path}")
    res = subprocess.run(
        [openssl_bin, "pkey", "-pubin", "-in", pub_key_path, "-outform", "DER"],
        capture_output=True,
    )
    if res.returncode != 0 or len(res.stdout) < MLDSA87_RAW_PK_BYTES:
        raise VerificationError(
            f"Failed parsing ML-DSA-87 public key via OpenSSL: {res.stderr.decode('utf-8', 'replace').strip()}"
        )
    der = res.stdout
    raw_pk = der[-MLDSA87_RAW_PK_BYTES:]
    return sha3_512_bytes(der), sha3_512_bytes(raw_pk)


def verify_trusted_key_pin(pub_key_path: str, trusted_sha3: str, openssl_bin: str) -> tuple[str, str]:
    pin = trusted_sha3.strip().lower()
    if not HEX128_RE.match(pin):
        raise VerificationError(
            "--trusted-key-sha3-512 must be a 128-character lowercase hex SHA3-512 digest"
        )
    spki_hash, raw_hash = inspect_public_key(pub_key_path, openssl_bin)
    if pin not in (spki_hash, raw_hash):
        raise VerificationError(
            f"Public key fingerprint mismatch!\n"
            f"  Trusted pin : {pin}\n"
            f"  Key SPKI    : {spki_hash}\n"
            f"  Key raw 2592: {raw_hash}"
        )
    return spki_hash, raw_hash


def verify_mldsa87_signature(
    data_path: str,
    sig_path: str,
    pub_key_path: str,
    context: str,
    openssl_bin: str,
) -> None:
    if os.path.islink(data_path) or not os.path.isfile(data_path):
        raise VerificationError(f"Signed payload missing or symlink: {data_path}")
    if os.path.islink(sig_path) or not os.path.isfile(sig_path):
        raise VerificationError(f"Signature file missing or symlink: {sig_path}")
    sig_size = os.path.getsize(sig_path)
    if sig_size != MLDSA87_SIG_BYTES:
        raise VerificationError(
            f"Invalid ML-DSA-87 signature byte length for {sig_path}: got {sig_size}, expected {MLDSA87_SIG_BYTES}"
        )
    res = subprocess.run(
        [
            openssl_bin,
            "pkeyutl",
            "-verify",
            "-rawin",
            "-pubin",
            "-inkey",
            pub_key_path,
            "-in",
            data_path,
            "-sigfile",
            sig_path,
            "-pkeyopt",
            f"context-string:{context}",
        ],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0 or "Signature Verified Successfully" not in res.stdout:
        raise VerificationError(
            f"ML-DSA-87 signature verification failed for {data_path} (ctx={context}): "
            f"{res.stdout.strip()} {res.stderr.strip()}"
        )


def verify_catalog(
    catalog_path: str,
    pub_key_path: str,
    spki_hash: str,
    raw_hash: str,
    openssl_bin: str,
) -> dict:
    sig_path = catalog_path + ".sig"
    verify_mldsa87_signature(catalog_path, sig_path, pub_key_path, CATALOG_CONTEXT, openssl_bin)
    raw = open(catalog_path, "rb").read()
    cat = load_strict_json_bytes(raw, catalog_path)
    if cat.get("schema") != CATALOG_SCHEMA:
        raise VerificationError(f"Unsupported catalog schema: {cat.get('schema')!r}")
    if cat.get("digest_algorithm") != EXPECTED_DIGEST_ALG:
        raise VerificationError(f"Unsupported catalog digest algorithm: {cat.get('digest_algorithm')!r}")
    if cat.get("signature_algorithm") != EXPECTED_SIG_ALG:
        raise VerificationError(f"Unsupported catalog signature algorithm: {cat.get('signature_algorithm')!r}")
    if cat.get("signature_context") != CATALOG_CONTEXT:
        raise VerificationError(f"Unexpected catalog signature context: {cat.get('signature_context')!r}")
    if cat.get("signing_key_spki_sha3_512") != spki_hash or cat.get("signing_key_raw_sha3_512") != raw_hash:
        raise VerificationError("Catalog signing_key fingerprint does not match trusted public key")
    if not isinstance(cat.get("publications"), list) or not cat["publications"]:
        raise VerificationError("Catalog publications list must be non-empty")
    seen_ids = set()
    for entry in cat["publications"]:
        pid = entry.get("publication_id")
        if not pid or pid in seen_ids:
            raise VerificationError(f"Invalid or duplicate publication_id in catalog: {pid!r}")
        seen_ids.add(pid)
        if not HEX128_RE.match(str(entry.get("current_manifest_sha3_512", ""))):
            raise VerificationError(f"Invalid current_manifest_sha3_512 for {pid}")
    return cat


def verify_release_dir(
    release_dir: str,
    pub_key_path: str,
    spki_hash: str,
    raw_hash: str,
    openssl_bin: str,
    catalog: dict | None = None,
    allow_historical: bool = False,
) -> dict:
    if os.path.islink(release_dir) or not os.path.isdir(release_dir):
        raise VerificationError(f"Release directory invalid or missing: {release_dir}")

    manifest_path = os.path.join(release_dir, "manifest.json")
    sig_path = os.path.join(release_dir, "manifest.json.sig")
    verify_mldsa87_signature(manifest_path, sig_path, pub_key_path, MANIFEST_CONTEXT, openssl_bin)

    manifest_bytes = open(manifest_path, "rb").read()
    manifest_sha3 = sha3_512_bytes(manifest_bytes)
    manifest = load_strict_json_bytes(manifest_bytes, manifest_path)

    if manifest.get("schema") != MANIFEST_SCHEMA:
        raise VerificationError(f"Unsupported manifest schema: {manifest.get('schema')!r}")
    if manifest.get("digest_algorithm") != EXPECTED_DIGEST_ALG:
        raise VerificationError(f"Unsupported digest algorithm: {manifest.get('digest_algorithm')!r}")
    if manifest.get("signature_algorithm") != EXPECTED_SIG_ALG:
        raise VerificationError(f"Unsupported signature algorithm: {manifest.get('signature_algorithm')!r}")
    if manifest.get("signature_context") != MANIFEST_CONTEXT:
        raise VerificationError(f"Unexpected signature context: {manifest.get('signature_context')!r}")
    if (
        manifest.get("signing_key_spki_sha3_512") != spki_hash
        or manifest.get("signing_key_raw_sha3_512") != raw_hash
    ):
        raise VerificationError("Manifest signing_key fingerprint does not match trusted public key")

    pub_id = manifest.get("publication_id")
    version = manifest.get("version")
    status = manifest.get("status")
    if not pub_id or not version or status not in ("current", "corrected", "superseded", "retracted"):
        raise VerificationError(f"Invalid manifest identity/status: id={pub_id!r} ver={version!r} status={status!r}")

    artifacts = manifest.get("artifacts")
    if not isinstance(artifacts, list) or not artifacts:
        raise VerificationError("Manifest must declare a non-empty artifacts list")

    declared_paths = set()
    real_root = os.path.realpath(release_dir)
    for art in artifacts:
        if not isinstance(art, dict):
            raise VerificationError("Artifact entry must be a JSON object")
        rel = validate_rel_path(art.get("path"))
        if rel in declared_paths:
            raise VerificationError(f"Duplicate artifact path in manifest: {rel!r}")
        declared_paths.add(rel)

        expected_bytes = art.get("bytes")
        expected_hash = art.get("sha3_512")
        if not isinstance(expected_bytes, int) or expected_bytes < 0:
            raise VerificationError(f"Invalid byte length for {rel}: {expected_bytes!r}")
        if not isinstance(expected_hash, str) or not HEX128_RE.match(expected_hash):
            raise VerificationError(f"Invalid SHA3-512 hex digest for {rel}: {expected_hash!r}")

        full_path = os.path.join(release_dir, rel)
        # Reject symlink components along path and ensure containment inside release_dir
        cur = release_dir
        for seg in rel.split("/"):
            cur = os.path.join(cur, seg)
            if os.path.islink(cur):
                raise VerificationError(f"Symlink component rejected in artifact path: {cur}")
        if not os.path.realpath(full_path).startswith(real_root + os.sep):
            raise VerificationError(f"Artifact path escapes release directory: {rel!r}")

        got_hash, got_bytes = sha3_512_file(full_path)
        if got_bytes != expected_bytes:
            raise VerificationError(f"{rel}: byte length mismatch (got {got_bytes}, expected {expected_bytes})")
        if got_hash != expected_hash:
            raise VerificationError(f"{rel}: SHA3-512 mismatch (got {got_hash}, expected {expected_hash})")

    # Closed-world directory check: reject any unlisted extra file or symlink inside release_dir
    actual_files = set()
    for dirpath, dirnames, filenames in os.walk(release_dir, followlinks=False):
        for dn in dirnames:
            full_d = os.path.join(dirpath, dn)
            if os.path.islink(full_d):
                raise VerificationError(f"Symlink directory rejected inside release bundle: {full_d}")
        for fn in filenames:
            full_f = os.path.join(dirpath, fn)
            if os.path.islink(full_f):
                raise VerificationError(f"Symlink file rejected inside release bundle: {full_f}")
            rel = os.path.relpath(full_f, release_dir).replace(os.sep, "/")
            if rel in ("manifest.json", "manifest.json.sig"):
                continue
            actual_files.add(rel)

    extra = actual_files - declared_paths
    if extra:
        raise VerificationError(f"Unlisted extra files present in release directory: {sorted(extra)}")
    missing = declared_paths - actual_files
    if missing:
        raise VerificationError(f"Declared artifacts missing from release directory: {sorted(missing)}")

    # Freshness / anti-replay check against signed catalog.json if provided
    if catalog is not None:
        match = next((e for e in catalog["publications"] if e["publication_id"] == pub_id), None)
        if match is None:
            raise VerificationError(f"Publication {pub_id} not found in signed catalog")
        if match["current_version"] != version or match["current_manifest_sha3_512"] != manifest_sha3:
            hist = next(
                (
                    h
                    for h in match.get("versions", [])
                    if h.get("version") == version and h.get("manifest_sha3_512") == manifest_sha3
                ),
                None,
            )
            if hist is not None and allow_historical:
                pass
            elif hist is not None:
                raise VerificationError(
                    f"Freshness failure (historical release): {pub_id} v{version} is historical; "
                    f"signed catalog declares current_version={match['current_version']}. "
                    "Pass --allow-historical to verify archived prior releases."
                )
            else:
                raise VerificationError(
                    f"Catalog mismatch: {pub_id} v{version} manifest SHA3-512 ({manifest_sha3[:16]}...) "
                    "is not authorized in signed catalog.json"
                )

    return {
        "publication_id": pub_id,
        "version": version,
        "status": status,
        "doi": manifest.get("doi"),
        "manifest_sha3_512": manifest_sha3,
        "artifact_count": len(declared_paths),
    }


def main():
    parser = argparse.ArgumentParser(
        description="Verify Lastelle AI Research PQC (SHA3-512 + ML-DSA-87) publication releases."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--release-dir", help="Path to a single publication releases/<ver>/ directory")
    group.add_argument("--research-root", help="Path to the research/ root directory containing catalog.json")
    parser.add_argument("--pub-key", required=True, help="Path to ML-DSA-87 SPKI PEM public key")
    parser.add_argument(
        "--trusted-key-sha3-512",
        required=True,
        help="Out-of-band pinned SHA3-512 fingerprint (SPKI DER or 2592-byte raw public key)",
    )
    parser.add_argument("--catalog", default=None, help="Optional path to signed catalog.json for freshness check")
    parser.add_argument(
        "--allow-historical",
        action="store_true",
        help="Allow verifying an authorized historical version listed in catalog.json",
    )
    parser.add_argument("--openssl", default="openssl", help="Path to OpenSSL >= 3.5 / 4.x binary")
    args = parser.parse_args()

    try:
        spki_hash, raw_hash = verify_trusted_key_pin(args.pub_key, args.trusted_key_sha3_512, args.openssl)
        if args.release_dir:
            cat = None
            if args.catalog:
                cat = verify_catalog(args.catalog, args.pub_key, spki_hash, raw_hash, args.openssl)
            info = verify_release_dir(
                args.release_dir,
                args.pub_key,
                spki_hash,
                raw_hash,
                args.openssl,
                catalog=cat,
                allow_historical=args.allow_historical,
            )
            print(
                f"[PASS] {info['publication_id']} v{info['version']} ({info['status']}, "
                f"{info['artifact_count']} artifacts, manifest={info['manifest_sha3_512'][:16]}...)"
            )
        else:
            cat_path = os.path.join(args.research_root, "catalog.json")
            cat = verify_catalog(cat_path, args.pub_key, spki_hash, raw_hash, args.openssl)
            print(
                f"[PASS] catalog.json (ML-DSA-87 verified, {len(cat['publications'])} publications, "
                f"issued={cat.get('issued_at')})"
            )
            for entry in cat["publications"]:
                rel_dir = os.path.join(
                    args.research_root, entry["slug"], "releases", entry["current_version"]
                )
                info = verify_release_dir(
                    rel_dir,
                    args.pub_key,
                    spki_hash,
                    raw_hash,
                    args.openssl,
                    catalog=cat,
                    allow_historical=False,
                )
                print(
                    f"[PASS] {info['publication_id']} v{info['version']} ({info['status']}, "
                    f"{info['artifact_count']} artifacts, doi={info['doi'] or 'pending'})"
                )
            print(f"\nALL {len(cat['publications'])} PUBLICATIONS VERIFIED (SHA3-512 + FIPS 204 ML-DSA-87).")
    except VerificationError as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
