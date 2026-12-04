# Mathematical derivations

> 📘 This file contains textbook-level derivations to help readers understand the formulas used in the deep dives throughout Lumen & Lattice. Each section notes the chapters and papers in which it is used.

Contents:

1. [Brus equation (quantum confinement)](#brus)
2. [Size distribution → spectral broadening → Voc loss](#voc-disorder)
3. [Shockley–Queisser limit](#sq)
4. [Hopping transport: Miller–Abrahams and Marcus](#hopping)
5. [Förster resonance energy transfer](#fret)
6. [Classical nucleation theory](#nucleation)
7. [Nernst, Butler–Volmer, and Tafel](#bv)
8. [Computational hydrogen electrode and the minimum OER overpotential](#che)
9. [Debye screening length](#debye)
10. [Nernst–Einstein relation and MSD](#ne)
11. [Average cathode voltage](#voltage)
12. [Electronegativity equalization (QEq)](#qeq)
13. [GNN input gradients and generation by inversion](#gnn)
14. [Non-differentiability of the bandgap](#cusp)

---

## 1. Brus equation <a id="brus"></a>

*Used in: [01 §2.1](../docs/01-colloidal-quantum-dots.md)*

**(a) Particle in a spherical infinite potential well.** For $l=0$, substitute $u(r)=rR(r)$ into the radial equation:

$$-\frac{\hbar^2}{2m^*}u''(r) = Eu(r),\quad u(0)=u(R)=0\ \Rightarrow\ u = \sin(kr),\ kR = n\pi$$

$$E_{n} = \frac{\hbar^2 k^2}{2m^*} = \frac{\hbar^2 n^2\pi^2}{2m^*R^2}\qquad(n=1:\ E_{1s} = \hbar^2\pi^2/2m^*R^2)$$

**(b) Electron + hole (strong confinement).** Under strong confinement, the kinetic energy ($\propto R^{-2}$) far exceeds the Coulomb energy ($\propto R^{-1}$), so the Coulomb interaction can be treated as a first-order perturbation:

$$E_g(R) = E_g^{\text{bulk}} + \frac{\hbar^2\pi^2}{2R^2}\Big(\frac1{m_e^*}+\frac1{m_h^*}\Big) - \Big\langle\frac{e^2}{4\pi\varepsilon_0\varepsilon_r|\mathbf r_e-\mathbf r_h|}\Big\rangle_{1s,1s}$$

Taking the expectation value over the two 1s wavefunctions $\psi = \frac{1}{\sqrt{2\pi R}}\frac{\sin(\pi r/R)}{r}$ gives the coefficient 1.786:

$$\Big\langle\frac{1}{|\mathbf r_e-\mathbf r_h|}\Big\rangle = \frac{1.786}{R}$$

Adding the correlation correction $-0.248E^*_{\text{Ry}}$ ($E^*_{\text{Ry}} = \mu e^4/[2(4\pi\varepsilon_0\varepsilon_r\hbar)^2]$) gives the Brus equation.

**(c) Limitations of the effective-mass approximation.** In small QDs, band nonparabolicity (especially pronounced in PbS), dielectric mismatch, and surface ligands all cause deviations from the Brus result, so in practice empirical sizing curves (exciton peak wavelength ↔ diameter) are used.

---

## 2. Size distribution → spectral broadening → Voc loss <a id="voc-disorder"></a>

*Used in: [01 §3.5, §4.5](../docs/01-colloidal-quantum-dots.md)*

**(a) Broadening.** Let $\Delta E(R) = A/R^2$ (the confinement energy); then

$$\frac{d\Delta E}{dR} = -\frac{2A}{R^3} = -\frac{2\Delta E}{R}\ \Rightarrow\ \sigma_E \approx \frac{2\Delta E}{R}\sigma_R$$

Example: $\Delta E = 0.6$ eV (small PbS QDs), $\sigma_R/R = 5\%$ → $\sigma_E = 60$ meV.

**(b) Voc with a Gaussian distribution of bandgaps.** In the radiative limit, $V_{oc} = \frac{k_BT}{q}\ln\frac{J_{sc}}{J_0}$, where $J_0 \propto \int a(E)\,\phi_{bb}(E)\,dE$ and $\phi_{bb}\propto E^2 e^{-E/k_BT}$. If the absorption edge $a(E)$ is a sum of step functions weighted by the Gaussian distribution $P(E_g) = \frac{1}{\sqrt{2\pi}\sigma}e^{-(E_g-\bar E_g)^2/2\sigma^2}$, then approximately

$$J_0 \propto \int P(E_g)\,e^{-E_g/k_BT}dE_g = e^{-\bar E_g/k_BT}\,e^{\sigma^2/2(k_BT)^2}$$

(Gaussian integral: $\int e^{-(x-\mu)^2/2\sigma^2 - x/\tau}dx\propto e^{-\mu/\tau + \sigma^2/2\tau^2}$.) Substituting gives

$$\Delta V_{oc} = \frac{k_BT}{q}\cdot\frac{\sigma^2}{2(k_BT)^2} = \frac{\sigma^2}{2k_BT\,q}$$

This is the result of Rau et al.: about 48 mV for $\sigma=50$ meV at 300 K.

---

## 3. Shockley–Queisser limit <a id="sq"></a>

*Used in: [01 §4.2](../docs/01-colloidal-quantum-dots.md), [02](../docs/02-halide-perovskites.md)*

**Detailed balance**: an ideal cell absorbs all photons with $E>E_g$, and the only recombination is radiative.

$$J(V) = q\big[\Phi_{\text{sun}}(E_g) - \Phi_{bb}(E_g, T_c)\,e^{qV/k_BT_c}\big],\qquad \Phi(E_g) = \int_{E_g}^\infty \phi(E)\,dE$$

Blackbody photon flux (per unit area, into a hemisphere): $\phi_{bb}(E) = \frac{2\pi}{h^3c^2}\frac{E^2}{e^{E/k_BT}-1}$.

- $J_{sc} = q\Phi_{\text{sun}}(E_g)$; $J_0 = q\Phi_{bb}(E_g)$; $V_{oc} = \frac{k_BT}{q}\ln\frac{J_{sc}}{J_0}$.
- Maximum power point: $\frac{d(JV)}{dV}=0 \Rightarrow e^{qV_m/k_BT}\big(1+\frac{qV_m}{k_BT}\big) = \frac{J_{sc}}{J_0}+1$.
- Under AM1.5G the optimum is $E_g\approx1.34$ eV, with an efficiency of about 33.7%. PbS CQDs (~1.3 eV) and MAPbI₃ (~1.6 eV) both lie close to the optimum; infrared CQDs (~1 eV) are suitable as bottom cells in tandem solar cells.

---

## 4. Hopping transport <a id="hopping"></a>

*Used in: [01 §4.1](../docs/01-colloidal-quantum-dots.md)*

**(a) Miller–Abrahams.** The tunneling probability is $\propto|\psi(d)|^2\propto e^{-2\beta d}$, with $\beta = \sqrt{2m^*\Phi_B}/\hbar$ ($\Phi_B$: ligand barrier height); an uphill hop requires the absorption of a phonon, with probability $e^{-\Delta E/k_BT}$:

$$\nu_{ij} = \nu_0 e^{-2\beta d_{ij}}\times\begin{cases}e^{-\Delta E_{ij}/k_BT} & \Delta E_{ij}>0\\ 1 & \Delta E_{ij}\le0\end{cases}$$

Numerical estimate: $\Phi_B = 1$ eV, $m^*=m_e$ → $\beta\approx5.1\ \mathrm{nm^{-1}}$; replacing 1.8 nm ligands (oleic acid) with 0.5 nm ones (short thiols) increases $e^{-2\beta d}$ by a factor of about $e^{2\times5.1\times1.3}\approx 6\times10^5$.

**(b) Marcus.** The intersection of two parabolic free-energy surfaces (reorganization energy $\lambda$) gives the activation energy:

$$G_a(x) = \lambda x^2,\quad G_b(x) = \lambda(x-1)^2 + \Delta G\ \Rightarrow\ x^\ddagger = \frac{\lambda+\Delta G}{2\lambda},\quad \Delta G^\ddagger = \frac{(\lambda+\Delta G)^2}{4\lambda}$$

Nonadiabatic limit (Fermi's golden rule + classical nuclei):

$$k = \frac{2\pi}{\hbar}|H_{ab}|^2\frac{1}{\sqrt{4\pi\lambda k_BT}}\exp\left[-\frac{(\Delta G+\lambda)^2}{4\lambda k_BT}\right]$$

**(c) Mobility.** Unbiased random walk: $D = \frac{1}{2d}\sum_j\nu_{ij}r_{ij}^2$. For a simple cubic lattice ($d=3$, 6 nearest neighbors, rate $\nu$ in each direction, spacing $a$): $D = \frac{6\nu a^2}{6} = \nu a^2$; expressed in terms of the total hopping rate $k=6\nu$, this becomes $D = a^2k/6$ (the form used in [01 §4.1](../docs/01-colloidal-quantum-dots.md)). Einstein relation: $\mu = qD/k_BT$; diffusion length: $L_D=\sqrt{D\tau}$.

---

## 5. Förster resonance energy transfer <a id="fret"></a>

*Used in: [01 §3.5](../docs/01-colloidal-quantum-dots.md), [02 §3.3](../docs/02-halide-perovskites.md)*

Substituting the point dipole–dipole interaction $V = \frac{\kappa\,\mu_D\mu_A}{4\pi\varepsilon_0 n^2 r^3}$ into Fermi's golden rule $k = \frac{2\pi}{\hbar}|V|^2\rho$, using the overlap integral of the donor emission spectrum and the acceptor absorption spectrum in place of the density of states $\rho$, and replacing the transition dipoles with experimentally measurable quantities ($\tau_D$, $\Phi_D$, and the extinction coefficient $\varepsilon_A$) gives

$$k_{\text{FRET}} = \frac{1}{\tau_D}\Big(\frac{R_0}{r}\Big)^6,\quad R_0^6 = \frac{9\ln10\,\kappa^2\Phi_D}{128\pi^5n^4N_A}J,\quad J = \int F_D(\lambda)\varepsilon_A(\lambda)\lambda^4d\lambda$$

Transfer efficiency: $E = \frac{1}{1+(r/R_0)^6}$. For QDs, $R_0$ is typically 5–10 nm, comparable to the spacing between close-packed QDs, so **transfer within aggregates is almost complete**.

---

## 6. Classical nucleation theory <a id="nucleation"></a>

*Used in: [01 §4.5](../docs/01-colloidal-quantum-dots.md)*

Free energy of a nucleus of radius $r$: a volume term ($\Delta g_v = k_BT\ln S/V_m$ per unit volume) competes with a surface term (surface energy $\gamma$):

$$\Delta G(r) = -\frac43\pi r^3\Delta g_v + 4\pi r^2\gamma,\quad \frac{d\Delta G}{dr}=0\Rightarrow r^* = \frac{2\gamma}{\Delta g_v},\quad \Delta G^* = \frac{16\pi\gamma^3}{3\Delta g_v^2}$$

Nucleation rate: $J = J_0\exp(-\Delta G^*/k_BT)\propto\exp\!\big[-\frac{16\pi\gamma^3V_m^2}{3k_B^3T^3(\ln S)^2}\big]$.

**Size focusing** (diffusion-controlled growth, Gibbs–Thomson solubility $c_r = c_\infty e^{2\gamma V_m/rk_BT}$):

$$\frac{dr}{dt}\propto\frac{1}{r}\Big(\frac{1}{r^*}-\frac{1}{r}\Big)\cdot\text{const}$$

At high monomer concentration (small $r^*$), $dr/dt$ is larger for small particles → the distribution narrows; after monomer depletion, $r^*$ increases → Ostwald ripening, and the distribution broadens. Suppressing growth and prolonging the nucleation/focusing stage is one strategy for improving monodispersity.

---

## 7. Nernst, Butler–Volmer, and Tafel <a id="bv"></a>

*Used in: [03](../docs/03-electrocatalysis.md), [05](../docs/05-batteries-energy-storage.md)*

**Nernst**: $\Delta G = -nFE$, $\Delta G = \Delta G^0 + RT\ln Q \Rightarrow E = E^0 - \frac{RT}{nF}\ln Q$. The potential shifts by 59 mV per pH unit (at 25 °C, for proton-coupled reactions with a 1:1 proton-to-electron ratio).

**Butler–Volmer** (a single-step, one-electron reaction with transfer coefficient $\alpha$):

$$j = j_0\left[\exp\Big(\frac{\alpha_aF\eta}{RT}\Big) - \exp\Big(-\frac{\alpha_cF\eta}{RT}\Big)\right]$$

At large $|\eta|$ one term can be neglected: $\eta = \frac{RT}{\alpha F}\ln\frac{j}{j_0}$, i.e., the **Tafel equation** $\eta = b\log_{10}(j/j_0)$, with $b = 2.303RT/\alpha F$ (about 118 mV/dec for $\alpha=0.5$). The Tafel slope can help identify the rate-determining step.

---

## 8. Computational hydrogen electrode and the minimum OER overpotential <a id="che"></a>

*Used in: [03 §1–2](../docs/03-electrocatalysis.md)*

At $U=0$ V vs RHE: $\mu(\mathrm{H^+}) + \mu(e^-) = \frac12\mu(\mathrm{H_2})$. At potential $U$, the electron chemical potential shifts by $-eU$, so for each $\mathrm{H^+}+e^-$ transfer step

$$\Delta G_i(U) = \Delta G_i(0) - eU$$

The free energies of the four OER steps, $\Delta G_1..\Delta G_4$, always sum to $4\times1.23 = 4.92$ eV. The minimum potential at which all steps are "downhill" is $U_L = \max_i\Delta G_i/e$, and the overpotential is $\eta = U_L - 1.23$.

Using the scaling relation $\Delta G_{\mathrm{OOH}} = \Delta G_{\mathrm{OH}} + 3.2$: the sum of steps 2 and 3 $=\Delta G_{\mathrm{OOH}}-\Delta G_{\mathrm{OH}} = 3.2$ eV. In the most balanced case, each is 1.6 eV, so

$$U_L \ge 1.6\ \text{V}\ \Rightarrow\ \eta_{\min}\approx 0.37\ \text{V}$$

---

## 9. Debye screening length <a id="debye"></a>

*Used in: [03 §3.2](../docs/03-electrocatalysis.md)*

Poisson: $\nabla^2\phi = -\rho/\varepsilon$; Boltzmann: $c_i = c_i^\infty e^{-z_ie\phi/k_BT}$. Linearizing for small $\phi$ (Debye–Hückel):

$$\rho = \sum_iz_iec_i^\infty\Big(1 - \frac{z_ie\phi}{k_BT}\Big) = -\frac{e^2\phi}{k_BT}\sum_iz_i^2c_i^\infty\ \Rightarrow\ \nabla^2\phi = \frac{\phi}{\lambda_D^2},\quad \lambda_D = \sqrt{\frac{\varepsilon k_BT}{2N_Ae^2I}}$$

($I = \frac12\sum z_i^2c_i$, in mol/m³.) In water at 25 °C: $\lambda_D\approx 0.304/\sqrt{I[\mathrm{M}]}$ nm.

---

## 10. Nernst–Einstein and MSD <a id="ne"></a>

*Used in: [04 §5.2](../docs/04-machine-learning-materials.md), [05 §3](../docs/05-batteries-energy-storage.md)*

Einstein: for a three-dimensional random walk, $\langle\Delta r^2\rangle = 6Dt$. In an electric field $E$, the drift velocity is $v=\mu E$; the fluctuation–dissipation theorem gives $\mu = qD/k_BT$. Since the conductivity is $\sigma = nq\mu$,

$$\sigma = \frac{nq^2D}{k_BT}$$

When the motions of real ions are correlated, the Haven ratio $H_R = D^*/D_\sigma$ is introduced. Temperature dependence: $D = D_0e^{-E_a/k_BT}$ → a plot of $\ln(\sigma T)$ against $1/T$ has a slope of $-E_a/k_B$.

---

## 11. Average cathode voltage <a id="voltage"></a>

*Used in: [04 §4](../docs/04-machine-learning-materials.md), [05 §1.1](../docs/05-batteries-energy-storage.md)*

Cell reaction: $\mathrm{Li}_{x_1}\mathrm{M} + (x_2-x_1)\mathrm{Li}\to\mathrm{Li}_{x_2}\mathrm{M}$. Open-circuit voltage: $V = -\frac{\mu_{\mathrm{Li}}^{\text{cathode}} - \mu_{\mathrm{Li}}^{\text{anode}}}{e}$. Integrating over the interval $x_1\to x_2$:

$$\bar V = \frac{1}{x_2-x_1}\int_{x_1}^{x_2}V\,dx = -\frac{\Delta G_r}{(x_2-x_1)F}\approx-\frac{E(\mathrm{Li}_{x_2}\mathrm{M}) - E(\mathrm{Li}_{x_1}\mathrm{M}) - (x_2-x_1)E(\mathrm{Li})}{(x_2-x_1)e}$$

The last step approximates $\Delta G_r$ by 0 K DFT total energies ($\Delta(PV)$ and $T\Delta S$ are small for solid-state reactions).

---

## 12. Electronegativity equalization (QEq) <a id="qeq"></a>

*Used in: [04 §5.4](../docs/04-machine-learning-materials.md)*

Expand the energy of each atom to second order in its charge: $E_i(q_i) = E_i^0 + \chi_iq_i + \frac12J_iq_i^2$ ($\chi_i$ = electronegativity, $J_i$ = twice the chemical hardness). Adding the interatomic Coulomb term $J_{ij}q_iq_j$ and imposing the total-charge constraint with a Lagrange multiplier $\lambda$:

$$\frac{\partial}{\partial q_i}\Big[E(\{q\}) - \lambda\Big(\sum_jq_j - Q\Big)\Big] = 0\ \Rightarrow\ \chi_i + J_iq_i + \sum_{j\ne i}J_{ij}q_j = \lambda$$

That is, at equilibrium all atoms have the same "effective electronegativity" (electronegativity equalization). This is a system of linear equations, $\mathbf J\mathbf q = \lambda\mathbf 1 - \boldsymbol\chi$. For the two-atom case, see [04 §5.4](../docs/04-machine-learning-materials.md).

---

## 13. GNN input gradients and generation by inversion <a id="gnn"></a>

*Used in: [04 §8](../docs/04-machine-learning-materials.md)*

Training: $\min_\theta\sum_n\mathcal L(f_\theta(G_n), y_n)$, with gradients taken with respect to $\theta$. Inversion: fix $\theta$ and take gradients with respect to the input:

$$\mathcal L(G) = \big(f_\theta(G) - y^\star\big)^2,\qquad \nabla_{\mathbf X}\mathcal L = 2\big(f_\theta(G)-y^\star\big)\frac{\partial f_\theta}{\partial\mathbf X}$$

The chain rule passes through every message-passing layer: $\frac{\partial\mathbf h^{(t+1)}}{\partial\mathbf h^{(t)}}$ depends on the adjacency matrix $\mathbf A$; if $\mathbf A$ is relaxed to continuous weights $\tilde A_{ij}\in[0,1]$ (e.g., $\tilde A = \text{sigmoid}(\mathbf W)$), gradients can also be taken with respect to $\mathbf W$. After each step the result must be "rounded/projected" back to a valid molecular graph (one that satisfies the valence constraint $\sum_jA_{ij}b_{ij}\le v_i$). Because no generator is trained, **the generative ability comes entirely from the structure–property relationships learned by the predictor** — which also means that the predictor's out-of-distribution errors turn directly into "hallucinated molecules," so DFT validation is needed (the paper performed this step on 1617 new molecules).

---

## 14. Non-differentiability of the bandgap <a id="cusp"></a>

*Used in: [04 §6](../docs/04-machine-learning-materials.md)*

Let the energies of two conduction-band valleys, $a(\mathbf x)$ and $b(\mathbf x)$, vary smoothly with a compositional or structural parameter $\mathbf x$, and let $E_c(\mathbf x) = \min(a,b) = \frac{a+b}{2} - \frac{|a-b|}{2}$. The term $|a-b|$ has a cusp at $a=b$, where the directional derivatives from the two sides differ:

$$\nabla E_c = \begin{cases}\nabla a & a<b\\ \nabla b & a>b\end{cases}$$

Networks with smooth activation functions (e.g., SiLU, softplus) can only approximate such a cusp with a finite number of parameters, and the error concentrates near the crossing; when different structure types in the training data (zinc blende vs rock salt) have their crossings at different positions, the model is forced to compromise between conflicting local gradients, which shows up as negative learning, where "adding data actually makes the model worse." By contrast, the total energy $E = \sum_n^{\text{occ}}\varepsilon_n + E_{\text{dc}}$ is a sum over the occupied bands; at a crossing the two bands merely swap labels and the sum is unchanged, so it is smooth.
