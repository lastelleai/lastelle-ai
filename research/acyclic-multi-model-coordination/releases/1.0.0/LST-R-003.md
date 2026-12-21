# LST-R-003: Vendor-Neutral Multi-Model Coordination Over Acyclic Work Graphs

- **Document ID:** `LST-R-003`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487443`](https://doi.org/10.5281/zenodo.25487443)
- **Category:** Distributed Agent Systems & Coordination Architecture
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

## Abstract
Multi-agent software engineering frameworks frequently couple coordination state to a single model vendor's runtime, rely on unstructured chat transcripts for task handoff, and lack mechanical invariants for dependency ordering, ownership, or crash-safe message delivery. This paper specifies a minimal, vendor-neutral local coordination architecture built around a Model Context Protocol (MCP) bus [1] over an embedded transactional store (`SQLite` in WAL mode [2]). Rather than synchronizing agents through free-form conversational polling, heterogeneous models from distinct providers collaborate over five formally checkable primitives: (1) a shared immutable mission envelope, (2) a cycle-checked Directed Acyclic Graph (DAG) of work nodes, (3) creator-locked node ownership with explicit capability tokens, (4) explicit-acknowledgment monotonic unread message cursors (at-least-once delivery with consumer idempotency), and (5) an in-transaction post-quantum hash-chained mutation audit ledger (`SHA3-512` [4] with optional `KMAC256` 512-bit MAC [5]). We derive the core safety invariants, analyze why single-store SQLite atomicity avoids dual-store crash divergence and POSIX `fcntl` thread-lock hazards, and document why a zero-JavaScript server-rendered inspection view eliminates client-side state desynchronization bugs.

## 1. Architectural Motivation: Decoupling Coordination from Model Vendors
Practical engineering increasingly benefits from combining heterogeneous models — pairing distinct frontier families for implementation, formal review, and systems debugging on the same repository. Single-vendor orchestration runtimes create three structural liabilities:
1. **Vendor lock-in at the state layer:** Work plans, dependency status, and review handoffs remain trapped inside one provider's conversation thread.
2. **Unbounded conversational drift:** Passing task state through appended chat prose causes lost dependencies, duplicate edits to the same module, and circular task deadlocks.
3. **Silent concurrency races:** Multiple autonomous workers reading and updating shared files or task lists without transactional cursors either drop messages or re-execute already-consumed instructions.

A local, vendor-neutral coordination bus resolves these liabilities by separating **state & invariant enforcement** (owned by a deterministic native server) from **reasoning** (performed by any MCP-compatible client over `stdio` or localhost `HTTP` [1]).

## 2. Formal State Model & Core Invariants
Let the coordination state be a tuple $\mathcal{S} = (M, G, \Omega, C, L)$, persisted **atomically inside a single transactional database** (`SQLite` with `journal_mode=WAL`, `synchronous=FULL`, and bounded busy timeout [2]):

### 2.1 Cycle-Checked Acyclic Work Graph ($G = (V, E)$)
Each task is a node $v \in V$ with status $\sigma(v) \in \{\text{PENDING}, \text{IN\_PROGRESS}, \text{BLOCKED}, \text{DONE}\}$ and directed dependency edges $(u, v) \in E$ denoting "$u$ must precede $v$."

**Invariant 1 (Strict Acyclicity):** Let $\operatorname{Reachable}^*_{G'}(v)$ denote the reflexive-transitive ($\ge 0$-hop) reachable set from $v$ in the proposed combined graph $G' = (V, E \cup E')$. Before committing any node insertion or batched edge update $E'$, the store executes a transactional Breadth-First Search (BFS) over $G'$ from every proposed target to verify:
$$\forall (u, v) \in E',\quad u \notin \operatorname{Reachable}^*_{G'}(v)$$
Evaluating reachability on the combined graph $G'$ (rather than independently against the pre-commit graph $G$) atomically rejects self-loops ($u = v$, caught at 0 hops), mutually cyclic pairs inserted in the same batch, and arbitrary multi-hop cycles prior to commit, guaranteeing topological schedulability at all times.

### 2.2 Creator-Locked Ownership & Capability Authentication ($\Omega$)
Every mutating RPC carries an authenticated actor identity resolved in constant time from a hardened capability-token registry. To prevent symlink substitution and parent-directory TOCTOU races, the registry file is opened via component-wise `openat(..., O_NOFOLLOW | O_DIRECTORY)` traversal (or Linux `openat2(RESOLVE_NO_SYMLINKS)`), final `O_NOFOLLOW | O_NONBLOCK`, and post-open `fstat` verification of regular file (`S_ISREG`) and `st_nlink == 1`.

**Invariant 2 (Ownership Isolation):** Each node $v \in V$ records its immutable `owner_actor` at creation. Subsequent mutations to $v$ are permitted **if and only if**:
$$\text{actor} = \Omega(v) \;\lor\; \text{actor} \in \mathcal{A}_{\text{admin}}$$
Unauthorized cross-agent overwrites fail closed and append an authenticated denial record to the audit ledger $L$. This prevents one model from silently rewriting or closing another model's active engineering slice.

### 2.3 Explicit-Acknowledgment Monotonic Unread Cursors ($C$)
Free-form polling either floods context windows with repeated history or misses interleaved messages during concurrent posts. Each message carries a strictly monotonic integer sequence ID $m_{\text{seq}} \in \mathbb{N}^+$ assigned inside the write transaction, and each registered agent $a$ maintains a persistent acknowledged cursor $c_a \in \mathbb{N}$.

**Why auto-advancing on read fails:** Advancing $c_a$ inside the `read` transaction *before* the JSON-RPC response traverses `stdio`/HTTP and is durably processed by the consumer creates a commit-before-transport crash window: a socket reset or client crash after SQLite commit permanently drops the batch (**at-most-once**, not exact-once delivery).

**Invariant 3 (Monotonic At-Least-Once Delivery with Explicit Acknowledgment):** Unread consumption is split into two distinct operations:
1. **`read_unread(a, K)`:** Returns up to $K$ messages with $m_{\text{seq}} > c_a$ ordered ascending without mutating $c_a$.
2. **`ack_cursor(a, m_{\text{seq}})`:** Executes transactionally, advancing $c_a \leftarrow \max(c_a, m_{\text{seq}})$ only after the consumer has received and processed the batch.

Under server or client crash before `ack_cursor`, $c_a$ does not advance and messages are re-delivered cleanly (requiring idempotent consumer handling keyed by $m_{\text{seq}}$); once `ack_cursor` commits, no message $\le c_a$ is re-delivered as unread and no gap is silently skipped.

### 2.4 Single-Store Tamper-Evident Mutation Ledger ($L$)
Every accepted or denied state mutation appends a length-bounded canonical JSON record inside an append-only `audit_log` table **within the exact same SQLite WAL transaction** as the state mutation itself, chained via NIST `FIPS 202` `SHA3-512` [4] (with fixed 64-byte predecessor digest $h_{k-1}$, genesis IV $h_0 = 0^{64}$, and optional NIST `SP 800-185` `KMAC256` authentication with 512-bit output [5]):
$$h_k = \operatorname{SHA3\text{-}512}\!\left(h_{k-1} \;\|\; \text{canonical\_json}(e_k)\right)$$

**Why single-store transactional logging is mandatory:** Writing the audit ledger to an external flat JSONL file alongside SQLite creates an unrecoverable dual-store crash window (a `SIGKILL` or power loss between SQLite commit and JSONL `fsync()` permanently desynchronizes state from the hash chain). Moreover, guarding an external file with POSIX `fcntl(F_SETLKW)` is **process-scoped, not thread-scoped**: in a multithreaded HTTP worker pool, threads in the same process do not exclude one another via `fcntl`, and closing any file descriptor to the inode releases the process lock. Keeping $L$ inside the same SQLite transaction eliminates both failure modes while still supporting deterministic offline JSONL export and independent hash-chain verification.

## 3. Transport Hygiene & Operational Boundaries
Running a local coordination server under multi-agent concurrency introduces four classic systems failure modes that must be bounded mechanically:

| Failure Mode | Deterministic Control |
| :--- | :--- |
| **JSON parser ambiguity & numeric drift** | Strict RFC 8259 [3] parser rejecting duplicate keys and enforcing a 128-level recursion cap. Integer tokens parse strictly via exact `int64_t` (`std::from_chars`) so 64-bit JSON-RPC IDs never lose precision above $2^{53}$; floating-point tokens use `"C"`-locale `strtod_l` / `std::to_chars` exact round-tripping. |
| **Multi-process SQLite lock contention** | WAL mode [2] for concurrent readers alongside serialized writers, explicit transaction retry bounds, and bounded worker-pool admission control returning HTTP `503` backpressure instead of unbounded thread spawning. |
| **Workspace path escape in delegated checks** | Explicit allowlisted workspace root confinement before invoking any external verification tool; relative `..` and symlink escapes fail closed. |
| **Observer UI state drift & XSS surface** | Zero-JavaScript, zero-timer server-rendered HTML view (`GET /`) with strict `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, and `Cache-Control: no-store`. Human operators inspect exact SQLite snapshot truth on demand without polling loops or client-side hydration lag. |

## 4. Formal & Empirical Verification Surface
Because the state machine is compact and deterministic, every core invariant admits multi-layered verification:
- **Abstract formal proofs:** Acyclicity preservation (`creates_cycle` BFS soundness on $G'$) and ownership/cursor state transitions can be verified in SMT (`Z3`) and interactive theorem provers (`Lean 4`) alongside exhaustive small-graph checks.
- **Differential & sanitizer fuzzing:** Feeding thousands of byte-mutated JSON-RPC frames under AddressSanitizer and fatal UndefinedBehaviorSanitizer (`-fsanitize=address,undefined -fno-sanitize-recover=all`) verifies memory safety and fail-closed parser behavior.
- **Multi-process WAL soak & fault injection:** Concurrent writer processes exercising SQLite lock contention, HTTP backpressure (`503`), mid-read client disconnects, and ledger tamper/truncation/reordering checks validate behavior outside idealized unit tests.

## 5. Scope Limits & Non-Goals
This architecture intentionally excludes three classes of functionality:
1. **No distributed multi-host consensus:** A single-host SQLite WAL store is optimal for local workstation or single-enclave engineering teams; cross-datacenter multi-writer replication requires a Raft/Paxos log rather than SQLite.
2. **No substitute for OS-level sandboxing:** An MCP bus enforces task-graph and message invariants, not filesystem or network confinement of the model clients themselves. Agents executing shell commands still require OS kernel sandboxing (`Seatbelt`/`Landlock`).
3. **No semantic arbitration:** The bus prevents cycles and unauthorized overwrites, but cannot judge whether a completed node's code is semantically correct — that remains the job of deterministic build/test gates and blind cross-model verification (`LST-R-002`).

## References
1. Model Context Protocol Specification (JSON-RPC 2.0 transport & tool schema). Anthropic / Open MCP Specification.
2. Hipp, D. R. *SQLite Write-Ahead Logging (WAL) Documentation*. SQLite Consortium.
3. Bray, T. (Ed.) (2017). *RFC 8259: The JavaScript Object Notation (JSON) Data Interchange Format*. IETF.
4. NIST (2015). *FIPS PUB 202: SHA-3 Standard*. National Institute of Standards and Technology.
5. Kelsey, J., Chang, S., & Perlner, R. (2016). *NIST SP 800-185: SHA-3 Derived Functions: cSHAKE, KMAC, TupleHash and ParallelHash*. NIST.

### Citation
```bibtex
@techreport{rosecraft2026_lstr003,
  title       = {Vendor-Neutral Multi-Model Coordination Over Acyclic Work Graphs},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-R-003},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487443},
  url         = {https://lastelle.ai/research/acyclic-multi-model-coordination/}
}
```
