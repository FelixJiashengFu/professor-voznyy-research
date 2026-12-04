# 03 · Electrocatalysis and carbon capture: from adsorption energies to selectivity

> Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified.

Starting in 2016, the Sargent group extended its materials-design capabilities to electrocatalysis, with Voznyy responsible for DFT and, later, machine-learning screening. After starting his independent group, he narrowed his focus to **nitrogen/carbon electroreduction, acidic oxygen evolution, reliable product detection**, and **electrochemical CO₂ capture** (CV research summary: "nitrogen and carbon electroreduction; CO₂ capture").

---

## 1. Shared theory

### 1.1 Computational hydrogen electrode (CHE) 📘

The CHE model of Nørskov et al. writes the free energy of each step that transfers a proton–electron pair as

$$\Delta G_i(U) = \Delta E_i + \Delta \text{ZPE}_i - T\Delta S_i - eU + k_BT\ln 10\cdot \text{pH}$$

- $\Delta E$ comes from DFT adsorption energies; ZPE and entropy come from vibrational frequencies/gas-phase tables.
- The key trick: at 0 V on the RHE scale, $\mathrm{H^+ + e^- \rightleftharpoons \tfrac12 H_2}$ is at equilibrium, so $\mu(\mathrm{H^+}+e^-) = \tfrac12\mu(\mathrm{H_2}) - eU$, and the solvated proton does not need to be calculated explicitly.

The **limiting potential** is $U_L = \max_i(\Delta G_i)/e$ and the **theoretical overpotential** is $\eta = U_L - U^0$. For the derivation, see [`math/derivations.md#che`](../math/derivations.md#che).

### 1.2 Scaling relations and volcano plots 📘

The adsorption energies of oxygenated intermediates on the same surface are highly correlated, for example

$$\Delta G_{\mathrm{OOH^*}} \approx \Delta G_{\mathrm{OH^*}} + 3.2\ \text{eV}$$

Ideally, each OER step should be 1.23 eV, i.e., $\Delta G_{\mathrm{OOH^*}} - \Delta G_{\mathrm{OH^*}} = 2.46$ eV; the scaling relation "locks" this difference at 3.2 eV, which leads to

$$\eta_{\text{OER}}^{\min} \approx \frac{3.2 - 2.46}{2}\ \text{V} \approx 0.37\ \text{V}$$

Plotting activity against the descriptor $\Delta G_{\mathrm{O^*}} - \Delta G_{\mathrm{OH^*}}$ on the horizontal axis gives a "volcano plot": adsorption too strong → products are hard to desorb; too weak → activation is hard. **Breaking scaling relations** (multiple sites, lattice oxygen participation, local fields) is the central theme of this field.

### 1.3 The d-band model 📘

Adsorption strength on transition-metal surfaces correlates with the d-band center $\varepsilon_d$ (relative to the Fermi level): the higher $\varepsilon_d$, the emptier the antibonding states and the stronger the adsorption. Alloying, strain, and ligand effects all tune adsorption energies by shifting $\varepsilon_d$.

### 1.4 Experimental metrics 📘

| Metric | Formula |
|---|---|
| Faradaic efficiency (FE) | $\text{FE}_k = \dfrac{z_k F n_k}{Q}$ ($z_k$: number of electrons needed to produce 1 mol of product) |
| Partial current density | $j_k = \text{FE}_k\cdot j_{\text{total}}$ |
| Half-cell energy efficiency | $\text{EE}_{\text{half}} = \dfrac{(E_{\text{OER}}^0 - E_k^0)\,\text{FE}_k}{E_{\text{OER}}^0 - E_{\text{applied}}}$, with $E^0_{\text{OER}} = 1.23$ V commonly used |
| Tafel equation | $\eta = b\log_{10}(j/j_0)$, obtained from the high-overpotential limit of the Butler–Volmer equation |

---

## 2. Oxygen evolution reaction (OER): high-valence metals and stability in acid

### 2.1 Four-electron mechanism 📘

Adsorbate evolution mechanism (AEM, written for acidic conditions):

$$\begin{aligned}
\mathrm{H_2O} + {*} &\to \mathrm{OH^*} + \mathrm{H^+} + e^- \\
\mathrm{OH^*} &\to \mathrm{O^*} + \mathrm{H^+} + e^- \\
\mathrm{O^*} + \mathrm{H_2O} &\to \mathrm{OOH^*} + \mathrm{H^+} + e^- \\
\mathrm{OOH^*} &\to {*} + \mathrm{O_2} + \mathrm{H^+} + e^-
\end{aligned}\qquad \sum \Delta G = 4.92\ \text{eV}$$

**Lattice oxygen mechanism (LOM)**: lattice O participates directly in O–O bond formation; this can bypass the scaling relations and give higher activity, but it leads to lattice collapse and metal dissolution (poor stability).

### 2.2 Modulating 3d oxides with high-valence metals

**[Zhang et al., *Science* 2016 — Homogeneously dispersed multimetal oxygen-evolving catalysts](https://doi.org/10.1126/science.aaf1525)** (Voznyy: 3rd author, ~2500 citations, **the most cited paper in this collection**) ✅

- DFT predicted that **non-3d high-valence metals (e.g., W) can modulate 3d metal oxides**, providing near-optimal adsorption energies for OER intermediates.
- A **room-temperature sol–gel synthesis** was developed to obtain **gelled FeCoW oxyhydroxides** with an atomically homogeneous distribution of the metals.
- In alkaline electrolyte, the overpotential at 10 mA/cm² is **191 mV** (the lowest reported at the time), with no degradation over **>500 h** of operation.
- X-ray absorption and calculations revealed that synergy among W, Fe, and Co optimizes the local coordination and electronic structure.

📘 Why "atomically homogeneous" matters: with high-temperature annealing, W would phase-separate into WO₃, Fe/Co/W would no longer share the same local environment, and the synergistic effect would vanish; room-temperature sol–gel synthesis kinetically "freezes" the homogeneous distribution.

Follow-up work: theory-driven design of high-valence metal sites, confirmed by in situ soft X-ray absorption [Zheng et al., *Nat. Chem.* 2017](https://doi.org/10.1038/nchem.2886); high-valence metals modulating the energetics of the 3d-metal oxidation cycle [Zhang et al., *Nat. Catal.* 2020](https://doi.org/10.1038/s41929-020-00525-6) (⚠️ see the original papers for details of both).

### 2.3 Acidic OER: using Ir to suppress lattice oxygen participation in Ru

**[Wen et al., *JACS* 2021 — Stabilizing Highly Active Ru Sites by Suppressing Lattice Oxygen Participation in Acidic Water Oxidation](https://doi.org/10.1021/jacs.1c00384)** ✅

- Proton-exchange membrane (PEM) electrolyzer anodes: Ir-based catalysts are not active enough, while Ru-based ones are more active but dissolve — which is related to **LOM**.
- A **Sr–Ru–Ir ternary oxide** was developed: its overpotential at 10 mA/cm² in acid is **190 mV** and remains <225 mV after **1500 h**.
- XAS and **¹⁸O isotope labeling with online mass spectrometry** showed that **the Ru–O–Ir local structure suppresses lattice oxygen participation**; Sr and Ir modulate the electronic structure of Ru and optimize the adsorption of oxygenated intermediates.

### 2.4 Low-cost acidic OER (Voznyy: corresponding author)

| Paper | Results ✅ |
|---|---|
| [Singh et al., *ACS Mater. Lett.* 2020 — Manganese MOF Enables Efficient OER in Acid](https://doi.org/10.1021/acsmaterialslett.0c00123) | First demonstration of the OER capability of a Mn-MOF in acid (pH 1.3); the MOF/carbon-black composite shows overpotentials of **539 / 764 mV** at 10 and 50 mA/cm², better than the 715 / 898 mV of MnO₂ |
| [Singh & Voznyy, *Results Mater.* 2022 — FeAlCr is an economical catalyst for OER in acid](https://doi.org/10.1016/j.rinma.2022.100303) | Costs about **1/670** as much as IrO₂; reaches 10 mA/cm² at an overpotential of 652 mV with a Faradaic efficiency of about 70%, and maintains it for **100 h** at pH 1.3 |

📘 The Pourbaix-diagram view: at oxidizing potentials in acid, most 3d metals are thermodynamically driven to dissolve ($\mathrm{M \to M^{n+}}$); only Ir/Ru oxides and a few passivating alloys (e.g., those containing Cr or Al, which form dense oxide films) can be kinetically stable.

### 2.5 Hydrogen evolution (HER)

**[Dinh et al., *Nat. Energy* 2018 — Multi-site electrocatalysts for hydrogen evolution in neutral media by destabilization of water molecules](https://doi.org/10.1038/s41560-018-0296-8)**: in neutral media, water dissociation is the rate-determining step of the HER; multi-site catalysts accelerate the Volmer step by "destabilizing" water molecules (⚠️ see the original paper for the specific materials). Photoelectrochemical water splitting: ZnFe₂O₄ "leaves" grown on TiO₂ "trees" [Zheng, *Small* 2016](https://doi.org/10.1002/smll.201600534).

---

## 3. CO₂ electroreduction (CO₂RR)

### 3.1 Reaction network 📘

| Product | Half-reaction | Electrons $z$ | $E^0$ (V vs RHE) |
|---|---|---|---|
| CO | $\mathrm{CO_2 + 2H^+ + 2e^- \to CO + H_2O}$ | 2 | −0.10 |
| Formic acid (HCOOH) | $\mathrm{CO_2 + 2H^+ + 2e^- \to HCOOH}$ | 2 | −0.12 |
| Methane (CH₄) | $\mathrm{CO_2 + 8H^+ + 8e^- \to CH_4 + 2H_2O}$ | 8 | +0.17 |
| Ethylene (C₂H₄) | $\mathrm{2CO_2 + 12H^+ + 12e^- \to C_2H_4 + 4H_2O}$ | 12 | +0.08 |
| Ethanol (C₂H₅OH) | $\mathrm{2CO_2 + 12H^+ + 12e^- \to C_2H_5OH + 3H_2O}$ | 12 | +0.09 |

Selectivity is determined by the adsorption of key intermediates: $^*\mathrm{COOH}$ binds weakly and $^*\mathrm{CO}$ desorbs easily → CO (Au, Ag); $^*\mathrm{OCHO}$ is stable → formic acid (Sn, Pd, Bi); $^*\mathrm{CO}$ binds moderately and can undergo C–C coupling → C₂₊ (Cu only).

### 3.2 Field-induced reagent concentration

**[Liu et al., *Nature* 2016 — Enhanced electrocatalytic CO₂ reduction via field-induced reagent concentration](https://doi.org/10.1038/nature19060)** (Voznyy: 5th author, ~2100 citations): the high curvature of nanotips produces strong local electric fields that attract and concentrate hydrated cations, which in turn raises the CO₂ concentration near the tips (⚠️ see the original paper for the system and data).

📘 Physics: the surface field of a conducting tip of radius $r$ is $E\approx \phi/r$; ion concentrations follow the Boltzmann distribution $c(x) = c_\infty\exp(-z e\phi(x)/k_BT)$; the thickness of the diffuse layer is given by the Debye length

$$\lambda_D = \sqrt{\frac{\varepsilon_r\varepsilon_0 k_BT}{2N_Ae^2 I}}$$

In 1 M electrolyte, $\lambda_D\approx0.3$ nm, so the local field is significantly amplified only when the radius of curvature approaches the nanometer scale.

### 3.3 Designing for selectivity

| Product | Paper | Key points |
|---|---|---|
| Formic acid | [Klinkova, *ACS Catal.* 2016](https://doi.org/10.1021/acscatal.6b01719) | Rational design of Pd catalysts |
| Formic acid | [Zheng, *Joule* 2017](https://doi.org/10.1016/j.joule.2017.09.014) | **Sulfur-modulated Sn sites** for highly selective formate production (~530 citations) |
| Formic acid | [Abdinejad, *Adv. Energy Mater.* 2023](https://doi.org/10.1002/aenm.202300402); [Fang, *Appl. Catal. A* 2026](https://doi.org/10.1016/j.apcata.2026.121140) | MXene inserted into a Cu–Pd aerogel; a CuSn aerogel supported on B,N-co-doped graphene oxide |
| Ethanol | **[Li et al., *JACS* 2019 — Binding Site Diversity Promotes CO₂ Electroreduction to Ethanol](https://doi.org/10.1021/jacs.9b02945)** ✅ | Introducing **diverse binding sites** into Cu destabilizes intermediates of the ethylene pathway and thereby promotes ethanol production; an Ag/Cu bimetallic catalyst reaches an ethanol FE of **41%** at 250 mA/cm² and −0.67 V vs RHE, with a cathodic half-cell energy efficiency of **24.7%**; in situ Raman spectra show a CO stretching band markedly broader than that on pure Cu, corresponding to the diversity of binding configurations |
| CO | [Wang, *J. Energy Chem.* 2025](https://doi.org/10.1016/j.jechem.2025.07.084); [Wang, *JCIS* 2026](https://doi.org/10.1016/j.jcis.2026.140712) | Re-oxide-doped Ag aerogel + surface ionic liquid; lanthanide-doped Ag aerogels for tuning CO/syngas |
| CH₄/CO, acetic acid | [Abdinejad, *ACS Sustain. Chem. Eng.* 2020](https://doi.org/10.1021/acssuschemeng.0c02791); [Abdinejad, *Chem. Eur. J.* 2023](https://doi.org/10.1002/chem.202203977) | Pyridine-porphyrins on carbon nanotubes; a heterogenized hydrophilic Mn porphyrin |
| Direct carbonate reduction | [Li et al., *ACS Energy Lett.* 2019](https://doi.org/10.1021/acsenergylett.9b00975) | Reduction directly from carbonate electrolyte, avoiding CO₂ gas purification (~310 citations) |
| Photothermal/vibrational activation | [Loh et al., *ACS Nano* 2026](https://doi.org/10.1021/acsnano.6c03111) | A superblackbody metasurface activates a CO₂ vibrational mode to improve selectivity |

**Checking the energy efficiency of Li 2019 with the formula** 📘: for ethanol, $E^0=0.09$ V,

$$\text{EE}_{\text{half}} = \frac{(1.23-0.09)\times0.41}{1.23-(-0.67)} = \frac{1.14\times0.41}{1.90} \approx 24.6\%$$

This agrees with the 24.7% reported in the paper (the difference comes from rounding).

📘 The carbonate problem: in alkaline/neutral GDEs, $\mathrm{CO_2 + 2OH^- \to CO_3^{2-} + H_2O}$ consumes large amounts of CO₂ (for CO, the theoretical upper limit of single-pass carbon utilization is about 50%); carbonate electrolysis and acidic CO₂RR both address this problem.

### 3.4 Discovering CO₂ catalysts with active machine learning

**[Zhong et al., *Nature* 2020 — Accelerated discovery of CO₂ electrocatalysts using active machine learning](https://doi.org/10.1038/s41586-020-2242-8)** (Voznyy: 12th author, ~1700 citations)

⚠️ The following details come from what is commonly known about this paper; the abstract could not be obtained in this search to check them; see the original paper: an active-learning loop of DFT + machine learning screened the surfaces/sites of a large number of Cu-containing intermetallic compounds for candidates with CO adsorption energies close to the optimal value and identified the **Cu–Al** system, which experimentally achieved a very high ethylene Faradaic efficiency at high current density.

📘 The active-learning loop: a surrogate model $\hat f(\mathbf x)$ predicts adsorption energies → the sites "closest to the optimal descriptor" or "with the largest uncertainty" are selected for DFT → the results are added to the training set → the model is retrained. See [04](04-machine-learning-materials.md#active-learning) for details.

### 3.5 "Adsorption energies are necessary but not sufficient"

**[Chatterjee et al., *ACS Catal.* 2026 — Adsorption Energies Are Necessary but Not Sufficient to Identify Good Catalysts](https://doi.org/10.1021/acscatal.6c04297)** (Voznyy: 7th author): the title is the conclusion — screening with adsorption-energy descriptors alone is not enough to identify good catalysts (⚠️ see the original paper for the additional criteria it proposes). 📘 Commonly overlooked factors include kinetic barriers (as opposed to thermodynamics), surface restructuring and coverage under operating conditions, solvent and electric-field effects, and mass transport.

### 3.6 The OC22 open dataset

**[Tran et al., *ACS Catal.* 2023 — The Open Catalyst 2022 (OC22) Dataset and Challenges for Oxide Electrocatalysts](https://doi.org/10.1021/acscatal.2c05426)** (Voznyy: 14th author, ~525 citations) ✅

- Addresses the lack of training data for **oxides**, which are key to the OER: **62,331** DFT relaxations (about **9.85 million** single-point calculations), covering a variety of oxides, coverages, and adsorbates.
- Defines generalized total-energy tasks (going beyond adsorption-energy prediction), tests several GNN baselines, and provides standard splits.
- Combining the chemically very different OC20 and OC22 for fine-tuning improves GemNet-OC energy predictions by about **36%**; joint training improves OC20 total-energy predictions by about 19% and OC22 force predictions by about 9%; literature adsorption energies and OER scaling relations can be reproduced.

---

## 4. The nitrogen cycle: NRR, nitrate, and urea

### 4.1 Nitrogen electroreduction (NRR)

📘 $\mathrm{N_2 + 6H^+ + 6e^- \to 2NH_3}$, $E^0\approx+0.09$ V vs RHE, but this is almost the same potential as the HER (0 V); moreover, the N≡N bond energy is 941 kJ/mol, and weak adsorption gives the HER an overwhelming advantage.

**[Hao et al., *ACS Mater. Lett.* 2021 — Underappreciated Role of Low-Energy Facets in Nitrogen Electroreduction](https://doi.org/10.1021/acsmaterialslett.0c00611)** (Voznyy: corresponding author) ✅

- Challenges the conventional wisdom that only high-index facets, grain boundaries, or edge sites are active, bringing **low-energy smooth facets** into NRR design rules.
- **Ni₃S₄** with low-energy facets has an NRR Faradaic efficiency of **6.8 ± 3.3%**, versus **1.9 ± 3.6%** for a control with the same structure and composition but a more disordered surface.
- First-principles calculations: the synthesis conditions determine whether Ni-rich or S-rich surfaces are more stable, which affects the coordination and reactivity of the active Ni sites.
- The combination of **Lewis acid sites and Lewis base sites** lets different reactants adsorb separately, suppressing the competing HER.

📘 Note the error bars: the errors on 6.8 ± 3.3% and 1.9 ± 3.6% are large, which is exactly why the NRR field needs rigorous controls and isotope-labeling experiments (¹⁵N₂) — see the emphasis on detection methods in §4.3.

### 4.2 Nitrate reduction to ammonia

**[Yuan et al., *Cell Rep. Phys. Sci.* 2024 — Sequential electrocatalytic reactions along a membrane electrode assembly drive efficient nitrate-to-ammonia conversion](https://doi.org/10.1016/j.xcrp.2024.101977)**: electrocatalytic reactions are arranged in sequence along the flow direction in a membrane electrode assembly (MEA). 📘 $\mathrm{NO_3^- + 9H^+ + 8e^- \to NH_3 + 3H_2O}$ (8 electrons), proceeding via $\mathrm{NO_2^-}$ as an intermediate; the sequential design lets NO₃⁻→NO₂⁻ and NO₂⁻→NH₃ each take place in the catalyst section best suited to it (⚠️ this interpretation of the design is inferred from the title).

### 4.3 Reliable urea detection

**[Yuan & Voznyy, *Cell Rep. Phys. Sci.* 2023 — Guidelines for reliable urea detection in electrocatalysis](https://doi.org/10.1016/j.xcrp.2023.101521)** ✅

- Electrochemical urea synthesis (C–N coupling of CO₂ with nitrogen-containing species) could replace fossil-based routes, but conventional detection methods (e.g., the diacetyl monoxime colorimetric method and the urease method) give inconsistent results, with **false positives and false negatives**.
- Proposes rigorous **¹³C NMR** and **LC-MS** protocols: in ¹³C NMR, **interference from HCO₃⁻/CO₃²⁻** must be identified, appropriate controls run, and an internal standard added.
- Recommends **LC-MS**: a low limit of detection, fast measurement, and compatibility with ¹⁵N and ¹³C isotope-labeling experiments.

📘 $\mathrm{CO_2 + 2NO_3^- + 18H^+ + 16e^- \to CO(NH_2)_2 + 7H_2O}$ (16 electrons). When the CO₂ is ¹³C-labeled, the urea carbonyl ¹³C appears at about 160 ppm, whereas bicarbonate/carbonate ¹³C appears at about 160–168 ppm and shifts with pH, so the two are easily confused — which is why the paper emphasizes identifying the interference.

---

## 5. Electrochemical CO₂ capture

**[Morozova & Voznyy, *J. Phys. Chem. Lett.* 2026 — High-Throughput Computational Screening of Quinones for Electrochemical CO₂ Capture](https://doi.org/10.1021/acs.jpclett.6c01786)** ✅

- Quinone-based electrochemical carbon capture (ECC) is more energy-efficient than thermal methods but is **oxygen-sensitive**.
- There is a persistent **trade-off** between the CO₂ affinity $K_{\mathrm{CO_2}}$ and the reduction potential $E_{\text{red}}$, so system-level optimization requires finding species at the critical threshold.
- DFT screening of **31,000** quinones found **681** candidates suitable for oxygen-tolerant ECC; it revealed unexplored structural motifs such as heterocycles, extended aromatic systems, and intramolecular hydrogen bonds, and identified functional groups prone to **fragmentation** upon binding CO₂ (unsuitable for long-term operation).
- Synthetic accessibility was assessed with two metrics, finally narrowing the list to **20** quinones prioritized for experimental validation.

📘 Principle:

$$\mathrm{Q} + 2e^- \rightleftharpoons \mathrm{Q^{2-}},\qquad \mathrm{Q^{2-}} + \mathrm{CO_2} \rightleftharpoons \mathrm{Q(CO_2)^{2-}}\ (K_{\mathrm{CO_2}})$$

The reduced quinone is a nucleophile that captures CO₂ to form a carbonate adduct; CO₂ is released upon oxidation. The trade-off comes from a linear free-energy relationship: the more negative $E_{\text{red}}$, the more electron-rich $\mathrm{Q^{2-}}$ and the larger $\log K_{\mathrm{CO_2}}$; but when $E_{\text{red}}$ is too negative, $\mathrm{Q^{2-}}$ reduces O₂ to superoxide (causing failure). The Nernst equation relates the equilibrium potential to concentration:

$$E = E^0 - \frac{RT}{nF}\ln\frac{[\mathrm{Q^{2-}}]}{[\mathrm{Q}]}$$

The theoretical minimum work for separating CO₂ from air at 400 ppm is approximately $W_{\min}\approx RT\ln(1/x) = 8.314\times298\times\ln 2500 \approx 19$ kJ/mol (neglecting mixing-term corrections); the goal of electrochemical capture is to approach this limit.

---

## 6. Takeaways

1. The progression from **tuning adsorption energies** (FeCoW: high-valence W modulates 3d oxides, bringing adsorption energies close to optimal), through **suppressing lattice oxygen participation to stabilize active sites** (Sr–Ru–Ir) and **using diverse binding sites to control product selectivity** (Ag/Cu for ethanol), to **"adsorption energies are not sufficient"** reflects the field's shift from thermodynamic descriptors toward kinetics and realism under operating conditions.
2. Since becoming independent, Voznyy has placed strong emphasis on **measurement reliability** (the urea detection guidelines, the NRR error bars), a pain point in nitrogen electrochemistry.
3. Combining computational screening (OC22, quinone ECC) with ML ([04](04-machine-learning-materials.md)) is his path to extending "materials discovery" to molecular systems.
