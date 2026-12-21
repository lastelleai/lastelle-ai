# LST-N-003: Clean-Room Copyleft Isolation and Permissive Post-Quantum Cryptographic Hygiene for Hardware–Software Systems

- **Document ID:** `LST-N-003`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487782`](https://doi.org/10.5281/zenodo.25487782)
- **Category:** Systems Engineering, Licensing & Cryptographic Architecture
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

## Abstract
Vertically integrated hardware–software teams face an asymmetric legal and engineering tension: modern mechanical, electromagnetic, fluid, and PCB design workflows rely heavily on `GPL`- and `LGPL`-licensed engineering tools (`Gmsh`, `CalculiX`, `Elmer FEM`, `openEMS`, `OpenFOAM`, `OpenCASCADE`, `KiCad`, `Blender`), whereas shipped embedded firmware, edge operating systems, and proprietary control binaries require strict copyleft isolation and predictable royalty-free commercial licensing. Informal pre-release license reviews fail routinely through transitive header inclusions (such as Eigen's optional `LGPL` sparse modules [2]) and accidental static linkage. This note specifies a mechanical, compile-time and OS-boundary isolation architecture — covering four enforceable tiers of SPDX clearance, the `-DEIGEN_MPL2_ONLY` compile-time firewall [2], `posix_spawn` clean-room process isolation over neutral interchange formats [1], and a permissive Post-Quantum Cryptography (PQC) stack built on `OpenSSL 3.5 LTS` (`Apache-2.0`) [3, 6] and Linux Foundation PQCA `mldsa-native` (`Apache-2.0 OR ISC OR MIT`) [4].

*Disclaimer: This note documents engineering architecture and mechanical compliance controls; it is not formal legal advice. Organizations should review final distribution boundaries with qualified IP counsel.*

## 1. The Four-Tier Mechanical Clearance Model
Rather than managing software licenses through ad-hoc spreadsheets, engineering pipelines should classify every third-party component into one of four mutually exclusive architectural tiers enforced in CI and build scripts:

| Tier | Deployment Scope | Permitted SPDX Licenses | Mandatory Isolation Mechanism |
| :--- | :--- | :--- | :--- |
| **Tier 1: Shipped Customer Binaries** | Embedded MCUs, edge SoMs, customer SDKs, shipped firmware | `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `MIT`, `ISC`, `CC0-1.0`, `LicenseRef-Intel-ISSL` (where redistribution permitted) | Direct static or dynamic linkage permitted; mandatory SPDX attribution bundle generated at release. Zero `GPL`, `AGPL`, `LGPL`, `SSPL`, or dual-license GPL/commercial-buyout dependencies. |
| **Tier 2: Internal Host-Linked Libraries** | Engineering workstations and internal cloud simulation runners (conservative house policy: excluded from Tier 1 customer binaries) | Permissive + `MPL-2.0` (with strict firewall) + unmodified `LGPL-2.1` | `MPL-2.0` libraries like `Eigen` compiled strictly with `-DEIGEN_MPL2_ONLY` [2] *(note: unmodified `MPL-2.0` files are legally shippable with file-level notice/source availability; keeping them in Tier 2 is an optional stricter house policy)*. `LGPL-2.1` kernels (e.g., `OpenCASCADE` / `OCCT` under `LGPL-2.1-only WITH OCCT-exception-1.0`) linked **strictly dynamically** (`.so` / `.dylib`), never statically, and excluded from customer build targets. |
| **Tier 3: Clean-Room Out-of-Process CLI Tools** | Internal CAD, FEA, CFD, EM, ECAD, and rendering pipelines | `GPL-2.0-only`, `GPL-2.0-or-later`, `GPL-3.0-only`, `AGPL-3.0-only` (internal execution only; never distributed or network-exposed if modified) | Strictly invoked as standalone external executables via `posix_spawn()` / `execv()` exchanging **neutral, non-proprietary-ABI interchange files** (`STEP`, `.inp`, Gerber, JSON) [1]. Zero shared-library linkage, zero in-process plugin hooks into proprietary code. |
| **Tier 4: Disqualified / Banned** | Prohibited across all targets | Dual-license `GPL`/commercial-buyout models (`wolfSSL` GPL tier, `CGAL` GPLv3/commercial), `CC-BY-NC` / non-commercial AI weights | Hard compile/CI rejection; replaced upfront with permissive commercial equivalents (e.g., `manifold3d` `Apache-2.0` instead of `CGAL`; `OpenSSL 3.5` + `mldsa-native` instead of `wolfSSL`). |

## 2. Mechanical Enforcement Primitives

### 2.1 The Compile-Time Eigen Copyleft Firewall (`-DEIGEN_MPL2_ONLY`)
`Eigen` is the de facto C++ linear algebra library across robotics, physics, and embedded control. While its core is licensed under `MPL-2.0` (file-level weak copyleft compatible with proprietary codebases when unmodified), several specialized sparse solvers and ordering modules inside the Eigen tree incorporate third-party `LGPL`-licensed code [2].

Without an explicit compiler guard, a single incidental `#include` during refactoring silently introduces `LGPL` code into a statically linked proprietary binary. Passing:
```text
-DEIGEN_MPL2_ONLY
```
globally across every CMake / Makefile target activates Eigen's built-in preprocessor `#error` firewall (`COPYING.README` [2]), causing any accidental inclusion of a non-MPL2 / `LGPL` header to fail compilation immediately.

### 2.2 Clean-Room Process Isolation (`posix_spawn` Over Neutral Interchange)
Under the GNU GPL, source-distribution obligations trigger upon *conveying/distributing* modified or combined works (whereas `AGPL-3.0` additionally triggers upon remote network interaction with a modified version). Thus private internal execution of an unmodified `GPL` CLI tool imposes no obligation to open-source proprietary inputs or outputs. Moreover, under the Free Software Foundation's published guidance [1], executing an unmodified `GPL` program as a separate process via standard OS execution interfaces and communicating strictly through command-line arguments and neutral data files (`STEP` AP214/AP242, CalculiX `.inp`, RS-274X Gerbers, JSON manifests) constitutes an **aggregate** of independent programs rather than a combined derivative work — preserving a clean architectural boundary even if pipelines are later packaged separately.

Engineering enforcement rules for Tier 3 tools (`Gmsh`, `CalculiX`, `Elmer FEM`, `openEMS`, `OpenFOAM`, `KiCad CLI`, `Blender`):
1. **Never link against their internal libraries** (no `libgmsh`, no `libblender`, no embedded `bpy` linked into proprietary binaries).
2. **Invoke strictly via `posix_spawn()` (or `fork`/`execv`) with explicit argument arrays** — never via `system()` or shell string interpolation, eliminating both command-injection surfaces and implicit environment leakage.
3. **Treat neutral interchange schemas as the contract boundary:** Input geometry/meshes and output solver/CAM artifacts belong to the engineering organization's proprietary data pipeline, cleanly decoupled from the `GPL` binary.

## 3. Permissive Post-Quantum Cryptography (PQC) Stack Architecture
With NIST's finalization of **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, and **FIPS 205 (`SLH-DSA`)** [5], hardware–software teams adopting quantum-resistant TLS and signed firmware can avoid per-SKU dual-license `GPLv2`/commercial TLS buyouts by standardizing on a 100% permissive stack across both Linux edge processors and bare-metal microcontrollers:

| Execution Domain | Recommended Permissive Stack | Exact SPDX Expression | Standards, Verification & Footprint Notes |
| :--- | :--- | :--- | :--- |
| **Edge Linux / Application Processors** | **OpenSSL 3.5 LTS** (released April 8, 2025; LTS supported through April 8, 2030 [3]) | `Apache-2.0` | Native built-in `ML-KEM-512/768/1024` (FIPS 203), `ML-DSA-44/65/87` (FIPS 204), `SLH-DSA` (FIPS 205) [5], `SHA3-512` (FIPS 202), and hybrid TLS 1.3 key exchange (`X25519MLKEM768`) with zero external provider plugins. |
| **Constrained Microcontrollers (Bootloaders / Root-of-Trust)** | **Linux Foundation PQCA `mldsa-native` / `mlkem-native`** [4] (+ `PQClean` `SLH-DSA`) | `Apache-2.0 OR ISC OR MIT` (`CC0-1.0` / `MIT` for `PQClean`) | Portable C90 implementations with `CBMC` memory/UB-safety verification on C90 and `HOL-Light` functional proofs on supported assembly backends (`x86-64`/`AArch64`) [4]. **RAM caveat:** Naive non-streaming `int32` storage of matrix $\hat{A} \in R_q^{k\times \ell}$ requires $16.0\text{ KiB}$ (`ML-DSA-44`), $30.0\text{ KiB}$ (`ML-DSA-65`), and **$56.0\text{ KiB}$ (`ML-DSA-87`)** (plus $3.6\text{–}7.1\text{ KiB}$ for `pk + sig`); achieving sub-$32\text{ KiB}$ SRAM on Cortex-M requires **on-the-fly streaming expansion of $\hat{A}$**. |
| **High-Throughput Hashing & Integrity** | **SHA3-512 (`FIPS 202`) / `KMAC256` (512-bit output, `SP 800-185`)** + **Official `BLAKE3`** | `Apache-2.0` / (`CC0-1.0 OR Apache-2.0`) | Provides **256-bit post-quantum preimage resistance** against Grover search ($O(2^{512/2}) = 2^{256}$) and **256-bit classical collision resistance** (Birthday bound $2^{256}$; abstract quantum query complexity is $O(2^{512/3}) \approx 2^{170.7}$ under BHT, while memory-cost analyses keep practical quantum collision cost near $2^{256}$), paired with SIMD Merkle XOF (`BLAKE3`) where non-FIPS throughput is required. |

## 4. Failure Modes & Audit Pitfalls
1. **Static linking of `LGPL` via package managers:** Default `vcpkg`, `Conan`, or Homebrew static builds can silently pull static `.a` archives of `LGPL` dependencies into shipped binaries. Release CI must run automated `otool -L` / `ldd` / `nm` symbol and linkage audits against a strict allowlist.
2. **Transitive Python / C++ wheel contamination:** Even when top-level libraries are `Apache-2.0`, transitive bindings (such as Python CAD wrappers dynamically loading `OCCT` or `CGAL`) must remain strictly separated from customer-shipped build graphs.
3. **Assuming FIPS 140-3 certificate coverage automatically includes every algorithm:** While OpenSSL 3.5 ships native PQC algorithms and OpenSSL Corporation submitted version `3.5.4` as the CMVP FIPS 140-3 evaluation baseline [6], regulated federal deployments must always verify the exact validated module certificate number, operating environment, and approved-algorithm scope rather than conflating library support with CMVP certification.
4. **Conflating internal `GPL` execution with customer redistribution:** Running a `GPL` CLI tool inside an internal build pipeline imposes zero obligation to open-source proprietary inputs or outputs; however, shipping that `GPL` binary *inside* a customer device or installer immediately triggers source-distribution obligations for that binary (and, under `AGPL-3.0`, exposing a modified tool over a network triggers remote source obligations).

## References
1. Free Software Foundation. *Frequently Asked Questions about the GNU Licenses* (Sections: "What is the difference between an 'aggregate' and other kinds of 'modified versions'?" and "Mere aggregation vs. combining modules").
2. Eigen Project. *Eigen Licensing & `COPYING.README`* (`EIGEN_MPL2_ONLY` preprocessor guard documentation).
3. OpenSSL Project (2025). *OpenSSL 3.5.0 Final Release Announcement & LTS Schedule* (April 8, 2025 – April 8, 2030; native FIPS 203/204/205 support).
4. Linux Foundation Post-Quantum Cryptography Alliance (PQCA). *`mldsa-native` and `mlkem-native` Portable C90 Implementations* (`CBMC` and `HOL-Light` verification documentation).
5. NIST (2024). *FIPS PUB 203 (ML-KEM)*, *FIPS PUB 204 (ML-DSA)*, and *FIPS PUB 205 (SLH-DSA)*. National Institute of Standards and Technology.
6. OpenSSL Corporation (2025–2026). *OpenSSL 3.5.4 FIPS 140-3 CMVP Submission & Validation Updates*.

### Citation
```bibtex
@techreport{rosecraft2026_lstn003,
  title       = {Clean-Room Copyleft Isolation and Permissive Post-Quantum Cryptographic Hygiene for Hardware--Software Systems},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-N-003},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487782},
  url         = {https://lastelle.ai/research/clean-room-copyleft-pqc-hygiene/}
}
```
