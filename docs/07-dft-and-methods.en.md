# 07 · Computational methods: density functional theory and its use in Voznyy's work

> 📘 This chapter is textbook-level background for understanding the computational parts of the preceding chapters. According to the CV, Voznyy taught the graduate course **CHM 1453 Density Functional Theory** at the University of Toronto in 2019–2024 ([CV](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf)). For the specific software, functionals, and parameters used in each paper, see the methods section of the original paper.

---

## 1. From the many-body problem to the Kohn–Sham equations

Within the **Born–Oppenheimer approximation**, the electronic Hamiltonian is

$$\hat H = -\frac12\sum_i\nabla_i^2 + \sum_i v_{\text{ext}}(\mathbf r_i) + \sum_{i<j}\frac{1}{|\mathbf r_i - \mathbf r_j|}\quad(\text{atomic units})$$

**Hohenberg–Kohn theorems**: (1) the ground-state density $n(\mathbf r)$ uniquely determines $v_{\text{ext}}$ (up to a constant), and hence all ground-state properties; (2) there exists an energy functional $E[n]$ that reaches its minimum at the true ground-state density.

The **Kohn–Sham** approach introduces a non-interacting reference system and lumps everything that is hard to treat into the exchange–correlation energy $E_{xc}$:

$$E[n] = T_s[n] + \int v_{\text{ext}}n\,d\mathbf r + \frac12\iint\frac{n(\mathbf r)n(\mathbf r')}{|\mathbf r-\mathbf r'|}d\mathbf r\,d\mathbf r' + E_{xc}[n]$$

Variational minimization yields the KS equations (solved self-consistently):

$$\left[-\frac12\nabla^2 + v_{\text{ext}}(\mathbf r) + v_H(\mathbf r) + v_{xc}(\mathbf r)\right]\psi_i = \varepsilon_i\psi_i,\qquad n(\mathbf r) = \sum_i^{\text{occ}}|\psi_i(\mathbf r)|^2,\qquad v_{xc} = \frac{\delta E_{xc}}{\delta n}$$

## 2. The "Jacob's ladder" of exchange–correlation functionals

| Rung | Form | Examples | Use in this collection |
|---|---|---|---|
| LDA | $E_{xc}[n]$ | PW92 | Early bulk calculations |
| GGA | $E_{xc}[n,\nabla n]$ | **PBE** | Default for most materials databases (Materials Project) and for ML training data |
| meta-GGA | + kinetic energy density $\tau$ | SCAN, r²SCAN | Better formation energies |
| Hybrid | Admixture of exact exchange $E_x^{\text{HF}}$ | PBE0, **HSE06**, B3LYP | Bandgaps, defect levels |
| Range-separated hybrid + nonlocal correlation | | **ωB97M-V** | Total energies of molecules (see the QM9 ωB97M-V dataset of Gameel & Voznyy) |

**Bandgap problem**: the KS eigenvalue difference $\varepsilon_{\text{LUMO}}-\varepsilon_{\text{HOMO}}$ systematically underestimates the fundamental gap, because approximate functionals lack the derivative discontinuity $\Delta_{xc}$: $E_g = \varepsilon_{N+1}^{KS} - \varepsilon_N^{KS} + \Delta_{xc}$. For semiconductors, PBE typically underestimates the gap by 30–50%. This also bears on the "error floor" of ML bandgap predictions discussed in [04 §6](04-machine-learning-materials.md): the training labels themselves carry the error of the functional.

**Spin–orbit coupling (SOC)**: $\hat H_{\text{SOC}} = \xi(r)\,\hat{\mathbf L}\cdot\hat{\mathbf S}$. In perovskites containing Pb, Bi, or I, SOC lowers the conduction band minimum by about 1 eV (PBE without SOC "fortuitously" gives a bandgap close to experiment because of error cancellation); Voznyy resolved an SOC splitting of about 0.2 eV in CdSe magic-size clusters ([01 §3.6](01-colloidal-quantum-dots.md)).

**DFT+U** (Dudarev): $E_{\text{DFT+U}} = E_{\text{DFT}} + \frac{U-J}{2}\sum_\sigma\mathrm{Tr}\big[\rho^\sigma - \rho^\sigma\rho^\sigma\big]$, which corrects the self-interaction error of transition-metal d electrons (cathode voltages, oxide catalysts).

**Dispersion correction**: $E_{\text{disp}} = -\sum_{i<j}\sum_{n=6,8}s_n\frac{C_n^{ij}}{r_{ij}^n}f_{\text{damp}}(r_{ij})$ (DFT-D3). It is essential for capturing the van der Waals stabilization of the organic spacer layers in quasi-2D perovskites ([02 §3.2](02-halide-perovskites.md)).

## 3. Numerical implementation

- **Plane-wave basis set**: $\psi_{n\mathbf k}(\mathbf r) = \sum_{\mathbf G}c_{n,\mathbf k+\mathbf G}e^{i(\mathbf k+\mathbf G)\cdot\mathbf r}$, with the cutoff $\frac12|\mathbf k+\mathbf G|^2 < E_{\text{cut}}$.
- **Pseudopotentials / PAW**: smooth pseudo-wavefunctions replace the rapidly oscillating part near the nuclei.
- **Brillouin-zone sampling**: Monkhorst–Pack $k$-point meshes; zero-dimensional systems such as QDs and clusters need only the Γ point, but require a sufficiently thick vacuum layer.
- **Gaussian basis sets** (molecules): e.g., def2-SVPD; mixed Gaussian and plane-wave methods are suited to nanocrystals containing a thousand or more atoms.

## 4. Defect calculations <a id="defect"></a>

Formation energy:

$$E_f[X^q]\,(E_F) = E_{\text{tot}}[X^q] - E_{\text{tot}}[\text{bulk}] - \sum_i n_i\mu_i + q\,(E_F + E_{\text{VBM}} + \Delta V_{\text{align}}) + E_{\text{corr}}$$

- $n_i$: the number of atoms added (+) or removed (−); $\mu_i$: the chemical potentials, constrained by the growth conditions (see [02 §1.3](02-halide-perovskites.md)).
- $\Delta V_{\text{align}}$: potential alignment; $E_{\text{corr}}$: the finite-size electrostatic correction for charged defects (Makov–Payne, Freysoldt–Neugebauer–Van de Walle). The first-order Makov–Payne term is $E_{\text{corr}}\approx\frac{q^2\alpha_M}{2\varepsilon L}$.

**Thermodynamic charge transition levels**:

$$\varepsilon(q/q') = \frac{E_f[X^q]\,(E_F=0) - E_f[X^{q'}]\,(E_F=0)}{q'-q}$$

A level that falls near midgap (≫ $k_BT$ from the band edges) is a deep level (recombination center); a level close to a band edge is a shallow level. The Shockley–Read–Hall recombination rate is

$$R_{\text{SRH}} = \frac{np - n_i^2}{\tau_p(n+n_1) + \tau_n(p+p_1)},\qquad n_1 = n_i e^{(E_t-E_i)/k_BT}$$

A deep level ($E_t\approx E_i$) makes $n_1,p_1$ small and $R$ maximal — this is the quantitative basis for the rule of thumb "deep traps are harmful, shallow traps are harmless."

## 5. Kinetics and reaction pathways

- **NEB (nudged elastic band)**: images $\{\mathbf R_k\}$ are placed along the reaction coordinate, with the force $\mathbf F_k = -\nabla E(\mathbf R_k)|_\perp + k_{\text{spr}}(|\mathbf R_{k+1}-\mathbf R_k| - |\mathbf R_k-\mathbf R_{k-1}|)\hat\tau_k$; at convergence this gives the minimum-energy path and the energy barrier.
- **Transition-state theory**: $k = \nu\exp(-E_a/k_BT)$ (in harmonic TST, $\nu=\prod_i^{3N}\nu_i^{\text{IS}}/\prod_i^{3N-1}\nu_i^{\text{TS}}$).
- **Ab initio molecular dynamics (AIMD)**: Born–Oppenheimer MD, used for ion migration, physisorption→chemisorption transitions ([06 §2](06-early-work.md)), and other processes; it is expensive and is the method that MLFFs aim to replace ([04 §5](04-machine-learning-materials.md)).

## 6. Charge analysis and spectroscopy

- **Bader charges**: space is divided into atomic regions bounded by zero-flux surfaces of the electron density, $\nabla n\cdot\hat{\mathbf n}=0$.
- **Mulliken / Löwdin / Hirshfeld / DDEC**: different partitioning schemes give different values — which is exactly why, in [04 §5.4](04-machine-learning-materials.md), the charge partitioning scheme must match the form of the external potential.
- **Optical absorption** (independent-particle approximation, Fermi's golden rule): $\varepsilon_2(\omega)\propto\frac{1}{\omega^2}\sum_{c,v,\mathbf k}|\langle c\mathbf k|\hat{\mathbf e}\cdot\mathbf p|v\mathbf k\rangle|^2\delta(E_c-E_v-\hbar\omega)$; excitonic effects require BSE or TDDFT.
- **ΔSCF**: the total energies of the excited state and the ground state are computed separately and their difference is taken (e.g., the T₁–S₀ phosphorescence energy, [04 §8.1](04-machine-learning-materials.md)).

## 7. Semiempirical and machine-learning levels

| Level | Cost scaling | Examples | Use in this collection |
|---|---|---|---|
| Empirical pseudopotential / tight binding | $O(N^3)$, small prefactor | EPM, TB | III-N alloys, graphene QDs ([06](06-early-work.md)) |
| Semiempirical DFTB / xTB | $O(N^3)$, very small prefactor | **GFN1-xTB** | Orbital-charge auxiliary task, Δ-learning baseline ([04 §5.3, §7](04-machine-learning-materials.md)) |
| KS-DFT | $O(N^3)$ | PBE, HSE | Workhorse |
| MLIP | $O(N)$ | SchNet, GemNet, equivariant networks | MD of large systems, high-throughput screening |

## 8. Computation in collaborations

Voznyy has also taken part in collaborations outside energy materials. None of the four abstracts below states how the work was divided among the authors; the summaries simply restate the abstracts, with the computational parts in bold (all co-authored by Voznyy):

- **¹⁹F NMR tags** [Frere et al., *JACS* 2024](https://doi.org/10.1021/jacs.3c09730) ✅: fluorine or trifluoromethyl reporter groups are built into pyridones, whose polarizability and fast tautomerism amplify the sensitivity of the ¹⁹F chemical shift to the local environment. All monofluoro- and trifluoromethyl-substituted 2-pyridones were measured in methanol/water mixtures from pure methanol to pure water; 4-fluoro-2-pyridone and 6-(trifluoromethyl)-2-pyridone (6-TFP) are the most sensitive, more so than conventional CF₃ reporters. Thiol-reactive 6-TFP derivatives used to label the stimulatory G protein α subunit (Gsα) and human serum albumin (HSA) resolve several functional states better than conventional tags.
- **Conformational states of an enzyme** [Suleiman et al., *RSC Chem. Biol.* 2024](https://doi.org/10.1039/d4cb00176a) ✅: using the precursor 5-fluoroanthranilic acid-(phenyl-¹³C₆), ¹³C-enriched 5-fluorotryptophan was biosynthetically incorporated into the homodimeric enzyme fluoroacetate dehalogenase (FAcD, a thermophilic α/β hydrolase that hydrolyses the C–F bond of fluoroacetate); two-dimensional ¹⁹F–¹³C TROSY spectra fully resolve all 9 tryptophan residues in the apo enzyme and in the enzyme saturated with the substrate analogue bromoacetate, and the apo sample shows many minor resonances. The role of each tryptophan in allosteric communication is checked with a **computational rigidity-transmission allostery analysis**.
- **Polyserotonin nanoparticles** [Jeon et al., *Nanomaterials* 2022](https://doi.org/10.3390/nano12122027) ✅: components of the buffer used during serotonin polymerization are incorporated into the polymer backbone, which **DFT calculations** also support; nanoparticles made in different buffers show no significant difference in elasticity, but the functional groups on film surfaces differ because of the solvent molecules.
- **Stress-free VO₂ films on mica** [Ekström et al., *Mater. Des.* 2023](https://doi.org/10.1016/j.matdes.2023.111864) ✅: van der Waals epitaxy of the non-layered material VO₂ on mica. The films have an out-of-plane 010 texture and inherit the three in-plane orientations of the substrate domains; the lattice parameters do not change with thickness, which indicates weak film–substrate bonding and fully relaxed interfacial stress, and the in-plane domain size goes through a minimum with thickness. **Ab initio calculations** suggest that VO₂ nucleation and van der Waals epitaxy involve subtle polarization effects around the potassium atoms on the mica surface, in which the potassium atoms take part directly; the films show a narrow conductance–temperature hysteresis that is sensitive to domain size.
