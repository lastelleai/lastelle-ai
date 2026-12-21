# LST-N-004: Octa-Vertex Gimballed-Rotor Wrench Allocation, Coaxial Momentum Bounds, and Singularity-Avoidant Kinematics on Cubic Omnidirectional Airframes

- **Document ID:** `LST-N-004`
- **Version:** `1.0.0`
- **DOI:** [`10.5281/zenodo.25487836`](https://doi.org/10.5281/zenodo.25487836)
- **Category:** Aerospace Control & Rotorcraft Aerodynamics
- **Classification:** Public Engineering Note (IP-Scrubbed · Scale-Invariant Analytical Model)
- **Published:** December 20, 2026
- **Author:** Damien Rosecraft (Lastelle AI)

---

## Abstract

Omnidirectional aerial platforms that position eight 2-DOF gimballed thrusters at the vertices of a cube ($\mathbf{r}_k = L(\pm 1, \pm 1, \pm 1)^T$) possess full octahedral ($O_h$) symmetry, extending fixed-tilt and tiltrotor omnidirectional multirotor architectures [1, 6, 7] to attitude-independent 6-DOF wrench generation across all six cardinal orientations. This note establishes exact, scale-invariant analytical bounds for this actuation class across four coupled domains: (1) cubic body-diagonal projection geometry, keep-out bounds, and fuselage clearance ($L_{\text{ext}}/R_o \ge \sqrt{3/2}$); (2) exact $6 \times 24$ control-effectiveness Gramians, a Tetrahedral Chirality Theorem ($s_k = \operatorname{sign}(x_k y_k z_k)$) guaranteeing simultaneous dipole cancellation and tri-axial coaxial contra-rotation, and closed-form single- and dual-rotor fault-tolerant allocation (contrasting isolated-disc vs. coaxial-coupled power bounds); (3) open-rotor versus shrouded/ducted-fan coaxial momentum theory [2, 3, 4, 5] (exposing both a classical torque-balance normalization trap and the $\sqrt{2}$ relative interference ceiling of fixed-exit shrouded coaxial pairs) alongside exact upper-only asymmetric cant optimization ($\sqrt{2/(1+\cos^3\delta_u)}$); and (4) 2-DOF spherical gimbal Jacobian conditioning, an exact $45^\circ$-diagonal singularity counterexample requiring nullspace avoidance, and complete gyroscopic plus steady/inertial axial servo torque coupling. All results are strictly parameterized by dimensionless geometry ($L, L_0, R, h, c_q, \sigma_d, I_r$) with explicit analytical boundaries.

---

## 1. Cubic Vertex Geometry, Pre-Trim Projection, and Fuselage Clearance

Consider a rigid body carrying $N = 8$ identical thruster modules at the vertices of a cube of half-edge length $L > 0$:
$$\mathbf{r}_k = L\left(s_{x,k},\; s_{y,k},\; s_{z,k}\right)^T, \qquad s_{x,k}, s_{y,k}, s_{z,k} \in \{-1, +1\}, \qquad \|\mathbf{r}_k\|_2 = \sqrt{3}\,L.$$
Each module is mounted on a 2-DOF serial spherical gimbal whose outer roll axis ($\alpha_k$) aligns with the outward cubic body diagonal $\hat{\mathbf{u}}_k = \mathbf{r}_k / \|\mathbf{r}_k\|_2 = \frac{1}{\sqrt{3}}(s_{x,k}, s_{y,k}, s_{z,k})^T$ and whose inner tilt axis ($\beta_k \in [0, \pi]$) pitches the thrust unit vector $\hat{\mathbf{t}}_k$ away from $+\hat{\mathbf{u}}_k$, subject to an inward structural/impingement keep-out half-cone $\gamma_{\text{ko}}$ around $-\hat{\mathbf{u}}_k$.

### 1.1 Cardinal Face-Normal Angles and Pre-Trim Thrust Projection
For every vertex $k$, the three adjacent cardinal face normals $\hat{\mathbf{n}}_i = s_{i,k}\hat{\mathbf{e}}_i$ and three opposite face normals $-\hat{\mathbf{n}}_i$ meet $\hat{\mathbf{u}}_k$ at exact complementary angles:
$$\theta_m = \arccos\!\left(\frac{1}{\sqrt{3}}\right) = \arctan(\sqrt{2}) \approx 54.7356^\circ, \qquad \pi - \theta_m = \arccos\!\left(-\frac{1}{\sqrt{3}}\right) \approx 125.2644^\circ,$$
with elevation angle $\phi_m = \frac{\pi}{2} - \theta_m = \arcsin(1/\sqrt{3}) \approx 35.2644^\circ$ above any horizontal face plane.

Evaluating hover along $+\hat{\mathbf{e}}_z$:
1. **Thrust aligned with body diagonal ($\hat{\mathbf{t}}_k = \pm \hat{\mathbf{u}}_k$):**
   The vertical thrust projection is $|\hat{\mathbf{u}}_k \cdot \hat{\mathbf{e}}_z| = 1/\sqrt{3} \approx 57.74\%$, which multiplies ideal hover induced power ($P_i \propto T^{3/2}$) by $(\sqrt{3})^{3/2} = 3^{3/4} \approx 2.2795$ ($+127.95\%$). Moreover, upper vertices thrusting along $+\hat{\mathbf{u}}_k$ direct their exhaust jet along $-\hat{\mathbf{u}}_k$ straight into the fuselage center, while lower vertices thrusting upward along $-\hat{\mathbf{u}}_k$ pull intake flow directly against the fuselage.
2. **Thrust tangent to the diagonal-normal plane ($\hat{\mathbf{t}}_k \perp \hat{\mathbf{u}}_k$, $\beta_k = 90^\circ$):**
   The unit vector in $\hat{\mathbf{u}}_k^\perp$ maximally aligned with $+\hat{\mathbf{e}}_z$ is:
   $$\hat{\mathbf{t}}_k^* = \frac{\hat{\mathbf{e}}_z - (\hat{\mathbf{e}}_z \cdot \hat{\mathbf{u}}_k)\hat{\mathbf{u}}_k}{\left\|\hat{\mathbf{e}}_z - (\hat{\mathbf{e}}_z \cdot \hat{\mathbf{u}}_k)\hat{\mathbf{u}}_k\right\|_2} = \frac{1}{\sqrt{6}}\left(-s_{x,k}s_{z,k},\; -s_{y,k}s_{z,k},\; 2\right)^T,$$
   yielding vertical projection $\hat{\mathbf{t}}_k^* \cdot \hat{\mathbf{e}}_z = \sqrt{2/3} \approx 81.65\%$ (induced power factor $(3/2)^{3/4} \approx 1.3554$ if unpitched).
3. **Full vertical trim ($\hat{\mathbf{t}}_k = +\hat{\mathbf{e}}_z$) and upper/lower keep-out asymmetry:**
   Reaching $100\%$ vertical lift requires pitching by $\Delta\beta = \arccos(\sqrt{2/3}) = 35.2644^\circ$ from $\beta = 90^\circ$, with opposite signs on the upper and lower planes:
   - **Upper four rotors ($s_{z,k} = +1$):** pitch toward $+\hat{\mathbf{u}}_k$ to $\beta_{\text{upper}} = 54.74^\circ$.
   - **Lower four rotors ($s_{z,k} = -1$):** pitch toward $-\hat{\mathbf{u}}_k$ to $\beta_{\text{lower}} = 125.26^\circ$.

   Consequently, purely vertical hover on all six cardinal faces imposes a hard upper bound on the inward chassis keep-out half-cone:
   $$\gamma_{\text{ko}} < \theta_m = \arccos\!\left(\frac{1}{\sqrt{3}}\right) \approx 54.74^\circ.$$
   Preserving $15^\circ\text{–}25^\circ$ of control tilt authority around hover tightens this bound to $\gamma_{\text{ko}} \lesssim 30^\circ\text{–}40^\circ$.

### 1.2 Bounding-Cube Fuselage Clearance
Suppose the airframe body is bounded by the cube $[-L_0, L_0]^3$ and each rotor center of outer radius $R_o$ and axial shroud height $h_s$ sits at radial extension $L_{\text{ext}} = \sqrt{3}(L - L_0) \ge 0$ beyond the bounding cube vertex $(L_0, L_0, L_0)^T$. In vertical hover ($\hat{\mathbf{t}}_k = +\hat{\mathbf{e}}_z$), the horizontal distance from the rotor center $(L, L)$ to the nearest vertical fuselage edge $(L_0, L_0)$ is:
$$d_{\text{edge}} = \sqrt{2}(L - L_0) = \sqrt{\frac{2}{3}}\,L_{\text{ext}}.$$
Zero geometric overlap between the vertical hover downwash cylinder of radius $R_o$ and the bounding cube requires:
$$\frac{L_{\text{ext}}}{R_o} \ge \sqrt{\frac{3}{2}} \approx 1.2247.$$
At $L_{\text{ext}} = 0$ (rotor centered on the bounding vertex), the fuselage quadrant $x \le L_0, y \le L_0$ directly obstructs **$25.00\%$** of the disc area (dropping to $9.53\%$ at $L_{\text{ext}}/R_o = 0.50$, $1.01\%$ at $1.00$, and $0\%$ at $\sqrt{3/2}$). Independently, mechanical collision-free spherical rotation of a cylindrical shroud of radius $R_o$ and height $h_s$ across arbitrary gimbal orientations $(\alpha, \beta)$ requires $L_{\text{ext}} > \sqrt{R_o^2 + (h_s/2)^2}$, which becomes the stricter condition whenever $h_s > \sqrt{2}\,R_o$. Because turbulent exhaust jets spread at half-angles $\theta_j \approx 8^\circ\text{–}10^\circ$ and jets passing within $\lesssim 0.2\text{–}0.4\,R_o$ of a vertical wall undergo Coandă attachment (inducing download drag and lateral suction moments), practical low-impingement standoffs require $L_{\text{ext}}/R_o \gtrsim 1.5\text{–}1.8$ or deliberate outward wake deflection (Section 3.3).

---

## 2. 6-DOF Wrench Allocation, Tetrahedral Chirality, and Fault Tolerance

### 2.1 Control-Effectiveness Gramian and Unconstrained vs. Constrained Isotropy
Extending fixed-thrust polyhedral omnidirectional wrench allocation [1, 7] and tiltrotor platforms [6], let each thruster apply 3D force $\mathbf{f}_k = T_k \hat{\mathbf{t}}_k \in \mathbb{R}^3$ and aerodynamic reaction torque $\boldsymbol{\tau}_{q,k} = -s_k c_q \mathbf{f}_k$, where $s_k \in \{+1,-1\}$ is spin chirality and $c_q = k_q/k_f$ [m] is the lumped torque-to-thrust ratio ($c_q \to 0$ when optional swirl-recovery stators are matched to the operating point). The wrench map $\mathbf{w} = (\mathbf{F}^T, \boldsymbol{\tau}^T)^T = B_q \mathbf{f}$ has effectiveness matrix:
$$B_q = \begin{bmatrix} I_3 & \cdots & I_3 \\ [\mathbf{r}_1]_\times - s_1 c_q I_3 & \cdots & [\mathbf{r}_8]_\times - s_8 c_q I_3 \end{bmatrix} \in \mathbb{R}^{6 \times 24}.$$
Evaluating $G_{8,q} = B_q B_q^T$ blockwise:
- **Force block:** $\sum_{k=1}^8 I_3 = 8 I_3$.
- **Force-torque coupling block:** $G_{12} = -\left[\sum_{k=1}^8 \mathbf{r}_k\right]_\times - c_q\left(\sum_{k=1}^8 s_k\right) I_3 = 0_{3\times 3} \iff \sum_{k=1}^8 s_k = 0$.
- **Torque block:** Because $[\mathbf{r}_k]_\times + [\mathbf{r}_k]_\times^T = 0$ identically, every linear $s_k c_q [\mathbf{r}_k]_\times$ cross-term cancels regardless of spin pattern, while $\sum \|\mathbf{r}_k\|^2 I_3 = 24L^2 I_3$, $\sum \mathbf{r}_k \mathbf{r}_k^T = 8L^2 I_3$, and $\sum s_k^2 = 8$:
  $$G_{8,q} = \begin{bmatrix} 8 I_3 & 0_{3\times 3} \\ 0_{3\times 3} & \left(16 L^2 + 8 c_q^2\right) I_3 \end{bmatrix}.$$

Thus, for any balanced spin assignment ($\sum s_k = 0$), the $L_2$-minimum-norm allocation decouples forces and torques completely, with exact singular values $\sigma_F = 2\sqrt{2}$ (multiplicity 3) and $\sigma_\tau = 2\sqrt{4L^2 + 2c_q^2}$ (multiplicity 3; $4L$ at $c_q = 0$) and directional isotropy condition numbers $\kappa_F = \kappa_\tau = 1$. Comparing force and torque singular values requires explicit length scaling ($\sigma_\tau/(\sigma_F L) = \sqrt{2}$ at $c_q = 0$, or $\sigma_\tau/(\sigma_F r) = \sqrt{2/3}$ normalized by vertex radius $r = \sqrt{3}L$).

**Unconstrained vs. physically constrained wrench sets:** Isotropy of $G_{8,q}$ holds for unconstrained $\mathbf{f}_k \in \mathbb{R}^3$. Each physical thruster is restricted to a truncated spherical cone:
$$\mathcal{F}_k = \left\{ T_k \hat{\mathbf{t}}_k : T_{\min} \le T_k \le T_{\max},\; \hat{\mathbf{t}}_k \cdot (-\hat{\mathbf{u}}_k) \le \cos\gamma_{\text{ko}} \right\},$$
further bounded instantaneously by finite gimbal slew rates $(\dot{\alpha}_{\max}, \dot{\beta}_{\max})$. The resulting achievable wrench envelope $\mathcal{W} = \bigoplus_{k=1}^8 B_{q,k} \mathcal{F}_k$ is **anisotropic**—for example, thrust capability along a body diagonal $+\hat{\mathbf{u}}_k$ is reduced relative to a cardinal face normal because the antipodal rotor faces its keep-out cone $-\hat{\mathbf{u}}_k$.

### 2.2 Tetrahedral Chirality Theorem
Assign spin directions by partitioning the cube vertices into two dual inscribed regular tetrahedra:
$$s_k = \operatorname{sign}(x_k y_k z_k) = s_{x,k} s_{y,k} s_{z,k} \in \{+1, -1\}.$$
This unique (up to global sign) assignment simultaneously satisfies four exact invariants:
1. **Zero net chirality:** $\sum_{k=1}^8 s_k = 0$.
2. **Zero first-order dipole moment:**
   $$\left(\sum_{k=1}^8 s_k \mathbf{r}_k\right)_x = L \sum_{k=1}^8 s_{x,k}^2 s_{y,k} s_{z,k} = L \sum_{k=1}^8 s_{y,k} s_{z,k} = 0,$$
   and identically for $y, z$, so $\sum_{k=1}^8 s_k \mathbf{r}_k = \mathbf{0}$. Generating pure roll or pitch moments via linear differential vertical thrust $\Delta T_k = \mathbf{a} \cdot \mathbf{r}_k$ therefore induces **zero parasitic yaw reaction torque** ($\tau_{q,z} = -c_q \mathbf{a} \cdot \sum s_k \mathbf{r}_k = 0$) on all six cardinal faces.
3. **Tri-axial coaxial contra-rotation:** Negating any single coordinate sign ($s_x, s_y$, or $s_z$) flips $s_k \mapsto -s_k$, automatically guaranteeing contra-rotating upper/lower coaxial pairs along all three cardinal axes ($\pm x, \pm y, \pm z$).
4. **Face-wise quadrotor balance:** Fixing any coordinate $s_i = \pm 1$ reduces $s_k = \pm s_j s_l$ on that face to an alternating quadrotor X-pattern ($\sum_{\text{face}} s_k = 0$, $\sum_{\text{face}} s_k \mathbf{r}_{\perp,k} = \mathbf{0}$). Unequal upper-to-lower coaxial thrust sharing ($T_u \ne T_l$) therefore produces zero net yaw torque, and any four-rotor single-face subset is inherently torque-balanced.

*Caveats:* Steady-state reaction-torque cancellation assumes parallel spin axes and constant RPM; transient rotor angular acceleration injects axial reaction torque $-s_k I_r \dot{\omega}_k \hat{\mathbf{t}}_k$ that stationary swirl-recovery vanes cannot absorb.

### 2.3 Single-Rotor ($N=7$) and Dual-Rotor ($N=6$) Fault Tolerance

#### Single-Rotor Loss ($N=7$)
Evaluating the nominal effectiveness matrix at $c_q = 0$, removing any single vertex $\mathbf{r}_m$ leaves $G_7 = G_8 - B_{\{m\}} B_{\{m\}}^T$:
$$G_7 = \begin{bmatrix} 7 I_3 & [\mathbf{r}_m]_\times \\ -[\mathbf{r}_m]_\times & 13 L^2 I_3 + \mathbf{r}_m \mathbf{r}_m^T \end{bmatrix}.$$
*(For $c_q > 0$, removing vertex $m$ adds $+s_m c_q I_3$ to the off-diagonal block $G_{12}$ and $+7 c_q^2 I_3$ to $G_{22}$, perturbing the spectrum by $O(c_q/L)$ while preserving full rank $6$.)* Decomposing $\mathbb{R}^3 = \operatorname{span}\{\hat{\mathbf{u}}_m\} \oplus \hat{\mathbf{u}}_m^\perp$ at $c_q = 0$ yields one invariant pair $(\lambda = 7, 16L^2)$ along $\hat{\mathbf{u}}_m$ and two identical $2\times 2$ blocks $\begin{bmatrix} 7 & -\sqrt{3}L \\ -\sqrt{3}L & 13L^2 \end{bmatrix}$ ($\det = 88L^2$) on $\hat{\mathbf{u}}_m^\perp$. In $L$-normalized coordinates ($\tilde{\mathbf{w}} = (\mathbf{F}^T, \boldsymbol{\tau}^T/L)^T$):
- **Exact rank:** $\operatorname{rank}(B_7) = 6$, $\det(G_7) = 7 \cdot 16 \cdot 88^2\, L^6 = 867{,}328\,L^6 > 0$.
- **Exact eigenvalues of $\tilde{G}_7$:** $\{16,\; 10 + 2\sqrt{3},\; 10 + 2\sqrt{3},\; 7,\; 10 - 2\sqrt{3},\; 10 - 2\sqrt{3}\}$.
- **Exact singular values of $\tilde{B}_7$:** $\{4.000,\; 3.669,\; 3.669,\; 2.646,\; 2.557,\; 2.557\}$ (normalized by $r = \sqrt{3}L$: $\{2.708, 2.708, 2.646, 2.309, 2.000, 2.000\}$).

**Positive-thrust static hover redistribution ($\hat{\mathbf{t}}_k = +\hat{\mathbf{e}}_z$, $T_k \ge 0$):**  
Without loss of generality, let $(+L,+L,+L)$ fail. Let $C_{++} = T_{++-}$ and let $C_{--}, C_{+-}, C_{-+}$ denote the summed vertical thrusts in the three intact columns. Static equilibrium ($F_z = W, \tau_x = \tau_y = 0$) forms a 1-parameter family parameterized by $t = C_{++} \in [0, W/2]$:
$$C_{++} = C_{--} = t, \qquad C_{+-} = C_{-+} = \frac{W}{2} - t.$$

1. **Isolated-disc induced power baseline ($c_q = 0$, ignoring coaxial wake interference):** Equal splitting inside each intact column yields $J(t) = (1 + 2^{-1/2})t^{3/2} + \sqrt{2}(W/2 - t)^{3/2}$. Setting $dJ/dt = 0$ gives the exact closed-form optimum:
   $$t^* = \frac{2}{7 + 2\sqrt{2}}\,W = \frac{2(7 - 2\sqrt{2})}{41}\,W \approx 0.20349\,W \implies \frac{T_{\max}}{W/8} = \frac{16}{7 + 2\sqrt{2}} \approx \mathbf{1.6279\times},$$
   with adjacent-column rotors at $1.1860\times (W/8)$, opposite-column rotors at $0.8140\times (W/8)$, and $+8.91\%$ total induced power over healthy hover.
2. **Coaxial-coupled induced power optimum (accounting for Section 3 wake unshadowing):** Losing one rotor in column $(+,+)$ **eliminates coaxial wake interference** on the sole survivor $T_{++-}$ while the three intact columns still pay coaxial penalty $\kappa_{\text{int}}$ (Section 3). Minimizing $P_7(t) \propto \left(1 + \frac{\kappa_{\text{int}}}{\sqrt{2}}\right)t^{3/2} + \sqrt{2}\,\kappa_{\text{int}}\left(\frac{W}{2} - t\right)^{3/2}$ shifts optimal load upward onto the unshadowed survivor and sharply shrinks the hover power penalty:
   - **Open coaxial ($\kappa_{\text{int}} = 1.2808$):** $t^* = 0.2373\,W$ (peak load $1.899\times T_0$), $P_7 / P_8 = \mathbf{1.0251}$ ($+2.51\%$).
   - **Ideal shrouded coaxial ($\kappa_{\text{int}} = \sqrt{2}$):** $t^* = 0.2500\,W$ (peak load $2.000\times T_0$), $P_7 / P_8 = \mathbf{1.0000}$ ($0.00\%$ ideal induced-power penalty, because an unshadowed single duct has the same exit area $A_e$ as a coaxial pair).

| $N=7$ Vertical Hover Allocation Strategy | $t / W$ | Peak Load Factor $T_{\max}/(W/8)$ | Induced Power $P_7 / P_8$ |
| :--- | :---: | :---: | :---: |
| **Isolated-disc min induced power ($c_q = 0$, exact)** | $\frac{2}{7+2\sqrt{2}} \approx 0.2035$ | **$1.6279\times$** | $1.0891$ ($+8.91\%$ isolated) |
| Minimum $L_2$-norm ($\min \sum T_k^2$, $c_q = 0$) | $1/5 = 0.2000$ | $1.6000\times$ | $1.0891$ ($+8.91\%$ isolated) |
| **Minimax peak-thrust ($\min \max_k T_k$, $c_q = 0$)** | $1/6 \approx 0.1667$ | **$4/3 \approx 1.3333\times$** | $1.0983$ ($+9.83\%$ isolated) |
| Naive equal-column ($C_{ij} = W/4$) | $1/4 = 0.2500$ | $2.0000\times$ | $1.1036$ ($+10.36\%$ isolated) |
| Pure-vertical yaw-trimmed ($c_q > 0$, $\tau_z = 0$) | $0.1895$ | $1.5160\times$ | $1.1078$ ($+10.78\%$ isolated) |
| **Coaxial-coupled min power (open $\kappa_{\text{int}} = 1.281$)** | $0.2373$ | $1.899\times$ | **$1.0251$ ($+2.51\%$ coaxial)** |
| **Coaxial-coupled min power (shrouded $\kappa_{\text{int}} = \sqrt{2}$)** | $0.2500$ | $2.000\times$ | **$1.0000$ ($+0.00\%$ coaxial)** |

With $c_q > 0$, purely vertical yaw equilibrium ($\sum_{k=2}^8 s_k T_k = 0$) remains strictly feasible for all $t \in [0, W/2]$ via upper/lower thrust biasing inside the three intact contra-rotating columns (or at lower power cost via small tangential gimbal cant).

#### Dual-Rotor Loss ($N=6$) and Column-Loss Controllability
At $c_q = 0$, all three vertex-pair failure symmetry classes preserve full unconstrained rank $6$:

| Two-Rotor Failure Class | $\operatorname{rank}(B_6)$ | $\det(G_6)/L^6$ | Singular Values of $\tilde{B}_6$ ($L=1$) |
| :--- | :---: | :---: | :--- |
| **Same vertical column (edge-adjacent, $d=2L$)** | **6** | $279{,}552$ | $\{3.742,\; 3.623,\; 3.386,\; 2.449,\; 2.208,\; 2.130\}$ |
| Face-diagonal pair ($d=2\sqrt{2}L$) | **6** | $322{,}560$ | $\{3.804,\; 3.464,\; 3.291,\; 2.449,\; 2.351,\; 2.274\}$ |
| Antipodal pair ($d=2\sqrt{3}L$) | **6** | $345{,}600$ | $\{4.000,\; 3.162,\; 3.162,\; 2.449,\; 2.449,\; 2.449\}$ |

For worst-case loss of both rotors in column $(+,+)$ ($C_{++} = 0$), actuation topology determines survivability:
1. **Purely vertical unidirectional thrust ($T_k \ge 0$ along $+\hat{\mathbf{e}}_z$):** Setting $t = 0$ forces $C_{--} = 0$ and $C_{+-} = C_{-+} = W/2$ ($2.0\times T_0$ on four rotors, zero on the two intact $(-,-)$ rotors). Hover lies on the boundary of the feasible wrench cone and **loses bidirectional torque authority** about the $(+,-)$–$(-,+)$ diagonal—it is **not locally 6-DOF controllable**.
2. **2-DOF gimballed actuation ($T_k > 0$) on the 3D cube:** Unlike a planar coaxial octocopter ($z_k = 0$), the $2L$ vertical separation enables opposing horizontal thrust components $\pm \Delta f\,\frac{1}{\sqrt{2}}(1,1,0)^T$ on the upper and lower survivors of columns $(+,-)$ and $(-,+)$, generating zero net horizontal force and a pure bidirectional torque couple $\pm 4L\Delta f$ along the missing diagonal axis $\frac{1}{\sqrt{2}}(-1,1,0)^T$. Hover $(0,0,W,0,0,0)^T$ returns strictly to the **interior** of the positive-thrust wrench set (allowing positive bias $C_{--} > 0$, with $\pm 0.20\,WL$ bidirectional diagonal torque shifting $\beta_k$ by $< 2.6^\circ$). *Caveat:* Torque bandwidth on this recovered axis is governed by gimbal servo slew dynamics rather than fast ESC RPM modulation.

---

## 3. Coaxial Wake Interference (Open vs. Shrouded) and Asymmetric Cant

In cardinal hover, four upper rotors operate directly above four lower rotors at vertical separation $h = 2L$. Define the system-level coaxial induced-power interference factor relative to two isolated identical rotors of disc area $A = \pi R^2$ sharing total thrust $T = T_u + T_l$ equally:
$$\kappa_{\text{int}}^{\text{eq}} \equiv \frac{P_u + P_l}{P_{\text{iso,eq}}}, \qquad P_{\text{iso,eq}} = 2\,\frac{(T/2)^{3/2}}{\sqrt{2\rho A}} = \frac{T^{3/2}}{2\sqrt{\rho A}} \quad (\text{open rotors}).$$

### 3.1 Open-Rotor Momentum Theory ($A_c = A/2$, $h \gtrsim R$)
For an isolated upper open rotor [2, 4], $v_u = \sqrt{T_u/(2\rho A)}$, far-wake velocity $w_u = 2v_u$, mass flow $\dot{m}_u = \rho A v_u$, and contracted wake area $A_c = A/2$. Let $r = T_l / T_u$.
1. **Coplanar / zero-separation single-disc limit ($h/R \to 0$):** $\kappa_{\text{int,coplanar}} = \sqrt{2} \approx \mathbf{1.4142}$.
2. **Leishman Ch. 2.13 Single-CV model (uniform lower-disc velocity $v_l$, uniform far-wake velocity $w_l$) [2]:**
   Momentum ($T_l = \rho A v_l w_l - T_u \implies v_l w_l = T/(\rho A)$) and energy ($T_l v_l = \frac{1}{2}\rho A v_l w_l^2 - \frac{1}{2}\dot{m}_u w_u^2$) yield:
   $$T_l v_l^2 + (T_u v_u) v_l - \frac{T^2}{2\rho A} = 0.$$
   - **Equal thrust ($r = 1$):** $v_l / v_u = \frac{-1+\sqrt{17}}{2} \approx 1.5616$, giving $\kappa_{\text{int}}^{\text{eq}} = \frac{1+\sqrt{17}}{4} \approx \mathbf{1.2808}$.
   - **Torque-balanced ($P_u = P_l \implies v_l = v_u/r$):** Substituting yields the exact cubic:
     $$r(1 + r)^2 = 2 \implies r \approx 0.69562 \quad \left(\frac{T_u}{T} \approx 58.98\%,\;\; \frac{T_l}{T} \approx 41.02\%\right).$$
     *Normalization subtlety:* Normalizing against two isolated rotors at the *same unequal thrust split* $P_{\text{iso}}(T_u, T_l)$ (Leishman's textbook convention [2]) yields $\kappa_{\text{int}}^{\text{split}} = \frac{2}{1 + r^{3/2}} \approx \mathbf{1.2657}$; normalizing against optimal equal-thrust isolated rotors $P_{\text{iso,eq}}$ gives $\kappa_{\text{int}}^{\text{eq}} = \frac{2\sqrt{2}}{(1+r)^{3/2}} \approx \mathbf{1.2810}$. In absolute hover power, torque balance is not lower than equal thrust (the Single-CV minimum occurs at $r^* \approx 0.843$, $\kappa_{\text{int}}^{\text{eq}} = 1.2800$).
3. **Exact mass-conserving uniform lower-disc loading ($dT_l/dA = T_l/A$):**
   Enforcing fixed upper mass flow $\dot{m}_u = \rho A v_u$ across contracted inner area $A_1 = \frac{2 v_u}{w_u + w_1} A$ with $\dot{m}_u(w_1 - w_u) = (A_1/A)T_l$ gives $w_1 = \sqrt{2T/(\rho A)}$, while outer annulus $A_2 = A - A_1$ draws ambient air. At $T_u = T_l$, $A_1/A = \sqrt{2}-1 \approx 0.4142$ and:
   $$\kappa_{\text{int}}^{\text{eq}} = 2 - \frac{1}{\sqrt{2}} \approx \mathbf{1.2929}.$$
4. **Inviscid mass-conserving two-streamtube uniform exit velocity ($w_1 = w_2 = w$) [4]:**
   Eliminating implicit constant-pressure stream mixing gives the inviscid lower bound $\kappa_{\text{int}}^{\text{eq}} \approx \mathbf{1.2056}$ ($T_u = T_l$) and $\mathbf{1.1865}$ (torque-balanced, $56.04\%/43.96\%$), closely bracketing experimental open coaxial measurements ($\sim 1.16\text{–}1.22$ [3]).

### 3.2 Shrouded / Ducted-Fan Coaxial Contraction Limit ($\sigma_d = A_e/A$)
For an ideal isolated shrouded fan of disc area $A$ and shroud exit area $A_e = \sigma_d A$ ($\sigma_d = 1/2$ recovers an open rotor; $\sigma_d = 1$ is a straight cylindrical shroud; $\sigma_d > 1$ is a diffuser) [5]:
$$w_u = \sqrt{\frac{T_u}{\rho \sigma_d A}}, \qquad P_{u,\text{iso}} = \frac{T_u^{3/2}}{2\sqrt{\rho \sigma_d A}}, \qquad \frac{T_{\text{shroud}}}{T_u} = 1 - \frac{1}{2\sigma_d}.$$
When an identical lower shrouded fan captures $100\%$ of the upper jet plus entrained ambient air and exhausts uniformly through its own fixed physical exit area $A_e = \sigma_d A$, global momentum ($T_l = \rho \sigma_d A w_l^2 - T_u$) and energy ($P_l = \frac{1}{2}\rho \sigma_d A w_l^3 - P_u$) yield:
$$w_l = \sqrt{\frac{T}{\rho \sigma_d A}}, \qquad P_{\text{total}} = P_u + P_l = \frac{T^{3/2}}{2\sqrt{\rho \sigma_d A}}.$$

Three aerodynamic consequences follow immediately:
1. **Relative interference worsens to the $\sqrt{2}$ coplanar ceiling:** Because the lower shroud caps final wake area at $A_e = \sigma_d A$ (preventing open-rotor wake-area expansion), relative interference against two isolated identical shrouded fans becomes:
   $$\kappa_{\text{int,shrouded}} = \frac{P_{\text{total}}}{2\,P_{\text{iso,duct}}(T/2)} = \sqrt{2} \approx \mathbf{1.4142} \qquad (\text{independent of } \sigma_d \text{ and } T_u/T_l).$$
2. **Severe upper/lower load asymmetry:** Equal thrust ($T_u = T_l$) requires $P_l / P_u = 2\sqrt{2} - 1 \approx 1.828\times$ ($64.64\%$ of total power on the lower fan). Torque balance ($P_u = P_l$) shifts the thrust split to:
   $$\frac{T_u}{T} = 2^{-2/3} \approx \mathbf{63.00\%}, \qquad \frac{T_l}{T} = 1 - 2^{-2/3} \approx \mathbf{37.00\%}.$$
3. **Lower-shroud lip-suction collapse and real-world caveats:** An isolated straight shroud ($\sigma_d = 1$) generates $50\%$ of its ideal thrust via low-pressure lip suction as quiescent air turns around the inlet bellmouth [5]; immersion in an axial upper jet suppresses radial lip acceleration, forcing the lower blades to carry a higher share of $T_l$. Although ideal straight-shrouded coaxial power equals $1.000\times$ two isolated *open* rotors (because the shroud doubles single-unit far-wake area from $A/2$ to $A$), real small-scale ducts incur shroud skin friction, lip separation, tip-gap losses, and turbulent jet expansion ($\theta_j \approx 8^\circ\text{–}10^\circ$) that cause partial jet spillage and viscous mixing losses at large $h/R$.

### 3.3 Asymmetric Staggered Cant Trade-Off
To deflect the upper wake away from both the fuselage and the lower rotor, the upper rotor's **exhaust jet must tilt outward**—meaning its **thrust vector tilts inward** toward the vertical symmetry axis by angle $\delta_u$ (tilting thrust outward directs exhaust inward into the hull).

Critically, **only the four upper rotors need to cant** while the four lower rotors remain purely vertical ($\delta_l = 0$). By four-fold symmetry on the upper plane, $\sum_{\text{upper}} \hat{\mathbf{e}}_{\rho,k} = \mathbf{0}$, $\sum_{\text{upper}} \mathbf{r}_k \times \hat{\mathbf{e}}_{\rho,k} = \mathbf{0}$, and $\sum_{\text{upper}} s_k \hat{\mathbf{e}}_{\rho,k} = \mathbf{0}$, preserving exact 6-DOF force, torque, and reaction-torque trim while improving upper gimbal conditioning toward $\beta_u = 54.74^\circ + \delta_u \to 90^\circ$.

Once the upper jet clears the lower rotor completely ($\delta_u \ge \delta_{\text{clear}}$), the wake-clear induced-power ratio depends on the vertical thrust split $x = T_{z,u}/T$:
- **Equal vertical thrust ($T_{z,u} = T_{z,l} = T/2$):** $\frac{P_{\text{eq}}(\delta_u)}{P_{\text{iso,eq}}} = \frac{1}{2}\cos^{-3/2}(\delta_u) + \frac{1}{2}$ (versus $\cos^{-3/2}(\delta)$ if all 8 rotors cant).
- **Optimal vertical thrust split (minimizing $P(x) \propto (x/\cos\delta_u)^{3/2} + (1 - x)^{3/2}$):** Shifting vertical load onto the uncanted lower rotors at $x^* = \frac{\cos^3\delta_u}{1 + \cos^3\delta_u}$ achieves the strictly tighter exact optimum:
  $$\frac{P_{\text{opt}}(\delta_u)}{P_{\text{iso,eq}}} = \sqrt{\frac{2}{1 + \cos^3\delta_u}}.$$

Full geometric wake clearance at vertical separation $h = 2L$ requires $\delta_{\text{clear}} = \arctan\!\left(\frac{R + R_j(h)}{h}\right)$, where $R_j(h) = R_e + h\tan\theta_j$:

| Reference Coaxial Penalty $\kappa_0$ | Break-Even $\delta$ (All 8 Canted) | Break-Even $\delta_u$ (Upper 4, Equal Split) | Break-Even $\delta_u$ (Upper 4, Optimal Split) | Min $h/R$ for Zero Overlap ($R_j = R$, $\theta_j = 0$, Optimal Split) |
| :--- | :---: | :---: | :---: | :---: |
| Open coaxial (empirical, $1.200$) | $27.7^\circ$ | $37.0^\circ$ | **$43.1^\circ$** | $2.14$ |
| Open coaxial (Leishman EQ, $1.281$) | $32.0^\circ$ | $42.0^\circ$ | **$52.9^\circ$** | $1.51$ |
| Shrouded coaxial (ideal, $1.414$) | $37.5^\circ$ | $48.0^\circ$ | **$90.0^\circ$** *(lower-only limit)* | — *(any $\delta_u < 90^\circ$ beats $\sqrt{2}$ once wake-clear)* |

*Practical structural & jet-spread caveat:* Under realistic turbulent jet spreading ($\theta_j = 8^\circ$) on a straight shroud ($R_e = R$) at $h/R = 4.0$, full geometric clearance requires $\delta_{\text{clear}} = \arctan((2 + 4\tan 8^\circ)/4) = 32.6^\circ$, yielding exact wake-clear optimal induced power $P_{\text{opt}}/P_{\text{iso,eq}} = 1.119$ (at $T_{z,u}/T = 37.4\%$, $T_{z,l}/T = 62.6\%$, consuming $18.8\%$ upper thrust margin and applying inward radial compression $0.54\,T_u$). Partial-overlap regimes ($\delta_u < \delta_{\text{clear}}$) depend on viscous turbulent shear-layer entrainment and require CFD or static thrust-stand characterization rather than closed-form inviscid momentum bounds.

---

## 4. 2-DOF Gimbal Kinematics, Singularity Avoidance, and Dynamic Couplings

### 4.1 Spherical Velocity Jacobian and Hover Conditioning
In a right-handed local orthonormal basis $\{\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{u}}_k\}$, let $\hat{\mathbf{e}}_\rho(\alpha) = \cos\alpha\,\hat{\mathbf{e}}_1 + \sin\alpha\,\hat{\mathbf{e}}_2$ and $\hat{\mathbf{e}}_\perp(\alpha) = -\sin\alpha\,\hat{\mathbf{e}}_1 + \cos\alpha\,\hat{\mathbf{e}}_2$ (so $\hat{\mathbf{u}}_k \times \hat{\mathbf{e}}_\rho = \hat{\mathbf{e}}_\perp$). The thrust direction map and its velocity Jacobian $J(\alpha,\beta) \in \mathbb{R}^{3\times 2}$ are:
$$\hat{\mathbf{t}}(\alpha, \beta) = \cos\beta\,\hat{\mathbf{u}}_k + \sin\beta\,\hat{\mathbf{e}}_\rho(\alpha), \qquad \dot{\hat{\mathbf{t}}} = \Big[\;\sin\beta\,\hat{\mathbf{e}}_\perp \;\;\Big|\;\; -\sin\beta\,\hat{\mathbf{u}}_k + \cos\beta\,\hat{\mathbf{e}}_\rho\;\Big]\begin{bmatrix}\dot{\alpha}\\ \dot{\beta}\end{bmatrix}.$$
Its columns are orthogonal, giving:
$$J^T J = \operatorname{diag}\!\left(\sin^2\beta,\; 1\right) \implies \sigma_1(J) = 1,\qquad \sigma_2(J) = |\sin\beta|,\qquad \kappa(J) = \frac{1}{|\sin\beta|}.$$

1. **Exact topological singularities:** $\beta = 0$ ($+\hat{\mathbf{u}}_k$, outward radial) and $\beta = \pi$ ($-\hat{\mathbf{u}}_k$, inward radial inside the fuselage keep-out cone). By spherical topology, no 2-DOF serial gimbal is globally singularity-free on $S^2$.
2. **Cardinal hover conditioning:** Across all six cardinal hover orientations, upper rotors sit at $\beta_{\text{upper}} = 54.74^\circ$ and lower rotors at $\beta_{\text{lower}} = 125.26^\circ$; both share $|\sin\beta| = \sqrt{2/3} \approx 0.8165$ and exact condition number $\kappa(J) = \sqrt{3/2} \approx \mathbf{1.2247}$.

### 4.2 Diagonal-Dart Singularity Counterexample & Nullspace Avoidance
The outward singularity $\beta = 0$ is **not** operationally benign during aggressive level omnidirectional maneuvers. Under horizontal acceleration $\mathbf{a}_h$ while countering gravity, the uniform thrust direction is $\hat{\mathbf{t}}_{\text{req}} = (\mathbf{a}_h + g\hat{\mathbf{e}}_z)/\|\mathbf{a}_h + g\hat{\mathbf{e}}_z\|_2$:
- Along a pure cardinal axis ($a_y = 0$), $\beta_{\min} = 35.26^\circ$ at $a_x = 1\,g$ ($\kappa(J) = \sqrt{3} \approx 1.732$).
- **Along a $45^\circ$ horizontal diagonal ($a_x = a_y = a_h/\sqrt{2}$):**
  - At $|a_h| = \sqrt{2}\,g \approx \mathbf{1.414\,g}$, $\hat{\mathbf{t}}_{\text{req}} = \frac{1}{\sqrt{3}}(1,1,1)^T = +\hat{\mathbf{u}}_k$, passing **directly through $\beta = 0$** on the leading upper rotor and simultaneously through $\beta = \pi$ on its antipodal lower rotor.
  - Even at $|a_h| = 1.0\,g$ along $45^\circ$, $\beta = 9.74^\circ$ ($\kappa(J) = 5.91$, amplifying outer-roll velocity $\dot{\alpha}$ by $\sim 6\times$ and angular acceleration $\ddot{\alpha}$ by $\sim 35\times$).

Mitigation exploits the system's **18-DOF actuation redundancy** ($24 - 6$): the control allocator enforces an angular exclusion cone $\beta_k \in [\beta_{\min}, \pi - \gamma_{\text{ko}}]$ and projects thrust demand into the nullspace of $B_q$, offloading any module approaching either pole onto the remaining six well-conditioned thrusters.

### 4.3 Dynamic Couplings Omitted by Static Wrench Allocation
1. **Complete gimbal servo torque (gyroscopic precession + axial drag/spin-up projection):** With rotor spin angular momentum $\mathbf{H}_k = s_k I_r \omega_k \hat{\mathbf{t}}_k$ and aerodynamic drag torque $-s_k c_q T_k \hat{\mathbf{t}}_k$ acting on the rotor (at $\boldsymbol{\Omega}_{\text{body}} = \mathbf{0}$), Euler's equation gives the total torque the gimbal structure must supply to the rotor–stator assembly:
   $$\boldsymbol{\tau}_{\text{req},k} = s_k\left(I_r \dot{\omega}_k + c_q T_k\right)\hat{\mathbf{t}}_k + s_k I_r \omega_k \dot{\hat{\mathbf{t}}}_k.$$
   Projecting $\boldsymbol{\tau}_{\text{req},k}$ onto the positive outer-roll axis ($+\hat{\mathbf{u}}_k$) and positive inner-tilt axis ($+\hat{\mathbf{e}}_{\perp,k}$, which is orthogonal to $\hat{\mathbf{t}}_k$) yields the exact actuator torques:
   $$\tau_\alpha = s_k\left(I_r \dot{\omega}_k + c_q T_k\right)\cos\beta_k - s_k I_r \omega_k \sin\beta_k\,\dot{\beta}_k, \qquad \tau_\beta = +s_k I_r \omega_k \sin\beta_k\,\dot{\alpha}_k.$$
   - **Static & throttle-transient outer-servo load:** Because $\hat{\mathbf{t}}_k \cdot \hat{\mathbf{u}}_k = \cos\beta_k \ne 0$, internal motor reaction torque on the stator housing projects onto the outer $\alpha$-servo even at zero slew rate ($\dot{\alpha}_k = \dot{\beta}_k = 0$). In cardinal hover ($\cos\beta_k = \pm 1/\sqrt{3}$), whenever $c_q > 0$, the outer $\alpha$-servo must continuously hold steady aerodynamic torque $\pm \frac{1}{\sqrt{3}} c_q T_k$ ($57.7\%$ of rotor drag torque), plus transient spin-up load $\pm \frac{1}{\sqrt{3}} I_r \dot{\omega}_k$ during RPM steps.
   - **High-polar-inertia amplification:** Perimeter-weighted or high-inertia shrouded rotor assemblies carry $3\times\text{–}6\times$ larger polar inertia $I_r$ per unit rotating mass than tapered hub-driven blades ($I \sim m R^2$ vs. $\sim 0.15\text{–}0.33\,m R^2$), directly magnifying cross-axis gyroscopic disturbance and throttle-transient torque.
   - **Airframe cancellation boundary:** Under tetrahedral chirality, net airframe gyroscopic torque cancels during uniform slews, upper/lower couples, and pure yaw slews—but **never cancels on individual gimbal servos** and fails to cancel on the airframe under $N=7$ single-rotor failure or quadrant-asymmetric RPM transients.
   - **Near-singularity scaling:** While $\tau_{\beta} = s_k I_r \omega_k (\sin\beta_k \dot{\alpha}_k) = s_k I_r \omega_k v_{\hat{\mathbf{t}},\perp}$ remains finite as $\beta_k \to 0$, rigid-body gimbal inertia torque $I_{\text{gimbal},\alpha}\ddot{\alpha}_k$ diverges as $1/\sin\beta_k$.
2. **Actuator bandwidth separation:** Direct ESC RPM modulation typically provides higher small-signal bandwidth ($15\text{–}40\text{ Hz}$, reduced as $I_r$ grows) than loaded 2-DOF gimbal servos ($3\text{–}10\text{ Hz}$). Static pseudoinverse allocation mixes fast and slow actuators; closed-loop flight control requires frequency-split or rate-constrained QP allocation routing high-frequency attitude stabilization primarily to differential thrust while reserving gimbals for trim, translation, and fault recovery.
3. **Unmodelled aerodynamic and mechanical drag terms:** Inviscid actuator-disk theory omits blade profile drag ($C_{d0}$), shroud wall skin friction, tip-clearance/gap windage, off-design stator-vane incidence drag, and bearing friction—all of which increase real shaft power above ideal induced-power bounds.

---

## 5. Scope, Modeling Assumptions, and Analytical Boundaries

This engineering note establishes **first-principles analytical bounds** for an idealized, scale-invariant cubic octa-vertex aerial architecture parameterized solely by half-edge length $L$, rotor disc radius $R$, shroud exit-area ratio $\sigma_d = A_e/A$, torque-to-thrust constant $c_q$, and rotor polar inertia $I_r$. No physical airframe dimensions, mass budgets, component selections, or measured flight-test performance figures are claimed.

Every closed-form result is strictly bounded by four modeling limits:
1. **Quasi-Steady Inviscid Momentum Theory:** Coaxial interference factors ($\kappa_{\text{int}}$) and wake-clear cant power bounds omit blade-tip vortex pairing, finite-blade profile drag, viscous shear-layer mixing, partial-overlap turbulent entrainment, unsteady rotor-to-rotor blade-pass interaction, Coandă wall-jet attachment, and lower-shroud lip-suction loss. Physical coaxial efficiency and optimal partial-cant angles require high-fidelity CFD and static thrust-stand measurement.
2. **Unconstrained vs. Constrained Wrench Envelopes:** Exact diagonal isotropy of $G_{8,q}$ characterizes local unconstrained $L_2$-minimum-norm allocation; physical achievable wrenches are anisotropic and bounded by $T_k \in [T_{\min}, T_{\max}]$, $\gamma_{\text{ko}} < 54.74^\circ$, and gimbal slew limits.
3. **Singularity Topology:** Any 2-DOF serial spherical gimbal has exact polar singularities at $\beta \in \{0, \pi\}$. Well-conditioned cardinal hover ($\kappa(J) = \sqrt{3/2}$) does not eliminate diagonal-maneuver singularity crossings without active nullspace redundancy management.
4. **Static vs. Dynamic Allocation:** Static wrench allocation omits gyroscopic and axial-projection gimbal servo loads ($\tau_\alpha, \tau_\beta$), transient spin-up reaction torques $I_r \dot{\omega}_k$, ESC-versus-gimbal bandwidth separation, and real shroud/gap parasitic losses. Closed-loop stability across aggressive maneuvers and $N=6$ column-loss fault recovery requires actuator-rate-limited dynamic simulation and bench validation.

---

## References

1. Brescianini, D., & D'Andrea, R. (2018). An omni-directional multirotor vehicle. *Mechatronics*, 55, 76–93. DOI: `10.1016/j.mechatronics.2018.08.005`.
2. Leishman, J. G. (2006). *Principles of Helicopter Aerodynamics* (2nd ed., Ch. 2.13: Coaxial Rotor Systems). Cambridge University Press.
3. Coleman, C. P. (1997). *A Survey of Theoretical and Experimental Coaxial Rotor Aerodynamic Research*. NASA Technical Paper 3675.
4. Johnson, W. (2013). *Rotorcraft Aeromechanics* (Ch. 3.3.2: Coaxial Rotors). Cambridge University Press.
5. Pereira, J. L. (2008). *Hover and Wind-Tunnel Testing of Shrouded Rotors for Improved Micro Air Vehicle Design* (Ph.D. dissertation). University of Maryland.
6. Allenspach, M., Bodie, K., Brunner, M., Rinsoz, L., Taylor, Z., Kamel, M., Siegwart, R., & Nieto, J. (2020). Design and optimal control of a tiltrotor micro-aerial vehicle for efficient omnidirectional flight. *The International Journal of Robotics Research*, 39(10–11), 1305–1325.
7. Park, S., Her, J., Kim, J., & Lee, D. (2016). Design, modeling and control of omni-directional aerial robot. *IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)*, 1570–1575.

### Citation
```bibtex
@techreport{rosecraft2026_lstn004,
  title       = {Octa-Vertex Gimballed-Rotor Wrench Allocation, Coaxial Momentum Bounds, and Singularity-Avoidant Kinematics on Cubic Omnidirectional Airframes},
  author      = {Rosecraft, Damien},
  institution = {Lastelle AI},
  number      = {LST-N-004},
  version     = {1.0.0},
  year        = {2026},
  month       = dec,
  doi         = {10.5281/zenodo.25487836},
  url         = {https://lastelle.ai/research/cubic-octa-vertex-wrench-allocation/}
}
```
