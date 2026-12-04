# 05 · Batteries and energy storage: cathodes, electrolytes, and interfaces

> Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified.

Batteries are a new research area that Voznyy took up after starting his independent group (CV: "phase stability of Li-ion cathodes; solid-state electrolytes with high ionic conductivity; supercapacitors"). Its hallmark is **computational screening + small-scale experimental validation** run in parallel: ML predicts cathode voltages and MLFFs simulate ion conductors, while the group also runs experiments on Li-rich cathodes, co-solvent-electrolyte capacitors, and other systems. In the index, the BAT tag covers about 11 journal articles, plus cross-cutting work in the ML research area.

---

## 1. Thermodynamics

### 1.1 Average intercalation voltage <a id="voltage"></a> 📘

The average voltage of a cathode over the lithium-content range $x_1\to x_2$ (Aydinol–Ceder formula; for the derivation, see [`math/derivations.md#voltage`](../math/derivations.md#voltage)):

$$\bar V = -\frac{E(\mathrm{Li}_{x_2}\mathrm{M}) - E(\mathrm{Li}_{x_1}\mathrm{M}) - (x_2-x_1)\,E(\mathrm{Li_{metal}})}{(x_2-x_1)\,e}$$

Here DFT total energies are used to approximate the Gibbs free energies (the $PV$ and entropy terms are neglected; the error is usually <0.1 V). Transition-metal oxides need a **DFT+U** correction for the self-interaction of the d electrons; otherwise the voltages come out systematically too low.

**This is why "no lithiated structure needed" in [04 §4](04-machine-learning-materials.md) matters**: the formula requires the relaxed structure of $\mathrm{Li}_{x_2}\mathrm{M}$, but for a new material the Li site occupancy and the relaxed structure are unknown; the Voznyy group trained a model to predict the voltage directly from the nonlithiated structure, bypassing this step.

### 1.2 Specific capacity and energy density 📘

$$Q_{\text{theo}} = \frac{n F}{3.6\,M}\ \ [\mathrm{mAh\,g^{-1}}],\qquad E = \int V\,dQ$$

Example: LiCoO₂ ($M=97.9$ g/mol, $n=1$) has a theoretical capacity of 274 mAh/g, but in practice only about half of it is used (about 0.5 Li) to avoid structural instability.

### 1.3 Electrolyte stability window 📘

The oxidation/reduction limits of an electrolyte are set by the position of its HOMO/LUMO (more precisely, the oxidation/reduction potentials of its solvation structures) relative to the electrochemical potentials of the electrodes. If the electrochemical potential of the cathode $\mu_c$ lies below the electrolyte HOMO, the electrolyte is oxidized unless a passivating **cathode–electrolyte interphase (CEI)** forms; the counterpart on the anode side is the **SEI**.

---

## 2. Li-rich layered oxides and Ni-rich cathodes

### 2.1 Li-rich layered oxides (LLO) 📘

Typical composition: $\mathrm{Li_{1.2}Mn_{0.6}Ni_{0.2}O_2} = 0.5\,\mathrm{Li_2MnO_3}\cdot0.5\,\mathrm{LiNi_{0.5}Mn_{0.5}O_2}$. On the first charge, above about 4.5 V, the $\mathrm{Li_2MnO_3}$ component is activated and **anionic (oxygen) redox** $\mathrm{O^{2-}\to O^{n-}}$ takes place, delivering a high capacity of >250 mAh/g; the price is **oxygen release**, transition-metal migration, a **layered → spinel** phase transformation at the surface, and **voltage fade**.

### 2.2 In situ carbonate CEI (Voznyy: corresponding author)

**[Vahdatkhah & Voznyy et al., *APL Energy* 2023 — In situ cathode-electrolyte interphase enables high cycling stability of Co-free Li-rich layered cathodes](https://doi.org/10.1063/5.0150919)** ✅

- The root cause of the poor cycle life of LLOs: **electrolyte decomposition** at high voltage → damage → a surface-initiated **layered→spinel** transformation; Co-free LLOs are more challenging still.
- A **polyol-assisted one-pot method** is used to synthesize nanostructured Co-free LLO with an in situ **carbonate coating** (**Li₂CO₃@LLO**).
- The inorganic coating **suppresses oxygen release**, provides good Li-ion transport, and prevents side reactions with the electrolyte.
- **76% capacity retention after 1000 cycles at 0.2 C**, with no Co at all.

Related collaborations: Co-free Li-rich cathodes modified with polypyrrole nanostructures [Vahdatkhah, *J. Electroanal. Chem.* 2022](https://doi.org/10.1016/j.jelechem.2022.116317); surface oxygen-vacancy engineering of concentration-gradient Co-free Li-rich cathodes [Vahdatkhah, *Mater. Today Sustain.* 2022](https://doi.org/10.1016/j.mtsust.2022.100309).

### 2.3 High-voltage NMC811: is it the cathode or the electrolyte that fails?

**[Kim & Voznyy, *ACS Appl. Eng. Mater.* 2026 — Cathode vs Electrolyte: Decoupling the Origins of Degradation in High-Voltage Ni-Rich Lithium-Ion](https://doi.org/10.1021/acsaenm.6c00999)** ✅

- Method: cyclic voltammetry in a three-electrode cell at a **scan rate close to cycling conditions (1.0 mV/s)**, combined with post-cycling ¹H NMR, ex situ XRD, SEM, and XRF, to decouple intrinsic cathode degradation from electrolyte degradation.
- Controls: an inert glassy-carbon working electrode; a 0.5 M LiTFSI/PC electrolyte.
- Finding 1: conventional **LiPF₆/EC/DMC electrolyte already undergoes oxidative decomposition on the inert electrode at ≥4.2 V vs Li/Li⁺**, and its characteristic decomposition products also appear when NMC811 is cycled.
- Finding 2: in LiTFSI/PC, NMC811 shows only slight solvent oxidation up to 4.3 V, but **at 4.5 V rapid surface reconstruction and a rock-salt phase appear**.
- Finding 3: NMC811 + LiPF₆/EC/DMC shows rapid electrochemical degradation at 4.3 V (**68 ± 13% loss of oxidation peak current after 20 cycles**), and an **intermediate superlattice phase** appears earlier in XRD.
- Summary: **around 4.3 V, the oxidative instability of the electrolyte is the main trigger**; at higher voltages a synergistic cathode–electrolyte mechanism operates → electrolytes that remain stable at higher voltages and protection of the cathode surface are needed.

📘 Background chemistry:

- LiPF₆ hydrolysis chain: $\mathrm{LiPF_6 \rightleftharpoons LiF + PF_5}$, $\mathrm{PF_5 + H_2O \to POF_3 + 2HF}$; HF corrodes the cathode and leaches transition metals.
- Ni-rich cathodes undergo the **H2→H3 phase transition** at about 4.2 V; the abrupt c-axis contraction causes intraparticle stress and microcracks.
- Surface Ni⁴⁺ is highly reactive; after oxygen loss, Ni²⁺ migrates into the Li layers and forms a **NiO-type rock-salt phase**, which hinders Li transport.
- Peak current in cyclic voltammetry (Randles–Ševčík, reversible system): $i_p = 0.4463\,nFAC\sqrt{\dfrac{nFvD}{RT}}$; the decay of the peak current reflects a loss of active material/kinetics.

### 2.4 Sodium-ion cathodes

**[Jamil et al., *ACS AMI* 2024 — Sb-Doped Biphasic P2/O3-Type Mn-Rich Layered Oxide Cathode for Sodium-Ion Batteries](https://doi.org/10.1021/acsami.3c15667)** (Voznyy: 7th author). 📘 Delmas notation: P/O indicates that Na occupies prismatic (P) or octahedral (O) sites, and the digit gives the number of transition-metal layers in the repeat unit. The P2 phase offers fast Na⁺ diffusion and the O3 phase a high initial Na content; the biphasic design aims to combine the two.

---

## 3. Solid-state electrolytes and lithium metal

- **ML force fields for simulating ion conductors**: [Duangdangchote & Voznyy, *Digital Discovery* 2024](https://doi.org/10.1039/d4dd00140k) (see [04 §5.2](04-machine-learning-materials.md)); discovery of solid-state electrolytes assisted by materials graph networks [ECS 2023](https://doi.org/10.1149/ma2023-01452471mtgabs).
- **Lateral lithium flux suppresses dendrites**: [Zhang et al., *Energy Environ. Sci.* 2026 — Suppressing dendrites via lateral lithium flux in Li metal solid-state batteries](https://doi.org/10.1039/d6ee02327d) (Voznyy: 9th author). ⚠️ Inferred from the title: promoting lateral diffusion/redistribution of Li along the interface makes the deposition uniform and avoids the local current concentration that triggers dendrites.
- **Ligand effects in silicane anodes**: [Deng et al., *Chem. Mater.* 2021](https://doi.org/10.1021/acs.chemmater.1c03254).

📘 Ionic conductivity: $\sigma T = A\exp(-E_a/k_BT)$; Nernst–Einstein relation: $\sigma = nq^2D/(k_BT)$. Sand's time for the onset of dendrites (liquid, binary electrolyte):

$$\tau_{\text{Sand}} = \pi D\,\frac{(z\,c_0\,F)^2}{4\,(J\,t_a)^2}$$

($t_a = 1-t_+$ is the anion transference number). The higher the current density, the faster lithium ions are depleted at the interface and the earlier dendrites appear; in solid-state systems, interfacial contact, grain-boundary electronic conductivity, and mechanical stress must also be considered.

---

## 4. Aqueous/co-solvent electrolytes and capacitors

### 4.1 Reducing water activity to widen the voltage window (Voznyy: corresponding author)

**[Khosrozadeh … Voznyy, *J. Mater. Chem. A* 2022 — Reduced water activity in co-solvent electrolyte enables 2 V zinc-ion hybrid capacitors](https://doi.org/10.1039/d2ta02345h)** ✅: a **water/acetonitrile co-solvent electrolyte** enables dendrite-free Zn deposition and, by **mitigating water deprotonation**, circumvents the cathodic challenge associated with aqueous electrolytes, giving a 2 V zinc-ion hybrid capacitor with a long lifetime and high energy density.

Earlier work: water/acetonitrile co-solvent electrolytes allow carbon-based supercapacitors to use smaller ions and reach higher energy densities [Khosrozadeh, *J. Power Sources* 2021](https://doi.org/10.1016/j.jpowsour.2021.229905).

📘 Why 2 V matters: the energy stored in a capacitor is $E = \tfrac12 CV^2$, so raising the voltage from the 1.23 V thermodynamic window of water to 2 V increases the energy by a factor of $(2/1.23)^2\approx 2.6$. The co-solvent (acetonitrile) competes with water for hydrogen bonds and coordinates to the cations, which reduces the amount of "free water" and raises the kinetic overpotential for water splitting. The standard potential of Zn²⁺/Zn, −0.76 V vs SHE, lies below that of the HER, so suppressing water reduction is the key to a stable zinc anode.

📘 Electric double-layer capacitance (Helmholtz approximation): $C = \varepsilon_r\varepsilon_0A/d$. The smaller the ions and the easier their desolvation, the more readily they enter the sub-nanometer pores of porous carbon and the larger the effective $A$ — this is the physical basis of "using smaller ions for achieving superior energy density" (⚠️ this interpretation of the mechanism in the 2021 paper is inferred from the title).

### 4.2 Aqueous aluminum-metal batteries

**[Dong et al., *Adv. Energy Mater.* 2021 — SEI Engineering for Aqueous Aluminum Metal Batteries: A Critical Evaluation](https://doi.org/10.1002/aenm.202100077)** (Voznyy: 4th author, ~120 citations): a critical evaluation of SEI engineering in aqueous Al-metal batteries (⚠️ see the original paper for the conclusions). 📘 The potential of Al³⁺/Al, −1.66 V vs SHE, lies far below that of the HER, and the surface Al₂O₃ passivation film hinders reversible plating, so whether aqueous Al-metal anodes are truly reversible has long been debated. Conference version: [ECS 2021](https://doi.org/10.1149/ma2021-017425mtgabs).

---

## 5. Critical-metal recycling (cross-cutting work)

**[Zhang et al., *Inorg. Chem.* 2023 — Metal–Tributyl Phosphate Complexes during Supercritical Fluid Extraction of NdFeB Magnets, DFT + XAS](https://doi.org/10.1021/acs.inorgchem.2c04508)**: uses DFT and X-ray absorption spectroscopy to study the complexes that tributyl phosphate (TBP) forms with rare earths/iron in supercritical CO₂, in support of the recycling of NdFeB permanent magnets (⚠️ see the original paper for details).

---

## 6. Takeaways

1. Computational side: **the voltage formula + ML that bypasses the lithiated structure** and **MLFF-MD screening of ion conductors** are the two lines of work that apply the methods of [04](04-machine-learning-materials.md) to energy storage.
2. Experimental side: the emphasis is on **mechanistic decoupling** (NMC811 cathode vs electrolyte) and **interfacial chemistry** (in situ CEI, control of water activity).
3. Common theme: side reactions at interfaces determine lifetime, whereas the thermodynamic window is only a necessary condition.
