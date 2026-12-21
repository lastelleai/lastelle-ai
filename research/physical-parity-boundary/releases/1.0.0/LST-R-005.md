# The Physical Parity Boundary: Causal Delay, Metrological Nullspaces, and Sampled-Data Passivity Limits of World-Model Control

- **Document ID:** `LST-R-005`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487573`](https://doi.org/10.5281/zenodo.25487573)
- **Category:** Control Theory, Mechanics & Formal Verification
- **Published:** `2026-12-21`
- **Author:** Damien Rosecraft (Lastelle AI)
- **Scope:** Analytical Derivation & Machine-Checked Formal Proofs (`Lean 4.16.0` + `Z3 QF_NRA`) · Public

---

## Abstract

Contemporary embodied-AI and robotics pipelines largely treat the sim-to-real gap as a prediction-scaling problem—training larger video or latent world models and running faster multibody physics engines on the implicit premise that driving one-step prediction error $\varepsilon_{\text{wm}} \to 0$ converges to closed-loop physical mastery. This paper proves from first principles that **closed-loop physical parity is not a curve-fitting ceiling, but the intersection of five independent physical invariants** governed by causality, sampled-data energy conservation, estimation/observability geometry, non-smooth contact mechanics, and contraction rate. We establish six exact algebraic theorems—every core identity and real-arithmetic inequality machine-checked in standalone **Lean 4.16.0** (`17` audited theorems, standard kernel axioms only, zero admitted goals) and native **Z3 4.13.3 `QF_NRA`** (`13` universal nonlinear real-arithmetic proofs plus a positive Corridor-VI feasibility witness): (1) an exact non-asymptotic causal delay–saturation `iff` bound ($\bar{u} \ge \rho^{d+1}\bar{w}$) and minimax tracking ceiling across arbitrary nonlinear/neural causal policies; (2) a trigonometry-free finite-horizon telescoping extension of Colgate–Schenkel sampled-data passivity to $d$-step world-model inference latency ($\tau = d T_s$), including the virtual-damping-independent stiffness ceiling $K \le \frac{2b}{\tau + T_s}$; (3) a two-point Le Cam minimax floor closing the pretrained-prior loophole over projective mass-scale and free-space contact nullspaces; (4) exact algebraic Painlevé bifurcation ($\kappa^2\mu^2 > 4(1+\kappa)$) and zero-calculus degree-8 bivariate Stribeck monotonicity ($64 v_S^2 b_v^2 \ge 27 f_N^2(\mu_s - \mu_k)^2$) boundaries; (5) exact open-loop vs. contracting $H$-step autoregressive rollout bounds; and (6) falsification and exact hardware-coupled repair of dual-rate energy-tank + empirical-residual wrappers via the **Scalar Tank Deadlock-vs-Shatter Impossibility** ($2 k_{\text{eff}} W_{\text{task}} > F_{\text{safe}}^2$), a **Quantized Pre-Commit ZOH Tank Gate** ($\frac{T_f u^2}{4\alpha B_{\text{res}}} + 2|u|\Delta_q \le T_k$) eliminating both intra-sample ZOH overdrafts and encoder-quantization leaks, and an **arbitrary-nonlinear-contact series-compliance rescue law** ($k_{\text{series}} \le F_{\text{safe}}^2 / (m_{\text{eff}} v_{\text{peak}}^2)$). Five polynomial feasibility predicates ($C_1$–$C_5$) partition closed-loop world-model control into six mutually exclusive regimes—demonstrating that for any fixed hardware and inner-loop architecture, scaling offline world-model accuracy only moves **one of the five failure regimes** while increasing inference latency $d_f$ degrades three of the others.

---

## 1. Closed-Loop Physical Parity as a Multi-Invariant Intersection

Consider a physical mechanical plant governed by continuous-time rigid/compliant multibody dynamics with unilateral frictional contact,
$$M(q; \theta_{\text{dyn}})\ddot{q} + C(q,\dot{q}; \theta_{\text{dyn}})\dot{q} + D(\dot{q}; \theta_{\text{fric}}) + g(q; \theta_{\text{dyn}}) = \tau_{\text{act}} + J_c(q)^\top \lambda_c(q,\dot{q}; \theta_{\text{contact}}) + f_{\text{ext}}, \tag{1}$$
interconnected through a digital Zero-Order Hold (ZOH) of fast inner-loop period $T_f > 0$, integer sensing-inference-actuation latency $d_f \in \mathbb{N}$ ($\tau_f = d_f T_f$), quantized position/state metrology (worst-case increment error $\Delta_q \ge 0$, sensor covariance $\Sigma_y \succ 0$), and a slower learned world-model planner operating at period $T_w = M_{\text{rate}} T_f$ over autoregressive horizon $H \ge 1$ with one-step prediction mismatch $\varepsilon_{\text{wm}} \ge 0$.

Classical literature addresses individual facets of Equation (1) in distinct subfields: frequency-domain feedback sensitivity limits [1, 2], continuous-time dissipativity [3], sampled-data haptic virtual-wall passivity [4, 5, 6], discrete port-Hamiltonian systems and virtual energy tanks [7, 8, 9, 10], statistical minimax estimation and inertial parameter identification [11, 12, 13], nonsmooth frictional contact mechanics [14, 15, 16, 17, 18], and nonlinear contraction / input-to-state stability [19, 20, 21]. The goal of `LST-R-005` is to unify these foundations into a single **algebraically closed, machine-checked theory of closed-loop physical parity**—explicitly crediting every classical precursor while closing the exact hardware-faithfulness gaps (inference latency, encoder quantization, nonlinear contact, and energy-tank deadlock-vs-shatter) where naive learned-world-model wrappers fail on real machines.

---

## 2. Theorem 1: Causal Inference-Delay Stabilizability & Minimax Tracking Ceiling

In continuous time, pure loop delay $e^{-s\tau}$ does not alter the unweighted Bode sensitivity integral when loop relative degree is $\ge 2$ [1, 2], yet by the Maximum Modulus Principle applied to $\tilde{T}(s) = e^{s\tau} T(s)$ on $\operatorname{Re}(s) \ge 0$, any open-loop unstable pole $p$ ($\operatorname{Re}(p) > 0$) forces $\|T\|_\infty \ge e^{\operatorname{Re}(p)\tau}$ and $\|S\|_\infty \ge e^{\operatorname{Re}(p)\tau} - 1$ for every stabilizing LTI controller. Extending causality directly to **arbitrary nonlinear or neural world-model policies** under actuator saturation yields an exact discrete-time `iff` ceiling.

**Theorem 1 (Causal Inference-Delay Stabilizability & Exact Minimax Ceiling).** *Consider an unstable scalar discrete plant mode (or the left-eigenvector projection $w_L^\top A = \rho w_L^\top$ of a multi-DOF unstable eigenmode):*
$$x_{k+1} = \rho x_k + u_k + w_k, \qquad x_0 = 0, \qquad \rho > 1, \qquad |u_k| \le \bar{u}, \qquad |w_k| \le \bar{w}, \tag{2}$$
*with integer causal latency $d \in \mathbb{N}$ such that $u_k = \pi_k(x_0, \dots, x_{k-d})$ is any deterministic function of measurements up to step $k - d$ (empty argument for $k < d$). Define the causal predictor $z_k := \rho^d x_{k-d} + \sum_{i=1}^d \rho^{i-1} u_{k-i}$ for $k \ge d$. Then:*
1. ***Exact Predictor Reduction (All $d, k \ge d$, All Policies $\pi$):***
   $$x_k - z_k = \sum_{i=1}^{d} \rho^{i-1} w_{k-i}, \qquad z_{k+1} = \rho z_k + u_k + \rho^d w_{k-d}. \tag{3}$$
2. ***Necessary & Sufficient Causal Stabilizability (`iff`):*** *There exists a causal policy $\pi$ keeping $\sup_{k \ge 0}\sup_{\|w\|_\infty \le \bar{w}} |x_k| < \infty$ **if and only if***
   $$\bar{u} \ge \rho^{d+1}\bar{w}. \tag{4}$$
   *Whenever $\bar{u} < \rho^{d+1}\bar{w}$, setting $\delta := \rho^{d+1}\bar{w} - \bar{u} > 0$, every causal policy admits an admissible disturbance sequence forcing exponential divergence $|z_{d+1+N}| \ge \rho^d\bar{w} + \delta\frac{\rho^N - 1}{\rho - 1} \to +\infty$.*
3. ***Exact Minimax Tracking Floor:*** *Whenever $\bar{u} \ge \rho^{d+1}\bar{w}$,*
   $$\inf_{\pi \text{ causal}} \sup_{k \ge d+1} \sup_{\|w\|_\infty \le \bar{w}} |x_k| = \bar{w}\sum_{j=0}^{d}\rho^j = \bar{w}\frac{\rho^{d+1} - 1}{\rho - 1}, \tag{5}$$
   *attained with exact equality by $u_k = 0$ ($k < d$) and deadbeat predictor control $u_k = -\rho z_k$ ($k \ge d$).*

*Machine-checked proof:* `predictor_error_exact`, `predictor_recursion_exact`, `causal_divergence_step`, and `deadbeat_predictor_invariant` in `LSTR005.lean`; universal real-arithmetic divergence step in Z3 `QF_NRA` Query 14.

Evaluating Equation (4)–(5) on a representative unstable attitude/inverted-pendulum mode ($a = 10\,\text{rad/s}$, loop period $T_f = 5\,\text{ms}$, $\rho = e^{0.05} \approx 1.051271$) demonstrates how adding inference latency $d$ collapses stabilizable margin exponentially—even for an **oracle world model** with $\varepsilon_{\text{wm}} = 0$:

| Inference Delay $d$ (at $200\,\text{Hz}$) | Total Causal Latency $\tau = d T_f$ | Minimum Authority Ratio $\bar{u}/\bar{w} \ge \rho^{d+1}$ | Exact Minimax Floor $\sup|x_k|/\bar{w}$ |
| :---: | :---: | :---: | :---: |
| $d = 0$ | $0.0\,\text{ms}$ | $1.0513$ | $1.000$ |
| $d = 1$ | $5.0\,\text{ms}$ | $1.1052$ | $2.051$ |
| $d = 2$ | $10.0\,\text{ms}$ | $1.1618$ | $3.156$ |
| $d = 5$ | $25.0\,\text{ms}$ | $1.3499$ | $6.824$ |
| $d = 10$ | $50.0\,\text{ms}$ | $1.7333$ | $14.301$ |
| $d = 20$ | $100.0\,\text{ms}$ | $2.8577$ | $36.232$ |
| $d = 40$ | $200.0\,\text{ms}$ | **$7.7679$** | **$132.002$** |

*Physical scope note:* Under time-varying inference jitter $d(k) \in [d_{\min}, d_{\max}]$, fixed-delay buffering to $d_{\max}$ restores Theorem 1 with $d = d_{\max}$. In multi-DOF non-normal systems ($A^\top A \ne A A^\top$), finite-horizon transient amplification $\|A^k\| \gg \rho(A)^k$ can still exceed $\Delta_{\text{tol}}$ even when all eigenvalues satisfy $|\rho| < 1$.

---

## 3. Theorem 2: Delayed-ZOH Passivity Ceiling (Trigonometry-Free Extension of Colgate–Schenkel)

Even when a mechanical plant is open-loop passive ($\rho \le 1$), Zero-Order Hold discretization converts a purely passive virtual spring $K > 0$ into an active mechanical energy generator unless continuous-time physical viscous damping $b \ge 0$ absorbs the discrete-time energy leak—the classical Colgate–Schenkel virtual-wall boundary $b > \frac{K T_s}{2} + |B|$ [4], later extended for quantization, Coulomb friction, and delay in haptic rendering [5, 6]. Here we derive an exact, **trigonometry-free finite-horizon polynomial telescoping identity** extending ZOH passivity to arbitrary $d$-step world-model latency $\tau = d T_s$, together with an exact virtual-damping-independent stiffness ceiling.

Consider a 1-DOF continuous mechanical port $m\dot{v}(t) + b v(t) = f_{\text{ext}}(t) - u_k$ ($t \in [k T_s, (k+1)T_s)$, $x_j = 0$ for $j \le 0$) with ZOH impedance $u_k = K x_{k-d} + \frac{B}{T_s}\Delta x_{k-d-1}$ ($\Delta x_k := x_{k+1} - x_k$). By Cauchy–Schwarz, $\int_{k T_s}^{(k+1)T_s} b v(t)^2\,dt \ge \frac{b}{T_s}(\Delta x_k)^2$ (tight for piecewise-constant velocity), so passivity from rest is equivalent to $W_N(b, K, B, d) \ge 0$ for all $N \ge 1$ and all $\{\Delta x_k\}$, where
$$W_N(b, K, B, d) := \sum_{k=0}^{N-1}\left[\frac{b}{T_s}(\Delta x_k)^2 + \left(K x_{k-d} + \frac{B}{T_s}\Delta x_{k-d-1}\right)\Delta x_k\right]. \tag{6}$$

**Theorem 2 (Exact Delayed-ZOH Polynomial Telescoping & Virtual-Damping-Independent Stiffness Ceiling).** *Let $T_s > 0, K > 0, b \ge 0, B \in \mathbb{R}$, and $d \in \mathbb{N}$ ($\tau := d T_s$).*
1. ***Exact Finite-Horizon Telescoping Identity ($B = 0$):*** *For every $N \ge 1, d \in \mathbb{N}$, and causal sequence $\{\Delta x_k\}$ ($\Delta x_j = 0$ for $j < 0$):*
   $$W_N(b, K, 0, d) = V_N + \sum_{k=0}^{N-1}\left[\frac{b}{T_s} - K\!\left(d + \tfrac{1}{2}\right)\right](\Delta x_k)^2 + \frac{K}{2}\sum_{m=1}^{d}\sum_{k=0}^{N-1}(\Delta x_k - \Delta x_{k-m})^2, \tag{7}$$
   *with strictly non-negative composite potential + discrete delay-buffer storage $V_N := \frac{1}{2}K x_N^2 + \frac{K}{2}\sum_{m=1}^{d}\sum_{j=\max(0, N-m)}^{N-1}(\Delta x_j)^2 \ge 0$.*
2. ***Exact Delayed-Stiffness Passivity Threshold ($B = 0$, `iff`):*** *$W_N(b, K, 0, d) \ge 0$ for all $N, \{\Delta x_k\}$ **if and only if***
   $$b \ge K T_s\!\left(d + \tfrac{1}{2}\right) = K\!\left(\tau + \tfrac{T_s}{2}\right). \tag{8}$$
   *Whenever $b < K(\tau + T_s/2)$, the closed rational triangle wave of half-period $L > d$ ($\Delta x_k = +1$ for $0 \le k < L$, $-1$ for $L \le k < 2L$) satisfies $W_{2L}(b, K, 0, d) = 2L[\frac{b}{T_s} - K(d+\frac{1}{2})] + \frac{3}{2}K d(d+1) < 0$ for all sufficiently large $L$.*
3. ***Universal Virtual-Damping-Independent Stiffness Ceiling ($\forall B \in \mathbb{R}$):*** *Evaluating $W_N$ on the long triangle wave ($L \to \infty$) requires $b + B \ge K T_s(d + \frac{1}{2})$, while repeating the periodic square-increment wave of half-period $L = d + 1$ causes all $d$ stiffness-lag cross-sums to cancel identically by exact antisymmetry ($\sum_{m=1}^{d}[(d+1)-2m] = 0$) while inverting the virtual-damping sign, requiring $b - B \ge \frac{K T_s}{2}$. Adding both inequalities eliminates $B$ identically:*
   $$K \le \frac{2 b}{T_s(d + 1)} = \frac{2 b}{\tau + T_s}. \tag{9}$$

*Machine-checked proof:* `posExt_lag_diff`, `zoh_delay_telescoping_exact`, `antisymmetric_lag_sum_zero`, and `zoh_b_independent_stiffness_ceiling` in `LSTR005.lean`; universal real-arithmetic elimination in Z3 `QF_NRA` Query 15.

At a $1\,\text{kHz}$ loop ($T_s = 1\,\text{ms}$) with $b = 2.0\,\text{N}\cdot\text{s/m}$, adding even $10\,\text{ms}$ of world-model latency ($d = 10$) collapses the absolute passive stiffness ceiling by **$11\times$**:

| Latency Steps $d$ ($T_s = 1\,\text{ms}, b = 2.0\,\text{N}\cdot\text{s/m}$) | Delay $\tau$ | Max Stiffness $K_{\max}(B=0)$ | Absolute Ceiling $K_{\text{abs}}$ (Any $B \in \mathbb{R}$) |
| :---: | :---: | :---: | :---: |
| $d = 0$ *(Colgate–Schenkel limit)* | $0.0\,\text{ms}$ | $4000.0\,\text{N/m}$ | $4000.0\,\text{N/m}$ |
| $d = 1$ | $1.0\,\text{ms}$ | $1333.3\,\text{N/m}$ | $2000.0\,\text{N/m}$ |
| $d = 2$ | $2.0\,\text{ms}$ | $800.0\,\text{N/m}$ | $1333.3\,\text{N/m}$ |
| $d = 5$ | $5.0\,\text{ms}$ | $363.6\,\text{N/m}$ | $666.7\,\text{N/m}$ |
| $d = 10$ | $10.0\,\text{ms}$ | $190.5\,\text{N/m}$ | $363.6\,\text{N/m}$ |
| $d = 20$ | $20.0\,\text{ms}$ | **$97.6\,\text{N/m}$** | **$190.5\,\text{N/m}$** |

*Physical scope note:* Equation (9) assumes a rigid 1-DOF mechanical port without flexible structural resonances above Nyquist $\pi/T_s$ and fixed integer delay $d$; unbuffered variable delay jitter breaks the lag-cancellation identity in Equation (7) and requires fixed-delay buffering to $d_{\max}$.

---

## 4. Theorem 3: Metrological Minimax Floor & Free-Space Observability Nullspace

A recurring premise in learned world models is that strong pretrained priors or biased neural estimators bypass classical Cramér–Rao unbiased variance bounds. Applying Le Cam's two-point minimax method [11] to multibody parameter identification [12, 13] refutes that premise whenever admissible physical parameters lie inside the trajectory observability nullspace.

**Theorem 3 (Two-Point Minimax Metrology Floor & Nullspace Impossibility).** *Let $\Theta \subseteq \mathbb{R}^p$ be the admissible physical parameter set, $\tau_{\text{task}}(\theta) = Y_{\text{task}}\theta \in \mathbb{R}^m$ the target closed-loop inverse-dynamics or contact-force vector, and $y_k = h_k(\theta) + \eta_k$ ($k = 1, \dots, N$) with $\eta_k \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, \Sigma_y)$ ($\Sigma_y \succ 0$). Define $D_N(\theta_1, \theta_2) := \bigl(\sum_{k=1}^N (h_k(\theta_1)-h_k(\theta_2))^\top \Sigma_y^{-1}(h_k(\theta_1)-h_k(\theta_2))\bigr)^{1/2}$. Then:*
1. ***Pointwise Parallelogram Lower Bound:*** *For any $\hat{\tau} \in \mathbb{R}^m$ and $\theta_1, \theta_2 \in \Theta$,*
   $$\|\hat{\tau} - Y_{\text{task}}\theta_1\|_2^2 + \|\hat{\tau} - Y_{\text{task}}\theta_2\|_2^2 \ge \tfrac{1}{2}\|Y_{\text{task}}(\theta_1 - \theta_2)\|_2^2. \tag{10}$$
2. ***Universal Minimax Floor (Biased, Bayesian, or Pretrained Estimators):*** *For every measurable estimator $\hat{\tau}(y_{1:N})$,*
   $$\max_{\theta \in \{\theta_1, \theta_2\}} \mathbb{E}_\theta\!\left[\|\hat{\tau}(y_{1:N}) - Y_{\text{task}}\theta\|_2^2\right] \ge \frac{1}{4}\|Y_{\text{task}}(\theta_1 - \theta_2)\|_2^2 \max\!\left(0,\; 1 - \tfrac{1}{2}D_N(\theta_1, \theta_2)\right). \tag{11}$$
3. ***Nullspace Impossibility ($D_N = 0$):*** *Whenever $h_k(\theta_1) = h_k(\theta_2)$ for all $k = 1, \dots, N$, minimax closed-loop torque MSE is permanently bounded below by $\frac{1}{4}\|Y_{\text{task}}(\theta_1 - \theta_2)\|_2^2$ independently of sample count $N \to \infty$ and model capacity. Three physical mechanisms enforce $D_N = 0$ identically:*
   - *(a) Force-uncalibrated video / kinematic pretraining:* Euler–Lagrange inertial and gravitational terms are homogeneous of degree $1$ in mass/inertia $(m_i, I_i)$; scaling $(m_i, I_i, b_v, k_c, \tau_{\text{act}}) \mapsto \alpha(m_i, I_i, b_v, k_c, \tau_{\text{act}})$ for any $\alpha > 0$ yields the exact identical trajectory $q(t)$ (even with known $g_0$ and metric cameras), leaving global force scale $\alpha$ strictly unobservable.
   - *(b) Free-space flight ($\phi_c(q(t)) > 0$):* Contact force vanishes identically ($\lambda_c \equiv 0$), leaving contact stiffness $k_c$, damping $b_c$, restitution $e_r$, and friction $(\mu_s, \mu_k, v_S)$ identically in $\ker \mathcal{I}_N$ even with calibrated joint torque sensors.
   - *(c) Unexcited inertial & backlash modes:* Structural nullspace $\ker_{\text{struct}} Y$ [12, 13], quasi-static trajectories ($\dot{q},\ddot{q}\approx 0$), and unidirectional torque ($\tau_m(t) > 0$, keeping gear teeth on one flank) leave inertia tensors and backlash deadzone width $\delta_b$ strictly unobservable until excitation or torque reversal occurs.
4. ***Schur / CRLB Floor:*** *For linear observations $h_k(\theta) = Y_k\theta$ with SPD Fisher matrix $\mathcal{I}_N = \sum_{k=1}^N Y_k^\top \Sigma_y^{-1} Y_k \succ 0$, every unbiased estimator satisfies $(v^\top \mathcal{I}_N v)(v^\top \operatorname{Cov}_\theta(\hat{\theta}) v) \ge \|v\|_2^4$ for all $v \in \mathbb{R}^p$.*

*Machine-checked proof:* `twopoint_parallelogram_minimax` in `LSTR005.lean`; $\mathbb{R}^2$ parallelogram and $2\times 2$ SPD Schur/CRLB floor in Z3 `QF_NRA` Queries 16–17. Under un-dithered uniform ADC quantization $\Delta_q$, pairs with $\max_k\|h_k(\theta_1)-h_k(\theta_2)\|_\infty < \Delta_q$ additionally produce bit-identical observations for all $N \to \infty$.

---

## 5. Theorem 4: Painlevé Jamming & Stribeck Incremental Passivity Breakdown

Smooth latent ODE world models and local linearization assume Lipschitz state-transition maps. Unilateral impacts violate Lipschitz continuity outright ($L = +\infty$: infinitesimal initial position offset $\delta$ across an impact separates post-impact velocities by $(1+e_r)v_0$, yielding slope $(1+e_r)v_0/\delta \to +\infty$). Even during persistent sliding without impact, dry friction triggers two exact algebraic failure boundaries.

**Theorem 4 (Painlevé Bifurcation & Stribeck Incremental Passivity Dichotomy).**
1. ***Painlevé Frictional Delassus Sign Threshold (Rigid-Body LCP [14, 15, 16, 18]):*** *For a planar rigid link of mass $m > 0$, centroidal inertia $J > 0$, lever arm $\ell > 0$ ($\kappa := m\ell^2/J > 0$), acute tilt $\alpha \in (0, \pi/2)$ ($t := \tan\alpha > 0$), and Coulomb friction $\mu \ge 0$ leaning backward into forward tip sliding, the acceleration-level unilateral complementarity problem $0 \le b_{\text{free}} + A(t,\kappa,\mu) f_N \perp f_N \ge 0$ has frictional Delassus scalar $A(t,\kappa,\mu) = \frac{t^2 - \kappa\mu t + (1+\kappa)}{m(1+t^2)}$. There exists $t > 0$ with $A(t,\kappa,\mu) < 0$ **if and only if***
   $$\kappa^2 \mu^2 > 4(1 + \kappa) \iff \mu > \mu_{\text{crit}}(\kappa) = \frac{2\sqrt{1 + \kappa}}{\kappa}. \tag{12}$$
   *When $A < 0$: if $b_{\text{free}} < 0$, no finite-force rigid-body solution exists; if $b_{\text{free}} > 0$, two distinct exact solutions coexist ($f_N = 0$ liftoff and $f_N = -b_{\text{free}}/A > 0$ wedged sliding).*
2. ***Stribeck Zero-State vs. Incremental Passivity Dichotomy (`iff`):*** *For $f_N > 0, \mu_s > \mu_k > 0, v_S > 0, b_v \ge 0$, and $v > 0$, let $F(v) := f_N\!\left(\mu_k + \frac{\mu_s - \mu_k}{1 + (v/v_S)^2}\right) + b_v v$. Then:*
   - *(a) Strict zero-state passivity holds everywhere: $F(v)\cdot v > 0$ for all $v > 0$.*
   - *(b) Incremental passivity (monotonicity $(F(v_2) - F(v_1))(v_2 - v_1) \ge 0$ for all $v_1, v_2 > 0$) holds **if and only if***
     $$64\, v_S^2\, b_v^2 \ge 27\, f_N^2\,(\mu_s - \mu_k)^2 \iff b_v \ge \frac{3\sqrt{3}}{8}\frac{f_N(\mu_s - \mu_k)}{v_S}, \tag{13}$$
     *backed by the exact integer sum-of-squares certificate $27(1+s^2)^4 - 256 s^2 = (3s^2 - 1)^2(3s^4 + 14s^2 + 27) \ge 0$ and the zero-calculus bivariate polynomial bound $27(1+s_1^2)^2(1+s_2^2)^2 \ge 64(s_1 + s_2)^2$ over all $s_1, s_2 \ge 0$.*

*Machine-checked proof:* `painleve_negative_witness` and `stribeck_sos_exact` in `LSTR005.lean`; universal Painlevé bifurcation, Stribeck derivative `iff`, and degree-8 bivariate difference-quotient bound in Z3 `QF_NRA` Queries 18–20.

| Planar Link Geometry ($\kappa = m\ell^2/J$) | Exact Painlevé Threshold $\mu_{\text{crit}}$ | Critical Tilt $\alpha^* = \arctan\sqrt{1+\kappa}$ |
| :--- | :---: | :---: |
| Point-mass / rim hoop ($\kappa = 1$) | $2.8284$ | $54.74^\circ$ |
| Uniform slender rod ($\kappa = 3$) | $1.3333$ | $63.43^\circ$ |
| Motor-weighted link ($\kappa = 8$) | **$0.7500$** | $71.57^\circ$ |
| End-heavy tool link ($\kappa = 15$) | **$0.5333$** | $75.96^\circ$ |

For Stribeck friction with $f_N = 20\,\text{N}$, $\mu_s - \mu_k = 0.15$, and $v_S = 0.05\,\text{m/s}$, Equation (13) requires viscous damping $b_v \ge 38.9711\,\text{N}\cdot\text{s/m}$ to prevent negative incremental damping and stick-slip limit cycles around $v^* = v_S/\sqrt{3}$.

*Physical faithfulness distinction (rigid simulator vs. real compliant hardware):* Real physical contacts possess finite stiffness $k_c < \infty$, so physical reality does not lack a dynamical solution; rather, as $k_c \to \infty$, compliance regularizes Painlevé non-existence into ultrafast tangential wedging and friction-induced reverse chattering [15, 17]. Thus Equation (12) simultaneously marks rigid-body simulator breakdown and the compliant-hardware onset of high-frequency impact chattering that destroys smooth world-model linearization.

---

## 6. Theorem 5: Autoregressive $H$-Step Rollout Drift vs. Prestabilized Contraction

**Theorem 5 (Autoregressive Rollout Compounding vs. Contracting Horizon Invariance [19, 20, 21]).** *Let $e_j := \|\hat{x}_j - x_j\|$ ($j = 0, \dots, H$) satisfy $e_0 \le \varepsilon_{\text{metro}}$ and $e_{j+1} \le L e_j + \varepsilon_{\text{wm}}$ at outer-loop step $T_w > 0$.*
1. ***Open-Loop Unstable Rollout ($L = \rho_w > 1$):*** *$e_H \le \rho_w^H \varepsilon_{\text{metro}} + \varepsilon_{\text{wm}}\frac{\rho_w^H - 1}{\rho_w - 1}$ (exact equality on linear modes), imposing the exact horizon ceiling $\rho_w^H[(\rho_w - 1)\varepsilon_{\text{metro}} + \varepsilon_{\text{wm}}] \le (\rho_w - 1)\Delta_{\text{tol}} + \varepsilon_{\text{wm}}$.*
2. ***Marginally Stable Double Integrator ($q_{j+1} = q_j + T_w v_j + \frac{1}{2}T_w^2(a_j + \delta_{a,j})$):*** *Position error grows quadratically as $|e_{q, H}| \le \varepsilon_q + H T_w \varepsilon_v + \frac{1}{2} H^2 T_w^2 \varepsilon_a$ (exact equality under constant bias $\delta_{a,j} \equiv \varepsilon_a$, via $\sum_{j=0}^{H-1}(2j+1) = H^2$).*
3. ***Contracting Inner-Loop Uniform Parity ($L = \gamma_w \in (0, 1)$):*** *When the fast inner loop prestabilizes the outer step to contraction $\gamma_w \in (0, 1)$, $e_H \le \Delta_{\text{tol}}$ holds **uniformly for every horizon $H \in \mathbb{N}$** whenever $\varepsilon_{\text{metro}} \le \Delta_{\text{tol}}$ and $\varepsilon_{\text{wm}} \le (1 - \gamma_w)\Delta_{\text{tol}}$.*

*Machine-checked proof:* `double_integrator_odd_sum_exact` and `contracting_rollout_uniform_bound` in `LSTR005.lean`; exact equivalence and uniform bound in Z3 `QF_NRA` Query 21.

---

## 7. Theorem 6: Falsification & Hardware-Coupled Repair of Dual-Rate Energy-Tank Gating

A widely studied safety wrapper couples a fast passive inner loop with a slow learned outer planner via a **scalar virtual energy tank** $T_k \in [0, T_{\max}]$ [7, 8, 9, 10] and an empirical prediction-residual monitor $\|\Delta_{\text{meas}}\| \le \bar{\Delta}$. First-principles inspection exposes **four distinct failure modes** in naive implementations—and yields their exact algebraic repairs:

1. **Sampled-velocity tank bookkeeping leaks unbounded ZOH energy:** Updating $T_{k+1}^{\text{book}} = T_k^{\text{book}} - T_f u_k^\top \dot{q}_k$ from rest ($\dot{q}_0 = 0$) records zero drain while injecting physical kinetic energy $\frac{u_0^2 T_f^2}{2m}$.
2. **Even true-increment bookkeeping ($u_k^\top \Delta q_k$) allows intra-sample overdrafts and encoder-quantization leaks:** Because $u_k$ is committed *before* $\Delta q_k$ is realized, clamping $T_{k+1} \leftarrow \max(0, T_{k+1})$ erases overdraft debt; and under real quantized encoders ($|\widehat{\Delta q}_k - \Delta q_k| \le \Delta_q$), raw harvesting can fabricate phantom dissipation energy at rest while under-counting physical work by $|u_k|\Delta_q$.
3. **A posteriori blindness of empirical residual gates:** Throughout free-space approach ($\phi_c > 0$) or static stiction, a world model with $1000\times$ wrong contact stiffness exhibits $\|\Delta_{\text{meas}}\| = 0$; the monitor trips only *after* sub-millisecond impact fracture.
4. **Scalar Tank Deadlock-vs-Shatter Impossibility:** Passivity bounds total energy, never peak contact force.

**Theorem 6 (Deadlock-vs-Shatter Impossibility, Quantized Pre-Commit ZOH Tank Gate, & Nonlinear-Contact Rescue).** *Consider a mechanical port with fast ZOH period $T_f > 0$, certified lower-bound physical viscous damping $B_{\text{phys,min}}$ yielding residual dissipation $B_{\text{res}} := B_{\text{phys,min}} - K_{\text{in}}(\tau_f + \frac{T_f}{2}) > 0$, harvest fraction $\alpha \in (0, 1]$, conservative task work $W_{\text{task}} > 0$, and contact fracture limit $F_{\text{safe}} > 0$.*

1. ***Scalar Energy-Tank Deadlock-vs-Shatter Impossibility:*** *Under effective linear contact stiffness $k_{\text{eff}} = \frac{k_{\text{series}} k_c}{k_{\text{series}} + k_c} > 0$, whenever*
   $$2\, k_{\text{eff}}\, W_{\text{task}} > F_{\text{safe}}^2, \tag{14}$$
   *no scalar tank cap $T_{\max} > 0$ can simultaneously permit task completion ($T_{\max} \ge W_{\text{task}}$) and certify impact force safety from energy conservation alone ($2 k_{\text{eff}} T_{\max} \le F_{\text{safe}}^2$).*
2. ***Exact Ideal & Quantized Pre-Commit ZOH Tank Gate (Zero Overdraft, Zero Phantom Harvesting):*** *Let $\widehat{\Delta q}_k$ be the quantized encoder increment satisfying $|\widehat{\Delta q}_k - \Delta q_k| \le \Delta_q$ ($\Delta_q \ge 0$), define deadzone-shrunk magnitude $r_k := [\,|\widehat{\Delta q}_k| - \Delta_q\,]_+ \ge 0$, and update*
   $$T_{k+1} = T_k + \frac{\alpha B_{\text{res}}}{T_f} r_k^2 - u_{\text{wm}, k} \widehat{\Delta q}_k - |u_{\text{wm}, k}|\Delta_q. \tag{15}$$
   *Then $r_k \le |\Delta q_k|$ always (zero phantom dissipation harvesting), and enforcing the causal pre-commit gate*
   $$\frac{T_f u_{\text{wm}, k}^2}{4\alpha B_{\text{res}}} + 2|u_{\text{wm}, k}|\Delta_q \le T_k \tag{16}$$
   *(which reduces to the exact `iff` square-completion gate $T_f u_{\text{wm}, k}^\top B_{\text{res}}^{-1} u_{\text{wm}, k} \le 4\alpha T_k$ at $\Delta_q = 0$) guarantees **both** $T_{k+1} \ge 0$ for all realized $\widehat{\Delta q}_k \in \mathbb{R}$ **and** strict continuous-time sampled-data physical passivity for composite storage $V_N = E_{\text{mech}}(N T_f) + \frac{K_{\text{in}}}{2}\sum_{m=1}^{d_f}\sum_{j=\max(0, N-m)}^{N-1}\|\Delta q_j\|_2^2 + T_N$.*
3. ***Metrological Contact-Velocity Barrier & Arbitrary-Nonlinear-Contact Series-Compliance Rescue:*** *Let $m_{\text{eff}} = (n^\top \Lambda(q)^{-1} n)^{-1} > 0$ be operational-space reflected inertia along the contact normal (including geared rotor inertia), $\tau_{\text{react}} = (d_f + 1)T_f$, $v_{\text{peak}, k} := \hat{v}_{\text{in}, k} + \varepsilon_{v,\text{metro}} + a_{\max}\tau_{\text{react}}$, $\phi_{\text{rem}, k} := [\,\hat{\phi}_{\text{low}, k} - (\hat{v}_{\text{in}, k} + \varepsilon_{v,\text{metro}})\tau_{\text{react}} - \frac{1}{2}a_{\max}\tau_{\text{react}}^2\,]_+$, and $F_{\text{brake}} \ge 0$ certified normal braking force net of inward gravity/drive bias during compression. Enforcing*
   $$m_{\text{eff}}\, v_{\text{peak}, k}^2 \le \frac{F_{\text{safe}}^2}{k_{\text{eff}}} + 2 F_{\text{brake}}\,\phi_{\text{rem}, k} \tag{17}$$
   *certifies $F_{\text{peak}} \le F_{\text{safe}}$ independently of $T_{\max} \ge W_{\text{task}}$. Moreover, even when environment contact is **arbitrarily nonlinear** (e.g., Hertzian $F \propto \delta^{3/2}$ with any strain energy $E_c \ge 0$) or infinitely stiff ($k_c \to \infty$) in the free-space observability nullspace (Theorem 3) with $\phi_{\text{rem}, k} = 0$, hardware series compliance satisfying*
   $$k_{\text{series}} \le \frac{F_{\text{safe}}^2}{m_{\text{eff}}\, v_{\text{peak}, k}^2} \tag{18}$$
   *certifies $F_{\text{peak}} \le F_{\text{safe}}$ unconditionally.*

*Machine-checked proof:* `deadlock_vs_shatter_impossibility`, `precommit_tank_square_completion`, and `quantized_precommit_tank_nonneg` in `LSTR005.lean`; ideal & quantized physical passivity, contact-velocity barrier, and arbitrary-nonlinear-contact series-compliance rescue in Z3 `QF_NRA` Queries 22–26.

Evaluating Equations (14) and (16) on a $W_{\text{task}} = 5.0\,\text{J}$ lift with $F_{\text{safe}} = 200\,\text{N}$, and on a quantized $1\,\text{kHz}$ tank ($\alpha = 0.8, B_{\text{res}} = 4.25\,\text{N}\cdot\text{s/m}, T_k = 0.50\,\text{J}, u = 40\,\text{N}$):

| Contact Regime ($W_{\text{task}} = 5.0\,\text{J}, F_{\text{safe}} = 200\,\text{N}$) | Peak Force $F_{\text{peak}}(5\,\text{J})$ | Safe Scalar Tank Cap $T_{\text{safe}}$ | Deadlock-vs-Shatter Conflict? |
| :--- | :---: | :---: | :---: |
| Rigid steel workpiece ($k_{\text{eff}} = 10^7\,\text{N/m}$) | **$10{,}000.0\,\text{N}$** ($50\times$) | $0.0020\,\text{J}$ | **Yes** |
| Stiff aluminum fixture ($k_{\text{eff}} = 10^6\,\text{N/m}$) | **$3{,}162.3\,\text{N}$** ($15.8\times$) | $0.0200\,\text{J}$ | **Yes** |
| Compliant polymer pad ($k_{\text{eff}} = 10^5\,\text{N/m}$) | **$1{,}000.0\,\text{N}$** ($5.0\times$) | $0.2000\,\text{J}$ | **Yes** |
| Series elastic actuator ($k_{\text{eff}} = 4\times 10^3\,\text{N/m}$) | **$200.0\,\text{N}$** ($1.0\times$) | $5.0000\,\text{J}$ | **No** *(boundary)* |

| Increment Quantization $\Delta_q$ ($T_f = 1\,\text{ms}, B_{\text{res}} = 4.25, \alpha = 0.8$) | Quadratic Term ($u = 40\,\text{N}$) | Linear Quantization Term $2|u|\Delta_q$ | Total Tank Reserve ($u = 40\,\text{N}$) | Max Certified Command $u_{\max}(T_k = 0.5\,\text{J})$ |
| :---: | :---: | :---: | :---: | :---: |
| $\Delta_q = 0.0\,\text{mm}$ *(ideal)* | $0.1176\,\text{J}$ | $0.0000\,\text{J}$ | $0.1176\,\text{J}$ | $82.46\,\text{N}$ |
| $\Delta_q = 0.1\,\text{mm}$ | $0.1176\,\text{J}$ | $0.0080\,\text{J}$ | $0.1256\,\text{J}$ | $81.11\,\text{N}$ |
| $\Delta_q = 0.5\,\text{mm}$ | $0.1176\,\text{J}$ | $0.0400\,\text{J}$ | $0.1576\,\text{J}$ | $75.94\,\text{N}$ |
| $\Delta_q = 1.0\,\text{mm}$ | $0.1176\,\text{J}$ | $0.0800\,\text{J}$ | $0.1976\,\text{J}$ | $69.98\,\text{N}$ |
| $\Delta_q = 2.0\,\text{mm}$ | $0.1176\,\text{J}$ | $0.1600\,\text{J}$ | $0.2776\,\text{J}$ | **$59.63\,\text{N}$** |

---

## 8. The 6-Regime Physical Parity Phase Diagram

Collecting Theorems 1–6 yields five atomic polynomial feasibility predicates over the hardware-and-controller specification tuple:

- **$C_1$ (Sampled-Delay & ZOH Passivity — Theorems 1 & 2):**
  $$\Big(\rho_f \le 1 \;\lor\; \bigl[\bar{u} \ge \rho_f^{d_f + 1}\bar{w} \;\land\; \bar{w}(\rho_f^{d_f+1}-1) \le (\rho_f-1)\Delta_{\text{tol}}\bigr]\Big) \;\land\; \Big(2 b_{\text{phys,min}} > K_{\text{in}} T_f(2 d_f + 1)\Big).$$
- **$C_2$ (Intrinsic Metrology & Blind-Touchdown Floor — Theorems 3 & 6):**
  $$\Big(\varepsilon_{\text{metro,min}} \le \Delta_{\text{tol}}\Big) \;\land\; \Big(m_{\text{eff}}\bigl(\varepsilon_{v,\text{metro}} + a_{\max}(d_f + 1)T_f\bigr)^2 \le \frac{F_{\text{safe}}^2}{k_{\text{eff}}}\Big).$$
- **$C_3$ (Persistent-Excitation Identifiability at Margin $k_\sigma$ — Theorem 3):**
  $$\lambda_{\text{obs}} > 0 \;\land\; k_\sigma^2\,\sigma_y^2\,\|Y_{\text{task}}\|_2^2 \le \lambda_{\text{obs}}\,\Delta_{\text{tol}}^2.$$
- **$C_4$ (Non-Smooth Contact Regularity & Braking-Barrier Safety — Theorems 4 & 6):**
  $$\Big(\kappa^2\mu^2 \le 4(1+\kappa) \;\lor\; t^2 - \kappa\mu t + (1+\kappa) > 0\Big) \;\land\; \Big(64 v_S^2 b_v^2 \ge 27 f_N^2(\mu_s - \mu_k)^2\Big) \;\land\; \Big(m_{\text{eff}} v_{\text{peak}, k}^2 \le \frac{F_{\text{safe}}^2}{k_{\text{eff}}} + 2 F_{\text{brake}}\phi_{\text{rem}, k}\Big).$$
- **$C_5$ (World-Model Rollout Contraction & Quantized Pre-Commit Tank Fidelity — Theorems 5 & 6):**
  $$\Big(\varepsilon_{\text{metro}} \le \Delta_{\text{tol}} \;\land\; \varepsilon_{\text{wm}} \le (1 - \gamma_w)\Delta_{\text{tol}}\Big) \;\land\; \Big(\frac{T_f u_{\text{wm}, k}^2}{4\alpha B_{\text{res}}} + 2|u_{\text{wm}, k}|\Delta_q \le T_k\Big).$$

These five predicates induce a provably **mutually exclusive and collectively exhaustive 6-regime partition** (`six_regime_partition_exact` in `LSTR005.lean`; positive non-vacuity of Regime VI certified by Z3 `QF_NRA` Query 27 on a $1\,\text{kHz}$ compliant actuator):

| Regime | Exact Predicate | Governing Physical Bottleneck | Does Scaling Offline World-Model Accuracy ($\varepsilon_{\text{wm}} \to 0$) Alone Fix It? | Required Physical / Architectural Remedy |
| :--- | :---: | :--- | :---: | :--- |
| **I. Sampled-Delay / Passivity-Collapsed** | $\neg C_1$ | Inference latency $d_f T_f$ exceeds unstable divergence horizon or ZOH stiffness pumps active energy. | **No** *(higher $d_f$ worsens $C_1$)* | Faster inner loop ($T_f, d_f \downarrow$), higher physical damping $b_{\text{phys,min}}$ or actuator authority $\bar{u}$. |
| **II. Metrology-Limited** | $C_1 \land \neg C_2$ | Sensor noise/quantization exceeds $\Delta_{\text{tol}}$ or blind reaction-window impact shatters contact even at $\hat{v}_{\text{in}} = 0$. | **No** *(higher $d_f$ worsens $C_2$)* | Lower sensor noise/quantization, lower reaction latency $\tau_{\text{react}}$, or physical series compliance $k_{\text{series}}$. |
| **III. Excitation-Nullspace-Limited** | $C_1 \land C_2 \land \neg C_3$ | Passive/free-space data leaves mass scale, contact stiffness, friction, or backlash in $\ker \mathcal{I}_N$. | **No** *(passive scale cannot invert singular $\mathcal{I}_N$)* | **Active** closed-loop persistent-excitation trajectories and guarded low-energy contact probing. |
| **IV. Non-Smooth Contact / Jamming-Limited** | $C_1 \land C_2 \land C_3 \land \neg C_4$ | Trajectory enters Painlevé wedging/chatter, Stribeck negative incremental damping, or unsafe impact velocity. | **No** *(higher $d_f$ shrinks $\phi_{\text{rem}}$)* | Re-orient contact geometry, add viscous damping, enforce kinetic-energy contact barrier. |
| **V. Rollout-Drift / Tank-Overdraft-Limited** | $C_1 \land C_2 \land C_3 \land C_4 \land \neg C_5$ | Physical hardware, metrology, excitation, and contact are viable, but $\varepsilon_{\text{wm}} > (1-\gamma_w)\Delta_{\text{tol}}$ or quantized tank gate fails. | **Yes — uniquely here** *(provided $d_f$ does not trip $\neg C_1, \neg C_2$)* | Lower $\varepsilon_{\text{wm}}$ at bounded latency, tighten inner contraction $\gamma_w$, enforce quantized pre-commit tank gate. |
| **VI. Certified Physical Parity Corridor** | $C_1 \land C_2 \land C_3 \land C_4 \land C_5$ | All five algebraic invariants hold simultaneously. | **Parity Certified** | Maintain online invariants via active probing + quantized pre-commit tank & contact-velocity barriers. |

*Exact coupling nuance:* For any fixed hardware and inner-loop architecture, predicates $C_1$–$C_4$ contain zero dependence on offline prediction error $\varepsilon_{\text{wm}}$. A better world model can indirectly trade across boundaries in two narrow ways that remain tightly bounded: (1) accurate feedforward may allow lowering inner stiffness $K_{\text{in}}$ (relaxing $C_1$), but lowering $K_{\text{in}}$ weakens inner-loop contraction $\gamma_w \to 1$ and tightens $C_5$'s budget $\varepsilon_{\text{wm}} \le (1-\gamma_w)\Delta_{\text{tol}}$; (2) planning an active probing policy can lift $\lambda_{\text{obs}}$ out of Regime III, but only via physical excitation subject to $C_2$ and $C_4$—never via passive dataset scaling alone; and (3) slowing approach speed $\hat{v}_{\text{in}, k}$ relaxes $C_4$ only down to the zero-commanded-velocity blind-touchdown floor inside $C_2$.

---

## 9. Explicit Scope Boundary (Outside Closed-Form Proof)

To keep a hard line between machine-checked theorems and physical reality, four physical domains remain explicitly outside `LST-R-005`'s closed-form guarantees:
1. **Infinite-Dimensional Continuum & Fluid-Structure PDEs:** Deformable elastodynamics, granular/soft-matter flows, cable/cloth buckling, and unsteady aerodynamics introduce modal truncation residuals and high-frequency spillover above Nyquist $\pi/T_f$.
2. **Non-Stationary Microscopic Tribology & Thermal Drift:** Flash heating, wear, surface oxidation, lubricant viscosity drift ($b_{\text{phys}}(T_{\text{temp}})$), and state-and-rate friction laws drift over operation and require conservative lower bounds ($b_{\text{phys,min}}$) plus recurrent online re-certification.
3. **Heavy-Tailed Structured Perception Failures:** Specular reflections, transparent surfaces, motion blur, and occlusions violate i.i.d. Gaussian noise ($\Sigma_y$) and certified depth bounds ($\hat{\phi}_{\text{low}, k}$); when perception fails outside its certified envelope, only passive mechanical series compliance $k_{\text{series}}$ (Equation 18) and hardware current/torque fuses provide physical fault containment.
4. **High-Dimensional Simultaneous 3D Multi-Contact Coupling:** Theorem 4(1) analyzes exact planar single-contact Painlevé bifurcation; verifying whether an $m$-point 3D frictional Delassus matrix is a $P$-matrix (unique LCP solution for all $b_{\text{free}} \in \mathbb{R}^m$) is co-NP-complete in general dimension $m$ and must be checked per contact configuration or regularized physically via contact compliance.

---

## References

1. Bode, H. W. (1945). *Network Analysis and Feedback Amplifier Design*. D. Van Nostrand Company, New York.
2. Freudenberg, J. S., & Looze, D. P. (1985). Right half plane poles and zeros and design tradeoffs in feedback systems. *IEEE Transactions on Automatic Control*, 30(6), 555–565.
3. Willems, J. C. (1972). Dissipative dynamical systems, Part I: General theory. *Archive for Rational Mechanics and Analysis*, 45(5), 321–351.
4. Colgate, J. E., & Schenkel, G. G. (1997). Passivity of a class of sampled-data systems: Application to haptic interfaces. *Journal of Robotic Systems*, 14(1), 37–47.
5. Abbott, J. J., & Okamura, A. M. (2005). Effects of position quantization and sampling rate on virtual-wall passivity. *IEEE Transactions on Robotics*, 21(5), 952–964.
6. Diolaiti, N., Niemeyer, G., Barbagli, F., & Salisbury, J. K. (2006). Stability of haptic rendering: Discretization, quantization, time delay, and Coulomb effects. *IEEE Transactions on Robotics*, 22(2), 256–268.
7. Stramigioli, S., Secchi, C., van der Schaft, A. J., & Fantuzzi, C. (2005). Sampled data systems passivity and discrete port-Hamiltonian systems. *IEEE Transactions on Robotics*, 21(4), 574–587.
8. Ferraguti, F., Secchi, C., & Fantuzzi, C. (2013). A tank-based approach to impedance control with variable stiffness. *Proceedings of the IEEE International Conference on Robotics and Automation (ICRA)*, 4948–4953.
9. Shahriari, E., Johannsmeier, L., Jensen, E. R., & Haddadin, S. (2020). Power flow regulation, adaptation, and learning for intrinsically robust virtual energy tanks. *IEEE Robotics and Automation Letters*, 5(1), 211–218.
10. Benzi, F., Ferraguti, F., & Secchi, C. (2023). Energy tank-based control framework for satisfying the ISO/TS 15066 constraint. *arXiv:2304.14059* (*IFAC-PapersOnLine*, 2023).
11. Le Cam, L. M. (1973). Convergence of estimates under dimensionality restrictions. *The Annals of Statistics*, 1(1), 38–53.
12. Atkeson, C. G., An, C. H., & Hollerbach, J. M. (1986). Estimation of inertial parameters of manipulator loads and links. *The International Journal of Robotics Research*, 5(3), 101–119.
13. Gautier, M., & Khalil, W. (1990). Direct calculation of minimum set of inertial parameters of serial robots. *IEEE Transactions on Robotics and Automation*, 6(3), 368–373.
14. Painlevé, P. (1895). Sur les lois du frottement de glissement. *Comptes Rendus Hebdomadaires des Séances de l'Académie des Sciences*, 121, 112–115.
15. Génot, F., & Brogliato, B. (1999). New results on Painlevé paradoxes. *European Journal of Mechanics – A/Solids*, 18(4), 653–677.
16. Stewart, D. E. (2000). Rigid-body dynamics with friction and impact. *SIAM Review*, 42(1), 3–39.
17. Nordmark, A. B., Dankowicz, H., & Champneys, A. R. (2011). Friction-induced reverse chatter in rigid-body mechanisms with impacts. *IMA Journal of Applied Mathematics*, 76(1), 85–119.
18. Brogliato, B. (2016). *Nonsmooth Mechanics: Models, Dynamics and Control* (3rd ed.). Springer International Publishing.
19. Sontag, E. D. (1989). Smooth stabilization implies coprime factorization. *IEEE Transactions on Automatic Control*, 34(4), 435–443.
20. Lohmiller, W., & Slotine, J.-J. E. (1998). On contraction analysis for non-linear systems. *Automatica*, 34(6), 683–696.
21. Khalil, H. K. (2002). *Nonlinear Systems* (3rd ed.). Prentice Hall, Upper Saddle River, NJ.

---

## Citation

```bibtex
@techreport{rosecraft2026_lstr005,
  title       = {The Physical Parity Boundary: Causal Delay, Metrological Nullspaces, and Sampled-Data Passivity Limits of World-Model Control},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-R-005},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487573},
  url         = {https://lastelle.ai/research/physical-parity-boundary/}
}
```
