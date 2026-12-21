# The Complexity-Unlock Boundary: Threshold-Saturated Capability DAGs, Continuous-Time Tempo Acceleration, and Active Probing Under Misspecified Mental Models

- **Document ID:** `LST-R-006`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487615`](https://doi.org/10.5281/zenodo.25487615)
- **Category:** Decision Theory, Combinatorial Control & Formal Verification
- **Published:** `2026-12-21`
- **Author:** Damien Rosecraft (Lastelle AI)
- **Scope:** Analytical Derivation & Machine-Checked Formal Proofs (`Lean 4.16.0` + `Z3 QF_NRA`) · Public

---

## Abstract

An autonomous agent entering physical and economic reality with low initial capital ($B_0$) and low direct influence cannot brute-force high access thresholds $\tau(x)$ directly. To expand effective **power**—defined formally as budgeted reachability and continuous-time action-rate capacity (the measure of world contexts and state transitions achievable per unit time, complementing information-theoretic empowerment [10])—the agent must solve structural complexity to unlock higher-leverage moves and compress execution time per move. Crucially, execution unfolds in continuous time rather than alternating board-game turns, and both the agent's feasible move set and its execution tempo are governed directly by the fidelity of its internal mental model $\hat{\mathcal{M}}$ against physical reality $\mathcal{M}$. This paper establishes a unified, four-pillar mathematical theory of single-agent complexity-unlock and tempo optimization under two-sided mental-model misspecification, with every core theorem, equivalence, and counterexample machine-checked in standalone **Lean 4.16.0** (`20` audited theorems, standard kernel axioms only, zero admitted goals) and native **Z3 4.13.3 `QF_NRA`** (`11` universal nonlinear real-arithmetic proofs plus a positive Corridor-V feasibility witness): (1) an exact **3-tier complexity trichotomy** on capability DAGs showing how a single scalar threshold cap $\tau$ turns polynomial modular cone peeling (Sidney 1975; Picard 1976 [2, 3]) into weak NP-hardness (exact Subset Sum) on depth-2 out-trees and **strong NP-hardness** (exact unit-cost $k$-Clique, $|W| = 1$) on depth-2 DAGs with in-degree 2, alongside the cone-greedy trilemma; (2) the exact **Smith-Prefix Optimality Theorem** for continuous-time uniform tempo multipliers ($t_j' = \eta t_j$) proved via ambient-shortfall convex elimination—showing every optimal schedule out of $n!(n+1)$ executes a strict Smith prefix before tooling in $O(n \log n)$—paired with an exact **Non-Unimodality Counterexample** proving 1-step myopic descent traps at $m=0$ when global optimum is $m=2$, the makespan-vs-shortfall separation ($6.89\times$ / $5.53\times$ penalty), and submodular breakdown; (3) an exact **Two-Sided Misspecified Capability-Graph POMDP** characterization establishing the false-negative cut-set trap `iff`, the Myopic Decoy Paradox, the false-positive prefix-commitment ruin `iff`, and a closed-form **Noisy Diagnostic Probing Corridor** with exact likelihood-ratio bounds, ruin-avoidance option value, and universal minimax peak Value of Information $(1-\alpha-\beta)\frac{GL}{G+L}$; and (4) exact **Sequential Complexity-Depth Ceilings** separating scale-invariant static ratios from true exponential/quadratic ceilings under multiplicative stage distortion ($L < \frac{\ln(\rho_L/\rho_1)}{\varepsilon} - 1$), upfront vs. sequential-abort `AND`-chain link failure ($L < \frac{\ln(1 + \varepsilon V/c)}{-\ln(1-\varepsilon)}$), and finite-horizon MDP simulation error ($H(H-1)\varepsilon_P R_{\max} < \Delta V_H$). Four atomic feasibility predicates ($U_1$–$U_4$) induce an exact 5-regime Capability-Unlock Phase Partition proving that expanding effective reachability requires simultaneously clearing structural DAG discovery, non-myopic tempo scheduling, active diagnostic probing, and sequential model-error ceilings.

---

## 1. Heuristic Motivation, Formal Boundary, & Single-Agent Model

### 1.1 Heuristic Motivation & Explicit Formal Scope Boundary

This research originates from an operational modeling heuristic hypothesizing that constrained agency across physical, technical, social, and economic domains exhibits an aspect of a *power simulation*, where the acting agent may be either a human decision-maker or an AI system entering with low initial capital ($B_0$) and low direct influence. Under this heuristic, "power" is not reduced to the narrow, myopic band of brute force, physical might, or coercion—though force is one limited slice of the spectrum—nor to static wealth. Rather, power is viewed as **multifaceted, fluid leverage**: a structural property of anything that exercises agency or influence across scales, spanning physical systems shaping their surrounding dynamics, social capital and speech generating persuasive leverage, and cognitive fidelity enabling an agent with a sharper mental model to perceive deeper move sequences and options invisible to a coarser model. Rather than brute-forcing high access thresholds directly, a constrained agent builds leverage by solving structural complexity—unlocking prerequisite moves that expand its feasible action space and compress execution time per move.

**Explicit Formal Boundary (Heuristic vs. Proof):** This *power-simulation* lens is stated strictly as the conceptual heuristic motivation that led to investigating these dynamics—never as a claim of ontological certainty about the ultimate nature of physical reality. Every theorem, equivalence, and counterexample in Sections 2–6 stands strictly on its own mathematical premises within a formal single-agent combinatorial control, scheduling, and decision-theoretic model, machine-checked in standalone Lean 4.16.0 and native Z3 `QF_NRA`.

### 1.2 Formal Single-Agent Model

Consider a single agent (human or AI) operating against fixed physical, technical, social, and economic constraints—a pure single-agent control and combinatorial decision problem rather than a two-player zero-sum game. Let $(W, \mathcal{F}, \mu)$ be a weighted space of world contexts with importance weight $w(x) > 0$ and access threshold $\tau(x) \ge 0$. A capability state is a finite subset $I \subseteq M$ of unlocked capabilities/moves organized by an acyclic prerequisite structure (capability DAG) $D = (M, \prec)$, where executing move $j \in M$ requires $\operatorname{Anc}(j) \subseteq I$, consumes irreversible capital $c_j > 0$ from endowment $B_0 > 0$, and occupies continuous execution duration $t_j > 0$.

Each unlocked state $I$ induces an effective capability profile $\lambda_I(x) \ge 0$ (even in the simplest additive case, $\lambda_I(x) = \sum_{i \in I} \delta_i(x)$ with $\delta_i(x) \ge 0$), defining the remaining **world-access shortfall**
$$\Phi(I) := \int_W w(x)\bigl[\tau(x) - \lambda_I(x)\bigr]_+\,d\mu(x), \qquad g(I) := \Phi(\emptyset) - \Phi(I). \tag{1}$$
Full target reachability corresponds to driving $\Phi(I) \to 0$ within budget $B_0$, while minimizing cumulative exposure $\int_0^{T_{\text{tot}}} \Phi(t)\,dt$ over continuous time. Under an internal mental model $\hat{\mathcal{M}}$ approximating physical reality $\mathcal{M}$, the causal chain governing effective reachability is:
$$\text{Mental-Model Fidelity } (\hat{\mathcal{M}} \approx \mathcal{M}) \;\longrightarrow\; \text{Complexity Depth Solved} \;\longrightarrow\; \text{Action-Space \& Tempo Expansion } (A_t, r_t) \;\longrightarrow\; \text{Accessible World } (\Phi \to 0).$$

Classical literature addresses isolated pieces of this chain across scheduling theory [1, 2, 4, 8], combinatorial optimization and submodular covering [3, 5, 6, 7, 9], information-theoretic empowerment [10], model-based reinforcement learning [11, 12], and misspecified Bayesian decision theory [13]. Prior informal drafts often collapse into static subset tautologies ($A_{\text{perc}} \subseteq A_{\text{phys}}$), assume modular shortfall reduction despite threshold saturation, rank moves by dimensionally invalid products $\Delta\Phi_i / (c_i t_i)$, or conflate makespan reduction with shortfall-area minimization. The goal of `LST-R-006` is to replace those approximations with **four exact, machine-checked pillars** isolating the true structural boundaries of single-agent complexity unlocking.

---

## 2. Pillar 1: Exact Modular-vs-Threshold Complexity Cliff on Capability DAGs

Even when individual capabilities contribute additively to $\lambda_I(x) = \sum_{i \in I} \delta_i(x)$, threshold clamping $[\tau(x) - \lambda_I(x)]_+$ breaks modularity immediately. For any single context $x$ with $\tau \ge 0$, coverage levels $a \le b$, and increment $d \ge 0$, marginal shortfall reduction obeys diminishing returns:
$$\min(\tau, b + d) - \min(\tau, b) \le \min(\tau, a + d) - \min(\tau, a), \tag{2}$$
with **strict** drop whenever $a < \tau \le b$ and $d > 0$ (`threshold_submodular_exact` in `LSTR006.lean`; Z3 `QF_NRA` Query 27). Integrating over $w(x)\,d\mu(x) \ge 0$ preserves monotone submodularity of $g(I)$ while destroying additivity wherever saturation occurs.

### 2.1 The Cone-Greedy Trilemma

Under prerequisite DAGs $D = (M, \prec)$, selecting the highest-density next unlock step $\max_{K} \frac{g(I \cup K) - g(I)}{c(K)}$ faces a structural trilemma across candidate families $K \subseteq M \setminus I$:

1. **Inclusion-minimal feasible sets collapse to myopic singletons:** The literally inclusion-minimal feasible sets in $M \setminus I$ are singletons in the currently available frontier $A(I) = \{v \notin I : \operatorname{Anc}(v) \subseteq I\}$. On a 2-node prerequisite chain $v_0 \prec v_1$ with $c_0 = 1, \delta_0 = 0$ and $c_1 = 1, \delta_1 = 100$ against a shallow move $v_{\text{alt}}$ with $c_{\text{alt}} = 1, \delta_{\text{alt}} = \varepsilon$, singleton greedy assigns $v_0$ density $0$ and misses the unlock with unbounded ratio $\infty$.
2. **Principal single-target cones fail by $\Omega(|M|)$ on shared prerequisites:** Evaluating only single-target cones $K_v := (\operatorname{Anc}(v) \cup \{v\}) \setminus I$ amortizes a shared root prerequisite of cost $C \ge m$ ($\delta_{\text{root}} = 0$) across only one leaf at a time (density $\frac{1}{C+1}$), whereas the multi-target order ideal unlocking all $m$ unit-cost unit-gain leaves simultaneously achieves density $\frac{m}{C + m} > \frac{m}{2(C+1)}$—a strict gap exceeding $m/2 = \Omega(|M|)$ (`cone_greedy_principal_gap` in `LSTR006.lean`).
3. **General multi-target order ideals hit an exact sharp complexity cliff under threshold saturation.**

### 2.2 Theorem 1: Exact 3-Tier Capability-DAG Complexity Trichotomy

**Theorem 1 (Modular-vs-Threshold Complexity Cliff on Capability DAGs).** *Consider maximizing order-ideal unlock density $\max_{\emptyset \ne I \in \mathcal{O}(D)} \frac{g(I)}{c(I)}$ over non-empty downward-closed subsets (order ideals) $I$ of a capability DAG $D = (M, \prec)$ with positive costs $c_i > 0$ and non-negative contributions $\delta_i \ge 0$.*

1. ***Tier 1 — Modular / Unsaturated Regime (Arbitrary DAG $\in \mathbf{P}$):*** *When threshold saturation is inactive ($g(I) = \sum_{i \in I} \delta_i$), testing whether $\max_{I \in \mathcal{O}(D)} \frac{\sum_{i \in I} \delta_i}{\sum_{i \in I} c_i} \ge \lambda$ reduces identically to finding a maximum-weight closure $\max_{I \in \mathcal{O}(D)} \sum_{i \in I}(\delta_i - \lambda c_i) \ge 0$, solvable in strongly polynomial time via minimum $s$-$t$ cut (Picard 1976 [3]; Sidney 1975 [2]; Goldberg 1984 [7]) and in $O(|M|\log|M|)$ on series-parallel and out-forest DAGs (Lawler 1978 [4]).*
2. ***Tier 2 — Threshold-Saturated Out-Forest / Tree DAG (in-degree $\le 1$, $|W| = 1$: Weakly NP-Hard, Exact Pseudopolynomial DP):*** *Even on a depth-2 star (1 root of cost $M > 0, \delta_{\text{root}} = 0$, and $n$ leaves with $c_j = \delta_j = a_j > 0$, threshold $\tau = B > 0$), for any leaf subset sum $S = \sum_{j \in S'} a_j \ge 0$:*
   $$\frac{\min(B, S)}{M + S} \ge \frac{B}{M + B} \iff S = B, \tag{3}$$
   *establishing weak NP-hardness via exact Subset Sum [14]. However, every out-forest (in-degree $\le 1$) admits an exact left-right DFS tree-knapsack dynamic program (Johnson & Niemi 1983 [6]) running in $O(|M| \tau)$ time—strictly polynomial $O(|M|^2)$ whenever gains are unit/binary ($\delta_i \in \{0,1\}$).*
3. ***Tier 3 — Threshold-Saturated Depth-2 DAG (in-degree $\le 2$, $|W| = 1$, All Unit Costs $c_i = 1$, Binary Gains $\delta_i \in \{0,1\}$: Strongly NP-Hard):*** *Given any undirected simple graph $G = (V, E)$ and integer $k \ge 2$, construct the depth-2 capability DAG $D_G = (V \cup E, \prec)$ with root layer $V$ ($c_v = 1, \delta_v = 0$), leaf layer $E$ ($c_e = 1, \delta_e = 1$, prerequisites $\{u,w\} \prec e$ for $e = \{u,w\}$), and single-context threshold $K := \binom{k}{2} = \frac{k(k-1)}{2}$. For every non-empty order ideal $I \in \mathcal{O}(D_G)$ with $s = |I \cap V| \ge 1$ and $e = |I \cap E| \le \binom{s}{2}$, setting $r := \min(K, e)$:*
   $$\frac{r}{s + e} \ge \frac{k - 1}{k + 1} \iff \Bigl(s = k \;\land\; e = \binom{k}{2}\Bigr) \iff I \cap V \text{ is a } k\text{-clique in } G. \tag{4}$$

*Proof sketch of (4):* Cross-multiplying gives $(k+1)r \ge (k-1)(s + e)$. Since $r \le e$, $(k-1)r \le (k-1)e$, forcing $2r \ge (k-1)s$. If $s < k$, then $2r \le 2e \le s(s-1) < s(k-1)$, impossible. If $s > k$, then $2r \le 2K = k(k-1) < s(k-1)$, impossible. Hence $s = k$, which forces $r = K$ and then $e \le r = K$, so $e = \binom{k}{2}$. Conversely, any $k$-clique attains $\frac{K}{k+K} = \frac{k(k-1)/2}{k(k+1)/2} = \frac{k-1}{k+1}$. $\square$

*Machine-checked proof:* `threshold_submodular_exact`, `cone_greedy_principal_gap`, `depth2_star_subset_sum_iff`, and `depth2_dag_kclique_iff` in `LSTR006.lean`; universal real-arithmetic equivalences in Z3 `QF_NRA` Queries 27–29.

Without threshold saturation ($\tau = \infty$), the identical depth-2 graph $D_G$ reduces to the polynomial-time Densest Subgraph Problem [3, 7]. Adding **one single scalar cap $\tau = \binom{k}{2}$** with unary unit weights flips single-step unlock discovery from $\mathbf{P}$ to strongly NP-hard ($k$-Clique [14]):

| Candidate Order Ideal in $D_G$ ($k = 5, K = 10$, Target Density $\frac{4}{6} = 0.666667$) | Saturated Gain $r = \min(10, e)$ | Unit Cost $s + e$ | Achieved Density $\frac{r}{s+e}$ | Meets $\frac{k-1}{k+1}$? |
| :--- | :---: | :---: | :---: | :---: |
| Triangle ($s = 3, e = 3$) | $3$ | $6$ | $0.500000$ | No *(under-sized)* |
| $K_4$ ($s = 4, e = 6$) | $6$ | $10$ | $0.600000$ | No *(under-sized)* |
| Almost-$K_5$ ($s = 5, e = 9$) | $9$ | $14$ | $0.642857$ | No *(1 missing edge)* |
| **Exact $5$-Clique ($s = 5, e = 10$)** | **$10$** | **$15$** | **$0.666667$** | **Yes (unique optimum)** |
| Saturated + 1 extra root ($s = 6, e = 10$) | $10$ | $16$ | $0.625000$ | No *(threshold cap penalty)* |
| Oversaturated $K_6$ ($s = 6, e = 15$) | $10$ | $21$ | $0.476190$ | No *(wasted excess edges)* |

*Architectural implication:* Low-capital complexity unlocking stays polynomially discoverable on **tree-structured / out-forest** capability hierarchies (zero multi-parent joins, unit gains) or when threshold caps are non-binding, whereas multi-parent synergistic unlocks crossing a binding threshold cannot be discovered reliably by local greedy density ratios alone. Note also that once prerequisite constraints are absent and all moves are available, greedy submodular set cover recovers Wolsey's $H(\max_i \delta_i)$ logarithmic guarantee [5].

---

## 3. Pillar 2: Continuous-Time Tempo Acceleration ("Adding More Moves Per Turn")

In continuous time, ranking moves by the multiplicative product $\Delta\Phi_i / (c_i t_i)$ is dimensionally invalid (mixing currency $\times$ time denominators) and arbitrarily suboptimal; joint capital and time constraints instead induce an additive Lagrangian cost $\alpha c_i + \beta t_i$. To isolate pure continuous-time **tempo acceleration** (compressing move durations to take more moves per unit time), consider $n$ additive shortfall-reducing moves $j \in \{1, \dots, n\}$ with durations $t_j > 0$, drops $\Delta_j > 0$, and initial shortfall $\Phi_0 = \Phi_{\text{res}} + \sum_{j=1}^n \Delta_j$ ($\Phi_{\text{res}} \ge 0$), together with a **uniform tempo-multiplying move** $u$ (e.g., building tooling, automation, or execution infrastructure) of duration $t_u > 0$ ($\Delta_u = 0$) that scales the duration of every subsequent move by $\eta \in (0, 1)$ ($t_j' = \eta t_j$).

For any permutation $\pi \in S_n$ and insertion index $m \in \{0, \dots, n\}$ placing $u$ immediately after the first $m$ moves, let $\Phi_k(\pi) := \Phi_0 - \sum_{r=1}^k \Delta_{\pi(r)}$. The continuous-time cumulative shortfall area $\int_0^{T_{\text{tot}}} \Phi(t)\,dt$ is
$$A(\pi, m) = \sum_{k=1}^{m} t_{\pi(k)}\Phi_{k-1}(\pi) + t_u \Phi_m(\pi) + \eta \sum_{k=m+1}^{n} t_{\pi(k)}\Phi_{k-1}(\pi). \tag{5}$$
When $\Phi_{\text{res}} = 0$, Equation (5) equals total weighted completion time $\sum_{j=1}^n \Delta_j C_j$ with a single rate-modifying activity (Lee & Leon 2001 [8]). While Lee & Leon proved that minimizing $\sum w_j C_j$ with **job-dependent** modifying rates $\alpha_j$ is binary NP-hard [8], we prove below that under a **uniform** tempo multiplier $\eta \in (0, 1)$ and arbitrary residual shortfall $\Phi_{\text{res}} \ge 0$, exact convex elimination collapses the $n!(n+1)$ search space to a single $O(n \log n)$ Smith-prefix scan—yet reveals a sharp **non-unimodality trap** defeating myopic lookahead.

### 3.1 Theorem 2: Smith-Prefix Optimality, Convex Elimination, & Non-Unimodality

**Theorem 2 (Smith-Prefix Optimality, Makespan Separation, & Non-Unimodality).** *Let $t_j > 0, \Delta_j > 0$ ($j = 1, \dots, n$), $t_u > 0$, $\eta \in (0, 1)$, and $\Phi_{\text{res}} \ge 0$.*

1. ***Exact Ambient-Shortfall Convex Elimination Across $u$:*** *For any two moves $a, b$ straddling $u$ at ambient shortfall $S$, letting $A(a, u, b), A(u, b, a), A(b, a, u)$ denote the total shortfall areas of the three local placements (holding all other moves fixed):*
   $$t_b\bigl(A(a, u, b) - A(u, b, a)\bigr) + t_a\bigl(A(a, u, b) - A(b, a, u)\bigr) = \bigl(t_u + \eta(t_a + t_b)\bigr)(t_a \Delta_b - t_b \Delta_a) + (1 - \eta)t_a^2 \Delta_b. \tag{6}$$
   *Consequently, whenever $\frac{\Delta_a}{t_a} \le \frac{\Delta_b}{t_b}$ (an inversion **or even a tie**), the right-hand side is strictly positive, forcing $\min\bigl(A(u, b, a), A(b, a, u)\bigr) < A(a, u, b)$ strictly.*
2. ***Global Smith-Prefix Optimality in $O(n \log n)$:*** *Combining Smith's adjacent swap rule [1] within the prefix ($1 \le k < m$) and within the scaled suffix ($m+1 \le k < n$) with Equation (6) across $u$, **every** globally optimal schedule out of all $n!(n+1)$ schedules executes a **strict Smith prefix** $\{1, \dots, m\}$ sorted by non-increasing $\Delta_j / t_j$ (never splitting any tied Smith-ratio group), then $u$, then the remaining Smith suffix $\{m+1, \dots, n\}$. The exact global optimum is computed in $O(n \log n)$ by sorting once and scanning all $n+1$ cutpoints $m \in \{0, \dots, n\}$ via the exact discrete difference:*
   $$A(m) - A(m - 1) = (1 - \eta) t_m \Phi_{m-1} - t_u \Delta_m = t_m\!\left[(1 - \eta)\Phi_{m-1} - t_u\frac{\Delta_m}{t_m}\right]. \tag{7}$$
3. ***Non-Unimodality & Local-Minimum Trap:*** *Because both $(1-\eta)\Phi_{m-1}$ and $t_u(\Delta_m/t_m)$ decrease with $m$, $A(m)$ is **not unimodal** and can possess multiple strict local minima. On the 3-move integer instance $t = (10, 10, 200)$, $\Delta = (50, 49, 1)$, $\eta = 1/2$, $t_u = 9$ (strict Smith order $5.0 > 4.9 > 0.005$):*
   $$A(0) = 1750 < A(1) = 1800, \qquad A(2) = 1609 < A(0) = 1750, \qquad A(2) = 1609 < A(3) = 1700, \tag{8}$$
   *trapping 1-step myopic descent at the suboptimal local minimum $m = 0$ ("tooling first") while global optimality requires executing both triage moves before $u$ ($m = 2$).*
4. ***Strict Makespan-vs-Shortfall Separation & Submodular Breakdown:*** *Tooling-first ($m=0$) beats no-tooling in makespan iff $t_u < (1-\eta)\sum_k t_k$, which is strictly weaker than the shortfall-area condition $t_u < (1-\eta)\sum_k t_k(\Phi_{k-1}/\Phi_0)$ whenever $n \ge 2$ and $\Delta_1 > 0$. On $(t_1=1, \Delta_1=99;\; t_2=99, \Delta_2=1;\; \eta=0.5, t_u=10)$, tooling-first slashes makespan ($60.0$ vs. $100.0$) yet incurs **$5.53\times$ worse** shortfall area than no-tooling ($1099.5$ vs. $199.0$) and **$6.89\times$ worse** than triage-first ($159.5$). Moreover, under submodular $\Phi(I)$ (overlapping contexts), even without a tempo multiplier, adaptive Smith ordering fails (3-move / 4-context witness: $M_1 = \{1,2\}, t_1 = 0.65$; $M_2 = \{1,2,3\}, t_2 = 1.0$; $M_3 = \{4\}, t_3 = 2.0$ yields adaptive Smith area $6.6$ vs. optimal $6.0$, reducing to APX-hard Min-Sum Set Cover [9]).*

*Machine-checked proof:* `smith_exchange_exact`, `smith_prefix_boundary_identity`, `smith_prefix_strict_dominance`, `tempo_prefix_step_difference`, `tempo_non_unimodality_witness`, and `makespan_vs_shortfall_and_submodular_smith_witness` in `LSTR006.lean`; universal real-arithmetic convex elimination and makespan-vs-shortfall separation in Z3 `QF_NRA` Queries 30–31.

| Cutpoint $m$ (Non-Unimodality Instance: $t=(10,10,200), \Delta=(50,49,1), \eta=0.5, t_u=9$) | Schedule Order | Exact Shortfall Area $A(m)$ | $\Delta A$ vs. $m = 0$ | Local / Global Status |
| :---: | :--- | :---: | :---: | :--- |
| $m = 0$ | $(u, 1, 2, 3)$ | $1750.0$ | $0.0$ | **Strict local minimum (myopic trap)** |
| $m = 1$ | $(1, u, 2, 3)$ | $1800.0$ | $+50.0$ | Local peak |
| **$m = 2$** | **$(1, 2, u, 3)$** | **$1609.0$** | **$-141.0$** | **Strict global minimum (triage-before-tooling)** |
| $m = 3$ | $(1, 2, 3, u)$ | $1700.0$ | $-50.0$ | No-tooling baseline |

| Schedule Policy ($t=(1,99), \Delta=(99,1), \eta=0.5, t_u=10$) | Makespan $T_{\text{tot}}$ | Shortfall Area $A$ | Ratio vs. Optimal | Ratio vs. No Tooling |
| :--- | :---: | :---: | :---: | :---: |
| Tooling-first $(u, 1, 2)$ | $60.00$ | $1099.50$ | **$6.8934\times$** | **$5.5251\times$** |
| **Triage-first $(1, u, 2)$** | $60.50$ | **$159.50$** | **$1.0000\times$** | **$0.8015\times$** |
| No tooling $(1, 2)$ | $100.00$ | $199.00$ | $1.2476\times$ | $1.0000\times$ |

*DAG-gated tempo-multiplier extension:* When $u$ is itself gated by prerequisite set $P_u \subseteq M$ (every $j \in P_u$ must precede $u$), any feasible schedule partitions $M$ into a prefix $S \supseteq P_u$ (ordered respecting DAG precedence) and suffix $M \setminus S$. When $P_u$ forms an independent parallel set or out-forest, Sidney–Lawler modular decomposition [2, 4] orders both prefix and suffix into $\rho$-maximal chains, and scanning all $O(n)$ cutpoints after the mandatory closure of $P_u$ preserves exact optimality; once moves have submodular overlap, scheduling reduces to precedence-constrained Min-Sum Set Cover (4-approximable in the unconstrained case via Feige, Lovász, & Tetali [9]).

---

## 4. Pillar 3: Two-Sided Misspecified Capability-Graph POMDP & Diagnostic Probing

Realistic mental-model error is **two-sided**, not a one-sided subset restriction. Represent physical reality as a capability graph $G = (V, E, c)$ with start state $s$, target set $T = \{v \in V : \Phi(v) = 0\}$, and irreversible capital endowment $B_0 > 0$. Let the agent's internal mental model be $\hat{G} = (V, \hat{E}, c)$, defining:
- **False negatives (omissions / blind spots):** $E_{\text{FN}} := E \setminus \hat{E}$;
- **False positives (hallucinated shortcuts / overconfidence):** $E_{\text{FP}} := \hat{E} \setminus E$.

Let $\mathcal{P}_{\le B_0}(G)$ denote the set of all physical $(s, T)$-paths in $G$ of total cost $\le B_0$, and let $C_{\text{win}}(G; v)$ denote the minimum true physical cost from state $v$ to $T$.

### 4.1 Theorem 3: Self-Limiting Cut-Sets, Sunk-Cost Ruin, & Active Probing Dominance

**Theorem 3 (Two-Sided Misspecification Traps, Sunk-Cost Ruin, & Noisy Diagnostic Probing).**

1. ***Passive Self-Limiting Traps (`iff` Cut-Set Condition):*** *Assume $E_{\text{FP}} = \emptyset$ and physical solvability $\mathcal{P}_{\le B_0}(G) \ne \emptyset$. Then the agent is capital-trapped ($C_{\text{win}}(\hat{G}) > B_0$, forcing budgeted time-to-win $T_{\text{win}}(B_0) = \infty$ even though $C_{\text{win}}(G) \le B_0$) **if and only if** $E_{\text{FN}}$ is a hitting set (cut-set) intersecting every path in $\mathcal{P}_{\le B_0}(G)$:*
   $$\Bigl(\neg\exists P \in \mathcal{P}_{\le B_0}(G),\; P \cap E_{\text{FN}} = \emptyset\Bigr) \iff \Bigl(\forall P \in \mathcal{P}_{\le B_0}(G),\; P \cap E_{\text{FN}} \ne \emptyset\Bigr). \tag{9}$$
   *Non-monotonicity under myopic planners (Myopic Decoy Paradox): Subset monotonicity holds only for globally optimal planners. Under a myopic density-greedy planner with $B_0 = 10$, a true decoy move $(c=6, \Delta\Phi=7)$ has strictly higher density ($7/6 > 1$) than two winning moves $(c=5, \Delta\Phi=5)$; full visibility ($E_{\text{FN}} = \emptyset$) selects the decoy, leaving capital $4 < 5$ and $\Phi = 3 > 0$, whereas omitting the decoy wins ($\Phi = 0$).*
2. ***Active Sunk-Cost Ruin (`iff` Prefix-Commitment Condition):*** *Even with **zero omissions** ($E_{\text{FN}} = \emptyset$) and initial physical solvability ($C_{\text{win}}(G; s) \le B_0$), suppose the agent commits to a perceived shortcut $\hat{P}$ containing a false-positive edge $e^* \in E_{\text{FP}}$ at prefix + failure cost $c_{\text{pre}} + c_{\text{fail}}$, halting at residual state $v$. The agent suffers **irreversible sunk-cost ruin** (unable to reach $T$ even after discovering the exact true graph $G$) **if and only if***
   $$c_{\text{pre}} + c_{\text{fail}} > B_0 - C_{\text{win}}(G; v). \tag{10}$$
3. ***Noisy Diagnostic Probing Corridor & Ruin-Avoidance Option Value:*** *Suppose candidate unlock edge $e$ exists physically with prior $q \in (0, 1)$, requires irreversible commitment cost $c_{\text{commit}} > 0$ yielding reward $R$ if real, safe outside-option value $V_{\text{safe}} \ge 0$, and post-failure residual continuation $V_{\text{fail}} \in [0, V_{\text{safe}}]$ ($V_{\text{fail}} = 0$ under sunk-cost ruin). Define net upside $G := R - c_{\text{commit}} - V_{\text{safe}} > 0$ and total downside $L := c_{\text{commit}} + (V_{\text{safe}} - V_{\text{fail}}) > 0$. Consider a diagnostic probe of cost $\delta_p > 0$ ($\delta_p + c_{\text{commit}} \le B_0$) with false-negative rate $\alpha \in [0, 1)$ and false-positive rate $\beta \in [0, 1)$ ($\alpha + \beta < 1$), committing to $e$ iff the probe returns positive. Then:*
   - *Probing strictly dominates the safe outside option ($U_{\text{probe}} > U_{\text{safe}}$) **iff** $\delta_p < m_{\text{safe}}(q) := q(1-\alpha)G - (1-q)\beta L$.*
   - *Probing strictly dominates blind commitment ($U_{\text{probe}} > U_{\text{blind}}$) **iff** $\delta_p < m_{\text{blind}}(q) := (1-q)(1-\beta)L - q\alpha G$.*
   - *A non-empty strict probing corridor ($\exists \delta_p > 0$ beating both) exists **if and only if** the prior-odds weighted payoff ratio lies inside the exact likelihood-ratio bracket:*
     $$\frac{\beta}{1 - \alpha} < \frac{q G}{(1 - q) L} < \frac{1 - \beta}{\alpha}. \tag{11}$$
   - *Whenever blind commitment triggers sunk-cost ruin ($V_{\text{fail}} < V_{\text{safe}}$), the probing budget threshold expands by the exact **ruin-avoidance option value** $(1-q)(1-\beta)(V_{\text{safe}} - V_{\text{fail}}) > 0$.*
4. ***Universal Minimax Peak Value of Information:*** *For all $q \in (0, 1)$ and all informative probes ($\alpha + \beta < 1$), the simultaneous dominance margin $\operatorname{VoI}(q; \alpha, \beta) := \min\bigl(m_{\text{safe}}(q), m_{\text{blind}}(q)\bigr)$ satisfies*
   $$\operatorname{VoI}(q; \alpha, \beta) \le (1 - \alpha - \beta)\frac{G L}{G + L}, \tag{12}$$
   *attained with exact equality at the blind-vs-safe indifference prior $q^* = \frac{L}{G + L}$ independently of $(\alpha, \beta)$.*

*Machine-checked proof:* `fn_cutset_trap_iff`, `myopic_decoy_paradox_witness`, `fp_sunk_cost_ruin_iff`, and `noisy_probe_dominance_and_peak_voi` in `LSTR006.lean`; universal real-arithmetic dominance corridor, minimax peak VoI, and ruin-avoidance option value in Z3 `QF_NRA` Queries 32, 33, and 37.

| Probe Error Profile ($\alpha, \beta$) ($G = 80, L = 70, q^* = 0.4667$) | Informative Margin $1 - \alpha - \beta$ | Prior Probing Corridor $(q_{\text{lo}}, q_{\text{hi}})$ | Exact Peak VoI $\delta_{p,\max}(q^*)$ |
| :---: | :---: | :---: | :---: |
| $\alpha = 0.00, \beta = 0.00$ *(exact test)* | $1.00$ | $(0.0000,\; 1.0000)$ | **$37.3333$** |
| $\alpha = 0.05, \beta = 0.05$ | $0.90$ | $(0.0440,\; 0.9433)$ | **$33.6000$** |
| $\alpha = 0.10, \beta = 0.10$ | $0.80$ | $(0.0886,\; 0.8873)$ | **$29.8667$** |
| $\alpha = 0.20, \beta = 0.20$ | $0.60$ | $(0.1795,\; 0.7778)$ | **$22.4000$** |
| $\alpha = 0.35, \beta = 0.35$ | $0.30$ | $(0.3203,\; 0.6190)$ | **$11.2000$** |

*Connection to misspecified learning equilibria:* In the Berk-Nash framework of Esponda & Pouzo (2016) [13], a single agent with a misspecified model can converge to a self-confirming belief fixed point precisely when its chosen action generates zero data on omitted edges $E_{\text{FN}}$—perpetuating passive capital traps indefinitely. Equation (11)–(12) provides the exact capital-budgeted criterion for breaking Berk-Nash stagnation safely via low-cost diagnostic experiments ($\delta_p \ll c_{\text{commit}}$) without triggering Equation (10)'s sunk-cost ruin.

---

## 5. Pillar 4: Sequential Complexity-Depth Ceilings Under Mental-Model Error

Why do earlier static analyses fail to produce a finite complexity-depth ceiling? Because in static density ratios $\rho(K) = \frac{\Delta\Phi(K)}{\sum_{j \in K} c_j}$, uniform positive cost scaling $\hat{c}_j = \lambda c_j$ ($\lambda > 0$) cancels identically across **all** depths $L$, and uniform additive cost bias $\hat{c}_j = c_j + \delta$ shifts total cost by $|K|\delta$—scaling with **plan cardinality $|K|$** rather than **DAG depth $L$**, leaving equal-cardinality comparisons invariant for all $L$ ($L_{\max} = \infty$). True algebraic depth ceilings emerge strictly from **sequential composition** of model error across dependent stages.

### 5.1 Theorem 4: Exact Sequential Depth Ceilings (Multiplicative, `AND`-Chain, & MDP Horizon)

**Theorem 4 (Sequential Complexity-Depth Ceilings Under Mental-Model Error).**

1. ***Scale & Equal-Cardinality Invariance of Static Ratios:*** *For all $\lambda > 0, c_1, c_2 > 0$, $\frac{d_1}{\lambda c_1} < \frac{d_2}{\lambda c_2} \iff \frac{d_1}{c_1} < \frac{d_2}{c_2}$ identically across all depths $L$, and $c_1 + k\delta < c_2 + k\delta \iff c_1 < c_2$ for all equal-cardinality plans $|K_1| = |K_2| = k$.*
2. ***Multiplicative Stage-Composition Ceiling:*** *Consider a depth-$L$ sequential unlock whose true end-to-end return is $\rho_L = \prod_{k=1}^L \gamma_k$ versus a shallow depth-1 baseline $\rho_1 < \rho_L$. If each sequential stage incurs worst-case relative mental-model distortion $r^{-1} \le \hat{\gamma}_k / \gamma_k \le r$ with $r := e^\varepsilon > 1$ ($\varepsilon > 0$), then the deep unlock is guaranteed to outrank the shallow baseline ($\hat{\rho}_L > \hat{\rho}_1$) across all admissible $\varepsilon$-bounded distortions **if and only if***
   $$\frac{\rho_L}{\rho_1} > r^{L + 1} \iff L < L_{\max}^{\text{mult}} := \frac{\ln(\rho_L / \rho_1)}{\varepsilon} - 1. \tag{13}$$
3. ***Upfront vs. Sequential-Abort `AND`-Chain Link-Failure Ceiling:*** *Consider a depth-$L$ prerequisite `AND`-chain ($v_1 \prec \dots \prec v_L$) with per-stage cost $c > 0$, completion reward $V > 0$, and independent per-link survival probability $1 - \varepsilon \in (0, 1)$.*
   - *Under **upfront commitment**, $U_{\text{upfront}}(L) = (1-\varepsilon)^L V - L c > 0 \iff (1-\varepsilon)^L > \frac{L c}{V}$.*
   - *Under **sequential-abort execution** (halt immediately upon first link failure), exact expected stages attempted equal $\sum_{k=0}^{L-1}(1-\varepsilon)^k = \frac{1 - (1-\varepsilon)^L}{\varepsilon}$, yielding the exact closed-form ceiling:*
     $$U_{\text{abort}}(L) = (1-\varepsilon)^L V - c\frac{1 - (1-\varepsilon)^L}{\varepsilon} > 0 \iff (1-\varepsilon)^L > \frac{c}{c + \varepsilon V} \iff L < L_{\max}^{\text{abort}} := \frac{\ln\!\left(1 + \frac{\varepsilon V}{c}\right)}{-\ln(1 - \varepsilon)}. \tag{14}$$
   - ***Universal Strict Dominance of Sequential-Abort:*** *For every depth $L \ge 2$, every $\varepsilon \in (0, 1)$, and every $c > 0$, $\sum_{k=0}^{L-1}(1-\varepsilon)^k < L$ strictly, hence $U_{\text{abort}}(L) > U_{\text{upfront}}(L)$ universally.*
4. ***Multi-Step MDP Transition-Kernel & Planning-Horizon Ceiling [11, 12]:*** *In an MDP with transition-kernel error $\sup_{s,a}\|P(\cdot|s,a) - \hat{P}(\cdot|s,a)\|_1 \le \varepsilon_P$ and rewards in $[0, R_{\max}]$:*
   - *Over an undiscounted finite planning horizon $H \in \mathbb{N}$, the Simulation Lemma recurrence $e_0 = 0, e_{h+1} = e_h + h\varepsilon_P R_{\max}$ satisfies the exact triangular identity*
     $$e_H = \frac{H(H - 1)}{2}\,\varepsilon_P R_{\max}. \tag{15}$$
     *Hence a deep $H$-step policy with true advantage $\Delta V_H > 0$ over a shallow baseline is guaranteed to survive greedy planning in $\hat{\mathcal{M}}$ whenever $H(H - 1)\varepsilon_P R_{\max} < \Delta V_H$, imposing the quadratic horizon ceiling $H_{\max} = O\bigl(\sqrt{\Delta V_H / (\varepsilon_P R_{\max})}\bigr)$.*
   - *Over an infinite discounted horizon $\gamma \in (0, 1)$ ($V_{\max} = \frac{R_{\max}}{1-\gamma}$), the Bellman fixed point $e \le \gamma e + \gamma \varepsilon_P V_{\max}$ yields $|V_\gamma^{\pi,\hat{\mathcal{M}}} - V_\gamma^{\pi,\mathcal{M}}| \le \frac{\gamma\varepsilon_P R_{\max}}{(1-\gamma)^2}$, recovering the effective planning-horizon trade-off of Jiang et al. [12]: deeper planning (larger $\gamma$ or $H$) amplifies model error quadratically before reaching higher-leverage unlocks.*

*Machine-checked proof:* `static_ratio_scale_and_card_invariance`, `multiplicative_depth_ceiling_iff`, `and_chain_abort_geometric_exact`, `and_chain_abort_strictly_dominates_upfront`, and `mdp_finite_horizon_triangular_exact` in `LSTR006.lean`; universal real-arithmetic depth ceilings and discounted Bellman bound in Z3 `QF_NRA` Queries 34–36.

| Per-Stage Error $\varepsilon$ ($\rho_L/\rho_1 = 10, V/c = 100, \Delta V_H/R_{\max} = 10$) | Multiplicative Ceiling $L_{\max}^{\text{mult}}$ | Upfront `AND`-Chain $L_{\max}^{\text{upfront}}$ | Sequential-Abort `AND`-Chain $L_{\max}^{\text{abort}}$ | MDP Horizon Ceiling $H_{\max}$ |
| :---: | :---: | :---: | :---: | :---: |
| $\varepsilon = 0.02$ | $114.13$ | $42$ | **$54$** *(+29%)* | $22$ |
| $\varepsilon = 0.05$ | $45.05$ | $26$ | **$34$** *(+31%)* | $14$ |
| $\varepsilon = 0.10$ | $22.03$ | $16$ | **$22$** *(+38%)* | $10$ |
| $\varepsilon = 0.20$ | $10.51$ | $10$ | **$13$** *(+30%)* | $7$ |
| $\varepsilon = 0.30$ | $6.68$ | $7$ | **$9$** *(+29%)* | $6$ |

Driving per-stage model error $\varepsilon$ down by $5\times$ (from $0.10$ to $0.02$) expands solvable sequential complexity depth by **$5.2\times$** under multiplicative composition, **$2.5\times$** under sequential-abort `AND`-chains, and **$2.2\times$** under finite-horizon MDP planning—directly converting mental-model fidelity into accessible complexity depth.

---

## 6. The 5-Regime Capability-Unlock Phase Partition

Collecting Theorems 1–4 yields four atomic feasibility predicates over the agent's capital endowment, capability DAG, tempo structure, probing channel, and mental-model fidelity:

- **$U_1$ (Budget Reachability & Discovery Without FN Cut-Set Trap — Theorems 1 & 3):**
  $$\bigl(\exists P \in \mathcal{P}_{\le B_0}(G),\; P \cap E_{\text{FN}} = \emptyset\bigr) \;\land\; \bigl(C_{\text{win}}(\hat{G}) \le B_0\bigr).$$
- **$U_2$ (Non-Myopic Continuous-Time Tempo Alignment — Theorem 2):**
  $$\text{Schedule executes global Smith-prefix optimum } m^* \in \arg\min_{m \in \{0,\dots,n\}} A(m) \text{ (escaping local traps such as } m = 0\text{)}.$$
- **$U_3$ (FP Ruin Immunity / Active Diagnostic Probing Corridor — Theorem 3):**
  $$\bigl(c_{\text{pre}} + c_{\text{fail}} \le B_0 - C_{\text{win}}(G; v)\bigr) \;\lor\; \Bigl(\delta_p + c_{\text{commit}} \le B_0 \;\land\; \delta_p < \min\bigl(m_{\text{safe}}(q),\, m_{\text{blind}}(q)\bigr)\Bigr).$$
- **$U_4$ (Sequential Model-Error Depth Survival — Theorem 4):**
  $$\bigl(\rho_L > \rho_1 e^{(L+1)\varepsilon}\bigr) \;\land\; \Bigl((1-\varepsilon)^L > \frac{c}{c + \varepsilon V}\Bigr) \;\land\; \bigl(H(H-1)\varepsilon_P R_{\max} < \Delta V_H\bigr).$$

These four predicates partition single-agent complexity unlocking into **five mutually exclusive and collectively exhaustive regimes** (`five_regime_unlock_partition_exact` in `LSTR006.lean`; positive non-vacuity of Regime V certified by Z3 `QF_NRA` Query 39):

| Regime | Exact Predicate | Governing Structural Bottleneck | Required Control / Architectural Intervention |
| :--- | :---: | :--- | :--- |
| **I. FN Cut-Set Capital-Trapped** | $\neg U_1$ | Omissions $E_{\text{FN}}$ sever every sub-$B_0$ winning path, or threshold-saturated multi-parent DAG hides viable unlock cones. | Broaden structural representation / model discovery; leverage out-forest decompositions; eliminate blind spots on sub-$B_0$ cuts. |
| **II. Tempo-Misordered / Myopic-Trapped** | $U_1 \land \neg U_2$ | Agent builds tooling prematurely ($m=0$ local trap) or optimizes makespan instead of shortfall area ($5.5\times$–$6.9\times$ penalty). | Execute exact $O(n \log n)$ global Smith-prefix scan; triage high-ratio drops before uniform tempo infrastructure. |
| **III. FP Ruin-Exposed / Unprobed** | $U_1 \land U_2 \land \neg U_3$ | Blind commitment to hallucinated shortcuts risks draining $B_0$ below residual $C_{\text{win}}(G; v)$ while skipping positive-VoI probes. | Enforce diagnostic probing whenever $\delta_p < \min(m_{\text{safe}}, m_{\text{blind}})$ and cap irreversible prefix exposure below $B_0 - C_{\text{win}}$. |
| **IV. Depth-Error-Collapsed** | $U_1 \land U_2 \land U_3 \land \neg U_4$ | Target unlock depth $L$ exceeds sequential composition, `AND`-chain survival, or MDP planning-horizon error ceilings. | Convert upfront commitments to sequential-abort stages, compress model error $\varepsilon$ / $\varepsilon_P$, or shorten prerequisite depth $L$. |
| **V. Certified Complexity-Unlock Corridor** | $U_1 \land U_2 \land U_3 \land U_4$ | All four invariants hold simultaneously. | Execute triage-ordered unlocks, probe uncertain high-leverage edges, and compound tempo gains toward $\Phi \to 0$. |

---

## 7. Explicit Scope Boundary (Outside Closed-Form Proof)

To maintain a strict boundary between machine-checked theorems and open problem classes, four settings lie outside `LST-R-006`'s closed-form guarantees:

1. **Job-Dependent Multi-Tool Rate Modification:** Theorem 2 assumes a single uniform tempo multiplier $\eta \in (0, 1)$. When tooling alters move durations by heterogeneous job-dependent factors $\eta_j$ (Lee & Leon 2001 [8]) or multiple interacting tooling layers coexist, Smith-prefix ordering breaks and the scheduling problem becomes binary NP-hard.
2. **Multi-Context Submodular DAGs ($|W| > 1$):** Theorem 1's Tier-2 pseudopolynomial DP assumes a single scalar threshold ($|W| = 1$) on an out-forest; when many overlapping contexts saturate simultaneously across a general DAG, optimal unlock selection inherits both $k$-Clique and submodular set-cover hardness.
3. **Non-Stationary Drift & Endogenous Environment Shift:** Pillars 1–4 treat physical laws and access thresholds $\tau(x)$ as stationary over the planning horizon. When external physical or economic regimes drift faster than diagnostic probe cadence, previously verified edges can transition from $E$ to $E_{\text{FP}}$ mid-execution, requiring continual re-probing.
4. **Multi-Agent Strategic Coupling:** `LST-R-006` intentionally models pure single-agent optimization against physical and structural reality. Strategic competition where another adaptive agent intentionally modifies $\tau(x)$ or $E$ in response to the agent's actions introduces game-theoretic equilibria outside this single-agent control framework.

---

## 8. Machine-Checked Verification Artifact Summary

All formal artifacts reside in the deterministic Lastelle AI formal verification repository (`research-proofs/verify.py`, standalone native Lean 4.16.0 with zero `elan` / zero JVM, and native Z3 4.13.3 `QF_NRA`):

- **Lean 4.16.0 (`LastelleResearch/LSTR006.lean`):** `20` kernel-checked, `#print axioms`-audited theorems (`threshold_submodular_exact`, `cone_greedy_principal_gap`, `depth2_star_subset_sum_iff`, `depth2_dag_kclique_iff`, `smith_exchange_exact`, `smith_prefix_boundary_identity`, `smith_prefix_strict_dominance`, `tempo_prefix_step_difference`, `tempo_non_unimodality_witness`, `makespan_vs_shortfall_and_submodular_smith_witness`, `fn_cutset_trap_iff`, `myopic_decoy_paradox_witness`, `fp_sunk_cost_ruin_iff`, `noisy_probe_dominance_and_peak_voi`, `static_ratio_scale_and_card_invariance`, `multiplicative_depth_ceiling_iff`, `and_chain_abort_geometric_exact`, `and_chain_abort_strictly_dominates_upfront`, `mdp_finite_horizon_triangular_exact`, `five_regime_unlock_partition_exact`) depending strictly on standard Lean kernel axioms (`propext`, `Classical.choice`, `Quot.sound`), zero `sorry`, zero `admit`, zero custom axioms.
- **Z3 4.13.3 `QF_NRA` (`smt2/universal_theorems.smt2`):** `11` universal real-arithmetic proofs (Queries 27–37, all `unsat`) covering continuous submodularity, real-valued Subset Sum and $k$-Clique density cliffs, universal Smith-prefix convex elimination, makespan-vs-shortfall separation, noisy diagnostic probe dominance corridor, universal minimax peak VoI, ruin-avoidance option value, static scale invariance, sequential-abort `AND`-chain profitability, and discounted MDP Simulation Lemma bounds, plus Query 39 (`sat`) certifying strict non-vacuity of Regime V (Certified Complexity-Unlock Corridor).

---

## References

1. Smith, W. E. (1956). Various optimizers for single-stage production. *Naval Research Logistics Quarterly*, 3(1–2), 59–66. DOI: `10.1002/nav.3800030106`.
2. Sidney, J. B. (1975). Decomposition algorithms for single-machine sequencing with precedence relations and deferral costs. *Operations Research*, 23(2), 283–298. DOI: `10.1287/opre.23.2.283`.
3. Picard, J.-C. (1976). Maximal closure of a graph and applications to combinatorial problems. *Management Science*, 22(11), 1268–1272. DOI: `10.1287/mnsc.22.11.1268`.
4. Lawler, E. L. (1978). Sequencing jobs to minimize total weighted completion time subject to precedence constraints. *Annals of Discrete Mathematics*, 2, 75–90. DOI: `10.1016/S0167-5060(08)70323-6`.
5. Wolsey, L. A. (1982). An analysis of the greedy algorithm for the submodular set covering problem. *Combinatorica*, 2(4), 385–393. DOI: `10.1007/BF02579435`.
6. Johnson, D. S., & Niemi, K. A. (1983). On knapsacks, partitions, and a new dynamic programming technique for trees. *Mathematics of Operations Research*, 8(1), 1–14. DOI: `10.1287/moor.8.1.1`.
7. Goldberg, A. V. (1984). Finding a maximum density subgraph. Technical Report UCB/CSD-84-171, Computer Science Division, University of California, Berkeley.
8. Lee, C.-Y., & Leon, V. J. (2001). Machine scheduling with a rate-modifying activity. *European Journal of Operational Research*, 128(1), 119–128. DOI: `10.1016/S0377-2217(99)00066-1`.
9. Feige, U., Lovász, L., & Tetali, P. (2004). Approximating min sum set cover. *Algorithmica*, 40(4), 219–234. DOI: `10.1007/s00453-004-1110-5`.
10. Klyubin, A. S., Polani, D., & Nehaniv, C. L. (2005). Empowerment: A universal agent-centric measure of control. *Proceedings of the 2005 IEEE Congress on Evolutionary Computation (CEC 2005)*, Vol. 1, 128–135. DOI: `10.1109/CEC.2005.1554676`.
11. Kearns, M., & Singh, S. (2002). Near-optimal reinforcement learning in polynomial time. *Machine Learning*, 49(2), 209–232. DOI: `10.1023/A:1017984413808`.
12. Jiang, N., Kulesza, A., Singh, S., & Lewis, R. (2015). The dependence of effective planning horizon on model accuracy. *Proceedings of the 14th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2015)*, 1181–1189.
13. Esponda, I., & Pouzo, D. (2016). Berk-Nash equilibrium: A framework for modeling agents with misspecified models. *Econometrica*, 84(3), 1093–1130. DOI: `10.3982/ECTA12609`.
14. Karp, R. M. (1972). Reducibility among combinatorial problems. In R. E. Miller & J. W. Thatcher (Eds.), *Complexity of Computer Computations* (pp. 85–103). Plenum Press, New York. DOI: `10.1007/978-1-4684-2001-2_9`.

---

## Citation

```bibtex
@techreport{rosecraft2026_lstr006,
  title       = {The Complexity-Unlock Boundary: Threshold-Saturated Capability {DAG}s, Continuous-Time Tempo Acceleration, and Active Probing Under Misspecified Mental Models},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-R-006},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487615},
  url         = {https://lastelle.ai/research/complexity-unlock-tempo-optimization/}
}
```
