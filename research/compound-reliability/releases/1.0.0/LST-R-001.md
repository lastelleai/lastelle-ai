# LST-R-001: Against the Naive $p^n$ Fallacy — Absorbing-State Bounds, Verifier Soundness, and Failure Correlation in Multi-Step Agentic Systems

- **Document ID:** `LST-R-001`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487275`](https://doi.org/10.5281/zenodo.25487275)
- **Category:** Formal Systems & Reliability Theory
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

## Abstract
A widely repeated heuristic in AI systems engineering asserts that an agent with per-step accuracy $p = 0.95$ achieves only $p^5 = 77.38\%$ end-to-end reliability across 5 steps and $p^{20} = 35.85\%$ across 20 steps. While algebraically exact for open-loop, independent and identically distributed (i.i.d.) Bernoulli trials, this model mischaracterizes engineered multi-step systems in two opposite ways. First, introducing localized deterministic verification gates with bounded retries transforms exponential decay into a sharp absorbing-state Markov process whose clean-completion probability rises from $35.85\%$ to $99.75\%$ at $n = 20, k = 3$ under a sound and complete verifier ($d = 1, \alpha = 0$), with identically zero silent error propagation ($P_{\text{escape}} = 0$). Second, relaxing the idealized soundness assumption reveals a strict ceiling that naive retry optimism also misses: under stationary independent retries, any non-zero undetected escape rate $e = 1 - d > 0$ caps asymptotic per-step clean reliability at $p(1-\alpha) / [p(1-\alpha) + (1-p)e]$ even as retries $k \to \infty$. Finally, we analyze positive latent-difficulty correlation via an exact Beta-Binomial model and prove a **Jensen concavity reversal**: whereas open-loop $f(\theta) = \theta^n$ is strictly convex ($\mathbb{E}[\theta^{20}]$ rises from $35.85\%$ to $65.12\%$ at $\kappa = 5$), the gated response $g(\theta) = (1 - (1-\theta)^3)^{20}$ is strictly concave above $\theta_{\text{inf}} = 0.6764$ ($\mathbb{E}[g(\theta)]$ declines from $99.75\%$ to $96.18\%$ at $\kappa = 5$), yet under a sound fail-closed gate ($e = 0$) every remaining failure halts cleanly with zero silent corruption. Multi-step reliability is therefore governed not by raw step count $n$, but by the coupled triad of verifier soundness, checkpoint blast radius, and cross-step failure correlation.

## 1. Problem Statement & Hidden Assumptions of the $p^n$ Heuristic
The expression
$$P_{\text{naive}}(n) = p^n$$
is frequently cited to argue that long-horizon autonomous workflows are fundamentally infeasible without near-unity base-model accuracy ($p \ge 0.999$). Evaluating $p = 0.95$ yields $P_{\text{naive}}(5) = 0.7738$, $P_{\text{naive}}(10) = 0.5987$, $P_{\text{naive}}(20) = 0.3585$, and $P_{\text{naive}}(50) = 0.0769$.

This calculation is **sufficiently guaranteed** under four strong structural assumptions held simultaneously (note that these assumptions are sufficient, not strictly necessary—for example, heterogeneous independent steps $p_1 = 0.9025, p_2 = 1.00$ still multiply to $0.95^2$):
1. **Open-loop execution (zero local verification):** No intermediate check detects and blocks a faulty state transition before the next step consumes it.
2. **Zero local recovery ($k = 1$):** Every step receives exactly one attempt, with no bounded retry or transactional state rollback.
3. **Strict mutual independence:** Step outcomes $X_1, \dots, X_n \in \{0, 1\}$ satisfy $P(X_i = 1 \mid X_1, \dots, X_{i-1}) = p$ for all $i$.
4. **Identical marginal difficulty:** Every step has identical error probability $1 - p$ regardless of whether it is deterministic glue, schema-constrained transformation, or open-ended synthesis.

Real production systems — compilers, distributed consensus protocols, aerospace flight-control loops, and deterministically gated agent pipelines [3] — are explicitly architected to violate Assumptions 1 and 2, and naturally violate Assumptions 3 and 4.

## 2. Absorbing-State Markov Model with Verification Gates
Consider a single workflow step $i$ guarded by a local verification gate $G_i$ (such as a type checker, schema validator, static analyzer, formal solver, or unit-test oracle) with a bounded retry budget of $k \ge 1$ attempts and transactional state rollback upon rejection [1].

On each attempt, the generator produces a valid candidate with probability $p \in (0, 1)$ and an invalid candidate with probability $q = 1 - p$. Characterize the gate $G_i$ by two orthogonal formal-verification rates:
- **Detection rate (soundness)** $d \in [0, 1]$: probability $G_i$ catches and rejects an invalid candidate. Its complement $e = 1 - d$ is the **undetected escape rate** (silent fault propagation). A **sound** verifier satisfies $d = 1$ ($e = 0$): no invalid candidate is ever accepted.
- **False-rejection rate (incompleteness)** $\alpha \in [0, 1)$: probability $G_i$ rejects a valid candidate. A **complete** verifier satisfies $\alpha = 0$ (whereas conservative sound static analyzers commonly accept $\alpha > 0$ to guarantee $e = 0$).

Each attempt transitions into one of three disjoint outcomes:
- **Clean acceptance (absorbing success):** $a = p(1 - \alpha)$
- **Silent escape (absorbing undetected failure):** $f = (1 - p)(1 - d) = q e$
- **Caught rejection (transient retry state):** $r = (1 - p)d + p\alpha = 1 - a - f$

Because $p \in (0, 1)$ and $\alpha < 1$, we have $a > 0$, hence $r < 1$ and $1 - r = a + f > 0$ strictly. Assuming stationary conditional independence across retried attempts within the step (an assumption we explicitly stress-test in Section 4), the probability that step $i$ terminates in clean acceptance within at most $k$ attempts is the finite geometric sum [1]:
$$P_{\text{step}}(k) = a \sum_{j=0}^{k-1} r^j = a\,\frac{1 - r^k}{1 - r} = \frac{p(1 - \alpha)}{p(1 - \alpha) + (1 - p)(1 - d)}\left(1 - r^k\right)$$

The probability of an undetected silent escape within $k$ attempts is:
$$P_{\text{escape}}(k) = \frac{(1 - p)(1 - d)}{p(1 - \alpha) + (1 - p)(1 - d)}\left(1 - r^k\right)$$

And the probability of safe, fail-closed budget exhaustion (explicit halt requiring escalation, with zero state corruption) is $r^k$, satisfying the exact partition $P_{\text{step}}(k) + P_{\text{escape}}(k) + r^k = 1$.

### 2.1 Sound and Complete Deterministic Gate ($d = 1, \alpha = 0$)
When the local invariant checker is both **sound** ($d = 1, e = 0$) and **complete** ($\alpha = 0$) for the target fault class, $P_{\text{escape}}(k) = 0$ identically and $P_{\text{step}}(k) = 1 - (1 - p)^k$. Across an $n$-step pipeline with isolated step boundaries:
$$P_{\text{pipeline}}(n, k) = \left(1 - (1 - p)^k\right)^n$$

| Gate & Retry Regime ($p = 0.95$, $\alpha = 0$) | Per-Step $P_{\text{step}}$ | $n = 20$ End-to-End | $n = 50$ End-to-End | Expected Attempts/Step $\mathbb{E}[T]$ |
| :--- | :--- | :--- | :--- | :--- |
| Open-loop ($k = 1$) | $0.950000$ | $35.85\%$ | $7.69\%$ | $1.0000$ |
| Sound & complete gate ($d = 1.0, k = 2$) | $0.997500$ | $95.12\%$ | $88.24\%$ | $1.0500$ |
| Sound & complete gate ($d = 1.0, k = 3$) | $0.999875$ | $99.75\%$ | $99.38\%$ | $1.0525$ |
| Sound & complete gate ($d = 1.0, k = 4$) | $0.999994$ | $99.99\%$ | $99.97\%$ | $1.0526$ |

Notice the compute overhead: in general, expected attempts per step is $\mathbb{E}[T] = \sum_{j=1}^{k} r^{j-1} = (1 - r^k)/(1 - r) \le 1/(a + f)$. For a sound and complete gate ($d = 1, \alpha = 0$), this reduces to $\mathbb{E}[T] = (1 - (1-p)^k)/p \le 1/p = 1.0526$ for $p = 0.95$ (if $\alpha > 0$ at $d = 1$, expected attempts rise to $\le 1/[p(1-\alpha)]$). A $5.25\%$ average compute overhead at $k = 3$ lifts 20-step clean reliability from $35.85\%$ to $99.75\%$ while guaranteeing $P_{\text{escape}} = 0$.

## 3. Theorem: The Imperfect-Verifier Ceiling
The naive $p^n$ model is overly pessimistic about gated systems, but naive retry engineering is equally dangerous when verifiers are weak (for example, heuristic LLM-as-judge checks). Under stationary independent retries ($p_j = p$ across attempts) and non-self-healing escapes (where an undetected fault in step $i$ cannot be repaired by downstream steps), taking $k \to \infty$ gives a hard architectural ceiling:
$$\lim_{k \to \infty} P_{\text{step}}(k) = \frac{p(1 - \alpha)}{p(1 - \alpha) + (1 - p)(1 - d)}$$

Even with infinite retry budget, end-to-end clean completion across $n$ steps under stationary retries cannot exceed:
$$P_{\text{pipeline}}^{*}(n) = \left(\frac{p(1 - \alpha)}{p(1 - \alpha) + (1 - p)(1 - d)}\right)^n$$

| Detection Rate $d$ (Escape $e = 1 - d$) | $P_{\text{step}}(k = 3)$ | $n = 20$ ($k = 3$) | $n = 20$ Ceiling ($k \to \infty$) |
| :--- | :--- | :--- | :--- |
| $d = 0.500$ ($e = 0.500$) | $0.974344$ | $59.46\%$ | $59.48\%$ |
| $d = 0.800$ ($e = 0.200$) | $0.989520$ | $81.00\%$ | $81.10\%$ |
| $d = 0.900$ ($e = 0.100$) | $0.994674$ | $89.87\%$ | $90.03\%$ |
| $d = 0.950$ ($e = 0.050$) | $0.997268$ | $94.68\%$ | $94.88\%$ |
| $d = 0.990$ ($e = 0.010$) | $0.999353$ | $98.71\%$ | $98.95\%$ |
| $d = 0.999$ ($e = 0.001$) | $0.999823$ | $99.65\%$ | $99.89\%$ |

**Engineering implication:** Beyond $k = 3$, additional stationary retries buy less than $0.25$ percentage points at $n = 20$ across every row above. Every serious gain in long-horizon reliability comes from driving the undetected escape rate $e = 1 - d$ toward zero through deterministic, mechanical verification — never from looping a weak verifier harder. *(Note: diagnostic feedback that strictly raises conditional accuracy $p_j > p$ on later retries can beat the stationary ceiling, but still leaves $P_{\text{escape}} > 0$ whenever $e > 0$.)*

## 4. Correlation, Heterogeneous Difficulty, and Where Our Model Breaks
Two non-i.i.d. regimes invalidate both naive $p^n$ and the independent-retry formula above:

### 4.1 Positive Inter-Step Correlation & the Jensen Concavity Reversal
In real software or hardware workflows, steps share a common repository, specification quality, and domain familiarity. Model a trajectory's latent step-success probability as a non-degenerate random variable $\theta \sim \operatorname{Beta}(\mu \kappa, (1 - \mu)\kappa)$ ($\kappa < \infty$) with fixed marginal mean $\mathbb{E}[\theta] = \mu = 0.95$ and exact pairwise Bernoulli intra-class correlation $\rho = \operatorname{Var}(\theta)/[\mu(1-\mu)] = 1/(\kappa + 1)$.

1. **Open-loop convexity:** Because $f(\theta) = \theta^n$ is strictly convex on $[0, 1]$ for $n \ge 2$, Jensen's inequality [2] guarantees:
   $$P_{\text{open}}(\text{all } n \text{ succeed}) = \mathbb{E}[\theta^n] = \prod_{j=0}^{n-1} \frac{\mu \kappa + j}{\kappa + j} > \mu^n$$
2. **Gated concavity reversal:** Now consider the sound, complete gated pipeline ($d = 1, \alpha = 0, k = 3, n = 20$) with conditionally independent retries given $\theta$. Its success curve $g(\theta) = \left(1 - (1 - \theta)^3\right)^{20}$ has an exact inflection point at $\theta_{\text{inf}} = 0.6764$ and is **strictly concave** on $(\theta_{\text{inf}}, 1]$ (where nearly all probability mass sits when $\mu = 0.95$). Evaluating the exact rational Beta moment expansion $\mathbb{E}[g(\theta)] = \sum_{j=0}^{n} \binom{n}{j}(-1)^j \prod_{i=0}^{kj-1}\frac{(1-\mu)\kappa + i}{\kappa + i}$ exposes the exact reversal:

| Concentration $\kappa$ | Correlation $\rho = 1/(\kappa + 1)$ | Open-Loop $\mathbb{E}[\theta^{20}]$ | Gated ($k = 3, d = 1$) $\mathbb{E}[g(\theta)]$ | Shift vs. Gated i.i.d. ($99.75\%$) |
| :--- | :--- | :--- | :--- | :--- |
| $\kappa \to \infty$ (i.i.d.) | $0.0000$ | $35.85\%$ | $99.75\%$ | $0.00\text{ pp}$ |
| $\kappa = 1000$ | $0.0010$ | $36.20\%$ | $99.74\%$ | $-0.01\text{ pp}$ |
| $\kappa = 100$ | $0.0099$ | $39.16\%$ | $99.59\%$ | $-0.16\text{ pp}$ |
| $\kappa = 20$ | $0.0476$ | $48.72\%$ | $98.79\%$ | $-0.96\text{ pp}$ |
| $\kappa = 5$ | $0.1667$ | $65.12\%$ | $96.18\%$ | $-3.57\text{ pp}$ |

Positive latent-difficulty correlation **raises** open-loop all-pass probability while **reducing** gated bounded-retry completion by concentrating failures into hard trajectories. Crucially, however, under a **sound fail-closed gate ($e = 0$)**, every one of those $3.82\%$ hard-tail trajectories terminates in a clean explicit halt ($P_{\text{escape}} = 0$ identically) rather than silent downstream state corruption.

### 4.2 Intra-Step Retry Correlation (Deterministic Failure Walls)
Conversely, **within** a single step, repeated attempts by the same model against a frozen prompt are strongly positively correlated. Suppose a step hits an unsolvable capability wall (missing context, broken spec, or systematic blind spot) with probability $\pi_{\text{wall}} \in [0, 1 - p]$, where retry success is $0$, while solvable steps succeed with conditional probability $p_s = p / (1 - \pi_{\text{wall}})$ (preserving marginal first-attempt accuracy $p$). Then even under a sound and complete gate ($d = 1, \alpha = 0$):
$$P_{\text{step}}(k) = (1 - \pi_{\text{wall}})\left(1 - (1 - p_s)^k\right) \le 1 - \pi_{\text{wall}}$$

Again, under $e = 0$, hitting a capability wall produces a **safe explicit halt** ($r^k$ termination) with zero silent corruption. Breaking intra-step correlation requires changing the information state between retries: feeding back deterministic compiler/test counterexamples, narrowing scope, or escalating to a different model family or human operator.

### 4.3 Rollback Granularity (Blast Radius $B$)
If a sound gate ($d = 1, \alpha = 0$) verifies only once every $B$ steps (assuming $B \mid n$) instead of at every step, the effective per-block error probability becomes $q_B = 1 - p^B$ and every rejection discards $B$ steps of work. Under unbounded retries, expected step executions across an $n$-step pipeline grow exponentially in $B$:
$$\mathbb{E}[\text{step executions}] = \frac{n}{B} \cdot \frac{B}{p^B} = \frac{n}{p^B}$$
Minimizing $B$ toward $B = 1$ (verifying atomic diffs, isolated module boundaries, and single transactions) minimizes both wasted compute and state-entanglement risk.

## 5. Summary Design Law
1. **Treat $p^n$ as a lower bound on open-loop reliability under positive correlation (equivalently, $1 - p^n$ as an upper bound on open-loop failure rate) — never as a law of physics for deterministically gated systems.**
2. **Optimize verifier soundness ($e = 1 - d \to 0$) before retry depth ($k$).** Stationary retries saturate by $k = 3$; undetected escapes compound across $n$ regardless of $k$, whereas $e = 0$ converts a stochastic generator into a fail-closed deterministic outcome ($P_{\text{escape}} = 0$).
3. **Never retry identically.** Inject deterministic diagnostic feedback or switch execution strategy on rejection to break intra-step correlation.
4. **Keep checkpoint blast radius $B = 1$** wherever mechanical invariants exist, bounding expected retry work to $O(n/p)$ instead of $O(n/p^B)$.

## References
1. Feller, W. (1968). *An Introduction to Probability Theory and Its Applications*, Vol. 1 (3rd ed.). Wiley. (Absorbing Markov chains & geometric stopping sums.)
2. Jensen, J. L. W. V. (1906). Sur les fonctions convexes et les inégalités entre les valeurs moyennes. *Acta Mathematica*, 30(1), 175–193.
3. Avižienis, A., Laprie, J.-C., Randell, B., & Landwehr, C. (2004). Basic concepts and taxonomy of dependable and secure computing. *IEEE Transactions on Dependable and Secure Computing*, 1(1), 11–33.

### Citation
```bibtex
@techreport{rosecraft2026_lstr001,
  title       = {Against the Naive {$p^n$} Fallacy: Absorbing-State Bounds, Verifier Soundness, and Failure Correlation in Multi-Step Agentic Systems},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-R-001},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487275},
  url         = {https://lastelle.ai/research/compound-reliability/}
}
```
