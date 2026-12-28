# 02 · Metal-halide perovskites: defects, dimensionality, and stability

> Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified.

Perovskites are one of Voznyy's most highly cited research areas (about 70 journal articles carry the PVK tag in the index). His role is mainly **DFT-based theoretical support**: explaining which defects are deep levels, why certain synthesis routes are "intrinsically trap-free," how organic spacer cations stabilize quasi-2D structures, and how dopants stabilize the cubic black phase of CsPbI₃. After starting his independent group in 2018, he has continued to study phase stability and lead-free systems as corresponding author.

---

## 1. Crystal chemistry

### 1.1 ABX₃ structure and tolerance factor 📘

Perovskite ABX₃: the B-site cation (Pb²⁺, Sn²⁺, Ge²⁺) and six halide anions X (I⁻/Br⁻/Cl⁻) form a corner-sharing network of [BX₆]⁴⁻ octahedra, and the A-site cation (Cs⁺, methylammonium MA⁺, formamidinium FA⁺) occupies the voids. Geometric stability is assessed with the **Goldschmidt tolerance factor** and the **octahedral factor**:

$$t = \frac{r_A + r_X}{\sqrt{2}\,(r_B + r_X)},\qquad \mu = \frac{r_B}{r_X}$$

Empirically, three-dimensional perovskites tend to form when $0.8 \lesssim t \lesssim 1.0$ and $0.44 \lesssim \mu \lesssim 0.90$. Estimates with Shannon radii ($r_{\mathrm{Pb}}=1.19$ Å, $r_{\mathrm{I}}=2.20$ Å):

| A cation | $r_A$ (Å) | $t$ | Room-temperature tendency |
|---|---|---|---|
| Cs⁺ | 1.88 | **0.85** | Non-perovskite "yellow phase" δ-CsPbI₃ (orthorhombic) |
| MA⁺ | ≈2.17 | 0.91 | Tetragonal/cubic perovskite |
| FA⁺ | ≈2.53 | 0.99 | Black phase α-FAPbI₃, but readily converts to the hexagonal δ phase |

📘 Hence **all-inorganic CsPbI₃ (bandgap ~1.7 eV, good thermal stability) thermodynamically prefers the yellow phase at room temperature**; the black phase is stable only at high temperature (above about 300 °C) and, after cooling, quickly reverts to the yellow phase in the presence of moisture. This is the starting point of the "phase stability" work in §4.

### 1.2 Electronic structure and defect tolerance 📘

- The valence band maximum (VBM) consists of **antibonding Pb 6s–I 5p states**, and the conduction band minimum (CBM) has mainly Pb 6p character.
- Because the VBM is antibonding, the levels created when "broken-bond" defects such as vacancies form tend to fall **inside the valence band or near the band edges** (shallow levels); this is what is known as "defect tolerance".
- But not all defects are shallow: **antisite defects (such as I on a Pb site, written $\mathrm{I_{Pb}}$)** and I interstitials can form deep levels.

### 1.3 Defect formation energy 📘

The formation energy of a charged defect $X^q$ in DFT (see [`docs/07`](07-dft-and-methods.md#defect) for details):

$$E_f[X^q] = E_{\text{tot}}[X^q] - E_{\text{tot}}[\text{bulk}] - \sum_i n_i\mu_i + q\,(E_F + E_{\text{VBM}} + \Delta V) + E_{\text{corr}}$$

where $\mu_i$ are the atomic chemical potentials, which are constrained by the growth conditions. For MAPbI₃:

$$\mu_{\mathrm{MA}} + \mu_{\mathrm{Pb}} + 3\mu_{\mathrm{I}} = \Delta H_f(\mathrm{MAPbI_3}),\quad \mu_{\mathrm{Pb}}+2\mu_{\mathrm{I}} < \Delta H_f(\mathrm{PbI_2}),\quad \mu_{\mathrm{MA}}+\mu_{\mathrm{I}} < \Delta H_f(\mathrm{MAI})$$

"I-rich" corresponds to $\mu_{\mathrm{I}}$ close to its upper limit, where **iodine-containing defects (I interstitials, $\mathrm{I_{Pb}}$ antisites) have low formation energies**; "I-poor" is the opposite.

---

## 2. Defect theory: Voznyy's theoretical explanations

### 2.1 Why chloride and lead acetate routes can produce trap-free perovskites

**[Buin et al., *Nano Lett.* 2014 — Materials Processing Routes to Trap-Free Halide Perovskites](https://doi.org/10.1021/nl502612m)** (Voznyy: 4th author, >800 citations) ✅

- Films grown under **I-rich conditions** tend to form a high density of **deep traps** (recombination centers).
- Using **chloride precursors** avoids the key defect — **I substituted on a Pb site (antisite)** — which is the culprit behind short diffusion lengths and poor device performance.
- **The lowest-energy surfaces are completely trap-free**, and electrons and holes remain very well delocalized, which helps explain why polycrystalline perovskite films perform so well.
- Films were made from a **lead acetate precursor** under I-poor conditions, and a long diffusion length of **600 ± 40 nm** was measured, confirming this picture.

### 2.2 Fullerenes passivate antisite defects and suppress hysteresis

**[Xu et al., *Nat. Commun.* 2015 — Perovskite–fullerene hybrid materials suppress hysteresis in planar diodes](https://doi.org/10.1038/ncomms8081)** (~1200 citations) ✅

- The first perovskite–PCBM hybrid solid made in a single step, with PCBM distributed uniformly at the grain boundaries.
- Theory and experiment show that **PCBM passivates the key PbI₃⁻ antisite defects**.
- PCBM is proposed to "bind" both the halide-rich antisites and the unincorporated halides, **suppressing electric-field-induced anion migration** — which is thought to be the root cause of J–V hysteresis and unstable diode behavior; conductive AFM reveals the memristive behavior of the perovskite films.

📘 Ion migration and hysteresis: the migration barrier of halide vacancies is about 0.1–0.6 eV; ions move on the time scale of a bias sweep (seconds), changing the built-in electric field → the forward- and reverse-scan J–V curves do not coincide. Ionic conductivity follows the Arrhenius relation $\sigma_{\text{ion}}T = A\exp(-E_a/k_BT)$.

### 2.3 Contact passivation: chlorine-capped TiO₂

**[Tan et al., *Science* 2017 — Efficient and stable solution-processed planar perovskite solar cells via contact passivation](https://doi.org/10.1126/science.aai9081)** (Voznyy: 3rd author, ~2400 citations, the second most cited paper in this collection) ✅

- A **chlorine-capped TiO₂ colloidal nanocrystal film** serves as the electron-selective layer, reducing interfacial recombination and strengthening interfacial binding.
- Low-temperature (<150 °C), fully solution-based processing; certified efficiencies of **20.1% (0.049 cm²)** and **19.5% (1.1 cm²)**.
- Devices with efficiencies >20%, operated continuously at the maximum power point under 1 sun, **retained 90% after 500 h** (97% after recovery in the dark).

### 2.4 Other defect engineering and device processing (co-authored by Voznyy)

| Strategy | Paper | Key points |
|---|---|---|
| Heterovalent doping (Bi³⁺/Au³⁺/In³⁺) | [Abdelhady, *JPCL* 2016](https://doi.org/10.1021/acs.jpclett.5b02681) ✅ | Exploits the **retrograde solubility** of perovskites (solubility falls as temperature rises) to incorporate trivalent cations in situ; Bi³⁺ gives about 300 meV of bandgap tuning, a $10^4$-fold increase in conductivity, and a switch in the sign of the majority carriers from positive to negative |
| Small isovalent ions suppress vacancies | [Saidaminov, *Nat. Energy* 2018](https://doi.org/10.1038/s41560-018-0192-2) | Introducing small-radius isovalent ions relieves lattice strain and suppresses vacancies, improving stability in air (⚠️ see the original paper for the specific ions) |
| Dipolar cations confer defect tolerance | [Tan, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-05531-8) | Screening by dipolar A-site cations in wide-bandgap perovskites |
| Amide-catalyzed phase-selective crystallization | [Kim, *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201706275) | Lowers the defect density of wide-bandgap perovskites |
| Perovskite seeded growth | [Zhao, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-04029-7) ✅ | The seeds act as both the Cs source and nucleation centers; stabilized efficiency **21.5%**, Voc **1.13 V**, FF > 80%; retains 60% after 140 h under 1 sun |
| In situ back-contact passivation | [Tan, *Adv. Mater.* 2019](https://doi.org/10.1002/adma.201807435) | Improves Voc and FF |
| Ultrathin 2D layers capping tin–lead grains | [Wei, *Adv. Mater.* 2020](https://doi.org/10.1002/adma.201907058) | Achieves both efficiency and stability |
| Film growth by converting an ALD seed layer | [Sutherland, *Adv. Mater.* 2014](https://doi.org/10.1002/adma.201403965) ✅ | A PbS seed layer is first grown by atomic layer deposition (ALD), then converted step by step into PbI₂ and CH₃NH₃PbI₃, inheriting the thickness control and conformality of ALD; the films show a gain coefficient of 3200 ± 830 cm⁻¹ |
| Crosslinked, remotely doped hole-extracting contact | [Xu, *Adv. Mater.* 2016](https://doi.org/10.1002/adma.201505630) ✅ | A polymerizable monomer and a crosslinking process were developed that do not damage the underlying perovskite; the crosslinked layer is band-aligned with the perovskite, and the free carriers it needs are supplied by "remote doping" from a high-work-function metal oxide layer at the top of the device; stability improves and hysteresis shrinks |
| Wide-bandgap mixed Br/Cl perovskites | [Comin, *J. Mater. Chem. C* 2015](https://doi.org/10.1039/c5tc01718a) ⚠️ | Structural, optical, and electronic properties of wide-bandgap lead halide perovskites; the OpenAlex abstract is a single sentence: the color of mixed Br/Cl lead-based perovskite films is tunable. See the original paper for details |
| B-site doping via anchoring ligands | [Yang, *JACS* 2019](https://doi.org/10.1021/jacs.9b02565) ✅ | B-site cations have far higher vacancy-diffusion activation energies than A- and X-site ions, so doping is slow and reaches low levels; a solution of metal carboxylates designed to anchor on the perovskite surface incorporates isovalent and heterovalent cations (Sn²⁺, Zn²⁺, Bi³⁺) rapidly at room temperature; reduced-dimensional perovskites are doped within 1 min, while in three-dimensional structures only surface adsorption occurs; the authors explain this by ammonium extraction and surface ion-pair substitution |

Disorder and transport (both co-authored by Voznyy):

- [Ashhab et al., *Sci. Rep.* 2017](https://doi.org/10.1038/s41598-017-09442-4) (Voznyy: 2nd author) ✅ added on-site energy disorder to a tight-binding model of lead halide perovskites and measured the spatial extent of the eigenstates with the inverse participation ratio: stronger disorder drives the eigenstates toward localization (possibly through a phase transition), but the disorder actually present in perovskites falls in the highly delocalized regime, consistent with their good transport despite inherent disorder. Electronic states in mixed-halide materials are more localized than in pure-halide ones and form extended bonding states less readily, which works against halide mixing.
- [Gong et al., *Nat. Commun.* 2019](https://doi.org/10.1038/s41467-019-09538-7) ✅: reported diffusion lengths in perovskite single crystals range from 3 μm to 3 mm. The authors epitaxially incorporated quenchers at different concentrations into single crystals and measured how the excited-state lifetime changes with quencher spacing, which gives mobility and diffusion length without contacts, avoiding the effects of contact resistance and high electric fields; different quencher concentrations give self-consistent results (within ±6%), and the diffusion length is 2.6 μm ± 0.1 μm.

📘 The inverse participation ratio $\mathrm{IPR} = \sum_i |\psi_i|^4$ (for a normalized wavefunction): a state spread uniformly over $N$ sites has $\mathrm{IPR} = 1/N$, and a state localized on a single site has an IPR of 1.

---

## 3. Reduced dimensionality: quasi-2D perovskites and energy funnels

### 3.1 Structure 📘

Ruddlesden–Popper quasi-2D perovskites $\mathrm{L}_2\mathrm{A}_{n-1}\mathrm{B}_n\mathrm{X}_{3n+1}$: bulky organic spacer cations L (e.g., phenethylammonium PEA⁺, butylammonium BA⁺) slice the octahedral framework into "quantum wells" $n$ layers thick.

- **Quantum confinement**: the well width is about $n\times 0.63$ nm, and the bandgap increases as $n$ decreases (≈2.4 eV for PEA₂PbI₄ with $n=1$, ≈1.6 eV for MAPbI₃ with $n=\infty$).
- **Dielectric confinement**: the organic layers have a low dielectric constant and screen weakly, so exciton binding energies can reach several hundred meV ($n=1$).
- **Stability**: the hydrophobic organic layers block moisture.

### 3.2 Ligand-stabilized reduced-dimensional perovskites

**[Quan et al., *JACS* 2016 — Ligand-Stabilized Reduced-Dimensionality Perovskites](https://doi.org/10.1021/jacs.5b11740)** (Voznyy: 4th author, ~1500 citations) ✅

- DFT shows that perovskites have a **low formation energy**, lower still in the presence of moisture, which explains their tendency to decompose back into their precursors.
- **PEA intercalation introduces substantial van der Waals interactions** and raises the formation energy → this should improve stability.
- Dimensionality is tuned continuously through the stoichiometry; this yielded **the first certified hysteresis-free planar perovskite solar cell, with a certified efficiency of 15.3%**, and the lifetime improved markedly.

📘 The more negative the formation energy $\Delta H_f = E[\mathrm{ABX_3}] - E[\mathrm{AX}] - E[\mathrm{BX_2}]$, the more stable the compound; van der Waals dispersion corrections (e.g., DFT-D3, vdW-DF) can contribute ~0.1 eV per formula unit of additional stabilization at organic–inorganic interfaces.

### 3.3 Energy funnels: concentrating excited states in a few emissive domains

- **[Yuan et al., *Nat. Nanotechnol.* 2016 — Perovskite energy funnels for efficient light-emitting diodes](https://doi.org/10.1038/nnano.2016.110)** (~2400 citations): in quasi-2D films, domains with different $n$ form an energy gradient, and the excitation energy is funneled step by step to the smallest-bandgap domains, which emit light (⚠️ see the original paper for the specific EQE values).
- **[Quan et al., *Nano Lett.* 2017 — Tailoring the Energy Landscape in Quasi-2D Halide Perovskites](https://doi.org/10.1021/acs.nanolett.7b00976)** ✅: the composition is tuned so that energy transfer **flows to the lowest-bandgap minority phase faster than it is lost to nonradiative centers**; the PLQY reaches **60%** under excitation of only **1.8 mW/cm²** (a ratio of 0.3 cm²/mW; the required excitation power is two orders of magnitude lower than in the previous best results); green LEDs reach an EQE of **7.4%** and a luminance of **8400 cd/m²**.
- **[Proppe et al., *JPCL* 2019 — Spectrally Resolved Ultrafast Exciton Transfer in Mixed Perovskite Quantum Wells](https://doi.org/10.1021/acs.jpclett.9b00018)** (Voznyy: 3rd author) ✅: ultrafast transient absorption and two-dimensional electronic spectroscopy follow the first few hundred femtoseconds after excitation: excitons "leak" from strongly confined to weakly confined quantum wells within **150 fs**, thanks to the strong spectral overlap and oriented alignment of neighboring wells; this energy transfer is orders of magnitude faster than charge transfer (tens to hundreds of picoseconds). Simulations of both Förster-type exciton transfer between wells and free-carrier charge transfer agree with the experiment, giving theoretical exciton transfer times of a few hundred femtoseconds (for the derivation of Förster transfer, see [`math/derivations.md#fret`](../math/derivations.md#fret)).
- **[Elkins et al., *JPCL* 2017 — Biexciton Resonances Reveal Exciton Localization in Stacked Perovskite Quantum Wells](https://doi.org/10.1021/acs.jpclett.7b01621)** ✅: double-quantum coherence spectroscopy probes how multiexciton states form and localize in quasi-two-dimensional MAₙ₋₁PbₙX₃ₙ₊₁: interwell biexciton excited states exist between the most strongly confined domains, showing that four-body Coulomb interactions couple neighbouring quantum wells electronically even though electron/hole hybridization is weak. Opposite to inorganic semiconductor quantum wells, the dephasing time drops faster as the wells get thicker, which indicates that exciton delocalization in low-dimensional perovskites is not limited by structural inhomogeneity.

📘 Rate equation for the funnel efficiency: with an energy-transfer rate $k_{\text{ET}}$ and a nonradiative rate $k_{\text{nr}}$, the fraction of excitations that reach the emissive domains is

$$\eta_{\text{funnel}} = \frac{k_{\text{ET}}}{k_{\text{ET}} + k_{\text{nr}}}$$

whereas in a single phase the PLQY is determined by the ABC recombination model:

$$\frac{dn}{dt} = G - An - Bn^2 - Cn^3,\qquad \text{PLQY}(n) = \frac{Bn}{A + Bn + Cn^2}$$

At low excitation $n$ is small, monomolecular trap recombination $A$ dominates, and the PLQY is low; the funnel **locally concentrates** the excited states in a few domains, which amounts to raising the effective $n$ in the emissive domains, so that even at low power bimolecular radiative recombination $B n$ can outcompete $A$.

### 3.4 Blue emission: the hardest color

| Paper | Key points |
|---|---|
| [Xing et al., *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-05909-8) ✅ | The choice of cation combination controls crystallization and the layer-thickness distribution, improving phase monodispersity; PLQY **88% (477 nm)**; **maximum luminance of 2480 cd/m² at 490 nm**, an order of magnitude above the previous quasi-2D blue record; stable color at high voltage |
| [Gong et al., *Nat. Mater.* 2018](https://doi.org/10.1038/s41563-018-0081-x) | Electron–phonon interaction and blue emission efficiency (⚠️ see the original paper for details) |
| [Wang et al., *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-020-17482-0) | A chelating agent controls the growth of CsPbBr₃ quantum wells |
| [Ma et al., *JACS* 2020](https://doi.org/10.1021/jacs.9b12323) | Chloride insertion–immobilization for narrowband, stable blue emission |
| [Dong et al., *Nat. Nanotechnol.* 2020](https://doi.org/10.1038/s41565-020-0714-5) | "Bipolar-shell" resurfacing of strongly confined perovskite QDs for blue LEDs (~860 citations, ⚠️ see the original paper for details) |
| [Liu et al., *JACS* 2022](https://doi.org/10.1021/jacs.1c12556) | Wide-bandgap perovskite QDs embedded in a perovskite matrix for sky-blue LEDs |
| [Yuan et al., *Nat. Photon.* 2019](https://doi.org/10.1038/s41566-019-0557-5) | (Not a perovskite) deep-blue LEDs based on edge-aminated carbon dots |

📘 Mixed-halide (Br/Cl) blue emitters undergo **halide segregation (the Hoke effect)** under illumination or an electric field; the Br-rich regions have a smaller bandgap, so the emission redshifts. This is why many of the works in the table above turn to **quantum confinement** rather than **composition** to tune the emission into the blue.

Another route to wider bandgaps is **octahedral distortion**: [Wang et al., *JPCL* 2020](https://doi.org/10.1021/acs.jpclett.0c02909) ✅ synthesized (4-Y-C₆H₄CH₂NH₃)₂PbI₄ (Y = H, F, Cl, Br, I) and then replaced the halogen with a –CF₃ group; the CF₃-substituted material has a bandgap about 0.16 eV larger than the halogen-substituted ones and emits blue light. XRD and DFT show that the blueshift comes from angular distortion of the PbI₄²⁻ octahedra, caused by repulsion between the trifluoromethyl groups on facing spacer cations. This route does not rely on mixed halides, so it avoids the phase-segregation problem described above.

### 3.5 Other functionalities
- Spin control in chiral quasi-2D perovskites [Long, *Nat. Photon.* 2018](https://doi.org/10.1038/s41566-018-0220-6).
- Quantum-confined Stark effect in layered perovskites mediated by the orientational polarizability of confined dipoles [Walters, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-06746-5).
- Linear electro-optic modulation [Sun, *Adv. Mater.* 2020](https://doi.org/10.1002/adma.202006368) and electro-optic modulation in metal-free perovskites [Gao, *ACS AMI* 2021](https://doi.org/10.1021/acsami.1c03406).
- Edge stabilization of reduced-dimensional perovskites [Quan, *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-019-13944-2); control of the quantum-well width distribution in quasi-2D perovskites [Proppe, *JACS* 2018](https://doi.org/10.1021/jacs.7b12551);
- ⚠️ A multifunctional molecular modulator for large-area perovskite LEDs [Wang, *Joule* 2020](https://doi.org/10.1016/j.joule.2020.07.002) (Voznyy: 10th author): OpenAlex has no abstract, so this summary rests on the title alone;
- ⚠️ A short article on efficient quasi-two-dimensional perovskite solar cells and LEDs, [Quan, *SPIE Newsroom* 2016](https://doi.org/10.1117/2.1201608.006639) (Voznyy: 4th author): no abstract is available, so only the title is listed.

---

## 4. Perovskite quantum dots and all-inorganic perovskite phases

### 4.1 Surface chemistry of CsPbX₃ quantum dots

- **[Yassitepe et al., *Adv. Funct. Mater.* 2016 — Amine-Free Synthesis of CsPbX₃ QDs](https://doi.org/10.1002/adfm.201604580)** ✅: perovskite QDs degrade during purification because **proton transfer between oleic acid and oleylamine** makes the ligands prone to detaching; using **quaternary ammonium halides** as precursors and capping with oleic acid alone enhanced colloidal stability and enabled the first inverted RGB perovskite QD LEDs based on a solution-processed polymer hole layer, raising the blue and green EQE 3-fold and 10-fold, respectively.
- **[Pan et al., *Adv. Mater.* 2016](https://doi.org/10.1002/adma.201600784)** ✅: a two-step ligand exchange replaces the long-chain ligands with **halide ion-pair ligands**, improving the EQE of green and blue LEDs.
- **[Kim et al., *ACS AMI* 2015](https://doi.org/10.1021/acsami.5b09084)** ✅: solution chemistry was developed that enables one-step centrifugal casting of dense, uniform perovskite nanocrystal films that retain bright PL.
- In situ inorganic ligand replenishment keeps the bandgap of mixed-halide QD solids stable [Wang, *Adv. Mater.* 2022](https://doi.org/10.1002/adma.202200854); bright, stable LEDs based on perovskite QDs embedded in a perovskite matrix [Liu, *JACS* 2021](https://doi.org/10.1021/jacs.1c02148).
- **[Castañeda et al., *ACS Nano* 2016](https://doi.org/10.1021/acsnano.6b03908)** (Voznyy: 5th author) ✅: ultrafast spectroscopy shows unusually strong Coulomb interactions between multiple excitons in cesium lead halide perovskite QDs, so biexcitons and trions emit only weakly, which may explain the low efficiency of early perovskite QD LEDs; in strong confinement the biexciton Auger lifetime scales linearly with QD volume, and it becomes sublinear once the size exceeds the Bohr radius and the QDs enter weak confinement (compare $\tau_{XX}\propto V$ in [01 §3.6](01-colloidal-quantum-dots.md)); at equal volume, Auger recombination is faster than in CdSe, and the biexciton binding energy reaches about 100 meV, three times that of CdSe QDs. The authors propose core–shell structures, especially type-II ones, to weaken band-edge Coulomb interactions.
- **[Kim et al., *Nano Energy* 2020](https://doi.org/10.1016/j.nanoen.2020.104985)** (Voznyy: 8th author) ✅ (OpenAlex has no abstract; the abstract comes from Semantic Scholar): the usual practice of replacing the long-chain ligands of CsPbI₃ QDs with formamidinium (FA) strips the hydrophobic protective layer and lets moisture in; with short, hydrophobic phenethylammonium (PEA) cations instead, infrared spectroscopy, ¹H NMR, and DFT calculations confirm that PEA binds only to the QD surface, leaving the QD size, all-inorganic composition, and dimensionality unchanged; the cells reach 14.1% efficiency and keep over 90% of their initial performance after 15 days in air.
- Voznyy's own conference talk: a first-principles study of the exciton fine structure of CsPbBr₃ perovskite QDs [nanoGe 2021](https://doi.org/10.29363/nanoge.nfm.2021.168).

### 4.2 QD-in-perovskite heteroepitaxy

**[Ning et al., *Nature* 2015 — Quantum-dot-in-perovskite solids](https://doi.org/10.1038/nature14563)**: PbS QDs are lattice-matched to MAPbI₃ and can be embedded epitaxially in a perovskite matrix, combining the infrared absorption/emission of the QDs with the excellent transport of the perovskite (⚠️ see the original paper for specific data). Follow-up work: perovskite shells [Yang, *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b03271), green perovskite nanocrystals embedded in a solid-state crystal matrix [Quan, *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201605945), near-infrared LEDs from QDs in layered perovskites [Gao, *Nat. Photon.* 2020](https://doi.org/10.1038/s41566-019-0577-1), and QD-in-perovskite field emission [García de Arquer, *Nat. Commun.* 2017](https://doi.org/10.1038/ncomms14757).

📘 Conditions for epitaxy: the lattice mismatch $f = (a_{\text{QD}} - a_{\text{host}})/a_{\text{host}}$ must be small enough (rock-salt PbS, $a=5.94$ Å, is close to the Pb–Pb distance of pseudocubic MAPbI₃, $a\approx6.3$ Å), and the facet orientations must match.

Follow-up work (all co-authored by Voznyy):

- [Yang et al., *ACS Photonics* 2017](https://doi.org/10.1021/acsphotonics.6b00865) (Voznyy: 2nd author) ✅: the three-dimensional perovskite matrix of the first dot-in-perovskite LEDs was unstable at practical operating voltages. Switching to a **two-dimensional perovskite** matrix, the authors performed in situ alkylammonium/alkylamine substitution during the QD ligand exchange to achieve two-dimensional perovskite passivation. A single deposition step gives a 40 nm active layer (more than 7 times thinner than the multistep first generation) and lowers the roughness from 31 nm to 3 nm; the best devices have a peak EQE >2%, a radiance of about 1 W sr⁻¹ m⁻², a breakdown voltage raised to 7.5 V, and use 10 times less material.
- [Yang et al., *JACS* 2015](https://doi.org/10.1021/jacs.5b10641) (Voznyy: 3rd author) ✅: perovskite surface ligands direct the oriented attachment and fusion of PbSe QDs into PbSe nanowires at mild temperatures: a perovskite ligand exchange first passivates the dots, then in situ ammonium/amine substitution with butylamine leaves the QDs clad in butylammonium lead iodide, which leads to PbSe nanowire superlattices in a two-dimensional perovskite matrix; the average spacing between adjacent nanowires matches the thickness of a single-layer two-dimensional perovskite.
- ⚠️ In 2021 Yu-Hao Deng published a Matters Arising in *Nature*, "Perovskite decomposition and missing crystal planes in HRTEM", and the original authors replied in [Ning et al., *Nature* 2021](https://doi.org/10.1038/s41586-021-03424-3) (Voznyy: 6th author). Neither item has an abstract; the only *Nature* paper the comment cites is Ning 2015 above, so that is presumably the paper being questioned (this is an inference); read the originals for the substance of the debate.

### 4.3 Stabilizing black-phase CsPbI₃ (Voznyy's independent group)

- **[Voznyy, *Joule* 2018 — Black and Stable: A Path to All-Inorganic Halide Perovskite Solar Cells](https://doi.org/10.1016/j.joule.2018.07.001)** (sole-authored commentary): discusses routes to stabilizing all-inorganic black-phase perovskites (⚠️ see the original paper for the specific arguments).
- **[Liu et al., *Nature* 2019 — Lattice anchoring stabilizes solution-processed semiconductors](https://doi.org/10.1038/s41586-019-1239-7)** (Voznyy: 8th author): ⚠️ based on the title and background knowledge of the field, "lattice anchoring" refers to the use of lattice-matched heterogeneous components to mutually stabilize metastable phases; see the original paper for the specific system.
- **[Pansa-Ngat et al., *Chem. Mater.* 2022 — Stereoelectronic Effect from B-Site Dopants Stabilizes Black Phase of CsPbI₃](https://doi.org/10.1021/acs.chemmater.2c03159)** (last/corresponding author) ✅:
    - A single dopant is difficult to incorporate into the lattice in large amounts → **dual doping** is proposed: introducing suitable amounts of **Ca²⁺ and Mn²⁺** simultaneously.
    - DFT reveals the importance of the **stereoelectronic effect of the dopants** for phase stability.
    - CaMn co-doped films **remain in the black phase for up to 16 days** at room temperature and 40–60% RH, whereas singly doped and undoped samples revert to the yellow phase **within seconds**.
- Bismuth-stabilized α-FAPbI₃ single crystals [Kundu, *ACS Mater. Lett.* 2022](https://doi.org/10.1021/acsmaterialslett.1c00778); conversely, the use of orthorhombic non-perovskite CsPbI₃ microwires to make stable X-ray detectors [Kundu, *Adv. Opt. Mater.* 2022](https://doi.org/10.1002/adom.202200516).
- Experimental and theoretical study of mixed ionic–electronic conduction in cesium metal halides before and after a solid–solid phase transition [Cheung & Voznyy, ECS 2025](https://doi.org/10.1149/ma2025-02602836mtgabs).

📘 Thermodynamics of phase stability: $\Delta G_{\alpha\to\delta}(T) = \Delta H - T\Delta S$. The black phase has higher entropy (its octahedral tilting and Cs vibrations are "softer"), so it is stable at high temperature; by changing $\Delta H$ (bond strength, octahedral distortion, stereoelectronic effects) or introducing strain, doping makes $\Delta G$ change sign near room temperature or raises the kinetic barrier of the phase transition.

---

## 5. Lead-free and novel perovskites

| System | Paper | Key points |
|---|---|---|
| High-throughput screening of lead-free perovskite-like materials | [Jain, Voznyy, Sargent, *JPCC* 2017](https://doi.org/10.1021/acs.jpcc.7b02221) | High-throughput DFT screening of lead-free candidates for optoelectronics |
| AgBi₂I₇ | [Kim, *Angew.* 2016](https://doi.org/10.1002/anie.201603608) | Photovoltaics based on pure cubic-phase iodobismuthate thin films |
| Rb₃Sb₂I₉ | [Johnston, *Adv. Opt. Mater.* 2019](https://doi.org/10.1002/adom.201901606) | Nanoparticles with narrow emission |
| 2D tin-based perovskites | [Yuan, *Sci. Adv.* 2020](https://doi.org/10.1126/sciadv.abb0253); [Voznyy, *Rare Metals* 2020](https://doi.org/10.1007/s12598-020-01402-8) | Color-pure red LEDs; the latter is a highlight written by Voznyy |
| Rb₂HfCl₆ double perovskite | [Wan, *Chem. Mater.* 2023](https://doi.org/10.1021/acs.chemmater.2c02673) | Bi³⁺ doping + Cs⁺ alloying enhance blue emission |
| Octahedral germanium perovskites | [Najarian, *Nature* 2023](https://doi.org/10.1038/s41586-023-06209-y) | Homomeric chains of intermolecular bonds "scaffold" octahedral Ge perovskites (⚠️ see the original paper for details) |
| 2D layered germanium halides | [VanOrman, *Adv. Mater.* 2025](https://doi.org/10.1002/adma.202419879) | Narrow-linewidth emission and weak exciton–phonon coupling |
| Review talk | [VanOrman … Voznyy, MATSUS 2026](https://doi.org/10.29363/nanoge.matsusfall.2026.277) | Lead-free halide perovskites for optoelectronic applications |

📘 Chemical challenges of lead-free substitution: Sn²⁺/Ge²⁺ are easily oxidized to the +4 state ($\mathrm{Sn^{2+}\to Sn^{4+}}$ produces p-type self-doping); Bi³⁺/Sb³⁺ are trivalent and require double perovskites $\mathrm{A_2B^+B^{3+}X_6}$ or low-dimensional structures to maintain charge neutrality, which often results in indirect bandgaps or strong localization.

---

## 6. High-throughput experimentation and data

- High-throughput exploration of composition-gradient films and their degradation mechanisms [Moradi, *Commun. Mater.* 2022](https://doi.org/10.1038/s43246-022-00235-5)
- High-throughput evaluation of the emission and structure of reduced-dimensional perovskites [Anwar, *ACS Cent. Sci.* 2022](https://doi.org/10.1021/acscentsci.2c00041)
- Inkjet-printed epitaxial perovskites [Sytnyk, *Adv. Funct. Mater.* 2020](https://doi.org/10.1002/adfm.202004612)

These works tie in with the [04 Machine learning](04-machine-learning-materials.md) research area: large-scale, standardized experimental data are a prerequisite for training materials models.

---

## 7. Takeaways

1. **"Growth conditions = chemical potentials = defect spectrum"**: the I-rich/I-poor analysis of Buin 2014 is the classic paradigm of perovskite defect chemistry.
2. **Dimensionality is a tuning knob**: spacer cations simultaneously tune stability (van der Waals), bandgap (quantum confinement), and the direction of energy flow (funnel).
3. **Phase stability is the central problem of all-inorganic perovskites**; after starting his independent group, Voznyy offered a viable solution with DFT + dual doping.
