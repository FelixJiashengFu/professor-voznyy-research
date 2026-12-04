# 05 · 电池与储能：正极、电解质与界面
# Batteries & Energy Storage: cathodes, electrolytes and interfaces

> 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实。

电池是 Voznyy 建组后新开的方向（CV："phase stability of Li-ion cathodes; solid-state electrolytes with high ionic conductivity; supercapacitors"）。特点是**计算筛选 + 小规模实验验证**并行：ML 预测正极电压、MLFF 模拟离子导体，同时组内做富锂正极、混合电解质电容器等实验。索引中 BAT 标签约 11 篇期刊论文，另有 ML 方向的交叉工作。

---

## 1. 热力学基础 · Thermodynamics

### 1.1 平均嵌锂电压 <a id="voltage"></a> 📘

正极在 $x_1\to x_2$ 锂含量区间的平均电压（Aydinol/Ceder 公式，推导见 [`math/derivations.md#voltage`](../math/derivations.md#voltage)）：

$$\bar V = -\frac{E(\mathrm{Li}_{x_2}\mathrm{M}) - E(\mathrm{Li}_{x_1}\mathrm{M}) - (x_2-x_1)\,E(\mathrm{Li_{metal}})}{(x_2-x_1)\,e}$$

这里用 DFT 总能近似 Gibbs 自由能（忽略 $PV$ 与熵项，误差通常 <0.1 V）。过渡金属氧化物需 **DFT+U** 修正 d 电子自相互作用，否则电压系统性偏低。

**这就是 [04 §4](04-machine-learning-materials.md) 中"不需要锂化结构"的意义**：公式需要 $\mathrm{Li}_{x_2}\mathrm{M}$ 的弛豫结构，而对新材料而言锂占位和弛豫结构未知；Voznyy 组训练模型直接从未锂化结构预测电压，绕开这一步。

### 1.2 比容量与能量密度 📘

$$Q_{\text{theo}} = \frac{n F}{3.6\,M}\ \ [\mathrm{mAh\,g^{-1}}],\qquad E = \int V\,dQ$$

例：LiCoO₂（$M=97.9$ g/mol，$n=1$）理论 274 mAh/g，实际只用约一半（约 0.5 Li）以避免结构失稳。

### 1.3 电解质稳定窗口 📘

电解质的氧化/还原极限由其 HOMO/LUMO（更准确地说是溶剂化结构的氧化/还原电位）相对电极电化学势决定。若正极电化学势 $\mu_c$ 低于电解质 HOMO，则电解质被氧化，除非形成钝化的**正极电解质界面（CEI）**；负极侧对应 **SEI**。

---

## 2. 富锂层状氧化物与高镍正极

### 2.1 富锂层状氧化物（LLO）📘

典型组成 $\mathrm{Li_{1.2}Mn_{0.6}Ni_{0.2}O_2} = 0.5\,\mathrm{Li_2MnO_3}\cdot0.5\,\mathrm{LiNi_{0.5}Mn_{0.5}O_2}$。首次充电高于约 4.5 V 时激活 $\mathrm{Li_2MnO_3}$ 组分，发生**阴离子（氧）氧化还原** $\mathrm{O^{2-}\to O^{n-}}$，提供 >250 mAh/g 的高容量；代价是**氧释放**、过渡金属迁移、表面**层状 → 尖晶石**相变和**电压衰减**。

### 2.2 原位碳酸盐 CEI（Voznyy 通讯）

**[Vahdatkhah & Voznyy et al., *APL Energy* 2023 — In situ cathode-electrolyte interphase enables high cycling stability of Co-free Li-rich layered cathodes](https://doi.org/10.1063/5.0150919)** ✅

- LLO 循环寿命差的根源：高电压下**电解质分解** → 损伤 → 表面引发的**层状→尖晶石**转变；无 Co 的 LLO 更具挑战；
- **多元醇辅助一锅法**合成原位**碳酸盐包覆**的纳米结构无 Co LLO（**Li₂CO₃@LLO**）；
- 无机包覆层**抑制氧释放**、提供良好的锂离子传输、阻止与电解质的副反应；
- **0.2 C 下 1000 次循环保持 76% 容量**，且完全不含 Co。

相关合作：聚吡咯纳米结构修饰无 Co 富锂正极 [Vahdatkhah, *J. Electroanal. Chem.* 2022](https://doi.org/10.1016/j.jelechem.2022.116317)；浓度梯度无 Co 富锂正极的表面氧空位工程 [Vahdatkhah, *Mater. Today Sustain.* 2022](https://doi.org/10.1016/j.mtsust.2022.100309)。

### 2.3 高电压 NMC811：到底是正极坏了还是电解液坏了？

**[Kim & Voznyy, *ACS Appl. Eng. Mater.* 2026 — Cathode vs Electrolyte: Decoupling the Origins of Degradation in High-Voltage Ni-Rich Lithium-Ion](https://doi.org/10.1021/acsaenm.6c00999)** ✅

- 方法：三电极电池中以**接近循环工况的扫速（1.0 mV/s）**做循环伏安，结合循环后 ¹H NMR、非原位 XRD、SEM、XRF，解耦正极本征降解与电解质降解；
- 对照：玻碳惰性工作电极；0.5 M LiTFSI/PC 电解液；
- 结论 1：常规 **LiPF₆/EC/DMC 在惰性电极上 ≥ 4.2 V vs Li/Li⁺ 即发生氧化分解**，其特征分解产物在 NMC811 循环时同样出现；
- 结论 2：NMC811 在 LiTFSI/PC 中到 4.3 V 只有轻微溶剂氧化，但 **4.5 V 时出现快速表面重构和岩盐相**；
- 结论 3：NMC811 + LiPF₆/EC/DMC 在 4.3 V 下电化学衰减迅速（**20 圈后氧化峰电流损失 68 ± 13%**），XRD 中更早出现**中间超晶格相**；
- 总结：**约 4.3 V 附近，电解质氧化不稳定是主要触发因素**；更高电压下为正极–电解质协同机制 → 需要更高电压稳定的电解质和正极表面保护。

📘 背景化学：

- LiPF₆ 水解链：$\mathrm{LiPF_6 \rightleftharpoons LiF + PF_5}$，$\mathrm{PF_5 + H_2O \to POF_3 + 2HF}$；HF 腐蚀正极、溶出过渡金属；
- 高镍正极在约 4.2 V 发生 **H2→H3 相变**，c 轴骤缩引起颗粒内应力和微裂纹；
- 表面 Ni⁴⁺ 高反应性，失氧后 Ni²⁺ 迁移到 Li 层形成 **NiO 型岩盐相**，阻碍锂传输；
- 循环伏安峰电流（Randles–Ševčík，可逆体系）：$i_p = 0.4463\,nFAC\sqrt{\dfrac{nFvD}{RT}}$，峰电流的衰减反映活性材料/动力学的损失。

### 2.4 钠离子正极

**[Jamil et al., *ACS AMI* 2024 — Sb-Doped Biphasic P2/O3-Type Mn-Rich Layered Oxide Cathode for Sodium-Ion Batteries](https://doi.org/10.1021/acsami.3c15667)**（Voznyy 第 7 作者）。📘 Delmas 记号：P/O 表示 Na 位于棱柱（prismatic）或八面体（octahedral）位，数字为重复单元中的过渡金属层数。P2 相 Na⁺ 扩散快、O3 相初始 Na 含量高；双相设计意在兼得。

---

## 3. 固态电解质与锂金属

- **ML 力场模拟离子导体**：[Duangdangchote & Voznyy, *Digital Discovery* 2024](https://doi.org/10.1039/d4dd00140k)（见 [04 §5.2](04-machine-learning-materials.md)）；材料图网络辅助发现固态电解质 [ECS 2023](https://doi.org/10.1149/ma2023-01452471mtgabs)。
- **侧向锂通量抑制枝晶**：[Zhang et al., *Energy Environ. Sci.* 2026 — Suppressing dendrites via lateral lithium flux in Li metal solid-state batteries](https://doi.org/10.1039/d6ee02327d)（Voznyy 第 9 作者）。⚠️ 据标题推断：促进锂沿界面横向扩散/再分布，使沉积均匀化，避免局部电流集中引发枝晶。
- **硅烷（silicane）负极的配体效应**：[Deng et al., *Chem. Mater.* 2021](https://doi.org/10.1021/acs.chemmater.1c03254)。

📘 离子电导：$\sigma T = A\exp(-E_a/k_BT)$；Nernst–Einstein $\sigma = nq^2D/(k_BT)$。枝晶起始的 Sand 时间（液态、二元电解质）：

$$\tau_{\text{Sand}} = \pi D\,\frac{(z\,c_0\,F)^2}{4\,(J\,t_a)^2}$$

（$t_a = 1-t_+$ 为阴离子迁移数）。电流密度越大，界面锂离子耗尽越快，枝晶越早出现；固态体系中还需考虑界面接触、晶界电子电导和机械应力。

---

## 4. 水系/混合电解质与电容器

### 4.1 降低水活度扩展电压窗口（Voznyy 通讯）

**[Khosrozadeh … Voznyy, *J. Mater. Chem. A* 2022 — Reduced water activity in co-solvent electrolyte enables 2 V zinc-ion hybrid capacitors](https://doi.org/10.1039/d2ta02345h)** ✅：**水/乙腈混合电解质**实现无枝晶 Zn 沉积，并通过**减轻水的去质子化**绕开水系电解质的阴极难题，获得 2 V、长寿命、高能量密度的锌离子混合电容器。

前序：水/乙腈混合电解质让碳基超级电容器能使用更小的离子、获得更高能量密度 [Khosrozadeh, *J. Power Sources* 2021](https://doi.org/10.1016/j.jpowsour.2021.229905)。

📘 为什么 2 V 很重要：电容器储能 $E = \tfrac12 CV^2$，从水的热力学窗口 1.23 V 提升到 2 V，能量提高 $(2/1.23)^2\approx 2.6$ 倍。共溶剂（乙腈）与水竞争氢键、与阳离子配位，减少"自由水"，提高水分解的动力学过电位。Zn²⁺/Zn 标准电位 −0.76 V vs SHE，低于 HER，所以抑制水还原是锌负极稳定的关键。

📘 双电层电容（Helmholtz 近似）：$C = \varepsilon_r\varepsilon_0A/d$。离子越小、去溶剂化越容易，越能进入多孔碳的亚纳米孔，有效 $A$ 越大——这是"使用更小离子提升能量密度"的物理基础（⚠️ 对 2021 论文机理的解读基于标题推断）。

### 4.2 水系铝金属电池

**[Dong et al., *Adv. Energy Mater.* 2021 — SEI Engineering for Aqueous Aluminum Metal Batteries: A Critical Evaluation](https://doi.org/10.1002/aenm.202100077)**（Voznyy 第 4 作者，引用 ~120）：批判性评估水系 Al 金属电池中的 SEI 工程（⚠️ 结论见原文）。📘 Al³⁺/Al 的 −1.66 V vs SHE 远低于 HER，且表面 Al₂O₃ 钝化膜阻碍可逆沉积，因此水系 Al 金属负极是否真正可逆一直有争议。会议版：[ECS 2021](https://doi.org/10.1149/ma2021-017425mtgabs)。

---

## 5. 关键金属回收（交叉工作）

**[Zhang et al., *Inorg. Chem.* 2023 — Metal–Tributyl Phosphate Complexes during Supercritical Fluid Extraction of NdFeB Magnets, DFT + XAS](https://doi.org/10.1021/acs.inorgchem.2c04508)**：用 DFT 与 X 射线吸收谱研究超临界 CO₂ 中磷酸三丁酯（TBP）与稀土/铁形成的配合物，服务于 NdFeB 永磁体回收（⚠️ 细节见原文）。

---

## 6. 小结 · Takeaways

1. 计算侧：**电压公式 + ML 绕开锂化结构** 与 **MLFF-MD 离子导体筛选**，是把 [04](04-machine-learning-materials.md) 方法落地到储能的两条线。
2. 实验侧：强调**机理解耦**（NMC811 正极 vs 电解质）和**界面化学**（原位 CEI、水活度调控）。
3. 共同主题：界面上的副反应决定寿命，而热力学窗口只是必要条件。
