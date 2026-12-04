# 03 · 电催化与碳捕集：从吸附能到选择性
# Electrocatalysis & Carbon Capture: from adsorption energies to selectivity

> 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实。

2016 年起，Sargent 组把材料设计能力扩展到电催化，Voznyy 负责 DFT 和后来的机器学习筛选。独立建组后，他把方向收窄到**氮/碳电还原、酸性析氧、可靠的产物检测**和**电化学 CO₂ 捕集**（CV 研究概述："nitrogen and carbon electroreduction; CO₂ capture"）。

---

## 1. 共同的理论框架 · Shared theory

### 1.1 计算氢电极 Computational Hydrogen Electrode (CHE) 📘

Nørskov 等人的 CHE 模型把每一步"质子-电子对"转移的自由能写成

$$\Delta G_i(U) = \Delta E_i + \Delta \text{ZPE}_i - T\Delta S_i - eU + k_BT\ln 10\cdot \text{pH}$$

- $\Delta E$ 来自 DFT 吸附能；ZPE 与熵来自振动频率/气相表；
- 关键技巧：在 RHE 标度 0 V 时 $\mathrm{H^+ + e^- \rightleftharpoons \tfrac12 H_2}$ 处于平衡，所以 $\mu(\mathrm{H^+}+e^-) = \tfrac12\mu(\mathrm{H_2}) - eU$，无需显式计算溶剂化质子。

**极限电位** $U_L = \max_i(\Delta G_i)/e$，**理论过电位** $\eta = U_L - U^0$。推导见 [`math/derivations.md#che`](../math/derivations.md#che)。

### 1.2 标度关系与火山图 📘

同一表面上的含氧中间体吸附能高度相关，例如

$$\Delta G_{\mathrm{OOH^*}} \approx \Delta G_{\mathrm{OH^*}} + 3.2\ \text{eV}$$

OER 理想情况每步应为 1.23 eV，即 $\Delta G_{\mathrm{OOH^*}} - \Delta G_{\mathrm{OH^*}} = 2.46$ eV；标度关系把它"锁"在 3.2 eV，导致

$$\eta_{\text{OER}}^{\min} \approx \frac{3.2 - 2.46}{2}\ \text{V} \approx 0.37\ \text{V}$$

以描述符 $\Delta G_{\mathrm{O^*}} - \Delta G_{\mathrm{OH^*}}$ 作横坐标画活性得到"火山图"：太强吸附 → 产物脱附难；太弱 → 活化难。**打破标度关系**（多位点、晶格氧参与、局域场）是该方向的核心主题。

### 1.3 d 带模型 📘

过渡金属表面吸附强度与 d 带中心 $\varepsilon_d$（相对费米能级）相关：$\varepsilon_d$ 越高，反键态越空，吸附越强。合金化、应变、配体效应都通过移动 $\varepsilon_d$ 来调吸附能。

### 1.4 实验指标 📘

| 指标 | 公式 |
|---|---|
| 法拉第效率 FE | $\text{FE}_k = \dfrac{z_k F n_k}{Q}$（$z_k$：生成 1 mol 产物所需电子数） |
| 分电流密度 | $j_k = \text{FE}_k\cdot j_{\text{total}}$ |
| 半电池能量效率 | $\text{EE}_{\text{half}} = \dfrac{(E_{\text{OER}}^0 - E_k^0)\,\text{FE}_k}{E_{\text{OER}}^0 - E_{\text{applied}}}$，常取 $E^0_{\text{OER}} = 1.23$ V |
| Tafel 关系 | $\eta = b\log_{10}(j/j_0)$，由 Butler–Volmer 高过电位极限得到 |

---

## 2. 析氧反应 OER：高价金属与酸性稳定性

### 2.1 四电子机理 📘

吸附质演化机理（AEM，酸性写法）：

$$\begin{aligned}
\mathrm{H_2O} + {*} &\to \mathrm{OH^*} + \mathrm{H^+} + e^- \\
\mathrm{OH^*} &\to \mathrm{O^*} + \mathrm{H^+} + e^- \\
\mathrm{O^*} + \mathrm{H_2O} &\to \mathrm{OOH^*} + \mathrm{H^+} + e^- \\
\mathrm{OOH^*} &\to {*} + \mathrm{O_2} + \mathrm{H^+} + e^-
\end{aligned}\qquad \sum \Delta G = 4.92\ \text{eV}$$

**晶格氧机理（LOM）**：晶格 O 直接参与 O–O 成键，可绕开标度关系，活性更高，但会导致晶格坍塌、金属溶出（稳定性差）。

### 2.2 高价金属调制 3d 氧化物

**[Zhang et al., *Science* 2016 — Homogeneously dispersed multimetal oxygen-evolving catalysts](https://doi.org/10.1126/science.aaf1525)**（Voznyy 第 3 作者，引用 ~2500，**本库被引最高**）✅

- DFT 预测：**非 3d 的高价金属（如 W）可调制 3d 金属氧化物**，为 OER 中间体提供近最优吸附能；
- 开发**室温溶胶-凝胶合成**得到金属原子级均匀分布的**凝胶态 FeCoW 羟基氧化物**；
- 碱性电解液中 10 mA/cm² 下过电位 **191 mV**（当时报道最低），运行 **>500 h** 无衰减；
- X 射线吸收与计算揭示 W、Fe、Co 之间的协同作用优化了局域配位和电子结构。

📘 为什么要"原子级均匀"：若用高温退火，W 会相分离成 WO₃，Fe/Co/W 不再处于同一局域环境，协同效应消失；室温溶胶-凝胶法动力学上"冻结"了均匀分布。

后续：理论驱动设计高价金属位并用原位软 X 射线吸收确认 [Zheng et al., *Nat. Chem.* 2017](https://doi.org/10.1038/nchem.2886)；高价金属调制 3d 金属氧化循环能量学 [Zhang et al., *Nat. Catal.* 2020](https://doi.org/10.1038/s41929-020-00525-6)（⚠️ 两篇细节见原文）。

### 2.3 酸性 OER：用 Ir 抑制 Ru 的晶格氧参与

**[Wen et al., *JACS* 2021 — Stabilizing Highly Active Ru Sites by Suppressing Lattice Oxygen Participation in Acidic Water Oxidation](https://doi.org/10.1021/jacs.1c00384)** ✅

- 质子交换膜（PEM）电解槽阳极：Ir 基催化剂活性不足，Ru 基更活泼但会溶解——与 **LOM** 相关；
- 开发 **Sr–Ru–Ir 三元氧化物**：酸性 10 mA/cm² 过电位 **190 mV**，**1500 h** 后仍 < 225 mV；
- XAS 与 **¹⁸O 同位素标记在线质谱**表明，**Ru–O–Ir 局域结构抑制了晶格氧参与**；Sr 和 Ir 调制 Ru 的电子结构、优化含氧中间体吸附。

### 2.4 廉价酸性 OER（Voznyy 通讯）

| 论文 | 结果 ✅ |
|---|---|
| [Singh et al., *ACS Mater. Lett.* 2020 — Manganese MOF Enables Efficient OER in Acid](https://doi.org/10.1021/acsmaterialslett.0c00123) | 首次在酸中（pH 1.3）展示 Mn-MOF 的 OER 能力；MOF/炭黑复合物在 10 与 50 mA/cm² 下过电位 **539 / 764 mV**，优于 MnO₂ 的 715 / 898 mV |
| [Singh & Voznyy, *Results Mater.* 2022 — FeAlCr is an economical catalyst for OER in acid](https://doi.org/10.1016/j.rinma.2022.100303) | 价格约为 IrO₂ 的 **1/670**；652 mV 过电位达 10 mA/cm²，法拉第效率约 70%，pH 1.3 下维持 **100 h** |

📘 Pourbaix 图视角：酸性氧化电位下，大多数 3d 金属热力学上会溶解（$\mathrm{M \to M^{n+}}$），只有 Ir/Ru 氧化物以及少数钝化合金（如含 Cr、Al 形成致密氧化膜）可动力学稳定。

### 2.5 析氢 HER

**[Dinh et al., *Nat. Energy* 2018 — Multi-site electrocatalysts for hydrogen evolution in neutral media by destabilization of water molecules](https://doi.org/10.1038/s41560-018-0296-8)**：中性介质中水解离是 HER 速控步，多位点催化剂通过"去稳定化"水分子加速 Volmer 步（⚠️ 具体材料见原文）。光电化学分解水：ZnFe₂O₄ "叶子"长在 TiO₂ "树"上 [Zheng, *Small* 2016](https://doi.org/10.1002/smll.201600534)。

---

## 3. CO₂ 电还原 CO₂RR

### 3.1 反应网络 📘

| 产物 | 半反应 | 电子数 $z$ | $E^0$ (V vs RHE) |
|---|---|---|---|
| CO | $\mathrm{CO_2 + 2H^+ + 2e^- \to CO + H_2O}$ | 2 | −0.10 |
| 甲酸 HCOOH | $\mathrm{CO_2 + 2H^+ + 2e^- \to HCOOH}$ | 2 | −0.12 |
| 甲烷 CH₄ | $\mathrm{CO_2 + 8H^+ + 8e^- \to CH_4 + 2H_2O}$ | 8 | +0.17 |
| 乙烯 C₂H₄ | $\mathrm{2CO_2 + 12H^+ + 12e^- \to C_2H_4 + 4H_2O}$ | 12 | +0.08 |
| 乙醇 C₂H₅OH | $\mathrm{2CO_2 + 12H^+ + 12e^- \to C_2H_5OH + 3H_2O}$ | 12 | +0.09 |

选择性由关键中间体吸附决定：$^*\mathrm{COOH}$ 弱结合、$^*\mathrm{CO}$ 易脱附 → CO（Au、Ag）；$^*\mathrm{OCHO}$ 稳定 → 甲酸（Sn、Pd、Bi）；$^*\mathrm{CO}$ 中等结合并能 C–C 偶联 → C₂₊（只有 Cu）。

### 3.2 场致试剂浓缩

**[Liu et al., *Nature* 2016 — Enhanced electrocatalytic CO₂ reduction via field-induced reagent concentration](https://doi.org/10.1038/nature19060)**（Voznyy 第 5 作者，引用 ~2100）：纳米尖端的高曲率产生强局域电场，吸引水合阳离子聚集，进而提高尖端附近 CO₂ 浓度（⚠️ 体系与数据见原文）。

📘 物理：半径 $r$ 的导体尖端表面场强 $E\approx \phi/r$；离子浓度服从 Boltzmann 分布 $c(x) = c_\infty\exp(-z e\phi(x)/k_BT)$；扩散层厚度由 Debye 长度给出

$$\lambda_D = \sqrt{\frac{\varepsilon_r\varepsilon_0 k_BT}{2N_Ae^2 I}}$$

1 M 电解液中 $\lambda_D\approx0.3$ nm，所以只有曲率半径接近纳米尺度时才会显著放大局域场。

### 3.3 选择性设计

| 产物 | 论文 | 要点 |
|---|---|---|
| 甲酸 | [Klinkova, *ACS Catal.* 2016](https://doi.org/10.1021/acscatal.6b01719) | 理性设计 Pd 催化剂 |
| 甲酸 | [Zheng, *Joule* 2017](https://doi.org/10.1016/j.joule.2017.09.014) | **硫调制 Sn 位**高选择性生成甲酸盐（引用 ~530） |
| 甲酸 | [Abdinejad, *Adv. Energy Mater.* 2023](https://doi.org/10.1002/aenm.202300402)；[Fang, *Appl. Catal. A* 2026](https://doi.org/10.1016/j.apcata.2026.121140) | MXene 插入 Cu–Pd 气凝胶；B,N 共掺氧化石墨烯负载 CuSn 气凝胶 |
| 乙醇 | **[Li et al., *JACS* 2019 — Binding Site Diversity Promotes CO₂ Electroreduction to Ethanol](https://doi.org/10.1021/jacs.9b02945)** ✅ | 在 Cu 中引入**多样化结合位点**，去稳定乙烯路径中间体，从而促进乙醇；Ag/Cu 双金属在 250 mA/cm²、−0.67 V vs RHE 下乙醇 FE **41%**，阴极半电池能量效率 **24.7%**；原位 Raman 的 CO 伸缩带显著宽于纯 Cu，对应结合构型多样性 |
| CO | [Wang, *J. Energy Chem.* 2025](https://doi.org/10.1016/j.jechem.2025.07.084)；[Wang, *JCIS* 2026](https://doi.org/10.1016/j.jcis.2026.140712) | Re 氧化物掺杂 Ag 气凝胶 + 表面离子液体；镧系掺杂 Ag 气凝胶调控 CO/合成气 |
| CH₄/CO、乙酸 | [Abdinejad, *ACS Sustain. Chem. Eng.* 2020](https://doi.org/10.1021/acssuschemeng.0c02791)；[Abdinejad, *Chem. Eur. J.* 2023](https://doi.org/10.1002/chem.202203977) | 碳纳米管上的吡啶卟啉；异相化亲水 Mn 卟啉 |
| 碳酸盐直接还原 | [Li et al., *ACS Energy Lett.* 2019](https://doi.org/10.1021/acsenergylett.9b00975) | 直接从碳酸盐电解液还原，避免 CO₂ 气体纯化（引用 ~310） |
| 光热/振动激活 | [Loh et al., *ACS Nano* 2026](https://doi.org/10.1021/acsnano.6c03111) | 超黑体超表面激活 CO₂ 振动模式提升选择性 |

**用公式复核 Li 2019 的能量效率** 📘：乙醇 $E^0=0.09$ V，

$$\text{EE}_{\text{half}} = \frac{(1.23-0.09)\times0.41}{1.23-(-0.67)} = \frac{1.14\times0.41}{1.90} \approx 24.6\%$$

与论文报告的 24.7% 一致（差异来自取整）。

📘 碳酸盐问题：碱性/中性 GDE 中 $\mathrm{CO_2 + 2OH^- \to CO_3^{2-} + H_2O}$ 消耗大量 CO₂（单程碳利用率理论上限约 50% 对 CO），碳酸盐电解或酸性 CO₂RR 都是针对这一问题。

### 3.4 主动机器学习发现 CO₂ 催化剂

**[Zhong et al., *Nature* 2020 — Accelerated discovery of CO₂ electrocatalysts using active machine learning](https://doi.org/10.1038/s41586-020-2242-8)**（Voznyy 第 12 作者，引用 ~1700）

⚠️ 以下细节来自对该论文的普遍认知，未能在本次检索中取得摘要原文核对，请以原文为准：用 DFT + 机器学习主动学习循环，在大量含 Cu 金属间化合物的表面/位点上筛选 CO 吸附能接近最优值的候选，识别出 **Cu–Al** 体系，实验上在高电流密度下获得很高的乙烯法拉第效率。

📘 主动学习循环：代理模型 $\hat f(\mathbf x)$ 预测吸附能 → 选取"最接近最优描述符"或"不确定度最大"的位点做 DFT → 加入训练集 → 重训练。详见 [04](04-machine-learning-materials.md#active-learning)。

### 3.5 "吸附能必要但不充分"

**[Chatterjee et al., *ACS Catal.* 2026 — Adsorption Energies Are Necessary but Not Sufficient to Identify Good Catalysts](https://doi.org/10.1021/acscatal.6c04297)**（Voznyy 第 7 作者）：标题即结论——仅靠吸附能描述符筛选不足以识别好催化剂（⚠️ 文中提出的额外判据请查原文）。📘 常被忽视的因素包括：动力学势垒（非热力学）、表面在工况下的重构与覆盖度、溶剂与电场效应、传质。

### 3.6 开放数据集 OC22

**[Tran et al., *ACS Catal.* 2023 — The Open Catalyst 2022 (OC22) Dataset and Challenges for Oxide Electrocatalysts](https://doi.org/10.1021/acscatal.2c05426)**（Voznyy 第 14 作者，引用 ~525）✅

- 针对 OER 关键的**氧化物**缺少训练数据：**62,331** 次 DFT 弛豫（约 **985 万**次单点计算），覆盖多种氧化物、覆盖度和吸附质；
- 定义广义总能任务（超越吸附能预测），测试多种 GNN 基线并给出标准划分；
- 把化学差异很大的 OC20 与 OC22 结合微调，GemNet-OC 能量预测提升约 **36%**；联合训练使 OC20 总能提升约 19%、OC22 力预测提升约 9%；能复现文献吸附能和 OER 标度关系。

---

## 4. 氮循环：NRR、硝酸盐与尿素

### 4.1 氮气电还原 NRR

📘 $\mathrm{N_2 + 6H^+ + 6e^- \to 2NH_3}$，$E^0\approx+0.09$ V vs RHE，但与 HER（0 V）几乎同电位，而 N≡N 键能 941 kJ/mol，弱吸附使 HER 占绝对优势。

**[Hao et al., *ACS Mater. Lett.* 2021 — Underappreciated Role of Low-Energy Facets in Nitrogen Electroreduction](https://doi.org/10.1021/acsmaterialslett.0c00611)**（Voznyy 通讯）✅

- 挑战"高指数晶面/晶界/边缘位才活泼"的常识，把**低能光滑晶面**纳入 NRR 设计规则；
- 具有低能晶面的 **Ni₃S₄** NRR 法拉第效率 **6.8 ± 3.3%**，同结构同组成但表面更无序的对照为 **1.9 ± 3.6%**；
- 第一性原理计算：合成条件决定富 Ni 还是富 S 表面更稳定，从而影响活性 Ni 位的配位与反应性；
- **Lewis 酸位与 Lewis 碱位**的组合让不同反应物分开吸附，抑制竞争的 HER。

📘 注意误差棒：6.8 ± 3.3% 与 1.9 ± 3.6% 的误差较大，这正是 NRR 领域需要严格对照和同位素实验（¹⁵N₂）的原因——参见 §4.3 对检测方法的强调。

### 4.2 硝酸盐还原制氨

**[Yuan et al., *Cell Rep. Phys. Sci.* 2024 — Sequential electrocatalytic reactions along a membrane electrode assembly drive efficient nitrate-to-ammonia conversion](https://doi.org/10.1016/j.xcrp.2024.101977)**：在膜电极组件（MEA）中沿流动方向串联电催化反应。📘 $\mathrm{NO_3^- + 9H^+ + 8e^- \to NH_3 + 3H_2O}$（8 电子），中间经历 $\mathrm{NO_2^-}$；串联设计让 NO₃⁻→NO₂⁻ 和 NO₂⁻→NH₃ 分别在最适合的催化剂区段进行（⚠️ 对设计的这种解读基于标题推断）。

### 4.3 可靠的尿素检测

**[Yuan & Voznyy, *Cell Rep. Phys. Sci.* 2023 — Guidelines for reliable urea detection in electrocatalysis](https://doi.org/10.1016/j.xcrp.2023.101521)** ✅

- 电化学合成尿素（CO₂ + 含氮物种 C–N 偶联）可替代化石路线；但常规检测（如二乙酰一肟比色法、脲酶法）结果不一致，存在**假阳性和假阴性**；
- 提出严格的 **¹³C NMR** 与 **LC-MS** 协议：¹³C NMR 中必须识别 **HCO₃⁻/CO₃²⁻ 的干扰**，做适当对照并加内标；
- 推荐 **LC-MS**：检出限低、测量快，兼容 ¹⁵N 和 ¹³C 同位素实验。

📘 $\mathrm{CO_2 + 2NO_3^- + 18H^+ + 16e^- \to CO(NH_2)_2 + 7H_2O}$（16 电子）。¹³C 标记 CO₂ 时，尿素羰基 ¹³C 约 160 ppm，而碳酸氢根/碳酸根 ¹³C 约 160–168 ppm 且随 pH 移动，二者容易混淆——这就是该文强调干扰识别的原因。

---

## 5. 电化学 CO₂ 捕集 · Electrochemical carbon capture

**[Morozova & Voznyy, *J. Phys. Chem. Lett.* 2026 — High-Throughput Computational Screening of Quinones for Electrochemical CO₂ Capture](https://doi.org/10.1021/acs.jpclett.6c01786)** ✅

- 醌类电化学碳捕集（ECC）比热法更节能，但**对氧敏感**；
- 存在 CO₂ 亲和力 $K_{\mathrm{CO_2}}$ 与还原电位 $E_{\text{red}}$ 之间的持续**权衡**，需要找"临界"物种做系统级优化；
- DFT 筛选 **31,000** 种醌，找到 **681** 个适合耐氧 ECC 的候选；发现杂环和扩展芳香体系、分子内氢键等未开发结构基元；识别出与 CO₂ 结合时易**碎裂**的官能团（不适合长期运行）；
- 用双指标评估合成可行性，最终缩小到 **20** 个优先实验验证的醌。

📘 原理：

$$\mathrm{Q} + 2e^- \rightleftharpoons \mathrm{Q^{2-}},\qquad \mathrm{Q^{2-}} + \mathrm{CO_2} \rightleftharpoons \mathrm{Q(CO_2)^{2-}}\ (K_{\mathrm{CO_2}})$$

还原态醌是亲核试剂，捕获 CO₂ 形成碳酸酯加合物；氧化时释放 CO₂。权衡来自线性自由能关系：$E_{\text{red}}$ 越负，$\mathrm{Q^{2-}}$ 电子越富集，$\log K_{\mathrm{CO_2}}$ 越大；但 $E_{\text{red}}$ 太负时 $\mathrm{Q^{2-}}$ 会把 O₂ 还原为超氧（失效）。Nernst 方程把平衡电位与浓度联系：

$$E = E^0 - \frac{RT}{nF}\ln\frac{[\mathrm{Q^{2-}}]}{[\mathrm{Q}]}$$

从 400 ppm 空气中分离 CO₂ 的理论最小功近似为 $W_{\min}\approx RT\ln(1/x) = 8.314\times298\times\ln 2500 \approx 19$ kJ/mol（忽略混合项修正），电化学捕集的目标是逼近这一极限。

---

## 6. 小结 · Takeaways

1. 从**调节吸附能**（FeCoW：高价 W 调制 3d 氧化物，使吸附能接近最优）、**抑制晶格氧参与以稳定活性位**（Sr–Ru–Ir）、**多样化结合位点调控产物选择性**（Ag/Cu 制乙醇），到**"吸附能不充分"**，体现了领域从热力学描述符向动力学/工况真实性的转变。
2. Voznyy 独立后高度重视**测量可靠性**（尿素检测指南、NRR 误差棒），这是氮电化学领域的痛点。
3. 计算筛选（OC22、醌类 ECC）与 ML（[04](04-machine-learning-materials.md)）结合，是他把"材料发现"推广到分子体系的路径。
