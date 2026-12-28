# 06 · Early work (2003–2011): electronic theory of alloys, surfaces, and nanostructures

> Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified.

This period laid the methodological foundation for all of Voznyy's later work: **"real surfaces/real disorder + first principles"**. It had three stages:

| Period | Institution / supervisor | Topic |
|---|---|---|
| 2000–2004 | Chernivtsi National University (Ukraine), PhD supervisor V. Deibuk | Bandgap bowing in group III nitride alloys |
| 2005–2008 | Université de Sherbrooke (Canada), Quantum Semiconductors & Nanotechnology Group (J. J. Dubowski) | Structure and adsorption of thiol self-assembled monolayers (SAMs) on GaAs/Au |
| 2008–2011 | National Research Council Canada (NRC), Quantum Theory Group (P. Hawrylak) | Graphene quantum dots; exciton/biexciton fine structure of CdSe nanocrystals |

(Periods and institutions are from the [CV](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf); of the supervisors, Deibuk's name is from the CV, whereas Dubowski and Hawrylak are inferred from their last-author position on the collaborative papers ⚠️.)

---

## 1. Optical bowing in group III nitride alloys (PhD work)

**[Voznyy, *SPQEO* 2003 — Chemical bonding and optical bowing in III-nitrides solid solutions](https://doi.org/10.15407/spqeo6.02.115)** (sole author) ✅: uses the **model empirical pseudopotential method within a modified virtual crystal approximation (VCA)**, taking positional and compositional disorder into account; analyzes the changes in chemical bonding within different ionicity models; the bowing is caused mainly by **compositional disorder, volume deformation effects, and valence-charge redistribution**, and the paper relates the bowing values to the basic parameters of the materials.

**[Voznyy & Deibuk, *Semiconductors* 2004 — The role of alloying effects in the formation of electronic structure of unordered Group III nitride solid solutions](https://doi.org/10.1134/1.1682332)** ✅: studies wurtzite nitride alloys with the model empirical pseudopotential method using **32-atom supercells**; bandgap bowing parameters: **AlGaN 0.44, InGaN 2.72, InAlN 4.16 eV**; **compositional disorder is the main source of the bowing**, and bond-length relaxation **weakens** the effects of compositional disorder and volume deformation.

📘 Math:

$$E_g(x) = x\,E_g^{AN} + (1-x)\,E_g^{BN} - b\,x(1-x)$$

For InGaN, for example ($E_g^{\mathrm{GaN}}=3.4$, $E_g^{\mathrm{InN}}\approx0.7$ eV), $b=2.72$ eV puts the bandgap at $x=0.5$ below the linear interpolation by $b/4\approx0.68$ eV — which is crucial when choosing the composition of blue and green LEDs.

📘 Empirical pseudopotential method:

$$V(\mathbf r) = \sum_{\mathbf G}\big[V^S(G)S^S(\mathbf G) + iV^A(G)S^A(\mathbf G)\big]e^{i\mathbf G\cdot\mathbf r}$$

$V(G)$ are the form factors fitted to the experimental band structure, and $S(\mathbf G)$ are the structure factors. The VCA represents the alloy by the average potential $\bar V = xV_A + (1-x)V_B$ and therefore **inherently cannot capture disorder-induced bowing**; only the supercell approach, which places the different atoms explicitly, yields the contribution of compositional disorder — and this is precisely the key point of the papers.

---

## 2. Self-assembled monolayers: thiols on GaAs and Au (Sherbrooke)

### 2.1 GaAs(001)

| Paper | Findings ✅ |
|---|---|
| [Voznyy & Dubowski, *J. Phys. Chem. B* 2006](https://doi.org/10.1021/jp064675l) | Chemisorption of alkanethiolates on As-rich GaAs(001) at low coverage (periodic supercell DFT): the adsorption site, tilt angle, and tilt direction are determined by the **strong directionality of the As dangling bonds and the S 3p orbitals** and by the steric repulsion of the first three CH₂ groups; the small charge transfer, the strong dependence of the total energy on the tilt angle, and the S–As bond length of **2.28 Å** → **highly covalent** bonding; the binding energy of **2.1 eV** agrees with experiment |
| [Voznyy & Dubowski, *MRS Proc.* 2006](https://doi.org/10.1557/proc-0950-d04-44) | Conference paper (abstract from Crossref): periodic-supercell DFT of alkanethiol adsorption on GaAs(001) at low coverage. On the way from a physisorbed precursor to chemisorption the S–H bond breaks and the H atom stays on the surface, which markedly affects the desorption products and energies, in agreement with earlier experiments; thiols bind to GaAs no more weakly than to noble-metal surfaces; thiolate binding energies are higher on Ga-rich than on As-rich surfaces and depend strongly on surface reconstruction, adsorption site and coverage, which can be explained by whether the electron counting rule is satisfied, by rehybridization of surface-atom orbitals, and by strain relaxation caused by the extra electrons brought by adsorption |
| [Voznyy & Dubowski, *J. Phys. Chem. C* 2008](https://doi.org/10.1021/jp075968x) | Adsorption kinetics of H₂S and thiols in vacuum: confirms that a **physisorbed precursor state** is required (energetic arguments + MD simulations of the physisorption → chemisorption transition); formation of **S–Ga bonds** is preferred, because the overlap of the S lone pair with empty Ga dangling bonds forms a weak non-dissociative chemisorbed state; the physisorption energy and the transition barrier are very similar to those on gold, the main difference being that **after S–H cleavage the H remains on the GaAs surface** |
| [Voznyy & Dubowski, *Langmuir* 2008](https://doi.org/10.1021/la8010635) | Proposes a new modeling approach that **takes the close-packed alkanethiol structure as the starting point and adjusts the surface reconstruction to accommodate it**: the SAM adsorbs along the [110] trenches with a **tilt angle of 19° and a twist angle of ±45°**, in agreement with experiment; the molecules bond to both Ga and As and cover only **50%** of the surface sites |
| [Dubowski et al., *Appl. Surf. Sci.* 2010](https://doi.org/10.1016/j.apsusc.2010.03.090) | Self-assembly of alkanethiol SAMs on GaAs(001) and passivation of the surface by them, with a view to biofunctionalization |

### 2.2 Au(111)

| Paper | Findings ✅ |
|---|---|
| [Voznyy & Dubowski, *Langmuir* 2009](https://doi.org/10.1021/la8043347) | Starting from close packing, finds six prototype structures compatible with the Au(111) $(3\times2\sqrt3)$ supercell, five of which can be accommodated only on a **reconstructed** surface; combining DFT, grazing-incidence X-ray diffraction patterns, and STM simulations, evaluates the "thiolate–adatom" and "thiolate–adatom–thiolate" models and proposes a new c(4×2) model with **four Au adatoms per unit cell** |
| [Voznyy et al., *JACS* 2009](https://doi.org/10.1021/ja902629y) | High-resolution STM + DFT resolve the low- and high-coverage structures of methylthiolate on Au(111): the basic unit of all the structures is **two thiolates linked by one gold adatom** (RS–Au–SR); their arrangement depends on their **stereochemistry** and can form (3×4) or (3×4√3) local order; the relationship to the common (√3×√3)R30° phase and to the long-chain c(4×2) phase is also discussed |
| [Maksymovych, Voznyy, Dougherty, Sorescu, Yates, *Prog. Surf. Sci.* 2010](https://doi.org/10.1016/j.progsurf.2010.05.001) | Review: **gold adatoms are a key structural element of SAMs of organosulfur molecules** (~330 citations) |
| [Maksymovych et al., *JACS* 2013](https://doi.org/10.1021/ja4000905); [Li et al., *J. Chem. Phys.* 2013](https://doi.org/10.1063/1.4806969) | Hybridization of benzenethiolate–adatom and methylthiolate–adatom species; STM of the striped phases of ethylthiolate |
| [Mezour et al., *Chem. Mater.* 2016](https://doi.org/10.1021/acs.chemmater.6b03527) | Dipole-induced band alignment controls the organization of C₆₀ at SAM interfaces |

📘 Why this work matters for his later QD research: **the real picture of "ligand–surface" binding often involves surface reconstruction and adatoms**, and it cannot be understood in terms of an ideally terminated surface + simple dangling bonds. This view carries over directly to "dangling bonds are not necessarily traps" in [01 §3](01-colloidal-quantum-dots.md).

📘 Geometric origin of the SAM tilt angle: the alkyl-chain cross-section is about 18.4 Å², whereas the Au(111) √3 lattice provides about 21.6 Å² per adsorption site; tilting the chains by $\theta$ matches the effective cross-section: $\cos\theta \approx 18.4/21.6 \Rightarrow \theta\approx 32°$, which is the origin of the tilt angle of about 30° for SAMs on Au. On GaAs the site density is different, so the tilt angle is different (the paper finds 19°).

---

## 3. Graphene quantum dots and CdSe nanocrystals (NRC)

### 3.1 Triangular graphene quantum dots with zigzag edges

**[Voznyy et al., *Phys. Rev. B* 2011 — Effect of edge reconstruction and passivation on zero-energy states and magnetism in triangular graphene quantum dots with zigzag edges](https://doi.org/10.1103/physrevb.83.165417)** (first author) ✅

- As in nanoribbons, **H-passivated ideal zigzag edges** are energetically more favorable than zigzag edges with the pentagon–heptagon (5-7) reconstruction; but **without H the reconstructed edges are more stable**, so delayed H passivation may "lock" the quantum dot into an unfavorable configuration.
- Both H-passivated edge morphologies produce a band of states at the Fermi level; unlike in nanoribbons, this quasi-degenerate band gives rise to a **net spin polarization** at all the sizes studied.
- The zero-energy band of the 5-7 zigzag edges is wider, which leads to the **loss of net magnetization**.

📘 Tight-binding model and Lieb's theorem:

$$H = -t\sum_{\langle ij\rangle,\sigma}\big(c^\dagger_{i\sigma}c_{j\sigma} + \text{h.c.}\big) + U\sum_i n_{i\uparrow}n_{i\downarrow}$$

For the half-filled Hubbard model on a bipartite lattice (A/B sublattices), the ground-state spin is $S = \tfrac12|N_A - N_B|$ (Lieb's theorem). A triangular zigzag GQD with $N$ atoms per edge has $|N_A-N_B| = N-1$ and therefore $N-1$ zero-energy states and a nonzero total spin. The 5-7 reconstruction destroys the bipartite character of the lattice, so the zero-energy states broaden and the magnetism disappears — consistent with the paper's conclusions.

Related: magnetism and correlations in fractionally filled degenerate shells [Güçlü et al., *PRL* 2009](https://doi.org/10.1103/physrevlett.103.246805); triangular graphene quantum rings [Potasz et al., *PRB* 2011](https://doi.org/10.1103/physrevb.83.174441); a review of the electronic and optical properties of semiconductor and graphene quantum dots [Sheng et al., *Front. Phys.* 2011](https://doi.org/10.1007/s11467-011-0200-5).

### 3.2 Excitons and biexcitons in CdSe nanocrystals

- Fine structure and size dependence of exciton and biexciton spectra [Korkusiński, Voznyy, Hawrylak, *PRB* 2010](https://doi.org/10.1103/physrevb.82.245304)
- Theory of highly excited nanostructures including Auger coupling: exciton–biexciton mixing [Korkusiński, Voznyy, Hawrylak, *PRB* 2011](https://doi.org/10.1103/physrevb.84.155327)
- Bandgap emission of magic-size Cd₃P₂ nanoparticles [Wang et al., *JPCC* 2009](https://doi.org/10.1021/jp907642b)

📘 Configuration interaction (CI) Hamiltonian:

$$H = \sum_i\varepsilon_i c_i^\dagger c_i + \frac12\sum_{ijkl}V_{ijkl}\,c_i^\dagger c_j^\dagger c_k c_l$$

The electron–hole **exchange** term splits the exciton into dark and bright states (fine structure); the **Auger coupling** term $\langle X|V|XX\rangle$ mixes single-exciton and biexciton configurations and is the theoretical basis for the later understanding of multiple exciton generation and Auger recombination ([01 §3.6](01-colloidal-quantum-dots.md)).

---

## 4. The bridge from the early work to the Sargent group

**[Voznyy, *J. Phys. Chem. C* 2011 — Mobile Surface Traps in CdSe Nanocrystals with Carboxylic Acid Ligands](https://doi.org/10.1021/jp205784g)** (sole author) is one of the last papers of the NRC period and also the starting point of the move into the surface chemistry of colloidal quantum dots: it combines the experience with "ligand–surface bonds + adsorbate migration" gained in the SAM work with the electronic-structure theory of nanocrystals developed at NRC; see [01 §3.1](01-colloidal-quantum-dots.md) for details.
