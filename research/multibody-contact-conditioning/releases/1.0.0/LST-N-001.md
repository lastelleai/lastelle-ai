# LST-N-001: Hard-Contact Multibody Solver Conditioning Under Extreme Mass Ratios (10,000:1)

- **Document ID:** `LST-N-001`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487663`](https://doi.org/10.5281/zenodo.25487663)
- **Category:** Computational Physics & Numerical Solvers
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

## Abstract
Precision electro-mechanical assemblies routinely couple lightweight fasteners, retaining pins, shims, or flexure elements ($m \sim 10^{-4}\text{ kg}$) directly against heavy structural frames or rotors ($m \sim 10^{0}\text{ kg}$), producing translational mass ratios of $10^{4}:1$ and rotational inertia ratios exceeding $10^{6}:1$ alongside mixed metallic–polymer contact stiffnesses ($E \in [2, 210]\text{ GPa}$). Under these regimes, two common robotics simulation defaults break down: (1) explicit time integration collapses under stiff ODE spectral stability limits ($\Delta t_{\text{crit}} \sim 10^{-6}\text{ s}$), and (2) first-order splitting solvers (PGS/Jacobi) or soft-constraint convex approximations introduce unphysical interpenetration and clearance drift. This note analyzes the Delassus-operator conditioning mechanisms, contrasts Non-Smooth Contact (`NSC` + `ADMM` KKT saddle-point factorization [1]) against Smooth Contact (`SMC` + implicit `HHT-α` [3]) in `Project Chrono`, defines the boundary where soft-convex engines (`MuJoCo` [4]) lose precision on hard-contact clearance checks, and documents cross-platform linear-solver constraints following Intel oneAPI MKL's 2024 macOS discontinuation [5] and MIT Drake's `v1.27.0` Intel macOS binary-tarball/CI sunset [6].

## 1. The Conditioning Pathology in Coupled Precision Mechanisms
Consider a constrained multibody system with generalized coordinates $q$, generalized velocities $v$, block-diagonal mass-inertia matrix $M \in \mathbb{R}^{n_v \times n_v}$, bilateral/unilateral constraint Jacobian $J \in \mathbb{R}^{n_c \times n_v}$, and constraint impulse multipliers $\gamma \in \mathbb{R}^{n_c}$.

In standard velocity-level Cone Complementarity Problem (CCP) time-stepping [2], eliminating $\Delta v$ produces the symmetric positive-semidefinite **Delassus (Schur-complement) operator** in constraint space:
$$N = J M^{-1} J^T$$

### 1.1 Sources of Spectral Ill-Conditioning in $N$
Consider a synthetic analytical benchmark coupling a lightweight solid metallic pin ($m_1 = 0.2\text{ g} = 2 \times 10^{-4}\text{ kg}$, radius $r_1 = 5\text{ mm}$, solid-cylinder axial inertia $I_1 = \frac{1}{2} m_1 r_1^2 = 2.5 \times 10^{-9}\text{ kg}\cdot\text{m}^2$; note that an annular ring of radii $r_{\text{in}}, r_{\text{out}}$ instead has $I = \frac{1}{2}m_1(r_{\text{in}}^2 + r_{\text{out}}^2)$) against a heavy structural carriage or flywheel ($m_2 = 2.0\text{ kg}$, radius $r_2 = 100\text{ mm}$, $I_2 = \frac{1}{2} m_2 r_2^2 = 1.0 \times 10^{-2}\text{ kg}\cdot\text{m}^2$):
- **Translational mass ratio:** $m_2 / m_1 = 1.0 \times 10^4$
- **Rotational inertia ratio:** $I_2 / I_1 = 4.0 \times 10^6$

Comparing $m^{-1}$ ($\text{kg}^{-1}$) directly against $I^{-1}$ ($\text{kg}^{-1}\text{m}^{-2}$) would mix incompatible SI units: for a translational contact at radius $r_1$, the Jacobian lever arm scales rotational inverse inertia to $r_1^2 / I_1 = 2/m_1 = 1.0 \times 10^4\text{ kg}^{-1}$ (identical units to $m_1^{-1}$). In practice, extreme effective condition numbers $\kappa_{\text{eff}}(N) = \lambda_{\max}(N) / \lambda_{\min}^{+}(N)$ — evaluated on $\operatorname{range}(N)$ because redundant bilateral constraints in closed loops render $N$ positive semidefinite ($\lambda_{\min}(N) = 0$) — reaching **$10^8$ to $10^{11}$** arise from three distinct mechanisms: (1) unscaled mixing of translational ($\text{kg}^{-1}$) and pure rotational ($\text{kg}^{-1}\text{m}^{-2}$) constraint rows, (2) long lever-arm amplification $(L/r_1)^2 / m_1$ on small-radius bodies, and (3) true structural ill-conditioning when a light body is pinched between heavy constrained assemblies across closed kinematic loops, which persists even after diagonal equilibration.

Under $\kappa_{\text{eff}}(N) \ge 10^8$, first-order splitting methods (Projected Gauss-Seidel or Jacobi, converging at $1 - O(1/\kappa_{\text{eff}})$ — note that optimal SOR on consistently ordered SPD linear systems improves to $1 - O(1/\sqrt{\kappa})$, which still fails to converge rapidly at $\kappa \sim 10^{10}$ and loses optimality under unilateral cone projections) stall before bilateral joint drift or hard-contact residuals converge, manifesting as spongy joints, tooth pass-through, or spurious energy injection.

### 1.2 Explicit ODE Spectral Stability Collapse
If a stiff metallic contact (linearized contact stiffness $k_c = 10^8\text{ N/m}$) is integrated via an explicit central-difference or symplectic Euler scheme, the undamped **explicit ODE spectral stability limit** for a two-body contact with reduced mass $m_{\text{eff}} = m_1 m_2 / (m_1 + m_2) \approx m_1$ (further lowered by eccentric rotational compliance) is:
$$\Delta t_{\text{crit}} = \frac{2}{\omega_{\max}} = 2 \sqrt{\frac{m_{\text{eff}}}{k_c}}$$
(With contact damping ratio $\zeta > 0$, stability tightens further to $\Delta t_{\text{crit}} = \frac{2}{\omega_{\max}}(\sqrt{1 + \zeta^2} - \zeta)$.)
- For the $2.0\text{ kg}$ body against ground: $\Delta t_{\text{crit}} = 282.84\,\mu\text{s}$.
- For the $0.2\text{ g}$ light element against the $2.0\text{ kg}$ body ($m_{\text{eff}} = 1.9998 \times 10^{-4}\text{ kg}$): $\Delta t_{\text{crit}} = \mathbf{2.83\,\mu\text{s}}$ — a $100\times$ timestep collapse dictated entirely by the lightest rigid component.

## 2. Two Complementary Implicit Formulations (Project Chrono 9.1+)
Rather than forcing one formulation across both rigid clearance checks and elastic preload analysis, high-precision multibody workflows pair two complementary implicit architectures available under permissive `BSD-3-Clause` licensing in `Project Chrono`:

### 2.1 Non-Smooth Hard Contact: `ChSystemNSC` + `ChSolverADMM` + Sparse Direct KKT Factorization
For rigid precision mechanisms, rotary/linear guideways, and closed kinematic loops where exact geometric clearance governs function, Tasora et al. [1] formulate the Cone Complementarity Problem via the Alternating Direction Method of Multipliers (`ADMM`). Let $v_{\text{free}}$ denote unconstrained free velocity, $\rho > 0$ the ADMM penalty parameter, $z^{(k)}$ the auxiliary constraint-space velocity iterate, and $y^{(k)} = -\gamma^{(k)}$ the scaled dual multiplier. Each outer ADMM iteration splits into:
1. **Sparse direct KKT saddle-point solve:** Eliminating dual variables yields the regularized primal system:
   $$\left(M + \rho J^T J\right) v^{(k+1)} = M v_{\text{free}} + J^T \left(\rho z^{(k)} - y^{(k)}\right)$$
   Rather than forming $J^T J$ explicitly (which squares $\kappa(J)$ and destroys sparsity), `ChSolverADMM` factorizes the equivalent **KKT saddle-point system** using a sparse direct solver (`PardisoMKL` or `Eigen` sparse direct) alongside adaptive $\rho$ scaling. In IEEE 754 `float64` ($\varepsilon_{\text{mach}} \approx 2.22 \times 10^{-16}$), backward-stable direct factorization achieves $\sim 10^{-15}$ **backward** residual, holding forward velocity error to $O(\kappa \varepsilon_{\text{mach}})$ ($\sim 10^{-5}$ even at $\kappa \sim 10^{11}$) where first-order smoothers fail to converge.
2. **Exact $O(1)$ Coulomb–Lorentz cone projection:** Each contact impulse is projected analytically onto the second-order friction cone:
   $$\mathcal{K}_{\mu} = \left\{(\gamma_n, \gamma_{t_1}, \gamma_{t_2}) \in \mathbb{R}^3 \;:\; \sqrt{\gamma_{t_1}^2 + \gamma_{t_2}^2} \le \mu \gamma_n,\; \gamma_n \ge 0\right\}$$

*Formulation caveat:* Velocity-level Anitescu–Tasora CCP cone projection [2] introduces a small artificial normal dilation proportional to $\mu \|v_t\|$ during rapid sliding; verification of sliding contacts should check timestep sensitivity when $\mu$ and tangential speed are both high.

### 2.2 Elastic Preload & Flexible Elements: `ChSystemSMC` + `Chrono::FEA` + Implicit `HHT-α`
When physical compliance is itself the observable — mating steel ($E \approx 200\text{ GPa}$) against structural thermoplastics ($E \approx 2\text{–}4\text{ GPa}$, stiffness ratio $50\text{–}100\times$), Hertzian bearing preload, or Absolute Nodal Coordinate Formulation (ANCF) flexible cables — smooth contact (`SMC`) paired with the **Hilber–Hughes–Taylor (`HHT-α`)** implicit integrator [3] with $\alpha \in [-1/3, 0]$ (e.g., $\alpha = -0.2$) provides second-order accuracy, controllable numerical dissipation of high-frequency mesh modes, and unconditional stability for **linear** dynamics via Newton–Raphson iterations backed by sparse direct LU factorization. *Caveat:* Nonlinear Hertzian contact switching ($F \propto \delta^{3/2}$) still imposes a practical Newton-convergence timestep ceiling during abrupt impact transitions.

## 3. Why Soft-Convex Robotics Engines Fail Precision Clearance Verification
`MuJoCo` [4] is engineered for fast, differentiable robotics control and reinforcement learning, not micron-scale rigid mechanical clearance verification:
1. **Complementarity-free soft constraints (`solref` / `solimp`):** To maintain strict convexity and smooth analytical invertibility, contacts and joint limits behave as compliant spring-dampers with intentional micro-penetration — directly confounding deterministic verification of sub-millimeter mechanical clearances and binding checks.
2. **Convex-hull geometry & SDF grid limits:** Native mesh collision relies on `qhull` convex hulls. While MuJoCo 3.x introduced Signed Distance Field (`mjGEOM_SDF`) support for concave shapes, SDFs discretize sharp concave mechanical features (internal recesses, keyways, and mating pockets) onto a finite grid and still resolve contact through the soft-constraint solver.

*Boundary caveat:* Conversely, `ChSolverADMM` is **not** a drop-in replacement for MuJoCo in GPU-parallel reinforcement learning. Engine selection must match the physical invariant being verified.

## 4. Cross-Platform Linear-Solver & Toolchain Qualification Matrix
Numerical stability is coupled to build-target survival. Two upstream platform deprecations directly govern multi-OS engineering pipelines:
1. **Intel oneAPI MKL macOS Discontinuation (2024.0) [5]:** Starting with release `2024.0`, Intel officially ended macOS support across all oneAPI toolkits including `oneMKL` (`PARDISO`). `Chrono::PardisoMKL` remains the production Linux `x86_64` standard, but macOS development environments cannot rely on modern oneMKL.
2. **MIT Drake Intel macOS `x86_64` Tarball/CI Sunset [6]:** Following `v1.22.0` (end of macOS 12 support) and `v1.27.0` (March 18, 2024 — the final release with full `mac-x86_64` support), upstream MIT Drake discontinued `mac-x86_64` binary tarballs (`*.tgz`) and full CI testing while restricting Intel macOS strictly to stable Python wheel (`*.whl`) builds as primary support consolidated onto Ubuntu Linux and Apple Silicon (`mac-arm64`).

| Target Platform | Outer Solver (`NSC` / `SMC`) | Qualified Direct Linear Backend | License & Platform Status |
| :--- | :--- | :--- | :--- |
| **Linux `x86_64` (Production / CI)** | `ChSolverADMM` / `ChTimestepperHHT` | `Chrono::PardisoMKL` (Intel oneAPI MKL PARDISO) | `BSD-3-Clause` + `LicenseRef-Intel-ISSL` (royalty-free commercial redistribution); AVX2/AVX-512 multithreaded. |
| **macOS (`arm64` & `x86_64` Dev)** | `ChSolverADMM` / `ChTimestepperHHT` | `Eigen::SparseQR` / `SparseLU` (native Chrono, compiled with `-DEIGEN_MPL2_ONLY`), or a custom `ChDirectSolverLS` wrapper over `Apple Accelerate` Sparse | `MPL-2.0` (LGPL-free via macro guard) + Apple SDK; zero Intel MKL dependency. |

**Cross-OS regression discipline:** Because floating-point pivot ordering differs between `PardisoMKL` and `Eigen::SparseQR`, cross-platform pipelines must enforce tolerance-bounded physical invariant checks (contact force balance, energy drift, clearance margins) across OS backends while reserving bit-identical regression checks for a pinned Linux `x86_64` reference image.

## References
1. Tasora, A., Mangoni, D., Benatti, S., & Garziera, R. (2021). Solving variational inequalities and cone complementarity problems in nonsmooth dynamics using the alternating direction method of multipliers. *International Journal for Numerical Methods in Engineering*, 122(16), 4093–4113.
2. Anitescu, M., & Tasora, A. (2010). An iterative approach for cone complementarity problems for nonsmooth dynamics. *Computational Optimization and Applications*, 47(2), 207–235.
3. Hilber, H. M., Hughes, T. J. R., & Taylor, R. L. (1977). Improved numerical dissipation for time integration algorithms in structural dynamics. *Earthquake Engineering & Structural Dynamics*, 5(3), 283–292.
4. Todorov, E. (2014). Convex and analytically-invertible dynamics with contacts and constraints: Theory and implementation in MuJoCo. *IEEE International Conference on Robotics and Automation (ICRA)*, 6054–6061.
5. Intel Corporation (2024). *Intel oneAPI Math Kernel Library (oneMKL) 2024.0 Release Notes — Discontinuation of macOS Support*.
6. Tedrake, R., & the Drake Development Team (2024). *Drake Supported Platform Policy & Release Notes (`v1.22.0` / `v1.27.0`)*.

### Citation
```bibtex
@techreport{rosecraft2026_lstn001,
  title       = {Hard-Contact Multibody Solver Conditioning Under Extreme Mass Ratios (10,000:1)},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-N-001},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487663},
  url         = {https://lastelle.ai/research/multibody-contact-conditioning/}
}
```
