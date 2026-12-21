# LST-R-002: Blind Cross-Model Verification and Experiment-Settled Defect Adjudication

- **Document ID:** `LST-R-002`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487373`](https://doi.org/10.5281/zenodo.25487373)
- **Category:** Verification Methodology & Standards
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

## Abstract
As engineering teams increasingly deploy large language models to write and audit production software, a widespread anti-pattern has emerged: asking the same model family — or a second model primed with the author's summary — to sign off on a change. This practice collapses into correlated self-attestation, mirroring the correlated-failure limits documented empirically in multiversion software engineering [1]. Even across distinct frontier model families, empirical reviews exhibit orthogonal blind spots: one family routinely catches concurrency or protocol races while overlooking input-ceiling or exit-code inconsistencies, and vice versa. This specification formalizes `REV-STD-001`, a vendor-neutral verification protocol built on **six** mechanical rules: immutable cryptographic subject freezing, blind orthogonal role rotation, deterministic experiment-settled adjudication, strict separation of review commentary from release authority, dependency-scoped reopening on toolchain or environment drift, and non-inheritance of scratch prototypes into production.

## 1. Failure Modes of Conventional AI Code & Architecture Review
Structured human software inspections established early that independent preparation and role separation dominate ad-hoc walkthroughs [4]. When stochastic models review code without structural isolation, four repeatable failure modes arise:

1. **Confirmation anchoring (priming bias):** Providing an implementer's "all checks passed" narrative or a prior reviewer's verdict collapses independent exploration into verification of the narrator's framing.
2. **Correlated model blind spots:** Models sharing pre-training corpora, post-training rubrics, or family inductive biases exhibit correlated false negatives on boundary conditions (truncation limits, crash-recovery torn writes, file-descriptor leaks, or implicit defaults), directly paralleling non-independent defect survival in classical N-version programming studies [1].
3. **Prose-settled disputes:** When two reviewers disagree over whether a defect is reachable, resolving the disagreement through additional prose debate favors fluency over ground truth.
4. **Scope conflation between specification proofs and host reality:** Teams routinely conflate a machine-checked theorem over an abstract model with end-to-end runtime soundness on a live OS kernel [2], ignoring unmodeled I/O, locking, timeouts, and environment drift.

## 2. The Six Mandatory Rules of REV-STD-001

### Rule 1 — Freeze One Immutable Subject
Every independent reviewer (drawn from at least two distinct model families, or human + independent model) receives the exact same frozen subject identity:
- Exact repository commit/tree digest and cryptographic fingerprints (`SHA3-512` per NIST FIPS 202 [3]) of all compiled binaries, policies, and schemas under review.
- Exact phase scope, authoritative requirements, target execution environment, and evidence inventory.
- **Blindness constraint:** Both the implementer's verdict and every sibling reviewer's findings are strictly withheld until all initial assessments are recorded. Authorship by any participating model must be disclosed upfront.

### Rule 2 — Assign Orthogonal Blind Roles (Rotated Every Round)
To maximize defect-class coverage rather than producing redundant surface summaries, reviewers are assigned non-overlapping falsification charters that rotate across review rounds:
- **Role A — Authority & Proof Auditor:** Traces authority boundaries, trust roots, proof assumptions, axiomatic blind spots, aliased resources (symlinks, hardlinks, mount/path aliasing), and stale-state replay paths.
- **Role B — Production & Fault-Propagation Auditor:** Traces live execution workflows, unbounded blocking waits, resource exhaustion, crash and torn-write recovery, exit-code vs. structured-output agreement, operator error inference, and out-of-spec input edge cases.
- **Dual control obligation:** Every reviewer must verify at least **one positive control** (confirming the intended path actually executes) and **explicitly attempt to falsify their own conclusions** before issuing a verdict.

### Rule 3 — Settle Disagreements by Deterministic Experiment, Never Prose
Whenever reviewers disagree on reachability, severity, or behavior:
- Each side exchanges the **smallest failing input** (or deterministic simulation seed) and the exact expected vs. observed outcome.
- The claim is executed against the frozen snapshot on a clean environment.
- **Policy ambiguity escalation:** If the underlying requirement itself is underspecified, reviewers enumerate competing interpretations and escalate to the human architecture owner. Agreement between two models never defines missing policy.

### Rule 4 — Hard Authority Boundary
No model reviewer — individually or by consensus — holds authority to:
- Waive a mandatory verification gate,
- Relax a locked architectural invariant,
- Declare an unmeasured target operating system or hardware host "qualified," or
- Self-approve a production release or policy relaxation.

### Rule 5 — Narrow Reopening on Dependency Drift
Every verification claim must record its explicit dependency closure: policy digest, compiler/toolchain identity, target language implementation, OS kernel/ABI assumptions, and runtime environment. Prior review conclusions may be reused **only** while those exact dependency digests remain unchanged. Any unexplained incident, changed trust boundary, or repeated defect escape invalidates cached confidence and mandates full re-review.

### Rule 6 — Scratch-to-Production Non-Inheritance
Proofs, schema prototypes, and micro-harnesses developed in scratch workspaces never confer verification credit onto production binaries. Every positive control and negative fault-rejection test (including compile-fail regressions and live host kernel checks) must be reproduced directly against compiled production artifacts on a clean version-control baseline.

## 3. Graded Verification Evidence Taxonomy
To eliminate conflation between unbounded mathematical proofs, finite-state model checking, and host execution [2], every claim in a `REV-STD-001` review must carry one or more explicit, non-interchangeable evidence labels:

| Evidence Label | Exact Scope Proven | Explicitly NOT Proven |
| :--- | :--- | :--- |
| `SPEC_PROVEN_TP` | Machine-checked unbounded theorem in an interactive theorem prover (e.g., `Lean 4`, `Rocq`/`Coq`, `Isabelle/HOL`) over a stated abstract specification, with zero unproven axioms or gaps. | Faithfulness of the compiled binary to the abstract model; unmodeled OS/I/O/timing behavior. |
| `SPEC_CHECKED_MC_SMT` | Exhaustive bounded state-space model checking (e.g., `TLA+`/`TLC`) or decidable SMT solver verification (`Z3`) over declared bounds/theories. | Unbounded state spaces beyond the checked bound; runtime host behavior. |
| `IMPL_DST_VERIFIED` | Deterministic Simulation Testing (seeded fault injection, crash/restart, lock contention) on the real implementation. | Exhaustive coverage outside the simulated fault space or real kernel ABI quirks. |
| `IMPL_DIFF_FUZZED` | Differential conformance and sanitizer-instrumented fuzzing (`ASan`/`UBSan`) comparing compiled binaries against a reference oracle. | Liveness, resource exhaustion under production load, or OS-level confinement. |
| `HOST_QUALIFIED` | Live positive and negative behavioral tests executed directly on the target OS kernel, architecture, and privilege level. | Portability to untested kernels, architectures, or updated toolchains. |
| `IMPL_REFINED` | Formal refinement correspondence linking concrete implementation semantics (e.g., C/IR) to the abstract specification [2]. | Compiler/ISA translation bugs (unless binary translation validation or a verified compiler is used) and physical hardware faults. |

## 4. Standardized Blind Handoff Schema
Every review round records a structured verdict separating **patch advancement** (whether code may advance to the next engineering phase) from **production release justification** (whether target-host qualification is complete):

```text
Claim / Scope ID:
Assigned Role: [Role A: Authority & Proof | Role B: Production & Fault-Propagation]
Frozen Candidate Identity: [Commit/Tree SHA, Binary & Policy SHA3-512]
Dependency Closure (Rule 5): [Toolchain/Compiler Digests, Target OS/Kernel/ABI, Policy Epoch]
Authoritative Decider & All Consumers:
Observable Side Effects:
Strongest Positive Control: [Command, Inputs, Exit Code, Output]
Smallest Counterexample / DST Seed: [Exact Reproducer, Expected vs. Actual]
Scope of Isolation During Failure: [What Remains Usable vs. Held]
Uncertain-Effect Reconciliation Rule:
Verification Evidence Labels (Set): [SPEC_PROVEN_TP | SPEC_CHECKED_MC_SMT | IMPL_DST_VERIFIED | IMPL_DIFF_FUZZED | HOST_QUALIFIED | IMPL_REFINED]
Unresolved Assumptions & Blind Spots:
Verdict:
  Patch Advancement: [GO | NO-GO | BLOCKED_ENV]
  Production Release: [JUSTIFIED | NOT_JUSTIFIED]
```

## 5. Boundary Conditions & Limits of the Protocol
`REV-STD-001` improves defect discovery and prevents premature sign-off, but has three explicit limits:
1. **Common-mode specification blindness:** If both reviewers evaluate against a flawed requirement document, blind rotation can verify adherence to the wrong requirement [1]. External domain testing and real-world fault modeling remain mandatory.
2. **Environment-blocked verification (`BLOCKED_ENV`):** A review conducted inside a restricted sandbox cannot verify kernel-level isolation, real filesystem `fsync` durability, or cross-OS ABI behavior; the protocol forbids upgrading `BLOCKED_ENV` to `HOST_QUALIFIED` by reasoning alone.
3. **Cost vs. cadence trade-off:** Full blind dual-role review is reserved for architectural boundaries, trust-critical code, and release gates — not trivial formatting diffs, which belong exclusively to fast deterministic tooling.

## References
1. Knight, J. C., & Leveson, N. G. (1986). An experimental evaluation of the assumption of independence in multiversion programming. *IEEE Transactions on Software Engineering*, SE-12(1), 96–109.
2. Klein, G., et al. (2009). seL4: Formal verification of an OS kernel. *Proceedings of the ACM SIGOPS 22nd Symposium on Operating Systems Principles (SOSP)*, 207–220.
3. NIST (2015). *FIPS PUB 202: SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*. National Institute of Standards and Technology.
4. Fagan, M. E. (1976). Design and code inspections to reduce errors in program development. *IBM Systems Journal*, 15(3), 182–211.

### Citation
```bibtex
@techreport{rosecraft2026_lstr002,
  title       = {{REV-STD-001}: Blind Cross-Model Verification and Experiment-Settled Defect Adjudication},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-R-002},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487373},
  url         = {https://lastelle.ai/research/blind-cross-model-verification/}
}
```
