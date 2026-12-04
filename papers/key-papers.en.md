# Annotated key papers

> Selection criteria: all research papers on which Voznyy is **first or last author**, plus the most-cited collaborative papers.
> ✅ = key points taken from the paper's abstract (via OpenAlex); ⚠️ = abstract not available this time; based only on the title and background knowledge of the field; see the original paper for details.
> Each entry: citation, then the key results in one paragraph. Fuller explanations of the principles and formulas are in the respective deep-dive chapters.

---

## A. Voznyy's first- or last-author (corresponding) papers

### Machine learning & computational discovery (→ [chapter details](../docs/04-machine-learning-materials.md))

1. **Neporozhnii … Voznyy, *PRX Intelligence* 2026** — [ML-Generated Electronic Fingerprints](https://doi.org/10.1103/g86f-dn26) ✅
   ProDosNet, a graph convolutional network (GCN) trained on orbital-resolved PDOS, predicts atom- and orbital-resolved PDOS and generates electronic fingerprints for every compound in the Materials Project. The fingerprints enable similarity search across structure types; clustering them finds materials that are electronically similar but structurally very different.

2. **Neporozhnii, …, Voznyy, arXiv 2026** — [Semiempirical orbital charges → sample-efficient MLIPs](https://doi.org/10.48550/arxiv.2605.24073) ✅
   Multitask training with linear-scaling GFN1-xTB orbital charges as the auxiliary target cuts the energy MAE by 58% and the training data needed 5-fold (5× data efficiency), at no inference cost; even compared with an energy + force baseline, the energy MAE is still 12% lower.

3. **Voznyy et al., Research Square 2026** / **Wang … Voznyy, ChemRxiv 2025** — [Illusion of Chemical Continuity](https://doi.org/10.21203/rs.3.rs-10463738/v1) · [Discreteness of the Periodic Table](https://doi.org/10.26434/chemrxiv-2025-vj4fk) ✅
   ML bandgap prediction hits an error floor of about 0.4 eV because the bandgap manifold is topologically disjoint; band crossings make the property surface non-differentiable, and adding structural diversity backfires, causing "negative learning" — more diverse data can degrade accuracy. The authors recommend using the Hamiltonian as the descriptor.

4. **Gameel … Voznyy, Research Square 2026** — [Better baseline makes Δ-learning worse](https://doi.org/10.21203/rs.3.rs-11733069/v1) ✅
   A more flexible baseline leaves smaller residuals that are nevertheless harder to learn (for GemNet-T, the error more than doubles), so residual scale is a poor guide; semiempirical baselines work better. The paper proposes the normalized graph Dirichlet roughness as a diagnostic and the principle of "baseline complementarity"; together, these predict Δ-learning success.

5. **Gameel & Voznyy, Zenodo 2026** — [Psi4 ωB97M-V/def2-SVPD energies of 130,807 QM9 molecules](https://doi.org/10.5281/zenodo.24203174) ✅ (the dataset's title states its content)

6. **Davis … Voznyy, ChemRxiv 2026** — [Blue phosphorescent OLED emitters via chemical foundation models](https://doi.org/10.26434/chemrxiv.15003869/v1) ✅
   MLIPs predict emission wavelengths as well as empirical ML does, and MLIP-based screening scales to millions of molecules (Ir-complex candidates) in the search for blue emitters.

7. **Therrien, …, Voznyy, *Nat. Commun.* 2025** — [GNN property predictors as molecule generators](https://doi.org/10.1038/s41467-025-59439-1) ✅
   With the weights of the GNN frozen, gradient ascent on the input molecular graph generates valid, diverse molecules with a target energy gap or logP; the molecules strictly obey valence rules, and no generative model has to be trained. The work produced a DFT dataset of 1617 new molecules.

8. **Davis … Voznyy, ChemRxiv 2025** — [Atomic charge models via a generalized force](https://doi.org/10.26434/chemrxiv-2025-p3wd5) ✅
   The charges are perturbed and the energy derivative (= the conceptual-DFT electronegativity) serves as the label; these charge-perturbation labels directly parameterize charge equilibration (QEq). A two-atom unit cell in an external potential shows a nearly linear relation between electronegativity difference and charge transfer, and regression yields the QEq parameters.

9. **Duangdangchote … Voznyy, *Digital Discovery* 2024** — [Stability & transferability of MLFFs for MD](https://doi.org/10.1039/d4dd00140k) ✅
   Introduces new benchmark metrics, beyond force and energy errors, for molecular dynamics with GNN-based machine-learning force fields (MLFF-MD), demonstrated on Li-ion conductors.

10. **Dinic … Voznyy, *Patterns* 2023** — [Strain data augmentation → ML geometry optimization](https://doi.org/10.1016/j.patter.2022.100663) ✅
    Strain data augmentation based on the elastic tensor teaches the model how the energy responds to global strain; the resulting ML geometry optimizer can relax unknown crystal structures and improves formation-energy predictions for perturbed structures.

11. **Dinic & Voznyy, *Adv. Theory Simul.* 2023** — [Unconstrained ML cathode screening with class balancing](https://doi.org/10.1002/adts.202300081) ✅
    Predicts the lithiation voltage from the nonlithiated structure alone, without needing the lithiated structure; balances the classes by additionally computing materials with unfavorable Li binding; predicts 572 candidates above 3.5 V.

12. **Dinic … Voznyy, *Comput. Mater. Sci.* 2023** — [ML for direct-bandgap materials](https://doi.org/10.1016/j.commatsci.2023.112580) ⚠️
13. **Dinic … Voznyy, *Adv. Funct. Mater.* 2021** — [Applied ML for next-generation functional materials](https://doi.org/10.1002/adfm.202104195) ✅ (review: ML methods, challenges, and trends in optoelectronics, batteries, and electrocatalysis)

### Electrocatalysis & carbon capture (→ [chapter details](../docs/03-electrocatalysis.md))

14. **Morozova & Voznyy, *JPCL* 2026** — [High-throughput screening of quinones for electrochemical CO₂ capture](https://doi.org/10.1021/acs.jpclett.6c01786) ✅
    DFT screening of 31,000 quinones → 681 oxygen-tolerant candidates → 20 prioritized for synthesis; reveals the $K_{\mathrm{CO_2}}$–$E_{\text{red}}$ trade-off and functional groups prone to fragmentation.

15. **Yuan & Voznyy, *Cell Rep. Phys. Sci.* 2023** — [Guidelines for reliable urea detection](https://doi.org/10.1016/j.xcrp.2023.101521) ✅
    Points out the false positives and false negatives in conventional urea detection and proposes rigorous ¹³C NMR protocols (identification of HCO₃⁻/CO₃²⁻ interference, control experiments, and internal standards) and LC-MS protocols for electrochemical urea quantification.

16. **Singh & Voznyy, *Results Mater.* 2022** — [FeAlCr for acidic OER](https://doi.org/10.1016/j.rinma.2022.100303) ✅
    Costs about 1/670 as much as IrO₂; reaches 10 mA/cm² at an overpotential of 652 mV; FE ≈ 70%; stable for 100 h at pH 1.3.

17. **Hao … Voznyy, *ACS Mater. Lett.* 2021** — [Low-energy facets in nitrogen electroreduction](https://doi.org/10.1021/acsmaterialslett.0c00611) ✅
    Ni₃S₄ with low-energy facets reaches an NRR FE of 6.8 ± 3.3% (disordered control: 1.9 ± 3.6%); Lewis acid and Lewis base sites adsorb species separately and suppress HER.

18. **Singh … Voznyy, *ACS Mater. Lett.* 2020** — [Manganese MOF for OER in acid](https://doi.org/10.1021/acsmaterialslett.0c00123) ✅
    First demonstration of OER on a Mn-MOF at pH 1.3; overpotentials of 539/764 mV at 10/50 mA/cm² (MnO₂: 715/898 mV).

### Batteries & energy storage (→ [chapter details](../docs/05-batteries-energy-storage.md))

19. **Kim & Voznyy, *ACS Appl. Eng. Mater.* 2026** — [Cathode vs electrolyte degradation in NMC811](https://doi.org/10.1021/acsaenm.6c00999) ✅
    LiPF₆/EC/DMC already oxidizes on an inert electrode at ≥4.2 V; at about 4.3 V, electrolyte oxidation is the main degradation trigger; at 4.5 V the cathode surface converts to a rock-salt phase; at 4.3 V the oxidation peak current falls by 68 ± 13% over 20 cycles.

20. **Vahdatkhah … Voznyy, *APL Energy* 2023** — [In situ CEI for Co-free Li-rich cathodes](https://doi.org/10.1063/5.0150919) ✅
    Li₂CO₃@LLO made by a one-pot polyol method; suppresses oxygen release; retains 76% after 1000 cycles at 0.2 C.

21. **Vahdatkhah … Voznyy, *J. Electroanal. Chem.* 2022** — [Polypyrrole-modified Co-free Li-rich cathodes](https://doi.org/10.1016/j.jelechem.2022.116317) ⚠️

22. **Khosrozadeh … Voznyy, *J. Mater. Chem. A* 2022** — [2 V zinc-ion hybrid capacitors via reduced water activity](https://doi.org/10.1039/d2ta02345h) ✅
    A water/acetonitrile co-solvent electrolyte gives dendrite-free Zn deposition and mitigates water deprotonation, enabling long-lived operation at 2 V.

### Perovskites (→ [chapter details](../docs/02-halide-perovskites.md))

23. **Pansa-Ngat … Voznyy, *Chem. Mater.* 2022** — [B-site dual dopants stabilize black CsPbI₃](https://doi.org/10.1021/acs.chemmater.2c03159) ✅
    Dual doping with Ca²⁺+Mn²⁺; DFT reveals a stereoelectronic effect; at room temperature and 40–60% RH, the black phase persists for 16 days (the control fails within seconds).

24. **Voznyy, *Rare Metals* 2020** — [Ultra-pure red emission with Sn-based lead-free perovskites](https://doi.org/10.1007/s12598-020-01402-8) (highlight) ⚠️
25. **Voznyy, *Joule* 2018** — [Black and Stable: all-inorganic halide perovskite solar cells](https://doi.org/10.1016/j.joule.2018.07.001) (sole-authored commentary) ⚠️

### Colloidal quantum dots (→ [chapter details](../docs/01-colloidal-quantum-dots.md))

26. **Voznyy et al., *ACS Nano* 2019** — [ML accelerates optimal CQD synthesis](https://doi.org/10.1021/acsnano.9b03864) ✅
    ML-in-the-loop guidance of PbS synthesis; oleylamine slows growth so that nucleation dominates; an exciton peak at 611 nm (HWHM 145 meV); HWHM of 55/24 meV at 950 nm/1500 nm (previous best: 75/26).

27. **Singh & Voznyy, *Chem* 2019** — [Fused QDs are undesired defects](https://doi.org/10.1016/j.chempr.2019.06.015) (commentary) ⚠️

28. **Voznyy et al., *Nano Lett.* 2017** — [Origins of Stokes shift in PbS nanocrystals](https://doi.org/10.1021/acs.nanolett.7b01843) ✅
    In polydisperse ensembles, inter-QD energy transfer caused by aggregation is enough to explain excess Stokes shifts of up to ~200 meV; dilution or a high-viscosity solvent can eliminate them; the effect is linked to the Voc deficit.

29. **Voznyy et al., *Nat. Rev. Mater.* 2017** — [Engineering charge transport by heterostructuring solution-processed semiconductors](https://doi.org/10.1038/natrevmats.2017.26) (review) ⚠️

30. **Voznyy et al., arXiv 2016** — [Passivation-sensitive exciton fine structure → excess Stokes shifts](https://doi.org/10.48550/arxiv.1608.05113) ✅
    The Stokes shift correlates with the degree of passivation; surface coupling reorders and splits the dark and bright transitions; the shift is attributed to parity-forbidden transitions rather than traps and is predicted to be removable by tuning the core stoichiometry.

31. **Voznyy et al., *J. Phys. Chem. C* 2016** — [Magic-size CdSe clusters, complementary carboxyl/amine passivation](https://doi.org/10.1021/acs.jpcc.5b10908) ✅
    Ligands cover every dangling bond; binding of Z-type carboxylates depends on excess amine; the absorption spectrum of Cd₃₅Se₂₀ matches experiment and resolves the 0.2 eV SOC splitting.

32. **Voznyy & Sargent, *PRL* 2014** — [Atomistic model of fluorescence intermittency](https://doi.org/10.1103/physrevlett.112.157401) ✅
    Surface vacancies, counterintuitively, increase fluorescence; dynamic clustering of vacancies produces the "off" state; foreign cations that fill the vacancies suppress blinking.

33. **Voznyy et al., *JPCL* 2013** — [Dynamic trap formation and elimination](https://doi.org/10.1021/jz400125r) ✅
    Charging or doping induces the formation of surface dimers → dynamic traps; cations with low electron affinity can stabilize the surface and enable trap-free doping.

34. **Voznyy et al., *ACS Nano* 2012** — [Charge-orbital balance picture of doping](https://doi.org/10.1021/nn303364d) ✅
    The doping type is predicted by summing the oxidation states of all components (ligands included); experiments cover 10¹⁶–>10¹⁸ cm⁻³ and achieve reversible p/n switching.

35. **Voznyy, *J. Phys. Chem. C* 2011** — [Mobile surface traps in CdSe with carboxylic acid ligands](https://doi.org/10.1021/jp205784g) ✅
    Dangling bonds do not necessarily become traps; ligands can create traps near the valence band maximum; an atomistic picture of ligand migration → spectral diffusion → blinking.

36. Voznyy's conference talks: [III–V QD monodispersity and oxide removal (MATSUS 2025)](https://doi.org/10.29363/nanoge.matsusspring.2025.523); [Exciton fine structure of CsPbBr₃ QDs (nanoGe 2021)](https://doi.org/10.29363/nanoge.nfm.2021.168); [Nanocrystal surface chemistry and exciton fine structure (nanoGe 2019)](https://doi.org/10.29363/nanoge.nfm.2019.231); elimination of deep traps in charged PbS/CdSe QDs (APS March Meeting 2013 abstract, no DOI)

### Early work (→ [chapter details](../docs/06-early-work.md))

37. **Voznyy et al., *PRB* 2011** — [Edge reconstruction & magnetism in triangular graphene QDs](https://doi.org/10.1103/physrevb.83.165417) ✅ (H-passivated zigzag edges are more stable; 5-7 reconstructed edges have a wider zero-energy band, and the net magnetization vanishes)
38. **Voznyy et al., *JACS* 2009** — [Gold adatoms & stereochemistry in methylthiolate SAMs on Au(111)](https://doi.org/10.1021/ja902629y) ✅ (RS–Au–SR is the basic unit)
39. **Voznyy & Dubowski, *Langmuir* 2009** — [c(4×2) alkanethiol structures on Au(111)](https://doi.org/10.1021/la8043347) ✅ (proposes a new model with 4 Au adatoms per unit cell)
40. **Voznyy & Dubowski, *Langmuir* 2008** — [Thiol SAMs commensurate with GaAs(001)](https://doi.org/10.1021/la8010635) ✅ (tilt angle 19°, twist ±45°, 50% of sites covered)
41. **Voznyy & Dubowski, *JPCC* 2008** — [H₂S and thiol adsorption kinetics on GaAs(001)](https://doi.org/10.1021/jp075968x) ✅ (physisorbed precursor state; S–Ga bonding preferred)
42. **Voznyy & Dubowski, *JPCB* 2006** — [Alkanethiolate on As-rich GaAs(001), DFT](https://doi.org/10.1021/jp064675l) ✅ (S–As 2.28 Å, binding energy 2.1 eV, covalent)
43. **Voznyy & Deibuk, *Semiconductors* 2004** — [Alloying effects in III-nitride solid solutions](https://doi.org/10.1134/1.1682332) ✅ (bowing parameters: AlGaN 0.44, InGaN 2.72, InAlN 4.16 eV)
44. **Voznyy, *SPQEO* 2003** — [Chemical bonding & optical bowing in III-nitrides](https://doi.org/10.15407/spqeo6.02.115) ✅

---

## B. Most-cited collaborative papers

| # | Paper | Voznyy's position | In one line | Evidence |
|---|---|---|---|---|
| 45 | [Zhang et al., *Science* 2016 — FeCoW OER](https://doi.org/10.1126/science.aaf1525) | 3/25 | DFT-guided modulation of 3d oxides by high-valence W; room-temperature sol–gel synthesis; 191 mV @10 mA/cm² in alkaline media, >500 h | ✅ |
| 46 | [Tan et al., *Science* 2017 — Contact passivation](https://doi.org/10.1126/science.aai9081) | 3/18 | Cl-capped TiO₂ electron-selective layer; certified 20.1%/19.5% (0.049/1.1 cm²); 90% retained after 500 h at MPP | ✅ |
| 47 | [Yuan et al., *Nat. Nanotechnol.* 2016 — Perovskite energy funnels](https://doi.org/10.1038/nnano.2016.110) | 6/13 | Quasi-2D energy funnels of mixed-n phases for efficient LEDs | ⚠️ |
| 48 | [Liu et al., *Nature* 2016 — Field-induced reagent concentration](https://doi.org/10.1038/nature19060) | 5/19 | Strong local fields at nanotips concentrate cations/CO₂ and enhance CO₂RR | ⚠️ |
| 49 | [Zhong et al., *Nature* 2020 — Active ML for CO₂ catalysts](https://doi.org/10.1038/s41586-020-2242-8) | 12/22 | DFT + active learning to screen Cu-based intermetallic compounds | ⚠️ |
| 50 | [Quan et al., *JACS* 2016 — Ligand-stabilized RD perovskites](https://doi.org/10.1021/jacs.5b11740) | 4/12 | DFT: van der Waals interactions of intercalated PEA raise the formation energy; certified 15.3%, hysteresis-free | ✅ |
| 51 | [Ip et al., *Nat. Nanotechnol.* 2012 — Hybrid passivation](https://doi.org/10.1038/nnano.2012.127) | 4/17 | Hybrid halide + organic passivation of CQD solids | ⚠️ |
| 52 | [Xu et al., *Nat. Commun.* 2015 — Perovskite–PCBM hybrids](https://doi.org/10.1038/ncomms8081) | 5/18 | PCBM passivates PbI₃⁻ antisites and suppresses ion migration and hysteresis | ✅ |
| 53 | [Pan et al., *Adv. Mater.* 2016 — PQD LEDs by surface engineering](https://doi.org/10.1002/adma.201600784) | 13/20 | Two-step exchange with halide ion-pair ligands | ✅ |
| 54 | [Dong et al., *Nat. Nanotechnol.* 2020 — Bipolar-shell PQDs](https://doi.org/10.1038/s41565-020-0714-5) | 28/30 | Bipolar shell on strongly confined perovskite QDs; blue LEDs | ⚠️ |
| 55 | [Buin et al., *Nano Lett.* 2014 — Trap-free perovskites](https://doi.org/10.1021/nl502612m) | 4/7 | I-rich conditions → deep traps ($\mathrm{I_{Pb}}$ antisite); avoided by Cl or lead acetate routes; diffusion length 600 ± 40 nm | ✅ |
| 56 | [Zhang et al., *Nat. Catal.* 2020 — High-valence metals & 3d oxidation cycle](https://doi.org/10.1038/s41929-020-00525-6) | 12/26 | High-valence metals modulate the energetics of the 3d-metal oxidation cycle | ⚠️ |
| 57 | [Liu et al., *Nat. Mater.* 2016 — Hybrid inks flatten energy landscape](https://doi.org/10.1038/nmat4800) | 2/14 | Hybrid organic–inorganic inks reduce energetic disorder in CQD solids | ⚠️ |
| 58 | [Saidaminov et al., *Nat. Energy* 2018 — Isovalent small ions](https://doi.org/10.1038/s41560-018-0192-2) | 10/11 | Small isovalent ions suppress vacancies and improve air stability | ⚠️ |
| 59 | [Xing et al., *Nat. Commun.* 2018 — Sky-blue PeLEDs](https://doi.org/10.1038/s41467-018-05909-8) | 12/16 | PLQY 88% @477 nm; 2480 cd/m² @490 nm | ✅ |
| 60 | [Dinh et al., *Nat. Energy* 2018 — Multi-site HER](https://doi.org/10.1038/s41560-018-0296-8) | 10/15 | Destabilizing water molecules in neutral media | ⚠️ |
| 61 | [Gong et al., *Nat. Mater.* 2018 — Electron–phonon in blue emitters](https://doi.org/10.1038/s41563-018-0081-x) | 2/15 | Electron–phonon interaction and blue-emission efficiency | ⚠️ |
| 62 | [Zheng et al., *Nat. Chem.* 2017 — High-valence metal sites](https://doi.org/10.1038/nchem.2886) | 6/18 | Theory-driven design + in situ soft X-ray absorption | ⚠️ |
| 63 | [Long et al., *Nat. Photon.* 2018 — Chiral RD perovskites](https://doi.org/10.1038/s41566-018-0220-6) | 19/24 | Spin control in chiral quasi-2D perovskites | ⚠️ |
| 64 | [Li et al., *JACS* 2019 — Binding-site diversity → ethanol](https://doi.org/10.1021/jacs.9b02945) | 13/15 | Multi-site Ag/Cu; ethanol FE 41% @250 mA/cm²; half-cell EE 24.7% | ✅ |
| 65 | [Ning et al., *Nature* 2015 — QD-in-perovskite solids](https://doi.org/10.1038/nature14563) | 6/10 | PbS QDs epitaxially embedded in a perovskite matrix | ⚠️ |
| 66 | [Wen et al., *JACS* 2021 — Sr–Ru–Ir acidic OER](https://doi.org/10.1021/jacs.1c00384) | 19/25 | 190 mV @10 mA/cm², <225 mV after 1500 h; suppresses LOM | ✅ |
| 67 | [Tran et al., *ACS Catal.* 2023 — OC22](https://doi.org/10.1021/acscatal.2c05426) | 14/17 | Dataset of 62,331 DFT relaxations of oxides, with GNN benchmarks | ✅ |
| 68 | [Quan et al., *Nano Lett.* 2017 — Energy landscape in quasi-2D](https://doi.org/10.1021/acs.nanolett.7b00976) | 6/16 | PLQY 60% at 1.8 mW/cm²; EQE 7.4% | ✅ |
| 69 | [Zheng et al., *Joule* 2017 — S-modulated Sn → formate](https://doi.org/10.1016/j.joule.2017.09.014) | 11/18 | Sulfur-modulated Sn sites give highly selective formate production | ⚠️ |
| 70 | [Zhao et al., *Nat. Commun.* 2018 — Perovskite seeding growth](https://doi.org/10.1038/s41467-018-04029-7) | 7/14 | Stabilized efficiency 21.5%, Voc 1.13 V | ✅ |

The full list is in [index-by-year.md](index-by-year.md) and [index-by-topic.md](index-by-topic.md).
