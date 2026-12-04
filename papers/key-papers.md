# 关键论文逐篇解读 · Annotated Key Papers

> 入选标准：Voznyy 为**第一/末位作者**的全部研究论文，加上引用量最高的合作论文。
> ✅ = 要点取自原文摘要（经 OpenAlex 获取）；⚠️ = 本次未取得摘要，仅据标题/领域背景，细节请读原文。
> 每条格式：**中文要点** / *English key result*。更完整的原理和公式见各深度解析章节。

---

## A. Voznyy 一作 / 末位（通讯）论文 · First- or last-author papers

### 机器学习与计算发现（→ [章节详解](../docs/04-machine-learning-materials.md)）

1. **Neporozhnii … Voznyy, *PRX Intelligence* 2026** — [ML-Generated Electronic Fingerprints](https://doi.org/10.1103/g86f-dn26) ✅
   ProDosNet 图卷积网络预测原子/轨道分辨 PDOS，为 Materials Project 全库生成电子指纹并聚类，找到电子相似而结构迥异的材料。
   *A GCN trained on orbital-resolved PDOS produces electronic fingerprints for all Materials Project compounds, enabling similarity search across structure types.*

2. **Neporozhnii, …, Voznyy, arXiv 2026** — [Semiempirical orbital charges → sample-efficient MLIPs](https://doi.org/10.48550/arxiv.2605.24073) ✅
   以 GFN1-xTB 轨道电荷做多任务辅助：能量 MAE 降 58%、数据需求降 5 倍；较能量+力基线仍降 12%。
   *Multitask training on linear-scaling xTB orbital charges cuts energy MAE by 58% (5× data efficiency) at no inference cost.*

3. **Voznyy et al., Research Square 2026** / **Wang … Voznyy, ChemRxiv 2025** — [Illusion of Chemical Continuity](https://doi.org/10.21203/rs.3.rs-10463738/v1) · [Discreteness of the Periodic Table](https://doi.org/10.26434/chemrxiv-2025-vj4fk) ✅
   带隙预测存在约 0.4 eV 的误差地板；能带交叉造成性质曲面不可微，增加结构多样性反而"负学习"；建议以哈密顿量为描述符。
   *Bandgap ML hits a ~0.4 eV floor because the bandgap manifold is topologically disjoint; more diverse data can degrade accuracy.*

4. **Gameel … Voznyy, Research Square 2026** — [Better baseline makes Δ-learning worse](https://doi.org/10.21203/rs.3.rs-11733069/v1) ✅
   更灵活的基线残差更小却更难学（GemNet-T 误差翻倍以上）；半经验基线更好；提出归一化图 Dirichlet 粗糙度作诊断、"基线互补性"原则。
   *Residual scale is a poor guide; baseline complementarity and normalized graph roughness predict Δ-learning success.*

5. **Gameel & Voznyy, Zenodo 2026** — [Psi4 ωB97M-V/def2-SVPD energies of 130,807 QM9 molecules](https://doi.org/10.5281/zenodo.24203174) ✅（数据集标题即内容）

6. **Davis … Voznyy, ChemRxiv 2026** — [Blue phosphorescent OLED emitters via chemical foundation models](https://doi.org/10.26434/chemrxiv.15003869/v1) ✅
   MLIP 预测发射波长不逊于经验 ML；用 MLIP 筛选数百万分子找蓝光候选。
   *MLIP-based screening matches empirical ML on emission wavelength and scales to millions of Ir-complex candidates.*

7. **Therrien, …, Voznyy, *Nat. Commun.* 2025** — [GNN property predictors as molecule generators](https://doi.org/10.1038/s41467-025-59439-1) ✅
   固定权重、对输入分子图做梯度上升生成目标能隙/logP 分子，严格满足化合价，无需训练生成模型；产出 1617 个新分子 DFT 数据集。
   *Gradient ascent on the input graph of a frozen GNN generates valid, diverse molecules with target properties.*

8. **Davis … Voznyy, ChemRxiv 2025** — [Atomic charge models via a generalized force](https://doi.org/10.26434/chemrxiv-2025-p3wd5) ✅
   扰动电荷并以能量导数（= 概念 DFT 电负性）为标签；两原子晶胞 + 外势显示电负性差与电荷转移近线性，回归得 QEq 参数。
   *Charge-perturbation labels equal conceptual-DFT electronegativity and directly parameterize charge equilibration.*

9. **Duangdangchote … Voznyy, *Digital Discovery* 2024** — [Stability & transferability of MLFFs for MD](https://doi.org/10.1039/d4dd00140k) ✅
   为 MLFF-MD 引入超越力/能误差的新指标，以锂离子导体为例。
   *New benchmark metrics for GNN force fields beyond energy/force error, demonstrated on Li-ion conductors.*

10. **Dinic … Voznyy, *Patterns* 2023** — [Strain data augmentation → ML geometry optimization](https://doi.org/10.1016/j.patter.2022.100663) ✅
    用弹性数据增强，学习能量对全局应变的响应，构建 ML 几何优化器，改善扰动结构的形成能预测。
    *Elastic-tensor-based strain augmentation lets an ML model relax unknown crystal structures.*

11. **Dinic & Voznyy, *Adv. Theory Simul.* 2023** — [Unconstrained ML cathode screening with class balancing](https://doi.org/10.1002/adts.202300081) ✅
    无需锂化结构预测嵌锂电压；补算 Li 结合不利的材料平衡类别；预测 572 种 >3.5 V 候选。
    *Predicts lithiation voltage from the nonlithiated structure alone; 572 candidates above 3.5 V.*

12. **Dinic … Voznyy, *Comput. Mater. Sci.* 2023** — [ML for direct-bandgap materials](https://doi.org/10.1016/j.commatsci.2023.112580) ⚠️
13. **Dinic … Voznyy, *Adv. Funct. Mater.* 2021** — [Applied ML for next-generation functional materials](https://doi.org/10.1002/adfm.202104195) ✅（综述：光电、电池、电催化中的 ML 方法、挑战与趋势）

### 电催化与碳捕集（→ [章节详解](../docs/03-electrocatalysis.md)）

14. **Morozova & Voznyy, *JPCL* 2026** — [High-throughput screening of quinones for electrochemical CO₂ capture](https://doi.org/10.1021/acs.jpclett.6c01786) ✅
    DFT 筛 31,000 种醌 → 681 个耐氧候选 → 20 个优先合成；揭示 $K_{\mathrm{CO_2}}$–$E_{\text{red}}$ 权衡与易碎官能团。
    *31k quinones screened; 681 oxygen-tolerant candidates; 20 prioritized for synthesis.*

15. **Yuan & Voznyy, *Cell Rep. Phys. Sci.* 2023** — [Guidelines for reliable urea detection](https://doi.org/10.1016/j.xcrp.2023.101521) ✅
    指出常规尿素检测的假阳/假阴性；提出 ¹³C NMR（识别 HCO₃⁻/CO₃²⁻ 干扰、对照、内标）与 LC-MS 协议。
    *Rigorous ¹³C-NMR and LC-MS protocols for electrochemical urea quantification.*

16. **Singh & Voznyy, *Results Mater.* 2022** — [FeAlCr for acidic OER](https://doi.org/10.1016/j.rinma.2022.100303) ✅
    价格约 IrO₂ 的 1/670；652 mV 过电位达 10 mA/cm²；FE ≈ 70%；pH 1.3 稳定 100 h。

17. **Hao … Voznyy, *ACS Mater. Lett.* 2021** — [Low-energy facets in nitrogen electroreduction](https://doi.org/10.1021/acsmaterialslett.0c00611) ✅
    低能晶面 Ni₃S₄ 的 NRR FE 6.8 ± 3.3%（无序对照 1.9 ± 3.6%）；Lewis 酸碱位分离吸附、抑制 HER。

18. **Singh … Voznyy, *ACS Mater. Lett.* 2020** — [Manganese MOF for OER in acid](https://doi.org/10.1021/acsmaterialslett.0c00123) ✅
    首次在 pH 1.3 展示 Mn-MOF OER；10/50 mA/cm² 过电位 539/764 mV（MnO₂：715/898 mV）。

### 电池与储能（→ [章节详解](../docs/05-batteries-energy-storage.md)）

19. **Kim & Voznyy, *ACS Appl. Eng. Mater.* 2026** — [Cathode vs electrolyte degradation in NMC811](https://doi.org/10.1021/acsaenm.6c00999) ✅
    LiPF₆/EC/DMC 在惰性电极 ≥4.2 V 即氧化；约 4.3 V 下电解质氧化是主触发；4.5 V 正极表面岩盐化；4.3 V 下 20 圈氧化峰电流损失 68 ± 13%。

20. **Vahdatkhah … Voznyy, *APL Energy* 2023** — [In situ CEI for Co-free Li-rich cathodes](https://doi.org/10.1063/5.0150919) ✅
    一锅多元醇法 Li₂CO₃@LLO；抑制氧释放；0.2 C 下 1000 圈保持 76%。

21. **Vahdatkhah … Voznyy, *J. Electroanal. Chem.* 2022** — [Polypyrrole-modified Co-free Li-rich cathodes](https://doi.org/10.1016/j.jelechem.2022.116317) ⚠️

22. **Khosrozadeh … Voznyy, *J. Mater. Chem. A* 2022** — [2 V zinc-ion hybrid capacitors via reduced water activity](https://doi.org/10.1039/d2ta02345h) ✅
    水/乙腈混合电解质：无枝晶 Zn 沉积、减轻水去质子化，实现 2 V 长寿命。

### 钙钛矿（→ [章节详解](../docs/02-halide-perovskites.md)）

23. **Pansa-Ngat … Voznyy, *Chem. Mater.* 2022** — [B-site dual dopants stabilize black CsPbI₃](https://doi.org/10.1021/acs.chemmater.2c03159) ✅
    Ca²⁺+Mn²⁺ 双掺；DFT 揭示立体电子效应；40–60% RH 室温黑相维持 16 天（对照几秒失效）。

24. **Voznyy, *Rare Metals* 2020** — [Ultra-pure red emission with Sn-based lead-free perovskites](https://doi.org/10.1007/s12598-020-01402-8)（亮点评述）⚠️
25. **Voznyy, *Joule* 2018** — [Black and Stable: all-inorganic halide perovskite solar cells](https://doi.org/10.1016/j.joule.2018.07.001)（独著评论）⚠️

### 胶体量子点（→ [章节详解](../docs/01-colloidal-quantum-dots.md)）

26. **Voznyy et al., *ACS Nano* 2019** — [ML accelerates optimal CQD synthesis](https://doi.org/10.1021/acsnano.9b03864) ✅
    ML 在环指导 PbS 合成；油胺减缓生长使成核占优；611 nm 激子峰（HWHM 145 meV）；950 nm/1500 nm 处 HWHM 55/24 meV（此前最佳 75/26）。

27. **Singh & Voznyy, *Chem* 2019** — [Fused QDs are undesired defects](https://doi.org/10.1016/j.chempr.2019.06.015)（评论）⚠️

28. **Voznyy et al., *Nano Lett.* 2017** — [Origins of Stokes shift in PbS nanocrystals](https://doi.org/10.1021/acs.nanolett.7b01843) ✅
    多分散系综中因团聚引起的 QD 间能量转移足以解释高达 ~200 meV 的超额 Stokes 位移；稀释/高黏溶剂可消除；关联 Voc 亏损。

29. **Voznyy et al., *Nat. Rev. Mater.* 2017** — [Engineering charge transport by heterostructuring solution-processed semiconductors](https://doi.org/10.1038/natrevmats.2017.26)（综述）⚠️

30. **Voznyy et al., arXiv 2016** — [Passivation-sensitive exciton fine structure → excess Stokes shifts](https://doi.org/10.48550/arxiv.1608.05113) ✅
    Stokes 位移与钝化程度相关；表面耦合使暗/亮跃迁重排劈裂；归因于宇称禁戒跃迁而非陷阱；预测可由核化学计量比消除。

31. **Voznyy et al., *J. Phys. Chem. C* 2016** — [Magic-size CdSe clusters, complementary carboxyl/amine passivation](https://doi.org/10.1021/acs.jpcc.5b10908) ✅
    配体覆盖每个悬挂键；Z 型羧酸盐结合依赖过量胺；Cd₃₅Se₂₀ 吸收谱与实验吻合，分辨 0.2 eV SOC 劈裂。

32. **Voznyy & Sargent, *PRL* 2014** — [Atomistic model of fluorescence intermittency](https://doi.org/10.1103/physrevlett.112.157401) ✅
    表面空位反而提高荧光；空位动态聚集导致"关"态；外来阳离子填充空位抑制闪烁。

33. **Voznyy et al., *JPCL* 2013** — [Dynamic trap formation and elimination](https://doi.org/10.1021/jz400125r) ✅
    充电/掺杂诱发表面二聚体形成 → 动态陷阱；低电子亲和能阳离子可稳定表面、实现无陷阱掺杂。

34. **Voznyy et al., *ACS Nano* 2012** — [Charge-orbital balance picture of doping](https://doi.org/10.1021/nn303364d) ✅
    掺杂类型由所有组分（含配体）氧化态求和预测；实验覆盖 10¹⁶–>10¹⁸ cm⁻³ 并实现 p/n 可逆切换。

35. **Voznyy, *J. Phys. Chem. C* 2011** — [Mobile surface traps in CdSe with carboxylic acid ligands](https://doi.org/10.1021/jp205784g) ✅
    悬挂键不必然成陷阱；配体可产生近价带顶陷阱；配体迁移 → 光谱扩散 → 闪烁的原子图像。

36. Voznyy 会议报告：[III–V QD 单分散与去氧化 (MATSUS 2025)](https://doi.org/10.29363/nanoge.matsusspring.2025.523)；[CsPbBr₃ QD 激子精细结构 (nanoGe 2021)](https://doi.org/10.29363/nanoge.nfm.2021.168)；[纳米晶表面化学与激子精细结构 (nanoGe 2019)](https://doi.org/10.29363/nanoge.nfm.2019.231)；带电 PbS/CdSe QD 深陷阱消除（APS March Meeting 2013 摘要，无 DOI）

### 早期（→ [章节详解](../docs/06-early-work.md)）

37. **Voznyy et al., *PRB* 2011** — [Edge reconstruction & magnetism in triangular graphene QDs](https://doi.org/10.1103/physrevb.83.165417) ✅（H 钝化锯齿边更稳定；5-7 重构边零能带更宽、净磁化消失）
38. **Voznyy et al., *JACS* 2009** — [Gold adatoms & stereochemistry in methylthiolate SAMs on Au(111)](https://doi.org/10.1021/ja902629y) ✅（RS–Au–SR 为基本单元）
39. **Voznyy & Dubowski, *Langmuir* 2009** — [c(4×2) alkanethiol structures on Au(111)](https://doi.org/10.1021/la8043347) ✅（提出每晶胞 4 个 Au 吸附原子的新模型）
40. **Voznyy & Dubowski, *Langmuir* 2008** — [Thiol SAMs commensurate with GaAs(001)](https://doi.org/10.1021/la8010635) ✅（倾角 19°、扭转 ±45°、覆盖 50% 位点）
41. **Voznyy & Dubowski, *JPCC* 2008** — [H₂S and thiol adsorption kinetics on GaAs(001)](https://doi.org/10.1021/jp075968x) ✅（物理吸附前驱态、S–Ga 偏好）
42. **Voznyy & Dubowski, *JPCB* 2006** — [Alkanethiolate on As-rich GaAs(001), DFT](https://doi.org/10.1021/jp064675l) ✅（S–As 2.28 Å，结合能 2.1 eV，共价）
43. **Voznyy & Deibuk, *Semiconductors* 2004** — [Alloying effects in III-nitride solid solutions](https://doi.org/10.1134/1.1682332) ✅（弯曲参数 AlGaN 0.44、InGaN 2.72、InAlN 4.16 eV）
44. **Voznyy, *SPQEO* 2003** — [Chemical bonding & optical bowing in III-nitrides](https://doi.org/10.15407/spqeo6.02.115) ✅

---

## B. 高被引合作论文 · Most-cited collaborative papers

| # | 论文 | Voznyy 位次 | 一句话 | 证据 |
|---|---|---|---|---|
| 45 | [Zhang et al., *Science* 2016 — FeCoW OER](https://doi.org/10.1126/science.aaf1525) | 3/25 | DFT 指导高价 W 调制 3d 氧化物；室温溶胶-凝胶法；碱性 191 mV @10 mA/cm²，>500 h | ✅ |
| 46 | [Tan et al., *Science* 2017 — Contact passivation](https://doi.org/10.1126/science.aai9081) | 3/18 | Cl 封端 TiO₂ 电子层；认证 20.1%/19.5%（0.049/1.1 cm²）；500 h MPP 保持 90% | ✅ |
| 47 | [Yuan et al., *Nat. Nanotechnol.* 2016 — Perovskite energy funnels](https://doi.org/10.1038/nnano.2016.110) | 6/13 | 准二维多 n 相能量漏斗用于高效 LED | ⚠️ |
| 48 | [Liu et al., *Nature* 2016 — Field-induced reagent concentration](https://doi.org/10.1038/nature19060) | 5/19 | 纳米尖端局域强场浓缩阳离子/CO₂ 提升 CO₂RR | ⚠️ |
| 49 | [Zhong et al., *Nature* 2020 — Active ML for CO₂ catalysts](https://doi.org/10.1038/s41586-020-2242-8) | 12/22 | DFT + 主动学习筛选 Cu 基金属间化合物 | ⚠️ |
| 50 | [Quan et al., *JACS* 2016 — Ligand-stabilized RD perovskites](https://doi.org/10.1021/jacs.5b11740) | 4/12 | DFT：PEA 插层范德华作用提高形成能；认证 15.3% 无迟滞 | ✅ |
| 51 | [Ip et al., *Nat. Nanotechnol.* 2012 — Hybrid passivation](https://doi.org/10.1038/nnano.2012.127) | 4/17 | 卤化物 + 有机混合钝化 CQD 固体 | ⚠️ |
| 52 | [Xu et al., *Nat. Commun.* 2015 — Perovskite–PCBM hybrids](https://doi.org/10.1038/ncomms8081) | 5/18 | PCBM 钝化 PbI₃⁻ 反位、抑制离子迁移与迟滞 | ✅ |
| 53 | [Pan et al., *Adv. Mater.* 2016 — PQD LEDs by surface engineering](https://doi.org/10.1002/adma.201600784) | 13/20 | 卤素离子对配体两步交换 | ✅ |
| 54 | [Dong et al., *Nat. Nanotechnol.* 2020 — Bipolar-shell PQDs](https://doi.org/10.1038/s41565-020-0714-5) | 28/30 | 强限域钙钛矿 QD 双极壳，蓝光 LED | ⚠️ |
| 55 | [Buin et al., *Nano Lett.* 2014 — Trap-free perovskites](https://doi.org/10.1021/nl502612m) | 4/7 | 富碘 → 深陷阱（$\mathrm{I_{Pb}}$ 反位）；Cl/醋酸铅路线避免；扩散长度 600 ± 40 nm | ✅ |
| 56 | [Zhang et al., *Nat. Catal.* 2020 — High-valence metals & 3d oxidation cycle](https://doi.org/10.1038/s41929-020-00525-6) | 12/26 | 高价金属调制 3d 金属氧化循环能量学 | ⚠️ |
| 57 | [Liu et al., *Nat. Mater.* 2016 — Hybrid inks flatten energy landscape](https://doi.org/10.1038/nmat4800) | 2/14 | 有机-无机杂化墨水降低 CQD 固体能量无序 | ⚠️ |
| 58 | [Saidaminov et al., *Nat. Energy* 2018 — Isovalent small ions](https://doi.org/10.1038/s41560-018-0192-2) | 10/11 | 等价小离子抑制空位、提升空气稳定性 | ⚠️ |
| 59 | [Xing et al., *Nat. Commun.* 2018 — Sky-blue PeLEDs](https://doi.org/10.1038/s41467-018-05909-8) | 12/16 | PLQY 88% @477 nm；2480 cd/m² @490 nm | ✅ |
| 60 | [Dinh et al., *Nat. Energy* 2018 — Multi-site HER](https://doi.org/10.1038/s41560-018-0296-8) | 10/15 | 中性介质中去稳定化水分子 | ⚠️ |
| 61 | [Gong et al., *Nat. Mater.* 2018 — Electron–phonon in blue emitters](https://doi.org/10.1038/s41563-018-0081-x) | 2/15 | 电子-声子作用与蓝光效率 | ⚠️ |
| 62 | [Zheng et al., *Nat. Chem.* 2017 — High-valence metal sites](https://doi.org/10.1038/nchem.2886) | 6/18 | 理论驱动设计 + 原位软 X 射线吸收 | ⚠️ |
| 63 | [Long et al., *Nat. Photon.* 2018 — Chiral RD perovskites](https://doi.org/10.1038/s41566-018-0220-6) | 19/24 | 手性准二维钙钛矿自旋控制 | ⚠️ |
| 64 | [Li et al., *JACS* 2019 — Binding-site diversity → ethanol](https://doi.org/10.1021/jacs.9b02945) | 13/15 | Ag/Cu 多位点；乙醇 FE 41% @250 mA/cm²；半电池 EE 24.7% | ✅ |
| 65 | [Ning et al., *Nature* 2015 — QD-in-perovskite solids](https://doi.org/10.1038/nature14563) | 6/10 | PbS QD 外延嵌入钙钛矿基质 | ⚠️ |
| 66 | [Wen et al., *JACS* 2021 — Sr–Ru–Ir acidic OER](https://doi.org/10.1021/jacs.1c00384) | 19/25 | 190 mV @10 mA/cm²，1500 h 后 <225 mV；抑制 LOM | ✅ |
| 67 | [Tran et al., *ACS Catal.* 2023 — OC22](https://doi.org/10.1021/acscatal.2c05426) | 14/17 | 62,331 次氧化物 DFT 弛豫数据集与 GNN 基准 | ✅ |
| 68 | [Quan et al., *Nano Lett.* 2017 — Energy landscape in quasi-2D](https://doi.org/10.1021/acs.nanolett.7b00976) | 6/16 | 1.8 mW/cm² 下 PLQY 60%；EQE 7.4% | ✅ |
| 69 | [Zheng et al., *Joule* 2017 — S-modulated Sn → formate](https://doi.org/10.1016/j.joule.2017.09.014) | 11/18 | 硫调制 Sn 位高选择性生成甲酸盐 | ⚠️ |
| 70 | [Zhao et al., *Nat. Commun.* 2018 — Perovskite seeding growth](https://doi.org/10.1038/s41467-018-04029-7) | 7/14 | 稳定效率 21.5%、Voc 1.13 V | ✅ |

完整列表见 [index-by-year.md](index-by-year.md) 与 [index-by-topic.md](index-by-topic.md)。
