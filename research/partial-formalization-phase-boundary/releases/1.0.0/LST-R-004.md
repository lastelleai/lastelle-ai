# The Partial-Formalization Phase Boundary: Exact Compute-Allocation Thresholds Between Incomplete Formal Specifications and Correlated Judge Panels

- **Document ID:** `LST-R-004`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487495`](https://doi.org/10.5281/zenodo.25487495)
- **Category:** Formal Systems & Reliability Theory
- **Published:** `2026-12-21`
- **Author:** Damien Rosecraft (Lastelle AI)
- **Scope:** Analytical Derivation · Public

---

## Abstract

Recent theoretical and empirical studies of multi-step LLM verification occupy two extremes: diagnosing correlated error collapse inside stochastic LLM-as-a-judge panels [1, 2, 7] or proposing end-to-end compilation of natural-language intent into complete formal specifications [5, 6]. Real-world software and hardware engineering operates almost exclusively in the **hybrid interior**, where sound deterministic checks (type systems, static analyzers, SMT solvers, theorem provers, or conservation-law invariants) cover only a partial fraction $\phi \in (0, 1)$ of defect modes while the remaining $1 - \phi$ semantic space relies on a panel of $M \ge 1$ correlated stochastic reviewers. This paper establishes exact closed-form phase boundaries governing that hybrid interior across two canonical correlation models: a hard common-mode blind-spot mixture (exact bijection $(e_1, \rho) \leftrightarrow (\gamma, \varepsilon_0)$) and a continuous Beta-Binomial latent difficulty model [7]. We prove four results: (1) substituting Kish's variance-based effective panel size $M_{\text{eff}}$ [3] as an escape-rate exponent $e_1^{M_{\text{eff}}}$ systematically understates asymptotic tail escape risk by up to two orders of magnitude; (2) under single-veto aggregation with any non-zero false-rejection rate $\alpha_J > 0$, even infinite-retry pipeline reliability is **strictly non-monotonic in panel size $M$**, peaking at a finite optimum $M^*$ and collapsing to $0$ as $M \to \infty$ in both correlation models; (3) under majority voting, continuous latent correlation imposes a permanent Condorcet escape floor $\mathbb{P}(U > \frac{1}{2}) = I_{1/2}(b, a) > 0$ even without a point-mass blind spot; and (4) an exact **Partial-Formalization Phase Boundary** $\phi_\infty^* = 1 - (1 - \alpha_J)(e_\infty / e_1)$ and feasibility surface $\phi_{\text{feas}}(n, R_{\text{target}})$ specify precisely when formalizing a small defect slice with a single reviewer strictly dominates an infinite panel of correlated judges for every pipeline horizon $n \ge 1$.

---

## 1. The Hybrid Mixed-Oracle Verification Model

Consider an $n$-step autonomous or human-in-the-loop engineering pipeline extending the absorbing-state Markov framework of `LST-R-001` and the blind verification standard of `LST-R-002`. On each step attempt, the generator emits a valid candidate with stationary probability $p \in (0, 1)$ and an invalid candidate containing a defect with probability $q = 1 - p$.

Partition the invalid-candidate defect space $\mathcal{D}$ into two disjoint classes parameterized by **formal specification coverage** $\phi \in [0, 1]$:

1. **Formally covered defect class $\mathcal{D}_F$ (measure $\phi$):** Structural, syntactic, algebraic, cryptographic, or invariant violations checked by a **sound deterministic formal gate** $G_F$ with zero escape rate ($e_F = 0$, detection rate $d_F = 1$) and conservative false-rejection rate $\alpha_F \in [0, 1)$ on valid candidates (with $\alpha_F = 0$ for a sound and complete decision procedure).
2. **Uncovered semantic defect class $\mathcal{D}_U$ (measure $1 - \phi$):** Residual defects outside the formal specification, evaluated by a **panel of $M \ge 1$ exchangeable stochastic reviewers** (e.g., cross-model LLM judges or independent reviewers [4]) with individual marginal escape rate $e_1 \in (0, 1)$, individual false-rejection rate $\alpha_J \in [0, 1)$, and pairwise miss correlation $\rho \in [0, 1)$.

Because $G_F$ catches every defect in $\mathcal{D}_F$ deterministically ($e_F = 0$), an invalid candidate escapes the hybrid gate $(G_F, G_U^{(M)})$ if and only if its defect falls in $\mathcal{D}_U$ **and** escapes the $M$-judge panel:

$$e_{\text{hyb}}(\phi, M) = (1 - \phi)\,e_{\text{panel}}(M), \qquad 1 - \alpha_{\text{tot}}(\phi, M) = (1 - \alpha_F)\bigl(1 - \alpha_{\text{panel}}(M)\bigr). \tag{1}$$

From `LST-R-001` Theorem 1 (and related absorbing-Markov analyses of LLM-verifier pipelines [5]), under conditionally independent retries and non-self-healing escapes, the exact asymptotic clean-completion ceiling as retry budget $k \to \infty$ is:

$$P_{\text{step}}^*(\phi, M) = \frac{1}{1 + \Lambda(\phi, M)}, \qquad \Lambda(\phi, M) \equiv \frac{(1 - p)\,(1 - \phi)\,e_{\text{panel}}(M)}{p\,(1 - \alpha_F)\bigl(1 - \alpha_{\text{panel}}(M)\bigr)}, \qquad P_{\text{pipeline}}^*(\phi, M; n) = \bigl[P_{\text{step}}^*(\phi, M)\bigr]^n. \tag{2}$$

Crucially, because $P_{\text{pipeline}}^*(\phi, M; n)$ is strictly decreasing in the single dimensionless escape-to-acceptance odds ratio $\Lambda(\phi, M)$, **any verification architecture with smaller $\Lambda$ strictly dominates a competing architecture simultaneously for every pipeline length $n \ge 1$** in the retry-saturated limit.

---

## 2. Two Exact Correlation Models & Why Kish's $M_{\text{eff}}$ Fails Tail Escape Rates

Following Littlewood and Miller's conceptual model of coincident failures in multiversion software [1, 2], stochastic judges trained on overlapping corpora or sharing architectural priors exhibit positive miss correlation $\rho > 0$ on $\mathcal{D}_U$. To ensure our phase boundaries do not depend on a single statistical ansatz, we analyze two canonical exchangeable models parameterized directly by observable $(e_1, \rho)$:

### 2.1 Model 1: Hard Common-Mode Blind-Spot Mixture (Exact Bijection)
Suppose a fraction $\gamma \in [0, 1]$ of uncovered defects in $\mathcal{D}_U$ lie in a **shared common-mode blind spot** (missed with probability $1$ by all $M$ judges), while the remaining $1 - \gamma$ are idiosyncratic defects missed independently by each judge with probability $\varepsilon_0 \in (0, 1)$.

**Theorem 1 (Exact Parameter Bijection).** *For any marginal miss rate $e_1 \in (0, 1)$ and pairwise Pearson miss correlation $\rho \in [0, 1)$, Model 1 admits a unique exact inversion:*

$$\gamma = \frac{\rho\,e_1}{1 - (1 - \rho)e_1}, \qquad \varepsilon_0 = (1 - \rho)\,e_1. \tag{3}$$

*Proof.* Let $I_j \in \{0, 1\}$ indicate that judge $j$ misses an uncovered defect. Then $\mathbb{E}[I_j] = \gamma + (1 - \gamma)\varepsilon_0 = e_1$, so $1 - e_1 = (1 - \gamma)(1 - \varepsilon_0)$. For $j \ne l$, $\mathbb{E}[I_j I_l] = \gamma + (1 - \gamma)\varepsilon_0^2$, giving $\operatorname{Cov}(I_j, I_l) = \gamma(1 - \gamma)(1 - \varepsilon_0)^2$. Dividing by $e_1(1 - e_1) = e_1(1 - \gamma)(1 - \varepsilon_0)$ yields $\rho = \gamma(1 - \varepsilon_0) / e_1 = \gamma(1 - e_1) / [e_1(1 - \gamma)]$. Solving for $\gamma$ and substituting into $\varepsilon_0 = (e_1 - \gamma)/(1 - \gamma)$ produces Equation (3) identically. $\square$

Under Model 1, the exact panel escape rates for **single-veto** (reject if $\ge 1$ judge flags) and **odd majority voting** ($M = 2m + 1$, reject if $\ge m + 1$ judges flag) are:

$$e_{\text{veto}}^{(1)}(M) = \gamma + (1 - \gamma)\varepsilon_0^M, \qquad e_{\text{maj}}^{(1)}(M) = \gamma + (1 - \gamma)\sum_{j=m+1}^{M} \binom{M}{j}\varepsilon_0^j(1 - \varepsilon_0)^{M-j}. \tag{4}$$

### 2.2 Model 2: Continuous Beta-Binomial Latent Difficulty (Zero Point-Mass Blind Spot)
Extending Han's correlated verifier cascade formulation [7], suppose every uncovered defect draws a continuous latent miss probability $U \sim \operatorname{Beta}(a, b)$ with mean $\mathbb{E}[U] = e_1$, intra-class correlation $\rho = 1/(\kappa + 1)$, concentration $\kappa = (1 - \rho)/\rho$, $a = e_1 \kappa$, and $b = (1 - e_1)\kappa$, with judges missing conditionally independently given $U$. Then:

$$e_{\text{veto}}^{(2)}(M) = \mathbb{E}[U^M] = \prod_{j=0}^{M-1}\frac{e_1 \kappa + j}{\kappa + j} = O\!\left(M^{-(1-e_1)\kappa}\right), \qquad e_{\text{maj}}^{(2)}(M) = \sum_{k=m+1}^{M} \binom{M}{k}\frac{\mathrm{B}(a + k,\, b + M - k)}{\mathrm{B}(a, b)}. \tag{5}$$

As $M \to \infty$, single-veto escape decays only **polynomially** ($O(M^{-b})$) rather than exponentially [7], whereas by the Law of Large Numbers, **majority voting hits a permanent, strictly positive Condorcet escape floor** equal to the upper tail mass above $1/2$:

$$\lim_{M \to \infty} e_{\text{maj}}^{(2)}(M) = \mathbb{P}\!\left(U > \tfrac{1}{2}\right) = I_{1/2}(b, a) > 0, \tag{6}$$

where $I_x(\cdot, \cdot)$ is the regularized incomplete beta function. Likewise, under Model 1, if hard idiosyncratic bugs satisfy $\varepsilon_0 > 1/2$, Condorcet's Jury Theorem reverses and $e_{\text{maj}}^{(1)}(M) \to 1$ as $M \to \infty$ (e.g., at $e_1 = 0.70, \rho = 0.20 \implies \varepsilon_0 = 0.56$, majority escape worsens from $70.00\%$ at $M=1$ to $73.51\%$ at $M=5$ and $78.34\%$ at $M=15$).

### 2.3 Why Kish's Effective Sample Size $M_{\text{eff}}$ Mispredicts Tail Escape Rates
In panel diagnostics, Kish's design effect $\operatorname{deff} = 1 + (M - 1)\rho$ yields effective sample size $M_{\text{eff}}(M) = M / [1 + (M - 1)\rho] \to 1/\rho$ [3]. While $M_{\text{eff}}$ is exact for the variance of an unweighted **sample mean**, substituting $M_{\text{eff}}$ as a cascade exponent $e_{\text{Kish}} = e_1^{M_{\text{eff}}}$ severely underestimates joint tail escapes:

| Pairwise Correlation $\rho$ ($e_1 = 0.20, \alpha_J = 0.05$) | Exact Floor $\gamma$ (Model 1) | Idiosyncratic $\varepsilon_0$ | $e_{\text{veto}}^{(1)}(9)$ | $e_{\text{maj}}^{(1)}(9)$ | Naive $e_1^{M_{\text{eff}}(\infty)}$ | Underestimation Ratio $\gamma / e_1^{1/\rho}$ | Dominance Threshold $\phi_\infty^*$ (Model 1) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $0.00$ *(independent)* | $0.00\%$ | $20.00\%$ | $0.00\%$ | $1.96\%$ | $0.00\%$ | — | $100.00\%$ |
| $0.20$ | **$4.76\%$** | $16.00\%$ | $4.76\%$ | $5.47\%$ | $0.03\%$ | **$148.8\times$** | **$77.38\%$** |
| $0.50$ | **$11.11\%$** | $10.00\%$ | $11.11\%$ | $11.19\%$ | $4.00\%$ | **$2.78\times$** | **$47.22\%$** |
| $0.70$ | **$14.89\%$** | $6.00\%$ | $14.89\%$ | $14.90\%$ | $10.03\%$ | **$1.48\times$** | **$29.26\%$** |
| $0.90$ | **$18.37\%$** | $2.00\%$ | $18.37\%$ | $18.37\%$ | $16.73\%$ | **$1.10\times$** | **$12.76\%$** |

At $(e_1 = 0.20, \rho = 0.20)$, Kish's $e_1^{1/\rho} = 0.20^5 = 0.03\%$ understates the true common-mode escape floor ($\gamma = 4.76\%$) by **$148.8\times$**. At $\rho = 0.50$, Kish predicts $4.00\%$ while Model 1 floors at $11.11\%$ ($2.78\times$ higher) and Beta-Binomial Model 2 majority voting ($\operatorname{Beta}(0.2, 0.8)$) floors at $I_{1/2}(0.8, 0.2) = \mathbf{16.90\%}$ ($4.22\times$ higher).

---

## 3. Theorem 2: Non-Monotonic Panel Collapse Under Single-Veto

A natural response to majority voting's $e_\infty$ floor is to switch to **single-veto** aggregation (rejecting whenever *any* judge flags a candidate). While single-veto minimizes defect escapes at fixed $M$, it compounds false rejections on valid candidates: when valid-candidate false rejections occur independently at rate $\alpha_J \in (0, 1)$, clean acceptance decays exponentially as $1 - \alpha_{\text{veto}}(M) = (1 - \alpha_J)^M$.

**Theorem 2 (Single-Veto Non-Monotonic Panel Collapse).** *Under single-veto aggregation with independent valid-candidate false rejection $\alpha_J \in (0, 1)$ and any positive defect correlation ($\gamma > 0$ in Model 1, or $\rho > 0$ in Beta-Binomial Model 2):*
1. *Even at infinite retries ($k \to \infty$), clean pipeline completion collapses to zero:*
   $$\lim_{M \to \infty} P_{\text{pipeline}}^*(\phi, M; n) = 0 \qquad \forall\,\phi \in [0, 1),\; n \ge 1.$$
2. *Under Model 1, whenever $\alpha_J < 1 - \varepsilon_0$, $P_{\text{pipeline}}^*(\phi, M; n)$ attains a unique global maximum at a finite panel size $M^* \in \{\lfloor M_{\text{cont}}^* \rfloor, \lceil M_{\text{cont}}^* \rceil\}$ given in closed form by:*
   $$M_{\text{cont}}^* = \frac{\ln\!\left(\frac{\gamma}{1 - \gamma}\cdot\frac{r_{\ln}}{1 - r_{\ln}}\right)}{\ln \varepsilon_0}, \qquad r_{\ln} \equiv \frac{\ln(1 - \alpha_J)}{\ln \varepsilon_0} \in (0, 1). \tag{7}$$

*Proof.* From Equation (2), maximizing $P_{\text{pipeline}}^*$ is equivalent to minimizing $\Lambda(M) \propto e_{\text{veto}}(M) / (1 - \alpha_J)^M$. In Model 1, $e_{\text{veto}}^{(1)}(M) \to \gamma > 0$ while $(1 - \alpha_J)^M \to 0$ exponentially, so $\Lambda(M) \to +\infty$. In Model 2, $e_{\text{veto}}^{(2)}(M) = \Theta(M^{-b})$ decays only polynomially while $(1 - \alpha_J)^M = e^{M\ln(1-\alpha_J)}$ decays exponentially, so again $\Lambda(M) \to +\infty$ and $P_{\text{pipeline}}^* \to 0$. Differentiating $\ln\Lambda(M) = \ln(\gamma + (1 - \gamma)\varepsilon_0^M) - M\ln(1 - \alpha_J)$ in Model 1 and setting the derivative to zero gives $\frac{(1-\gamma)\varepsilon_0^M}{\gamma + (1-\gamma)\varepsilon_0^M} = r_{\ln}$, whose unique solution is Equation (7); its second derivative is strictly positive for all $M \in \mathbb{R}$. $\square$

Evaluating Model 1 at $e_1 = 0.20, \rho = 0.50$ ($\gamma = 1/9, \varepsilon_0 = 0.10$), $\alpha_J = 0.05, p = 0.95, n = 20, \phi = 0$ gives $r_{\ln} = 0.022276$ and $M_{\text{cont}}^* = \mathbf{2.5455}$ (exact discrete optimum **$M^* = 3$**):

| Panel Size $M$ (Single-Veto, Model 1) | Panel Escape $e_{\text{veto}}^{(1)}(M)$ | Panel False Reject $\alpha_{\text{veto}}(M)$ | Infinite-Retry $P_{\text{pipeline}}^*(20)$ | Asymptotic Attempts $\mathbb{E}[T]_\infty$ |
| :---: | :---: | :---: | :---: | :---: |
| $M = 1$ | $20.000\%$ | $5.00\%$ | $80.22\%$ | $1.096$ |
| $M = 2$ | $12.000\%$ | $9.75\%$ | $86.98\%$ | $1.158$ |
| **$M^* = 3$ *(optimum)*** | **$11.200\%$** | **$14.26\%$** | **$87.19\%$** | **$1.219$** |
| $M = 5$ | $11.112\%$ | $22.62\%$ | $86.02\%$ | $1.350$ |
| $M = 10$ | $11.111\%$ | $40.13\%$ | $82.33\%$ | $1.741$ |
| $M = 20$ | $11.111\%$ | $64.15\%$ | $72.35\%$ | $2.889$ |
| $M = 50$ | $11.111\%$ | $92.31\%$ | **$23.11\%$** | **$12.714$** |

Adding a fourth or fifth judge actively *reduces* reliability while multiplying compute cost; by $M = 50$, infinite-retry gated reliability ($23.11\%$) falls **below open-loop unverified execution** ($0.95^{20} = 35.85\%$). The exact same non-monotonic collapse occurs under Beta-Binomial Model 2 ($\operatorname{Beta}(0.2, 0.8), \alpha_J = 0.05$):

| Panel Size $M$ (Beta-Binomial Model 2, $\rho = 0.50$) | Single-Veto $e_{\text{veto}}^{(2)}$ | Single-Veto $P^*(20)$ | Majority $e_{\text{maj}}^{(2)}$ | Majority $P^*(20)$ | Naive Kish $e_1^{M_{\text{eff}}}$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $M = 1$ | $20.00\%$ | $80.22\%$ | $20.00\%$ | $80.22\%$ | $20.00\%$ |
| $M = 3$ | $8.80\%$ | $89.79\%$ | $18.40\%$ | $82.35\%$ | $8.94\%$ |
| $M = 5$ | $5.91\%$ | $92.29\%$ | $17.88\%$ | $82.90\%$ | $6.84\%$ |
| $M = 9$ | $3.72\%$ | $93.98\%$ | $17.48\%$ | $83.26\%$ | $5.52\%$ |
| **$M = 15$ *(veto peak)*** | **$2.48\%$** | **$94.52\%$** | $17.26\%$ | $83.46\%$ | $4.89\%$ |
| $M = 21$ | $1.90\%$ | $94.31\%$ | $17.16\%$ | $83.54\%$ | $4.63\%$ |
| $M = 51$ | $0.94\%$ | **$87.43\%$** *(collapsing)* | $17.01\%$ | $83.67\%$ | $4.26\%$ |
| $M \to \infty$ | $0\%$ *(polynomial)* | **$0.00\%$** | **$16.90\%$** | **$83.77\%$** | $4.00\%$ |

*Boundary caveat on false-rejection correlation:* Theorem 2 assumes independent false rejections across judges on valid inputs. If valid-candidate false rejections are themselves positively correlated across judges with a common-mode acceptance floor $\mathbb{P}(\text{all pass} \mid \text{valid}) \to c_\alpha > 0$, then single-veto does not decay to $0$ but instead saturates at $\Lambda(\infty) \propto \gamma / c_\alpha$—still permanently trapped below unity whenever $\gamma > 0$.

---

## 4. Theorem 3: The Partial-Formalization Phase Boundary & Feasibility Surface

Every stochastic aggregation rule thus faces a structural vise: single-veto collapses under $\alpha_J > 0$, while majority voting hits a permanent non-zero escape floor $e_\infty$ ($\gamma$ in Model 1; $I_{1/2}(b, a)$ in Model 2). Partial formalization ($\phi > 0$) breaks this ceiling directly because $G_F$ annihilates defects on $\mathcal{D}_F$ without multiplying judge false rejections.

**Theorem 3 (Partial-Formalization Phase Boundary & Feasibility Surface).**
1. *(Infinite-Panel Dominance Boundary):* *A hybrid gate combining a sound, complete formal check of coverage $\phi \in (0, 1)$ ($\alpha_F = 0$) with a single stochastic judge ($M_0 = 1$, escape $e_1$, false rejection $\alpha_J$) strictly dominates an infinite majority-vote panel ($M \to \infty$, asymptotic escape $e_\infty > 0$, $\alpha_{\text{maj}}(\infty) = 0$) simultaneously for every pipeline length $n \ge 1$ if and only if:*
   $$\phi > \phi_\infty^* \equiv 1 - (1 - \alpha_J)\frac{e_\infty}{e_1}. \tag{8}$$
   *Under Model 1 ($e_\infty = \gamma$), this reduces to $\phi_\infty^* = 1 - \frac{(1 - \alpha_J)\rho}{1 - (1 - \rho)e_1}$. Under Beta-Binomial Model 2 ($e_\infty = I_{1/2}(b, a)$), at $e_1 = 0.20, \rho = 0.50, \alpha_J = 0.05$, we obtain $\phi_\infty^* = \mathbf{19.73\%}$: formalizing less than one-fifth of the defect space with a single reviewer beats infinite correlated judges.*
2. *(Exact Minimum Formalization Feasibility Surface):* *Achieving target end-to-end clean reliability $R_{\text{target}} \in (0, 1)$ across $n$ steps with a residual panel escape rate $e_{\text{panel}}$ and total false-rejection rate $\alpha_{\text{tot}}$ is mathematically infeasible unless formal coverage satisfies:*
   $$\phi \ge \phi_{\text{feas}}(n, R_{\text{target}}) \equiv \max\!\left(0,\; 1 - \frac{p\,(1 - \alpha_{\text{tot}})}{(1 - p)\,e_{\text{panel}}}\bigl(R_{\text{target}}^{-1/n} - 1\bigr)\right). \tag{9}$$

*Proof.* Part 1 equates the odds ratio $\Lambda(\phi, 1) < \Lambda(0, \infty)$ from Equation (2): $\frac{(1-\phi)e_1}{1-\alpha_J} < e_\infty \iff \phi > 1 - (1-\alpha_J)(e_\infty/e_1)$. Part 2 solves $[1 + \Lambda(\phi, M)]^{-n} \ge R_{\text{target}} \iff \Lambda(\phi, M) \le R_{\text{target}}^{-1/n} - 1$ directly for $\phi$. $\square$

Evaluating Equation (9) at $p = 0.95, e_1 = 0.20, \rho = 0.50$ ($\gamma = 1/9$), $\alpha_F = 0, \alpha_J = 0.05$:

| Horizon $n$ & Target $R_{\text{target}}$ | Pure Infinite Panel ($\phi = 0, M = \infty$) | Min Formal Coverage $\phi_{\text{feas}}$ ($M = 1$) | Min Formal Coverage $\phi_{\text{feas}}$ ($M = \infty$ maj.) |
| :---: | :---: | :---: | :---: |
| $n = 10,\; R = 99.0\%$ | $94.34\%$ *(infeasible)* | **$90.93\%$** | **$82.81\%$** |
| $n = 20,\; R = 95.0\%$ | $88.99\%$ *(infeasible)* | **$76.82\%$** | **$56.09\%$** |
| $n = 20,\; R = 99.0\%$ | $88.99\%$ *(infeasible)* | **$95.46\%$** | **$91.40\%$** |
| $n = 50,\; R = 99.0\%$ | $74.71\%$ *(infeasible)* | **$98.19\%$** | **$96.56\%$** |
| $n = 100,\; R = 99.0\%$ | $55.82\%$ *(infeasible)* | **$99.09\%$** | **$98.28\%$** |

Notice the engineering sharp edge in every row: at $n = 20$ and $99\%$ target reliability, scaling stochastic judges from $M = 1$ to $M = \infty$ shrinks required formal coverage only from $95.46\%$ to $91.40\%$ ($4.06$ percentage points), while pure judge panels ($\phi = 0$) remain permanently stuck at $88.99\%$.

---

## 5. Theorem 4: Marginal Reliability Elasticity & Amortized Break-Even Volume

From Equation (2), the exact marginal log-reliability gain with respect to formal coverage $\phi$ is:

$$\frac{\partial \ln P_{\text{pipeline}}^*}{\partial \phi} = \frac{n}{1 - \phi} \cdot \frac{\Lambda(\phi, M)}{1 + \Lambda(\phi, M)} > 0. \tag{10}$$

Two structural asymmetries separate formalization from judge replication:

1. **Diverging vs. vanishing returns:** Adding stochastic judges yields exponentially decaying marginal reduction in $e_{\text{veto}}^{(1)}(M)$ (bounded strictly by $\gamma$ and turning *negative* above $M^*$ under single-veto), whereas formalization compresses $(1 - \phi)\gamma$ linearly all the way to $0$ with elasticity scaling as $O(n / (1 - \phi))$ whenever $\Lambda \not\ll 1$.
2. **One-time engineering cost vs. recurring inference tax:** Suppose authoring formal invariants covering $\Delta\phi$ costs one-time engineering effort $C_{\text{spec}}(\Delta\phi)$ with per-attempt mechanical check cost $c_F \ll c_J$, whereas expanding a panel by $\Delta M$ judges adds recurring inference cost $\Delta M \cdot c_J$ on every attempt of every step across $V$ production runs. Whenever the hybrid architecture matches or exceeds the expanded panel's reliability ($\Lambda_{\text{hyb}} \le \Lambda_{\text{panel}}$), total cumulative cost of formalization falls below panel expansion for all deployment volumes exceeding the exact break-even threshold:
   $$V^* = \frac{C_{\text{spec}}(\Delta\phi)}{n\Bigl[\mathbb{E}[T_{\text{panel}}]\bigl(c_{\text{gen}} + (M_0 + \Delta M)c_J\bigr) - \mathbb{E}[T_{\text{hyb}}]\bigl(c_{\text{gen}} + M_0 c_J + c_F\bigr)\Bigr]}. \tag{11}$$
   Whenever single-veto judge expansion inflates false-rejection retries ($\mathbb{E}[T_{\text{panel}}] > \mathbb{E}[T_{\text{hyb}}]$), the denominator includes **avoided generator recomputation** $(\mathbb{E}[T_{\text{panel}}] - \mathbb{E}[T_{\text{hyb}}])c_{\text{gen}}$ in addition to saved judge calls—sharply shortening $V^*$ on high-volume autonomous pipelines.

---

## 6. Explicit Scope Boundaries & Design Laws

Every closed-form result above rests on four stated modeling boundaries:
1. **Formal soundness ($e_F = 0$) applies strictly to the checked property:** If the formal specification itself misstates physical or business intent (specification-level common-mode error), $G_F$ faithfully enforces the wrong invariant; external domain qualification (`HOST_QUALIFIED` in `LST-R-002`) remains mandatory.
2. **Stationary retry and non-self-healing assumptions:** Equation (2) evaluates the $k \to \infty$ absorbing ceiling under conditionally independent retries; finite retry budgets $k$ introduce the additional $(1 - r^k)^n$ factor derived in `LST-R-001`, and intra-step capability walls bound clean completion at $1 - \pi_{\text{wall}}$.
3. **Uniform defect-partition independence:** Factorizing $e_{\text{hyb}} = (1 - \phi)e_{\text{panel}}$ assumes $\phi$ measures probability mass over invalid candidates weighted by defect occurrence—not unweighted line-of-code count. Prioritizing high-frequency or high-correlation defect modes (targeting $\gamma$ first) achieves strictly greater reduction in $e_{\text{hyb}}$ than uniform $\phi$.
4. **No fabricated empirical constants:** All numerical evaluations in Sections 2–4 are exact analytical evaluations of parameterized closed-form equations; live teams should measure $(e_1, \rho, \alpha_J)$ on their own blinded calibration suite using exact correlation estimators [2, 4] before sizing $M^*$ or $\phi_{\text{feas}}$.

### Architectural Design Laws
1. **Never treat Kish's $M_{\text{eff}}$ as a cascade escape exponent.** Always extract the tail floor ($\gamma$ or $I_{1/2}(b, a)$) directly.
2. **Cap single-veto judge panels at $M^*$ (typically $2$–$3$ genuinely orthogonal families).** Beyond $M^*$, additional stochastic judges destroy both reliability and throughput.
3. **Cross $\phi_\infty^*$ before scaling judge count.** Formalizing invariant classes that sit inside model common-mode blind spots (type/ABI boundaries, state-machine acyclicity, exact arithmetic/physics checks, cryptographic signatures) pays once and beats infinite correlated judges permanently.
4. **Size $\phi_{\text{feas}}(n, R_{\text{target}})$ from horizon $n$ upfront.** Long-horizon pipelines ($n \ge 20$) targeting $\ge 99\%$ reliability are mathematically unreachable via stochastic judge panels alone.

---

## References

1. Knight, J. C., & Leveson, N. G. (1986). An experimental evaluation of the assumption of independence in multiversion programming. *IEEE Transactions on Software Engineering*, SE-12(1), 96–109.
2. Littlewood, B., & Miller, D. R. (1989). Conceptual modeling of coincident failures in multiversion software. *IEEE Transactions on Software Engineering*, SE-15(12), 1596–1614.
3. Kish, L. (1965). *Survey Sampling*. John Wiley & Sons.
4. Dawid, A. P., & Skene, A. M. (1979). Maximum likelihood estimation of observer error-rates using the EM algorithm. *Journal of the Royal Statistical Society: Series C (Applied Statistics)*, 28(1), 20–28.
5. Dantas, P., Cordeiro, L., Sun, Y., & Junior, W. (2025). The $4/\delta$ bound: Designing predictable LLM-verifier systems for formal method guarantee. *arXiv:2512.02080*.
6. Zhou, J., Sheng, Y., Lou, H., Yang, Y., & Fu, J. (2026). FormalJudge: A neuro-symbolic paradigm for agentic oversight. *arXiv:2602.11136*.
7. Han, J. (2026). Partially correlated verifier cascades in LLM harnesses: Concave log-odds, polynomial reliability, and blind-spot ceilings. *arXiv:2607.13918*.

---

## Citation

```bibtex
@techreport{rosecraft2026_lstr004,
  title       = {The Partial-Formalization Phase Boundary: Exact Compute-Allocation Thresholds Between Incomplete Formal Specifications and Correlated Judge Panels},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-R-004},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487495},
  url         = {https://lastelle.ai/research/partial-formalization-phase-boundary/}
}
```
