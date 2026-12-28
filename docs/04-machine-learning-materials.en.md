# 04 · Machine learning and computational materials discovery

> Legend: ✅ verified against the abstract · 📘 textbook background · ⚠️ inference / unverified.

This is **the main thread of Voznyy's independent group (2018–)**. The first item in the research summary listed in his CV consists of "density of states and eigenvectors predictions using graph convolution neural networks," "machine-learning-based force fields for crystalline materials," and "defects and defect tolerance." In U of T News, he called conventional quantum chemistry "computing by brute force"; **his team's ML model can do these calculations 1000 times faster**, so that the group can "start physically creating" new materials "sooner and with greater certainty that they will work" ([U of T News, 2023](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently)).

In recent years, his ML work has followed a clear trajectory: **a shift from "fitting DFT data better" to "asking why ML fails for certain properties"**, together with proposals to inject quantum-mechanical information (orbital charges, Hamiltonians, PDOS) explicitly into the models.

---

## 0. Roadmap

```
2019  ML-in-the-loop optimization of QD synthesis (ACS Nano)
2020  Active learning for CO2 catalysts (Nature, collaboration)  ·  Crystal site feature embedding (Matter, collaboration)
2021  Review: applying ML to develop next-generation functional materials (AFM)
2023  Strain data augmentation → ML geometry optimization (Patterns) · Unconstrained cathode screening + class balancing (Adv Theory Simul)
      ML for direct-bandgap materials (Comput Mater Sci) · Interpretable semiconductor discovery (npj, collaboration) · OC22 (ACS Catal, collaboration)
2024  Stability and transferability of ML force fields (Digital Discovery)
2025  GNN property predictors inverted into molecule generators (Nat Commun) · Training atomic charges with generalized forces (preprint)
2026  ProDosNet electronic fingerprints (PRX Intelligence) · Illusion of chemical continuity / discreteness of the periodic table (preprint)
      Δ-learning baseline paradox (preprint) · Multitask MLIPs with semiempirical orbital charges (arXiv) · Screening of blue OLED phosphors (ChemRxiv)
      QM9 ωB97M-V dataset (Zenodo)
```

---

## 1. Crystal GNN basics 📘

A crystal is represented as a graph $G=(V,E)$: nodes = atoms (features: element, electronegativity, radius…), edges = neighbors within a cutoff radius (features: a Gaussian expansion of the distance, $e_k(d) = \exp[-(d-\mu_k)^2/\sigma^2]$).

**CGCNN-type convolution** (Xie & Grossman 2018):

$$\mathbf v_i^{(t+1)} = \mathbf v_i^{(t)} + \sum_{j,k}\sigma\!\left(\mathbf z_{(i,j)_k}\mathbf W_f + \mathbf b_f\right)\odot g\!\left(\mathbf z_{(i,j)_k}\mathbf W_s + \mathbf b_s\right),\quad \mathbf z_{(i,j)_k} = \mathbf v_i\oplus\mathbf v_j\oplus\mathbf u_{(i,j)_k}$$

The general **message-passing** framework:

$$\mathbf m_i^{(t)} = \sum_{j\in\mathcal N(i)} M_t(\mathbf h_i^{(t)},\mathbf h_j^{(t)},\mathbf e_{ij}),\qquad \mathbf h_i^{(t+1)} = U_t(\mathbf h_i^{(t)},\mathbf m_i^{(t)}),\qquad \hat y = R(\{\mathbf h_i^{(T)}\})$$

The readout $R$ is usually sum or mean pooling. **Sum pooling** naturally guarantees the **extensivity** of the total energy: $E=\sum_i E_i$.

---

## 2. Electronic-structure fingerprints: ProDosNet

**[Neporozhnii et al., *PRX Intelligence* 2026 — Navigating the Materials Space with Machine-Learning-Generated Electronic Fingerprints](https://doi.org/10.1103/g86f-dn26)** (preprint [ChemRxiv 2023](https://doi.org/10.26434/chemrxiv-2023-j1szt-v2); Voznyy: corresponding author) ✅

- Problem: finding new materials "near" known high-performing ones requires a similarity measure; **structural fingerprints often do not translate into similarity of properties**; electronic fingerprints (DOS, band structures) are better, but computing them one by one for >100,000 materials is too expensive.
- **ProDosNet**: a graph convolutional network trained on **atom- and orbital-resolved projected densities of states (PDOS)** that predicts electronic structure at very low cost.
- PDOS fingerprints are generated for **all compounds in the Materials Project** and clustered by orbital-resolved PDOS similarity.
- The authors demonstrate that the approach can find materials with **similar electronic properties but very different structures**, for use in photovoltaics, catalysis, and batteries.

Related project page: [Lawson Climate Institute project "Accelerated discovery of battery materials using ML-predicted projected density of states"](https://lci.utoronto.ca/project/accelerated-discovery-of-battery-materials-using-ml-predicted-projected-density-of-states/) (PhD student Ihor Neporozhnii).

📘 Definition of the PDOS:

$$g_{i,l}(E) = \sum_{n,\mathbf k} w_{\mathbf k}\,\big|\langle \phi_{i,l}|\psi_{n\mathbf k}\rangle\big|^2\,\delta(E-\varepsilon_{n\mathbf k})$$

In practice, $\delta$ is replaced by Gaussian broadening and the result is discretized into a vector on an energy grid; the similarity of two materials can be measured with the cosine similarity $\cos\theta = \frac{\mathbf g_A\cdot\mathbf g_B}{\|\mathbf g_A\|\|\mathbf g_B\|}$ or with the Wasserstein (earth mover's) distance, the latter being more robust to energy shifts. ⚠️ See the original paper for the similarity measure and clustering algorithm that ProDosNet actually uses.

📘 Why electronic fingerprints are better: many functional properties (light absorption, the d-band center in catalysis, cathode redox) are determined directly by the states of specific orbitals of specific elements near the band edges, and such states can occur in compounds with completely different structures.

---

## 3. No need to know the equilibrium structure first: strain augmentation and geometry optimization

**[Dinic et al., *Patterns* 2023 — Strain data augmentation enables machine learning of inorganic crystal geometry optimization](https://doi.org/10.1016/j.patter.2022.100663)** ✅

- Existing ML models need **optimized equilibrium structures** to predict formation energies accurately, but the equilibrium structures of new materials are unknown and require expensive optimization → a screening bottleneck.
- The dataset is augmented with readily available **elastic data**, so that the model learns **the response of the crystal energy to global strain**.
- Adding global strain also improves the model's understanding of **local strain**, significantly increasing the accuracy of energy predictions for distorted structures.
- On this basis, an **ML geometry optimizer** is built, which improves formation-energy predictions for structures with perturbed atomic positions.
- Additional details from the press release: the calculations were run on Niagara, the University of Toronto supercomputer at SciNet, with NSERC funding, and the approach "allows the model to relax a crystal structure to its more stable configuration" ([U of T News](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently)) ✅.

📘 Linear-elastic energy (Voigt notation):

$$E(\boldsymbol\varepsilon) \approx E_0 + \frac{V_0}{2}\,\boldsymbol\varepsilon^{\mathsf T}\mathbf C\,\boldsymbol\varepsilon$$

Once the elastic tensor $\mathbf C$ is known, "free" energy labels can be generated for any small strain $\boldsymbol\varepsilon$. Given a differentiable $\hat E(\mathbf r,\mathbf h)$ ($\mathbf h$ is the lattice matrix), geometry optimization is simply gradient descent:

$$\mathbf F_i = -\frac{\partial\hat E}{\partial\mathbf r_i},\qquad \boldsymbol\sigma = \frac{1}{V}\frac{\partial\hat E}{\partial\boldsymbol\varepsilon},\qquad \mathbf r_i \leftarrow \mathbf r_i + \alpha\,\mathbf F_i$$

---

## 4. Cathode-material screening and class imbalance

**[Dinic & Voznyy, *Adv. Theory Simul.* 2023 — Unconstrained ML Screening for New Li-Ion Cathode Materials Enhanced by Class Balancing](https://doi.org/10.1002/adts.202300081)** ✅

- Earlier models were trained on both lithiated and nonlithiated structures, which amounts to "reproducing the known" and does not generalize to materials whose lithiated structures are unknown.
- The authors train models that **predict the lithiation voltage without requiring an explicit lithiated structure**.
- Among the newly added DFT data, **the most valuable are materials with unfavorable Li binding** (a class missing from the original dataset) → class balancing.
- The screening covers an order of magnitude more materials than previous studies, and the best candidates are verified with DFT; with stability and conductivity constraints added, **572 materials with voltages > 3.5 V** are predicted, some of which are **not based on conventional transition metals**.

📘 For the cathode voltage formula, see [05](05-batteries-energy-storage.md#voltage). Standard remedies for class imbalance: a weighted loss $\mathcal L = \sum_c w_c\sum_{i\in c}\ell_i$, $w_c\propto 1/n_c$; or oversampling of the minority class. This paper instead **actively computes additional** minority-class data, which is especially effective in fields where data can be generated by computation.

Related: ML discovery of direct-bandgap light-emitting and photovoltaic materials [Dinic et al., *Comput. Mater. Sci.* 2023](https://doi.org/10.1016/j.commatsci.2023.112580); the review [Dinic … Voznyy, *Adv. Funct. Mater.* 2021](https://doi.org/10.1002/adfm.202104195) ✅ (summarizing ML-driven materials discovery in optoelectronics, batteries, and electrocatalysis, along with methods, challenges, and trends); crystal site feature embedding for exploring large chemical spaces [Choubisa, *Matter* 2020](https://doi.org/10.1016/j.matt.2020.04.016); interpretable ML discovery of semiconductors [Choubisa, *npj Comput. Mater.* 2023](https://doi.org/10.1038/s41524-023-01066-9).

---

## 5. Machine-learning force fields (MLFF / MLIP)

### 5.1 Basic form 📘

$$E = \sum_i \varepsilon_\theta(\mathcal N_i),\qquad \mathbf F_i = -\nabla_{\mathbf r_i}E,\qquad \mathcal L = \lambda_E\,\big(E-\hat E\big)^2 + \frac{\lambda_F}{3N}\sum_i\big\|\mathbf F_i-\hat{\mathbf F}_i\big\|^2$$

Equivariant networks satisfy $f(\mathbf R\mathbf x) = \mathbf R f(\mathbf x)$ (vector outputs rotate together with the input), so they are naturally correct for vector properties such as forces and dipoles.

### 5.2 Stability and transferability

**[Duangdangchote & Voznyy et al., *Digital Discovery* 2024 — Stability and transferability of MLFFs for MD applications](https://doi.org/10.1039/d4dd00140k)** ✅: the paper benchmarks GNN models for MLFF-MD and **introduces new metrics that go beyond the usual force and energy errors**; with lithium-ion conductors as the example, the aim is to expand the screening of ion conductors for batteries.

📘 Why a small force error ≠ good MD: MD involves long-time integration, and once the model produces an unphysical attractive force outside its training distribution (high temperatures, rare configurations), the trajectory "explodes" (atomic collapse). Evaluation is therefore needed at the level of **stability** (how long a run lasts without crashing) and of **observables** (diffusion coefficients, RDF). The ionic conductivity is computed from MD:

$$D = \lim_{t\to\infty}\frac{\langle|\mathbf r(t)-\mathbf r(0)|^2\rangle}{6t},\qquad \sigma = \frac{n q^2 D}{k_BT\,H_R},\qquad D(T) = D_0 e^{-E_a/k_BT}$$

($H_R$: Haven ratio). Related conference abstract: discovery of solid-state electrolytes assisted by materials graph networks [ECS 2023](https://doi.org/10.1149/ma2023-01452471mtgabs).

### 5.3 Multitask learning with electronic structure: semiempirical orbital charges

**[Neporozhnii et al., arXiv 2026 — Multitask learning with semiempirical orbital charges enables sample-efficient MLIPs](https://doi.org/10.48550/arxiv.2605.24073)** ✅

- Multitask training on the full Hamiltonian works well, but its size grows **quadratically** with the number of atoms, which makes it infeasible for large datasets.
- Instead, **orbital-resolved semiempirical charges** (**GFN1-xTB**, which grow **linearly** with the number of atoms) are used as the auxiliary task, and a dedicated **equivariant** charge-prediction model is implemented.
- Relative to an energy-only baseline, the energy MAE is **reduced by 58%** and **the data requirement drops 5-fold**; relative to a stronger baseline trained jointly on energies and forces, the reduction is still **12%**.
- The models match or outperform those trained on expensive DFT atomic charges; the latent space spontaneously **clusters metals by their chemical properties**; the charges are needed only during training, so inference efficiency is unchanged.

### 5.4 Training atomic charges with a "generalized force"

**[Davis & Voznyy et al., ChemRxiv 2025 — Training Models of Atomic Charge by Predicting a Generalized Force](https://doi.org/10.26434/chemrxiv-2025-p3wd5)** ✅

- The authors propose **perturbing atomic charges** to increase the diversity of the training data and labeling atoms with the corresponding **energy derivatives**; these atom-level labels **are exactly the electronegativities defined in conceptual DFT**.
- A crystal dataset of two-atom unit cells is constructed, and **an external potential is applied** to control the charge transfer between atoms; with the form of the external potential matched to the charge partitioning scheme, the electronegativity difference is computed from the strength of the external potential, and a **near-linear** relationship with the charge transfer is observed.
- Fitting these electronegativity differences by linear regression yields the parameters of a **charge equilibration (QEq) model**.

📘 Conceptual DFT and QEq:

$$\mu = \left(\frac{\partial E}{\partial N}\right)_{v} = -\chi,\qquad \eta = \left(\frac{\partial^2E}{\partial N^2}\right)_{v}$$

$$E(\{q\}) = \sum_i\left(\chi_i q_i + \tfrac12 J_i q_i^2\right) + \sum_{i<j}J_{ij}q_iq_j,\quad \text{s.t.}\ \sum_i q_i = Q \;\Rightarrow\; \chi_i + J_iq_i + \sum_{j\ne i}J_{ij}q_j = \lambda\ (\forall i)$$

This is the **electronegativity equalization principle**. For a two-atom system with $q_A=-q_B=q$, the equilibrium condition gives $\chi_A-\chi_B = -(J_A+J_B-2J_{AB})\,q$: **the electronegativity difference is linear in the charge transfer** — exactly the "near-linear relationship" reported in the abstract, and the hardness parameters can be obtained from the slope by regression.

---

## 6. The "ceiling" of ML: the discreteness of the periodic table

**[Wang … Voznyy, ChemRxiv 2025 — How the Discreteness of the Periodic Table Undermines ML Predictions](https://doi.org/10.26434/chemrxiv-2025-vj4fk)**; extended version **[Voznyy et al., Research Square 2026 — The Illusion of Chemical Continuity Limits ML Generalization](https://doi.org/10.21203/rs.3.rs-10463738/v1)** ([ChemRxiv v2](https://doi.org/10.26434/chemrxiv-2025-vj4fk/v2)) ✅

- The "central dogma" of materials informatics is the **scaling hypothesis**: chemical space is a continuous manifold, and with enough data, deep learning can approximate any structure–property relationship.
- Thermodynamic properties such as formation energies have already approached DFT accuracy, but **bandgap prediction has an error floor (about 0.4 eV) that does not converge with more data**.
- Using a dataset of binary semiconductors and state-of-the-art GNNs (including coGN and foundation-model embeddings), the authors analyze the root cause: **the total-energy landscape is smooth and transferable, whereas the bandgap manifold is topologically disconnected**.
- Consequently, **enlarging the dataset does not improve predictions**; instead, **negative learning** appears: increasing the structural diversity of the training set (for example, adding rock-salt data to a zinc-blende model) **lowers** the prediction accuracy for unseen chemistries.
- The root of the problem lies in **the discrete quantization of atomic orbitals and the resulting band crossings**, which create **non-differentiable cusps** on the property surface.
- Conclusion: simple regression on atomic coordinates cannot resolve the intrinsic discontinuity of eigenvalue phenomena; a deeper integration of quantum mechanics is needed, for example **using the Hamiltonian directly as a descriptor**.

📘 The "cusp" in one line of math: the bandgap is $E_g(\mathbf x) = \min_{\mathbf k}\varepsilon_c(\mathbf k;\mathbf x) - \max_{\mathbf k}\varepsilon_v(\mathbf k;\mathbf x)$. When two bands (for example, the Γ and X valleys) cross as the composition $\mathbf x$ changes,

$$E_g(\mathbf x) = \min\big(a(\mathbf x),\,b(\mathbf x)\big)$$

even if $a,b$ are both smooth, the $\min$ is **not differentiable** at $a=b$ (direct-to-indirect gap transition). The total energy, by contrast, is a sum over all occupied states (plus double-counting terms); at a crossing, the contributions of the two bands are exchanged continuously, so **the total energy remains smooth**. This is the mathematical reason why "the total energy is easy to learn, but the bandgap is hard."

---

## 7. Δ-learning: can a better baseline make things worse?

**[Gameel & Voznyy et al., Research Square 2026 — When a better baseline makes delta learning worse](https://doi.org/10.21203/rs.3.rs-11733069/v1)** ✅

- Δ-learning trains on the residuals of an approximate baseline, and it is often assumed that "the smaller the residuals, the better"; the authors show that **scale-based heuristics are not sufficient for choosing a baseline**.
- Baselines for molecular total energies are tested with local GNNs (**GemNet-T, SchNet**): replacing a linear baseline with a neural network fitted to the same element counts **makes the residuals smaller in scale, but the test errors of both networks increase**, with the GemNet-T error **more than doubling**.
- Across several local structural descriptors, more flexible baselines leave smaller residuals that are nonetheless **harder to learn** relative to their scale; **semiempirical baselines** leave larger residuals yet improve in-domain accuracy and out-of-domain transferability.
- Before training, the difference is characterized by a **scale-normalized graph Dirichlet roughness**, which varies in step with the normalized prediction error and can serve as a diagnostic for choosing the target.
- The authors propose a principle of **baseline complementarity**: a good baseline should capture the part of the contribution that the downstream architecture **finds hard to predict**.
- Accompanying data: **[Gameel & Voznyy, Zenodo 2026 — Psi4 total energies of 130,807 QM9 molecules at ωB97M-V/def2-SVPD](https://doi.org/10.5281/zenodo.24203174)**.

📘 Graph Dirichlet energy (roughness):

$$\mathcal E_D(f) = \frac12\sum_{(i,j)\in E} w_{ij}\,(f_i - f_j)^2 = \mathbf f^{\mathsf T}\mathbf L\,\mathbf f$$

($\mathbf L$: graph Laplacian). Normalized by the signal variance, it measures "how sharply" the target varies over the graph; local message-passing networks are essentially low-pass filters and are good at learning smooth signals. ⚠️ See the original paper for the exact definition of the normalization.

---

## 8. Generation: running a GNN in reverse

**[Therrien, … Voznyy, *Nat. Commun.* 2025 — Using GNN property predictors as molecule generators](https://doi.org/10.1038/s41467-025-59439-1)** (Voznyy: corresponding author, 45 citations) ✅

- The **invertibility** of neural networks is used to generate molecular structures with target electronic properties directly: starting from a random graph or an existing molecule, **the GNN weights are kept fixed and gradient ascent is performed on the input (the molecular graph)**, pushing it toward the target property.
- **Valence rules are strictly enforced** through careful graph construction.
- The method **relies entirely on the property predictor** and requires no additional training of a generative model on molecular structures.
- Molecules with a specified HOMO–LUMO gap (verified by DFT) and a specified octanol–water partition coefficient, logP, are generated; hit rates are comparable to or better than those of state-of-the-art generative models, with **higher diversity**.
- During validation, a dataset of **1617 new molecules** and their DFT properties was built, which can serve as an **out-of-distribution test set** for models trained on QM9.

📘 Formalization:

$$\mathbf A^*,\mathbf X^* = \arg\min_{\mathbf A,\mathbf X}\big(f_\theta(\mathbf A,\mathbf X) - y^\star\big)^2,\qquad \mathbf X\leftarrow\mathbf X - \eta\,\nabla_{\mathbf X}\mathcal L,\ \ \mathbf A\leftarrow\mathbf A - \eta\,\nabla_{\mathbf A}\mathcal L$$

The discrete adjacency matrix and atom types have to be relaxed into continuous variables (for example, through a softmax parameterization) and projected back onto a graph that satisfies valence after each step. ⚠️ See the original paper for the specific relaxation and constraint construction. The method shares its roots with DeepDream and adversarial examples: all of them take gradients with respect to the input.

### 8.1 Phosphorescent blue OLED emitters

**[Davis … Voznyy, ChemRxiv 2026 — Accelerating discovery of phosphorescent blue OLED emitters using chemical foundation models](https://doi.org/10.26434/chemrxiv.15003869/v1)** ✅: on an experimental dataset extracted from the literature, **MLIP-based predictions of emission wavelengths are no worse than those of empirical ML**; MLIPs are used to screen **millions of molecules** for blue emission; the authors recommend that virtual screening in the future focus on "machine learned proxies for DFT prediction pipelines" rather than on models fitted directly to experimental data. 📘 The phosphorescence of Ir complexes arises because strong spin–orbit coupling makes the T₁→S₀ transition allowed; the emission energy ≈ $E(T_1)-E(S_0)$ can be computed with ΔSCF (optimizing the T₁ and S₀ geometries separately), and this is precisely the step at which MLIPs can replace DFT.

---

## 9. Active learning and closed loops <a id="active-learning"></a>

- **ML-in-the-loop synthesis**: [Voznyy, *ACS Nano* 2019](https://doi.org/10.1021/acsnano.9b03864) (see [01 §4.5](01-colloidal-quantum-dots.md)).
- **Active-learning discovery of CO₂ catalysts**: [Zhong, *Nature* 2020](https://doi.org/10.1038/s41586-020-2242-8) (see [03 §3.4](03-electrocatalysis.md)).
- AI + high-throughput experimentation accelerating the discovery of reaction mechanisms (invited talk) [Han … Sargent, ECS 2025](https://doi.org/10.1149/ma2025-01381828mtgabs).

📘 Bayesian optimization: a Gaussian-process surrogate provides the posterior mean $\mu(\mathbf x)$ and standard deviation $\sigma(\mathbf x)$, and an acquisition function selects the next experiment:

$$\text{UCB}(\mathbf x) = \mu(\mathbf x) + \kappa\,\sigma(\mathbf x),\qquad \text{EI}(\mathbf x) = (\mu - f^*)\,\Phi(z) + \sigma\,\phi(z),\ \ z = \frac{\mu - f^*}{\sigma}$$

$\kappa$ controls "exploitation vs exploration." In a self-driving lab (SDL), this loop is carried out by robots that perform the synthesis and characterization.

---

## 10. Takeaways

1. **Data engineering > piling on models**: strain augmentation, class balancing, and the choice of Δ-learning baselines are all ways of "giving the model a more suitable learning target."
2. **The return of physics priors**: PDOS fingerprints, multitask learning with orbital charges, generalized forces and electronegativity, Hamiltonian descriptors — putting quantum-mechanical structure explicitly back into the models.
3. **Honest negative results**: the bandgap error floor and negative learning mark the limits of the "big data" paradigm, which is of methodological significance for the entire materials-ML community.
4. **His own summary**: on 2026-03-06 Voznyy gave a seminar at the Brockhouse Institute for Materials Research, McMaster University, titled *What AI can and cannot do for materials discovery?* ([event page](https://brockhouse.mcmaster.ca/events/what-ai-can-and-cannot-do-for-materials-discovery/)). According to the abstract on the event page: conventional materials AI mostly **interpolates** between known trends and has not learned the physics; problems where the local atomic environment is enough, such as ion diffusion in solid electrolytes (§5.2), are the "easy" successes of MLIPs; catalysis needs a description of long-range charge transfer, where conventional MLIPs fail completely, and he proposes fourth-generation potentials and "electronegativity training" as the remedy (see §5.4); finally, he argues for moving from fitting data to **discovering laws**: using low-rank constraints such as singular value decomposition (SVD) to compress data into physical laws, going from interpolation to extrapolation.
