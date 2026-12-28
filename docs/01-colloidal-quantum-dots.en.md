# 01 · Colloidal quantum dots: surface chemistry, traps, and optoelectronic devices

> Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified. All paper links are DOIs.

During his 2011–2018 tenure in Ted Sargent's Nanomaterials for Energy Group, Voznyy's most important contribution was **using first-principles calculations to connect the surface chemistry of colloidal quantum dots (CQDs) with their electronic structure**: which surface configurations produce trap states, how traps form dynamically upon charging, how the doping type is determined by stoichiometry, and where the Stokes shift comes from. These theories went on to guide a large body of experimental work on PbS CQD solar cells, LEDs, lasers, and infrared detectors (116 journal articles under the QD tag in this collection's index).

---

## 1. Why it matters

📘 CQDs are solution-synthesized semiconductor nanocrystals about 2–10 nm in diameter (PbS, CdSe, InAs, InSb, Ag₂Te, etc.) whose surfaces are capped with ligands. Their appeal lies in:

- **Tunable bandgap**: absorption and emission can be tuned by size all the way from the visible to the short-wave infrared (SWIR, 1–2.5 µm); the >1100 nm region, which silicon cannot cover, is especially important.
- **Solution processing**: they can be spin-coated, spray-coated, or inkjet-printed, which suits low-cost, large-area devices, and they can also be monolithically integrated with silicon CMOS readout circuits (infrared cameras).

But nanocrystals have an enormous surface-to-volume ratio (in a 3 nm PbS nanocrystal, about 1/3 of the atoms are at the surface), so **the surface determines everything**: unpassivated dangling bonds or the wrong surface stoichiometry create "trap states" in the bandgap, leading to nonradiative recombination, open-circuit voltage loss, and reduced mobility.

Milestones of the field's first 25 years (synthesis and assembly, optical and electrical properties, materials processing, optoelectronic applications) are reviewed in [Kim, Voznyy, Zhitomirsky & Sargent, *Adv. Mater.* 2013](https://doi.org/10.1002/adma.201301947) (Voznyy: 2nd author, >500 citations) ✅.

---

## 2. Chemistry principles

### 2.1 Quantum confinement 📘

In the effective-mass approximation, for a carrier confined to a sphere of radius $R$, the lowest energy level is

$$E_{1s} = \frac{\hbar^2 \pi^2}{2 m^* R^2}$$

Combining the electron, the hole, and their Coulomb interaction gives the **Brus equation** (for the derivation, see [`math/derivations.md#brus`](../math/derivations.md#brus)):

$$E_g(R) \approx E_g^{\text{bulk}} + \frac{\hbar^2\pi^2}{2R^2}\left(\frac{1}{m_e^*}+\frac{1}{m_h^*}\right) - \frac{1.786\,e^2}{4\pi\varepsilon_0\varepsilon_r R} - 0.248\,E^*_{\text{Ry}}$$

The exciton Bohr radius of PbS is about 18 nm, much larger than typical QD sizes, which places PbS QDs in the **strong-confinement** regime, so the bandgap is extremely sensitive to size:

$$\frac{\partial E_g}{\partial R} \approx -\frac{\hbar^2\pi^2}{\mu R^3} \quad\Rightarrow\quad \sigma_E \approx \left|\frac{\partial E_g}{\partial R}\right|\sigma_R = 2\,\Delta E_{\text{conf}}\,\frac{\sigma_R}{R}$$

This expression explains why **monodispersity** is so critical: a 5% size fluctuation in small QDs broadens the absorption peak by tens of meV (see the machine-learning synthesis work in §4.5).

### 2.2 Covalent bond classification of ligands (L/X/Z) 📘

| Type | Electrons | Examples | Role at the QD surface |
|---|---|---|---|
| **X-type** | 1 electron (bonds with a surface atom, each side contributing one electron; formally an anion) | carboxylate RCOO⁻, thiolate RS⁻, halides Cl⁻/Br⁻/I⁻ | compensates the positive charge of excess surface metal cations |
| **L-type** | 2-electron donor (neutral Lewis base) | amines RNH₂, phosphines R₃P | coordinates to empty orbitals of surface metal atoms |
| **Z-type** | 2-electron acceptor (neutral Lewis acid) | Pb(OOCR)₂, CdCl₂ | interacts with the lone pairs of surface chalcogenide anions |

PbS and CdSe nanocrystals are usually **metal-rich** (e.g., Pb:S > 1); the excess cation charge is compensated by X-type ligands, so that overall charge neutrality is maintained. This idea of "charge balance" is the starting point of Voznyy's doping model (§3.2).

What actually happens at the atomic scale in an inorganic ligand exchange? [Protesescu et al., *JACS* 2015](https://doi.org/10.1021/ja510862c) (Voznyy: 3rd author) ✅ took oleate-capped CdSe nanocrystals and thiostannates (K₄SnS₄, K₄Sn₂S₆, K₆Sn₂S₇) as a model system and combined solution ¹H NMR, solution and solid-state ¹¹⁹Sn NMR, far-infrared and X-ray absorption spectroscopy, elemental analysis, and DFT. After the X-type oleate-to-thiostannate exchange, the nanocrystals keep their **Cd-rich** stoichiometry: a stoichiometric CdSe core plus surface Cd adatoms, which are exactly the binding sites for the terminal S atoms of the thiostannates. SnS₄⁴⁻ and Sn₂S₇⁶⁻ keep a (distorted) tetrahedral SnS₄ geometry when bound, whereas Sn₂S₆⁴⁻, with its rigid Sn₂S₂ rings, is less stable in most solvents and adapts less well to the nanocrystal surface.

### 2.3 Halide and hybrid passivation

- 📘 Halide ions have small radii and can reach surface sites that long-chain organic ligands cannot access (e.g., the trenches between the (111)/(100) facets of PbS), forming stable Pb–X bonds with Pb.
- ⚠️ The representative work [Ip et al., *Nat. Nanotechnol.* 2012](https://doi.org/10.1038/nnano.2012.127) (Voznyy: 4th author, >1400 citations) proposed "hybrid passivation": first passivating with halide (Cl⁻) in solution and then performing a solid-state exchange with short organic ligands, which reduces the trap density. See the original paper for the specific efficiency figures.
- Companion work from the same period: all-inorganic CQD photovoltaics with solution-phase halide passivation [Ning et al., *Adv. Mater.* 2012](https://doi.org/10.1002/adma.201202942); air-stable n-type CQD solids [Ning et al., *Nat. Mater.* 2014](https://doi.org/10.1038/nmat4007); molecular halide passivation [Lan et al., *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201503657); a 10.6% certified efficiency from halide passivation controlled by solvent polarity [Lan et al., *Nano Lett.* 2016](https://doi.org/10.1021/acs.nanolett.6b01957) (✅ efficiency figure taken from the title).
- **Halide passivation and n-type doping at once** [Zhitomirsky et al., *Adv. Mater.* 2012](https://doi.org/10.1002/adma.201202825) ✅: in a controlled halide treatment under inert atmosphere, halide ions both passivate the surface and **substitute for surface chalcogen sites**, which turns the film n-type; the mobility reaches 0.1 cm² V⁻¹ s⁻¹, and the majority electron concentration can be tuned systematically between $10^{16}$ and $10^{18}$ cm⁻³. This is exactly the phenomenon that the "charge-orbital balance" model of §3.2 sets out to explain.
- **Pseudohalides** [Sun et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201700749) (Voznyy: 2nd author) ✅: pseudohalides are polyatomic analogues of halides; like halides, they bind strongly to the QD surface and can replace halogen atoms. Hybrid passivation with thiocyanate (SCN⁻) cut the trap-state density measured in field-effect transistors to a quarter of the control and lengthened carrier transport distances, which made possible the thickest CQD absorber layers of the time, with an EQE of 80% at the exciton peak.
- **Facet-specific passivation** [Kim et al., *Adv. Mater.* 2019](https://doi.org/10.1002/adma.201805580) ✅: large (narrow-gap, infrared) CQDs expose nonpolar (100) facets that small QDs do not have, so the surface chemistry of small QDs cannot simply be carried over. Passivating the (100) and (111) facets with different cations and anions improved colloidal stability and PLQY, brought the Stokes shift down to about 47 meV and the Urbach tail to about 29 meV (compare §3.5), raised the infrared photovoltaic efficiency by about 50% over the control, and gave an EQE of about 70% at the exciton peak.
- **Ligand choice for infrared CQDs** [Ip et al., *ACS Nano* 2015](https://doi.org/10.1021/acsnano.5b02164) (Voznyy: 4th author) ✅: a detailed-balance model first identified the best CQD bandgap for "topping up" the infrared absorption of silicon, thin-film, and solution-processed cells (exciton peak at 1.3 μm). Computational studies showed that QDs of this size need a different ligand strategy from PbS with a 0.95 μm bandgap: only short bromothiols applied in the solution phase keep the QDs from fusing during later solid-state processing while preserving a high density of states at the valence band edge for hole transport. The resulting cells had the highest AM1.5 efficiency of any solution-processed material with a bandgap below 1 eV at the time.
- **A general strategy for metal-cation passivation** [Thon et al., *ACS Nano* 2013](https://doi.org/10.1021/nn4021983) (Voznyy: 3rd author) ✅: Cd cations were already known to passivate surface chalcogen sites on PbS and lower the trap density; this paper extends solution-phase metal-cation passivation to many metals and links the choice of cation to the trap density of states in the film, the minority-carrier mobility, and the photovoltaic efficiency. The DFT-supported model: metals with the **shallowest electron affinities and the most adaptable surface bonding** remove both deep and shallow traps, even in submonolayer amounts. This matches the use of low-electron-affinity cations to stabilize the surface in §3.3.

---

## 3. Voznyy's theory contributions

### 3.1 The true origin of trap states: not as simple as "dangling bonds"

**[Voznyy, *J. Phys. Chem. C* 2011 — Mobile Surface Traps in CdSe Nanocrystals with Carboxylic Acid Ligands](https://doi.org/10.1021/jp205784g)** (sole author) ✅

- Performed ab initio calculations on realistic Cd-rich CdSe nanocrystals (with carboxylic acid X-type ligands).
- Found that **Cd and Se dangling bonds do not necessarily produce traps by themselves**; instead, traps may originate from the **ligands** and lie near the valence band maximum.
- Some ligands can **migrate** on the surface, accompanied by **spectral diffusion** of the trap levels → the first atomistic picture explaining fluctuations of emission wavelength/lifetime and **blinking**.

📘 Background: the conventional view holds that dangling bonds of undercoordinated atoms give rise to levels in the bandgap. Voznyy's conclusion holds because nanocrystal surfaces **reconstruct**: the lone-pair levels of Se dangling bonds usually fall within the valence band (in ionic semiconductors, the anion p states form the valence band), and the empty s orbitals of Cd fall within the conduction band; as long as the overall charge is balanced, they do not lie in the bandgap.

Experimental counterparts (all co-authored by Voznyy):

- [Katsiev et al., *Adv. Mater.* 2013](https://doi.org/10.1002/adma.201304166) ✅ measured the complete in-gap electronic structure of a family of PbS CQD solids directly by photoelectron spectroscopy; halide-passivated films show far fewer midgap states, in line with their clearly better device performance.
- [Carey et al., *ACS Nano* 2014](https://doi.org/10.1021/nn505343e) ✅ found that traps can also come from "impurities": solid-state ligand exchange can form a high-molecular-weight complex containing both lead oleate and the short conductive ligand; this poorly soluble complex ends up buried in the CQD active layer. An added acid treatment during film processing breaks it up and washes it away, lowering the series resistance and raising the fill factor of the cells.

### 3.2 The "charge-orbital balance" model of doping

**[Voznyy et al., *ACS Nano* 2012 — A Charge-Orbital Balance Picture of Doping in Colloidal Quantum Dot Solids](https://doi.org/10.1021/nn303364d)** (first author) ✅

Central claim: in CQD films of ionic semiconductors, **the doping type can be predicted by summing the oxidation states of every component (inorganic ions and organic ligands)**, largely independently of the microscopic bonding geometry. This was verified experimentally with field-effect transistors, Rutherford backscattering, and XPS, with carrier concentrations spanning $10^{16}$ to $>10^{18}\ \mathrm{cm^{-3}}$, and **reversible p ↔ n switching** was achieved by changing the stoichiometry.

Expressed as a formula (📘 a formalization of the idea in the abstract):

$$\delta = \sum_{\text{cations } i} N_i Z_i \;-\; \sum_{\text{anions } j} N_j |Z_j|, \qquad Z_{\mathrm{Pb}}=+2,\; Z_{\mathrm{S}}=-2,\; Z_{\mathrm{X^-}}=-1$$

- $\delta > 0$: the "excess" electrons from the cations have nowhere to go → they fill the conduction band → **n-type**.
- $\delta < 0$: electron deficit → holes appear in the valence band → **p-type**.
- Ideally, the carrier concentration is $|n-p| \approx |\delta| / V$.

Example: a Pb₁₄₀S₁₀₀ QD carrying 80 oleates (X-type): $\delta = 140\times2 - 100\times2 - 80 = 0$ → intrinsic. If only 60 X-type ligands remain after ligand exchange and no other anions compensate: $\delta=+20$ → 20 extra electrons per QD, strongly n-type (in practice partly compensated by traps/oxidation). ⚠️ This numerical example is illustrative, not data from the paper.

This framework explains why **iodide treatment gives n-type material** (I⁻ replaces O₂-related p-type dopants), why **PbS turns p-type on exposure to air** (oxygen/hydroxyl groups act as acceptors), and why **graded-doping** junctions can be made ([Ning et al., *Adv. Mater.* 2013 — Graded Doping](https://doi.org/10.1002/adma.201204502)).

Two experimental routes that control doping by "adding or removing electrons" with ligands and molecules (both co-authored by Voznyy):

- [Yuan et al., *Adv. Mater.* 2013](https://doi.org/10.1002/adma201302802) ✅: the design of the bidentate ligand that crosslinks the CQDs sets the net doping of the film, in a single processing ambient instead of switching atmospheres between steps; doping levels differing by an order of magnitude made a graded-doping cell possible that keeps both current and voltage high at the maximum power point.
- [Kirmani et al., *ACS Energy Lett.* 2016](https://doi.org/10.1021/acsenergylett.6b00429) ✅: **molecular doping** with a library of metal–organic complexes: complexes with low effective ionization energy give n-type solids, those with high electron affinity give p-type. Photoemission spectroscopy shows two regimes: at low concentration doping is efficient; at high concentration large surface dipoles also form and create energy barriers to carrier flow. P-doping the absorber in the low-concentration regime removes midgap electrons and raises the efficiency by 25% relative to undoped cells.

📘 Both fit the $\delta$ bookkeeping above: crosslinking ligands and molecular dopants both change the net number of electrons the QD gains or loses (⚠️ this is our reading; the abstracts do not put it this way).

### 3.3 Dynamic traps: traps can be "created" and "eliminated"

**[Voznyy et al., *J. Phys. Chem. Lett.* 2013 — Dynamic Trap Formation and Elimination in Colloidal Quantum Dots](https://doi.org/10.1021/jz400125r)** (first author) ✅

- PbS and CdSe QDs form surface defects in response to **being doped/charged**.
- Traps are **dynamic entities** — not the traditional "fixed levels that can be filled or emptied," but something that can be created and destroyed.
- Mechanism: the **formation or breaking of surface atomic dimers**; the bonding/antibonding levels of a dimer can fall into the bandgap.
- Solution: a class of **cations with low electron affinity** can stabilize the surface, suppress dynamic trap formation, and enable "trap-free doping."

📘 Intuitive picture: after an electron is added to a QD, if two neighboring surface anions (e.g., S–S) or cations (e.g., Cd–Cd) can lower the total energy by moving closer together to form a dimer, the system reconstructs spontaneously and "captures" the electron in the localized orbital of the dimer. This is similar to DX centers or self-trapped excitons in bulk semiconductors.

Temperature can "create" traps too: [Sabatini et al., *ACS Nano* 2019](https://doi.org/10.1021/acsnano.9b02834) ✅ asked why the continuous-wave (CW) lasing threshold of CQDs is so much higher than the femtosecond threshold, and found a subpicosecond recombination process that is very efficient at the temperatures reached under CW excitation. DFT and molecular dynamics simulations show that crystal defects whose energy levels fluctuate with thermal vibrations can protrude into the bandgap and become electronic traps when they are distorted enough at high temperature ("self-compensating defect traps"). Biaxially strained CQDs, which have a lower femtosecond threshold, produce less heat for a given transparency/gain level and so suffer less from this trapping; the authors also propose ways to design CQDs that avoid such traps. Compare with the dynamic traps above.

### 3.4 An atomistic model of fluorescence blinking

**[Voznyy & Sargent, *Phys. Rev. Lett.* 2014 — Atomistic Model of Fluorescence Intermittency of Colloidal Quantum Dots](https://doi.org/10.1103/physrevlett.112.157401)** ✅

- Counterintuitive conclusion: **surface vacancies actually increase the fluorescence yield** (relative to a vacancy-free surface).
- **Dynamic clustering** of vacancies temporarily switches off the fluorescence (the "off" state) → blinking.
- **Filling the vacancies** with foreign cations stabilizes them, suppressing blinking and raising the quantum yield — which explains experimental observations of the time (e.g., Cd-treated PbS and ZnS shells).

### 3.5 The Stokes shift puzzle

The difference between the absorption and emission peaks of PbS QDs (the Stokes shift) can reach ~200 meV, far larger than estimates based on dark–bright exciton splitting and vibrational relaxation. Voznyy proposed explanations at two levels in succession:

1. **[Voznyy et al., arXiv 2016 — Passivation-sensitive exciton finestructure produces excess Stokes shifts](https://doi.org/10.48550/arxiv.1608.05113)** ✅: the Stokes shift correlates with the **degree of surface passivation**; surface coupling **reorders and splits** the dark/bright transitions, increasing the Stokes shift even in the absence of deep traps; the work predicts that the Stokes shift of PbS can be eliminated by **controlling the core stoichiometry**.
2. **[Voznyy et al., *Nano Lett.* 2017 — Origins of Stokes Shift in PbS Nanocrystals](https://doi.org/10.1021/acs.nanolett.7b01843)** ✅: in polydisperse systems, **energy transfer** between QDs (driven mainly by **aggregation**) is sufficient to explain the excess Stokes shift; extreme dilution, high-viscosity solvents, or better dispersion essentially eliminate it. Conclusion: **ensemble polydispersity is the main source of the Stokes shift in solution**, and it carries over to the Stokes shift of films and to the **open-circuit voltage deficit** of solar cells.

📘 Math: the energy transfer follows the Förster mechanism (for the derivation, see [`math/derivations.md#fret`](../math/derivations.md#fret)),

$$k_{\text{FRET}} = \frac{1}{\tau_D}\left(\frac{R_0}{r}\right)^6,\qquad R_0^6 = \frac{9\ln 10\,\kappa^2\,\Phi_D\,J}{128\,\pi^5\,n^4\,N_A}$$

Aggregation reduces $r$ from ~100 nm in dilute solution to a contact distance of ~5 nm, so $k_{\text{FRET}}$ increases by a factor of about $20^6\approx 6\times10^7$; the excitation energy flows rapidly to the largest (smallest-bandgap) QD in the cluster, and the emission redshifts.

📘 Bandgap distribution and Voc loss: if the bandgap follows a Gaussian distribution with standard deviation $\sigma$, the open-circuit voltage in the radiative limit is lowered by about

$$\Delta V_{oc} \approx \frac{\sigma^2}{2 k_B T\, q}$$

For example, for $\sigma = 50$ meV, $\Delta V_{oc}\approx 48$ mV (300 K). This gives a quantitative basis for "better monodispersity → higher Voc."

Related commentary: **[Singh & Voznyy, *Chem* 2019 — It's a Trap! Fused Quantum Dots Are Undesired Defects in Thin-Film Solar Cells](https://doi.org/10.1016/j.chempr.2019.06.015)**: "fusion" between QDs during ligand exchange creates local small-bandgap regions that act as energy/charge traps. ⚠️ See the original paper for the detailed argument.

### 3.6 Magic-size clusters and core–shell structures

- **[Voznyy et al., *J. Phys. Chem. C* 2016 — Magic-Size CdSe Clusters with Complementary Passivation](https://doi.org/10.1021/acs.jpcc.5b10908)** ✅: DFT calculations on tetrahedral CdSe magic-size clusters about 1.5 nm in size (carboxylic and amine ligands): the ligands are packed extremely densely, and **every dangling bond is covered**; the binding of Z-type metal carboxylates depends strongly on excess amine; the computed absorption spectrum of Cd₃₅Se₂₀ agrees with experiment and resolves a **0.2 eV spin–orbit splitting** of the first exciton peak.
- Structure of sub-nanometer Cd₁₄Se₁₃ clusters [Bootharaju et al., *Chem* 2022](https://doi.org/10.1016/j.chempr.2022.06.025).
- Suppressing Auger recombination: atomic-scale design of CdSe/CdS core–shell structures [Jain et al., *Nano Lett.* 2016](https://doi.org/10.1021/acs.nanolett.6b03059); small-band-offset perovskite shells that extend the Auger lifetime [Quintero-Bermudez et al., *ACS Nano* 2017](https://doi.org/10.1021/acsnano.7b06363); graded alloying in InAs/CdSe/CdS [Sagar et al., *Chem. Mater.* 2020](https://doi.org/10.1021/acs.chemmater.0c01788).
- ⚠️ At the level of crystal structure: crystal symmetry breaking and vacancies in colloidal lead chalcogenide QDs [Bertolotti et al., *Nat. Mater.* 2016](https://doi.org/10.1038/nmat4661) (Voznyy: 7th author, about 150 citations). OpenAlex has no abstract for this paper, and the publisher's page could not be reached when we checked, so this summary rests on the title alone; see the original paper for methods and conclusions.
- Measuring the symmetry breaking: [Bertolotti et al., *Chemistry Squared* 2018](https://doi.org/10.28954/2018.csq.02.001) ✅ used synchrotron X-ray total scattering and a homo-core–shell model to analyze PbS CQDs made by the classic and the thiourea routes, finding a size-dependent elongation of up to 0.7% of one body diagonal of the cubic rock-salt structure, that is, a rhombohedral lattice deformation. The driving forces are attributed jointly to the oleate ligands (which cause surface tensile strain) and the Pb(II) lone pair; Pb displacements along [111] lie between 0.0 and 0.1 Å and depend on the synthesis conditions.
- The lattice under photoexcitation: [Krawczyk et al., *J. Phys. Chem. C* 2021](https://doi.org/10.1021/acs.jpcc.1c07064) ✅ used ultrafast electron diffraction to follow atomic motion in 2.4–8.7 nm PbS QDs after intense photoexcitation: short-range, nonthermal lattice distortions and disorder appear, stronger in smaller dots and weaker with chloride-containing surfaces than with organic ligands alone, which points to a surface origin. The disorder develops preferentially along the (100) directions, suggesting that localized charge is unevenly distributed between the {111} and {100} facet terminations.
- Even thick shells do not stop Auger-assisted trapping: [Jain et al., *J. Phys. Chem. Lett.* 2017](https://doi.org/10.1021/acs.jpclett.7b01503) (Voznyy: 2nd author) ✅ ran atomistic simulations of CdSe/CdS core–shell QDs up to 10 nm in total diameter: with 2 nm shells the trapping lifetime can be as short as 1 ps, and shells about 6 nm thick are needed to suppress trapping completely. The most efficient recombination channel passes through **shallow empty traps**, so it can be suppressed by filling the traps through doping or an external electrochemical potential. Conclusion: efficient emission requires surface traps to be eliminated completely, even in thick-shell QDs.
- Hierarchical self-assembly of clusters: [Han et al., *JACS* 2020](https://doi.org/10.1021/jacs.0c04764) ✅ used a rigid planar ligand with an aromatic ring and two binding sites to make 1.2 nm sulfur-bridged copper clusters. The primary structure is clockwise or counterclockwise chiral "cap" and "core" molecules, which combine into clusters; because of the C–H···π cap–core interaction, only two enantiomers form (secondary structure); alternating enantiomers self-assemble through hydrogen bonds into the tertiary structure. The clusters are air-stable, with Cu oxidation states ranging from Cu(0) to Cu(I). ⚠️ The related [Han et al., *Nat. Mater.* 2022](https://doi.org/10.1038/s41563-022-01223-3) (multiscale hierarchical structures from a nanocluster mesophase) has no available abstract, so only its title is listed here.

📘 Auger recombination: the bulk rate is $R_{\text{Auger}} = C\,n^3$; in QDs, the biexciton Auger lifetime is approximately proportional to volume, $\tau_{XX}\propto V$ ("universal volume scaling"). Softening the confinement potential (graded alloys, small-band-offset shells) can reduce the extent to which momentum conservation (the k-selection rule) is relaxed, and thereby slow down the Auger process.

---

## 4. Device principles: from QDs to devices

### 4.1 Charge transport in CQD solids 📘

Charges move between QDs by tunneling-mediated hopping. Two rate models are commonly used:

- **Miller–Abrahams**: $\nu_{ij} = \nu_0\, e^{-2\beta d_{ij}}\,\exp\!\left(-\frac{\max(\Delta E_{ij},0)}{k_BT}\right)$, where $d$ is the inter-QD spacing (set by the ligand length) and $\beta$ is the tunneling decay constant.
- **Marcus**: $k = \frac{2\pi}{\hbar}|H_{ab}|^2\frac{1}{\sqrt{4\pi\lambda k_BT}}\exp\!\left[-\frac{(\Delta G+\lambda)^2}{4\lambda k_BT}\right]$.

The mobility is $\mu = qD/(k_BT)$ (Einstein relation); for a three-dimensional cubic lattice, $D = a^2 k/6$; and the diffusion length is $L_D = \sqrt{D\tau}$.

This yields three "levers" for device design — **all of which appear in papers Voznyy co-authored**:

| Lever | Quantity | Representative papers |
|---|---|---|
| Shorten the ligands (reduce $d$) | $e^{-2\beta d}$ | organic–inorganic hybrid inks [Liu, *Nat. Mater.* 2016](https://doi.org/10.1038/nmat4800); acid-assisted ligand exchange [Jo, *Nano Lett.* 2018](https://doi.org/10.1021/acs.nanolett.8b01470) |
| Reduce energetic disorder (reduce $\Delta E$) | monodispersity, no aggregation | 2D matrix engineering [Xu, *Nat. Nanotechnol.* 2018](https://doi.org/10.1038/s41565-018-0117-z); monolayer perovskite bridges [Sun, *Joule* 2020](https://doi.org/10.1016/j.joule.2020.05.011) |
| Reduce traps (increase $\tau$) | passivation | record diffusion length through mutual passivation [Carey, *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201405782); fewer traps through ligand-assisted reconstruction [Sun, *Nano Lett.* 2020](https://doi.org/10.1021/acs.nanolett.0c00638) |

For the concept of a "mobility-invariant regime," see [Zhitomirsky et al., *Nat. Commun.* 2014](https://doi.org/10.1038/ncomms4803); for a method of measuring the diffusion length, see [Zhitomirsky et al., *ACS Nano* 2013](https://doi.org/10.1021/nn402197a). Comprehensive review: **[Voznyy et al., *Nat. Rev. Mater.* 2017 — Engineering charge transport by heterostructuring solution-processed semiconductors](https://doi.org/10.1038/natrevmats.2017.26)** (first author).

Measuring and improving transport directly (all co-authored by Voznyy):

- [Proppe et al., *Nano Lett.* 2018](https://doi.org/10.1021/acs.nanolett.8b03020) (OpenAlex lists Voznyy as one of the corresponding authors) ✅: small-bandgap QDs placed at a known spacing in a larger-bandgap QD matrix act as "acceptors", and ultrafast transient absorption (rather than PL, which is often weak in strongly coupled films) directly measures how fast excitations reach them. Metal-halide-exchanged PbS QD solids (the kind used in 12%-efficient cells) reach a record diffusion length of about 300 nm, with interdot hopping in 8 ps after photoexcitation; solids made of smaller QDs (about 3.2 nm in diameter) show 5 times faster interdot charge transfer and 10 times lower trap density than those of larger QDs (about 5.5 nm).
- [Carey et al., *ACS AMI* 2015](https://doi.org/10.1021/acsami.5b06890) ✅: combining the advantages of solid-state and solution-phase ligand exchange, a medium-length thioamide ligand that is cleaved in a single chemical treatment gives QD solids whose uniformly close-packed domains are 3 times larger than in ligand-exchanged films.
- [Biondi et al., *Adv. Mater.* 2021](https://doi.org/10.1002/adma.202101056) (OpenAlex lists Voznyy as one of the corresponding authors) ✅: as-synthesized QDs touch at randomly oriented facets, which limits interdot coupling; reconstructing the QD surfaces in the colloidal phase makes the dots prefer to couple through (100):(100) facets and raises the hole mobility 10 times. The resulting photodiodes reach 70% EQE at 1550 nm (vs 45% for the control) and a specific detectivity $D^*$ > 10¹² Jones, and a 0.01 mm² device responds in 7 ns, the fastest among solution-processed short-wave infrared detectors at the time.

### 4.2 Photovoltaics 📘

$$J(V) = J_0\left(e^{qV/n k_BT}-1\right) - J_{\text{ph}},\qquad V_{oc} = \frac{n k_BT}{q}\ln\!\left(\frac{J_{sc}}{J_0}+1\right),\qquad \text{PCE} = \frac{J_{sc}V_{oc}\,FF}{P_{\text{in}}}$$

Shockley–Queisser limit: for the derivation, see [`math/derivations.md#sq`](../math/derivations.md#sq). The main losses in CQD cells are the $V_{oc}$ deficit (traps and the bandgap distribution, see §3.5) and a $J_{sc}$ limited by the trade-off between diffusion length and absorption depth.

Evolution of device architectures (all co-authored by Voznyy): depleted heterojunction → graded doping [Ning 2013](https://doi.org/10.1002/adma.201204502) → n-type inks [Ning, *ACS Nano* 2014](https://doi.org/10.1021/nn503569p) → double-sided junctions [Liu, *Adv. Mater.* 2016](https://doi.org/10.1002/adma.201506213) → bulk homojunctions [Choi, *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-019-13437-2) → multilayer devices from orthogonal inks [Lee, *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-020-18655-7); infrared/tandem: mixed-QD cells [Yang, *Nat. Commun.* 2017](https://doi.org/10.1038/s41467-017-01362-1), multi-bandgap QD ensembles [Sun, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-06342-7), perovskite/CQD tandems [Manekkathodi, *J. Mater. Chem. A* 2019](https://doi.org/10.1039/c9ta11462a), thermophotovoltaics [Kiani, *ACS Energy Lett.* 2016](https://doi.org/10.1021/acsenergylett.6b00314).

Interfaces, transport layers, and manufacturing (all co-authored by Voznyy):

- **Robust self-assembled monolayers** [Kim et al., *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b03677) ✅: a self-assembled monolayer (SAM) can shift interfacial energy levels locally, but it has to survive the many solvent and ligand treatments needed to build a CQD solid. The authors deposited and firmly anchored an aromatic SAM (R-SAM) in a water-free environment, then matched the band alignment of the rectifying interface to the quantum-confined electronic levels of the QDs, reaching a then-record CQD photovoltaic efficiency of 10.7% with better reproducibility than the control.
- **Chloride-passivated ZnO electron-transport layer** [Choi et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201702350) (OpenAlex lists Voznyy as one of the corresponding authors) ✅: the best CQD cells use ZnO as the electron-transport layer, but its surface defects and unfavorable band alignment limit the devices. Treating presynthesized ZnO nanoparticles with a chloride salt that dissolves in organic solvents lowered the surface trap density, improved the band alignment, and enhanced charge extraction: best efficiency 11.6%, average 11.4 ± 0.2%.
- **Manufacturing in humid air** [Kirmani et al., *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201801661) ✅: humidity hinders the oxygen doping that the hole-transport layer needs during fabrication in air, which lowers efficiency. One simple added oxygen-doping step makes the result independent of seasonal humidity: cells with PCE > 10% were printed at high humidity at industrially viable speeds, using a small fraction of the usual amount of ink, and stayed stable in air for over a year.
- **A single-step QD ink** [Fischer et al., *Adv. Mater.* 2013](https://doi.org/10.1002/adma.201302147) ✅: exchanging the ligands in solution for short, transport-compatible ones gave 1-thioglycerol-capped PbS QDs dispersed in dimethyl sulfoxide (PLQY 24%), which can be coated over large areas in a single step without losses; a proof-of-concept cell reached 2.1% efficiency.
- ⚠️ **CQD/organic hybrid cells** [Baek et al., *Nat. Energy* 2019](https://doi.org/10.1038/s41560-019-0492-1) (Voznyy: 6th author): OpenAlex has no abstract. Judging by the title, a near-infrared-sensitizing small molecule acts as a mediator in hybrid cells made of CQDs and organic materials; see the original paper for data.
- **Synergistic doping of a fullerene electron-transport layer** [Yuan et al., *Adv. Mater.* 2014](https://doi.org/10.1002/adma.201404411) (Voznyy: 2nd author) ✅: the authors first located the performance-limiting recombination in the best CQD cells of the time at the TiO₂:CQD junction, then inserted a heavily n-doped PCBM layer at that heterointerface to maintain the depletion region and allow efficient current extraction, reaching a record overall efficiency of 8.9%.
- **An electron-transport layer that needs no UV activation** [Choi et al., *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201801720) ✅: ZnO has a low carrier density and must be "activated" by UV light, which rules out CQD cells behind perovskite or silicon in a tandem. In sol–gel Al/Cl hybrid-doped ZnO (CAZO), heterovalent Al doping gives strong n-type character and Cl surface passivation improves the band alignment for electron extraction; at wavelengths beyond the silicon bandgap the EQE reaches 73%, adding 0.92% of infrared power conversion efficiency without UV activation, whereas conventional ZnO devices add less than 0.01 percentage points under the same conditions.
- **Top and bottom surfaces of polymer films** [Zhong et al., *J. Mater. Chem. A* 2022](https://doi.org/10.1039/d1ta09544g) ✅: the top and bottom surfaces of conjugated polymer films differ in aggregation state; using one or the other to build heterojunction interfaces in organic and CQD photovoltaics changes the device figures of merit markedly (the abstract is only two sentences long, so see the paper for details).
- **Continuous operation at the maximum power point in air** [Choi et al., *Adv. Mater.* 2020](https://doi.org/10.1002/adma.201906497) ✅: earlier CQD stability reports covered only dark storage or illuminated operation under inert atmosphere; under continuous operation in air, both the QDs and their surface passivation oxidize rapidly. Extra potassium iodide (KI) on the QD surface acts as a shielding layer: unencapsulated devices keep >80% of their initial efficiency after 300 h of continuous operation in air, whereas devices without KI lose as much within 21 h. KI also improves passivation, giving 12.6% efficiency (vs 11.4% for the control).

Infrared CQD inks and tandems (all co-authored by Voznyy). Silicon and perovskites do not absorb beyond 1100 nm, so small-bandgap CQDs can serve as a rear cell that "tops up" the infrared, but ligand exchange and film formation are harder for large QDs:

- [Kiani et al., *Appl. Phys. Lett.* 2016](https://doi.org/10.1063/1.4966217) ✅: infrared CQD cells had relied on a wasteful and complex layer-by-layer process; a fast-drying solvent mixture for metal-iodide-capped CQDs deposits absorber layers with a bandgap of about 1 eV, >200 nm thick and with a mean roughness <1 nm, in a single step. The cells are air-stable, with 3.5% efficiency under the full solar spectrum and 0.4% through a simulated silicon-cell filter.
- [Fan et al., *ACS AMI* 2017](https://doi.org/10.1021/acsami.7b11449) (Voznyy: 3rd author) ✅: inks of infrared-bandgap CQDs tend to agglomerate and fuse during solution exchange. Oleic acid is first exchanged for a mix of medium-chain ammonium and chloride ligands, and the surface is then "re-shelled" with short halides and pseudohalides that allow transfer to a polar solvent; the exciton peak stays sharp, and the efficiency behind a silicon filter is 0.76 percentage points, 1.9 times that of earlier single-step solution-processed infrared CQD cells.
- [Jo et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201703627) (OpenAlex lists Voznyy as one of the corresponding authors) ✅: energy disorder from polydispersity limits $V_{oc}$, and ligand exchange and film assembly make this broadening worse. Adding reactivity-engineered additives to the solution exchange, with more of the less reactive species, prevents QD fusion and etching; for films with an exciton peak at 1.28 eV, $V_{oc}$ is 0.7 V (vs 0.61 V for the control) and the efficiency 10.9% (vs 10.1%).
- [Kim et al., *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201803830) (Voznyy: 3rd author) ✅: the best CQD cells suffer recombination in the quasi-neutral region near the back hole-extracting junction; graded architectures widen the depletion region at the back junction, but the solvents used for the best materials are not orthogonal. Butylamine, a neutral donor ligand acting as a phase-transfer catalyst, gives a CQD ink that is stable in nonpolar solvents, which makes the graded architecture and an engineered back-junction band alignment possible; infrared cells with a bandgap of about 1.3 eV reach 12.3% efficiency. About 1 eV CQDs behind a 1.58 eV perovskite filter add 5 percentage points, the largest addition from a solution-processed active layer, a path to more than 23% in four-terminal tandems.
- [Liu et al., *ACS Energy Lett.* 2019](https://doi.org/10.1021/acsenergylett.9b00388) ✅: conventional ligand exchanges fail for CQDs larger than 4 nm in diameter that absorb well beyond the silicon bandgap; short-chain carboxylates act as a "steric-hindrance controller" and lower the net energy barrier for replacing the original ligands with lead halide anions. The exchange is more complete, packing denser, and monodispersity better; the trap density is half that of the best earlier exchange, and the infrared photon-to-electron conversion efficiency at the exciton peak is a record.
- [Zhao et al., *Nano Energy* 2019](https://doi.org/10.1016/j.nanoen.2019.103876) (Voznyy: 3rd author) ✅ (OpenAlex has no abstract; the abstract comes from Semantic Scholar): solution-phase exchange combines ligand exchange and phase transfer, two processes with very different rates, and the authors hypothesized that the mismatch disrupts the surface and leaves unpassivated sites. Using highly concentrated alkane-capped CQD solutions, exchange and phase transfer finish in seconds instead of minutes or hours: PLQY rises from 22% to 32%, the band tail narrows from 38 meV to 17 meV, $V_{oc}$ is 0.670 V (vs 0.650 V for the control), and the efficiency 12.1% (vs 11.0%).

### 4.3 Light emission: LEDs and lasers 📘

Decomposition of the LED external quantum efficiency:

$$\text{EQE} = \gamma_{\text{balance}} \times \eta_{\text{rad}} \times \chi_{\text{spin}} \times \eta_{\text{out}}$$

Lasing: stimulated emission requires population inversion. For $g$-fold degenerate band-edge states, the threshold requires an average number of excitons per QD of $\langle N\rangle > g/2$; the PbS band edge is 8-fold degenerate (including spin and 4 L valleys) → $\langle N\rangle > 4$, while Auger recombination depletes multiexcitons within ~100 ps, which is precisely why CQD lasing is difficult. Related: microsecond-sustained lasing [Adachi, *Nat. Commun.* 2015](https://doi.org/10.1038/ncomms9694); **continuous-wave lasing in CQD solids via facet-selective epitaxy** [Fan et al., *Nature* 2017](https://doi.org/10.1038/nature21424); high-brightness CQD LEDs via chlorination [Li, *Nat. Photon.* 2018](https://doi.org/10.1038/s41566-018-0105-8); efficient near-infrared QD LEDs [Gong, *Nat. Photon.* 2016](https://doi.org/10.1038/nphoton.2016.11); **efficient LEDs from QD self-assembly assisted by dipole–dipole interactions** [Xu et al., *Nat. Photon.* 2024](https://doi.org/10.1038/s41566-023-01344-4).

- **Nanoplatelet LEDs with continuously tunable emission** [Fan et al., *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b01233) ✅: colloidal nanoplatelets (quasi-two-dimensional quantum wells) have PL linewidths of about 10 nm, the narrowest known, but their emission wavelength can change only in discrete steps with the number of atomic layers. Alloying CdSe nanoplatelets with CdS tunes the emission continuously while keeping atomic-level thickness control; the LEDs turn on below the bandgap (2.1 V for a device emitting at 2.4 eV), and their electroluminescence FWHM of about 12.5 nm was the narrowest among colloidal semiconductor LEDs at the time.
- **QD-plasmon lasing with controllable polarization** [Guan et al., *ACS Nano* 2020](https://doi.org/10.1021/acsnano.9b09466) ✅: conformally coating Ag nanoparticle lattices with CdSe-CdS core–shell QD films creates hybrid waveguide–surface lattice resonance (W-SLR) modes; the band edges of these modes at nonzero wavevectors give directional lasing, and the QD film thickness decides whether the polarization is radial or azimuthal.
- **All-QD infrared LEDs** [Yang et al., *ACS Nano* 2015](https://doi.org/10.1021/acsnano.5b05617) (Voznyy: 2nd author) ✅: the hole-transport, electron-transport, and emitting layers are all made of quantum-tuned CQDs, with the bandgap and band position of each layer tailored; emission can be tuned from 1220 to 1622 nm, and devices emitting at 1350 nm reach a peak EQE of 1.6% with a turn-on voltage as low as 1.2 V, better than earlier all-inorganic CQD LEDs.
- **Engineering the lasing direction** [Guan et al., *Nano Lett.* 2020](https://doi.org/10.1021/acs.nanolett.9b05342) ✅: again with CdSe-CdS core–shell QDs conformally coated on square arrays of Ag nanoparticles, W-SLRs near the Δ point of the Brillouin zone provide the optical feedback, and gain in the CdS shells gives lasing at off-normal angles. Changing the lattice period lets other high-symmetry points (Γ or M) overlap with the shell emission, which tunes the lasing direction; thicker QD layers add higher-order W-SLR modes and widen the choice of emission angles.
- **Asymmetric strain for more directional emission** [Yang et al., *Sci. Adv.* 2022](https://doi.org/10.1126/sciadv.abl8219) (OpenAlex lists Voznyy as one of the corresponding authors) ✅: QD LEDs already have internal quantum efficiencies close to 100%, so further gains in external quantum efficiency must come mainly from better light out-coupling. Growing an **asymmetric compressive shell** lifts the band-edge degeneracy so that excitons with an in-plane dipole moment dominate; back-focal-plane imaging gives an in-plane dipole fraction of 88%, well above the 70% of conventional hydrostatically strained QDs.
- **Color conversion at kilowatts per square centimeter** [Wang et al., *Chem. Mater.* 2017](https://doi.org/10.1021/acs.chemmater.7b00164) ✅: at high brightness, Auger recombination lowers the multiexciton PLQY. A thin-shell CdSe/CdS design reduces the absorption cross section at the excitation wavelength and thus Auger losses; a thin ZnS layer on top acts as a higher conduction-band barrier; and a silica matrix separates the QDs and suppresses interdot energy transfer. The film PLQY at low excitation rises from 20% to 65%; under 1 kW/cm² excitation the PLQY stays >50% and the absolute power conversion efficiency is 28%, the highest reported for QDs under intense illumination.

### 4.4 Infrared photodetectors (III–V and heavy-metal-free QDs) 📘

$$\mathcal{R} = \text{EQE}\frac{q\lambda}{hc},\qquad D^* = \frac{\mathcal{R}\sqrt{A\,\Delta f}}{i_n},\qquad \text{NEP} = \frac{i_n}{\mathcal{R}}$$

Because of RoHS requirements (restricting Pb, Cd, and Hg), recent work has shifted toward **InAs/InSb/Ag₂Te**:

- III–V CQDs for fast near-infrared detection [Sun et al., *Adv. Mater.* 2022](https://doi.org/10.1002/adma.202203039)
- Halide-driven control of InSb synthesis [Muhammad et al., *Adv. Mater.* 2023](https://doi.org/10.1002/adma.202306147)
- Removal of InSb surface oxides with dicarboxylic acids [Zhang et al., *Angew.* 2024](https://doi.org/10.1002/anie.202316733)
- Uniform InSb growth by controlling metal-halide reactivity [Imran et al., *Adv. Mater.* 2025](https://doi.org/10.1002/adma.202420273)
- Highly monodisperse Ag₂Te QDs enabled by zinc halides [Yuan et al., *Nano Energy* 2025](https://doi.org/10.1016/j.nanoen.2025.111026)
- InSb QD SWIR detectors with orthogonal passivation of polar facets [Hu et al., *Adv. Mater.* 2026](https://doi.org/10.1002/adma.75563)
- Voznyy's own conference talk: improving the monodispersity of In-based III–V QDs and oxide removal [MATSUS 2025](https://doi.org/10.29363/nanoge.matsusspring.2025.523)
- Monodisperse InSb QDs through reversible dissolution [Dinic et al., *JACS* 2026](https://doi.org/10.1021/jacs.6c18284) (details below)

📘 Challenges of III–V QDs: strong covalency (In–Sb/As bonds), highly reactive precursors, and nucleation and growth that are hard to separate; surfaces that readily oxidize to form oxide layers such as In₂O₃ (traps); and the polar facets (111)In and (111)Sb, which require different passivation strategies ("orthogonal passivation").

**[Dinic et al., *JACS* 2026 — Reversible Dissolution of Covalent III–V Nanocrystals Enables Monodisperse InSb Quantum Dots](https://doi.org/10.1021/jacs.6c18284)** (published online 2026-12-07, Voznyy: 5th author) ✅ takes on the difficulty named above, that nucleation and growth are hard to separate:

- III–V covalent bonds are usually thought to be strong and growth irreversible, so nucleation–growth models that involve "dissolution" are rarely considered; this paper finds that **excess In-based Z-type ligands act as a chemical etchant**, enlarging the critical nucleus and reducing the number of nuclei;
- monomer therefore goes to fewer growth sites, so larger QDs grow without raising the temperature;
- using absorbance as a proxy for particle concentration, the authors observed monomer depletion; when dissolution is present, monomer depletion triggers **Ostwald ripening**, a route to polydispersity besides continuous nucleation and particle coalescence;
- raising the InCl₃ concentration in the precursor solution allows further growth without entering the Ostwald-ripening regime, giving highly monodisperse InSb CQDs with a bandgap corresponding to about 1400 nm at a growth temperature of 245 °C.

📘 In terms of the classical nucleation theory of §4.5, $r^* = 2\gamma V_m/(k_BT\ln S)$: etching lowers the effective supersaturation $S$ of the solution, so $r^*$ grows, the nucleation barrier rises, and fewer nuclei form. This is only a schematic reading of the mechanism above (⚠️ inferred; the abstract contains no such formula); for the derivation, see [`math/derivations.md#nucleation`](../math/derivations.md#nucleation).

CQDs can also serve as gas sensors: [Liu et al., *Adv. Mater.* 2014](https://doi.org/10.1002/adma.201304366) (Voznyy: 3rd author) ✅ built flexible NO₂ sensors from solution-processed PbS CQDs on paper substrates, with high sensitivity, fast response, and full recovery at room temperature; the authors attribute this to easy access of gas molecules to the QD surface once the surface ligands are removed, and to a suitable binding energy between NO₂ and PbS CQDs.

Device structures for PbS CQD infrared detectors (all co-authored by Voznyy; for fast detectors based on facet coupling, see §4.1):

- **Quantum funnels** [Kim et al., *Nat. Commun.* 2015](https://doi.org/10.1038/ncomms8772) ✅: centrifugal casting, widely used for composites, was applied to nanoparticles ("centrifugal colloidal casting") to make the first bandgap-graded nanoparticle films in a single step: the QDs stack in order of bandgap, and carriers "funnel" efficiently toward the lowest-energy layer. The result was the first quantum-gradient photodiode made in a single deposition step; thanks to the gradient-enhanced electric field, its normalized detectivity was the highest of any CQD detector at the time.
- **The silicon/CQD heterojunction** [Masala et al., *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201503212) ✅: a heterojunction between crystalline silicon and CQDs, with a special interface modification that overcomes the inherent band mismatch between the two semiconductors, collects the infrared photocarriers generated in the CQD film efficiently and yields a sensitive near-infrared detector.

### 4.5 ML-guided synthesis

**[Voznyy et al., *ACS Nano* 2019 — Machine Learning Accelerates Discovery of Optimal Colloidal Quantum Dot Synthesis](https://doi.org/10.1021/acsnano.9b03864)** (first author, about 200 citations) ✅

- Uses "ML-in-the-loop" to learn from existing experimental data and propose the next batch of experimental parameters, ultimately pointing to the synthesis region that yields PbS QDs of record monodispersity.
- Key chemical finding: adding **oleylamine, a growth-slowing precursor**, allows **nucleation to prevail over growth**.
- Results: PbS with a record large bandgap (exciton peak at **611 nm**, HWHM **145 meV**); HWHM of **55 meV** at 950 nm and **24 meV** at 1500 nm, better than the previous best of 75 and 26 meV.

📘 Classical nucleation theory (LaMer mechanism):

$$\Delta G(r) = -\frac{4}{3}\pi r^3\,\frac{k_BT\ln S}{V_m} + 4\pi r^2\gamma,\quad r^* = \frac{2\gamma V_m}{k_BT\ln S},\quad \Delta G^* = \frac{16\pi\gamma^3V_m^2}{3(k_BT\ln S)^2}$$

The nucleation rate $J\propto\exp(-\Delta G^*/k_BT)$ is extremely sensitive to the supersaturation $S$. If growth is suppressed (monomer consumption slows down), the "nucleation burst" can be kept shorter and more concentrated, after which the system enters the **size-focusing** regime (in diffusion-controlled growth, small particles grow faster than large ones), which narrows the distribution. The role of oleylamine is consistent with this (⚠️ this interpretation of the mechanism is inferred from the abstract).

An early precedent for automated synthesis: automated PbS synthesis that separates the nucleation and growth stages [Pan et al., *ACS Nano* 2013](https://doi.org/10.1021/nn404397d).

Other threads in synthesis chemistry (all co-authored by Voznyy):

- [Green et al., *J. Mater. Chem. C* 2020](https://doi.org/10.1039/d0tc03252b) ✅: glycol ethers added to the colloidal synthesis of PbS QDs suppress the formation of metastable cluster intermediates to varying degrees, which controls the nanocrystal size even in reactions run to completion; this is close in spirit to the additive control of nucleation and growth described above.
- [Chen et al., *JACS* 2022](https://doi.org/10.1021/jacs.2c07423) (Voznyy: 4th author) ✅: pentatwinned Au nanorods were grown in solution without Br, Ag, or surfactants, and lower supersaturation favored anisotropic growth. Time-resolved electron microscopy showed adatoms diffusing **asymmetrically** along the vicinal facets between the {100} side facets and the {111} end facets; a growth model derived from classical theory shows two modes at once: radial growth proceeds layer by layer on the {100} side facets, while longitudinal growth is fed by adatoms diffusing across facets to the {111} end facets. Shape anisotropy thus comes from different rates of monomer *integration* on different facets, not from different rates of *deposition* as usually assumed.
- [Li et al., *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-07422-4) (Voznyy: 4th author) ✅: "pulsed axial epitaxy" stacks several CdS QDs inside ZnS nanowires; the nucleation sequence is set by the energy difference of incorporating the different atoms into the catalyst particle, which allows precise control of QD size, number, spacing, and crystal phase. Embedding in the nanowire passivates the defective facets selectively, and the photocatalytic hydrogen-evolution rate is an order of magnitude higher than for plain CdS QDs.

---

## 5. Takeaways and open questions

1. **Surface = device**: Voznyy's series of theoretical works advanced the picture of "traps" from static dangling bonds to **charge balance and dynamic reconstruction**; the actionable design rules are "control the stoichiometry, choose the right cations, and avoid aggregation/fusion."
2. **Monodispersity is a primary metric**: Stokes shift → energetic disorder → Voc deficit; this chain links synthesis quantitatively to device performance and also directly gave rise to ML-driven synthesis optimization.
3. Open questions: surface oxidation and polar-facet passivation in III–V/nontoxic QDs; how to extend DFT-level surface models to realistic sizes (thousands of atoms) — which is also one of the motivations for Voznyy's later turn to **ML potentials** (see [04](04-machine-learning-materials.md)) (⚠️ inferred).
