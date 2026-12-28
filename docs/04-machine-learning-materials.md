# 04 · 机器学习与计算材料发现
# Machine Learning for Materials & Molecular Discovery

> 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实。

这是 Voznyy **独立课题组（2018–）的主轴**。CV 中列出的研究概述首条即"用图卷积网络预测态密度与本征矢、晶体材料的机器学习力场、缺陷与缺陷容忍"。他在 U of T 新闻中把传统量子化学称为"computing by brute force"，**其团队的 ML 模型可把这类计算提速 1000 倍**，从而"更早、更有把握（确信其可行）地开始实际制备这些材料"（[U of T News, 2023](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently)）。

近年他的 ML 工作呈现一条清晰主线：**从"把 DFT 数据拟合得更好"转向"追问 ML 为什么在某些性质上失败"**，并提出把量子力学信息（轨道电荷、哈密顿量、PDOS）显式注入模型。

---

## 0. 路线图 · Roadmap

```
2019  ML 在环优化 QD 合成 (ACS Nano)
2020  主动学习 CO2 催化剂 (Nature, 合作)  ·  晶体位点特征嵌入 (Matter, 合作)
2021  综述：应用 ML 开发下一代功能材料 (AFM)
2023  应变数据增强→ML 几何优化 (Patterns) · 无约束正极筛选+类别平衡 (Adv Theory Simul)
      直接带隙材料 ML (Comput Mater Sci) · 可解释半导体发现 (npj, 合作) · OC22 (ACS Catal, 合作)
2024  ML 力场的稳定性与可迁移性 (Digital Discovery)
2025  GNN 性质预测器反演为分子生成器 (Nat Commun) · 广义力训练原子电荷 (preprint)
2026  ProDosNet 电子指纹 (PRX Intelligence) · 化学连续性的幻觉/周期表离散性 (preprint)
      Δ-学习基线悖论 (preprint) · 半经验轨道电荷多任务 MLIP (arXiv) · 蓝光 OLED 磷光体筛选 (ChemRxiv)
      QM9 ωB97M-V 数据集 (Zenodo)
```

---

## 1. 晶体图神经网络基础 · Crystal GNN basics 📘

把晶体表示成图 $G=(V,E)$：节点 = 原子（特征：元素、电负性、半径…），边 = 截断半径内的近邻（特征：距离的高斯展开 $e_k(d) = \exp[-(d-\mu_k)^2/\sigma^2]$）。

**CGCNN 型卷积**（Xie & Grossman 2018）：

$$\mathbf v_i^{(t+1)} = \mathbf v_i^{(t)} + \sum_{j,k}\sigma\!\left(\mathbf z_{(i,j)_k}\mathbf W_f + \mathbf b_f\right)\odot g\!\left(\mathbf z_{(i,j)_k}\mathbf W_s + \mathbf b_s\right),\quad \mathbf z_{(i,j)_k} = \mathbf v_i\oplus\mathbf v_j\oplus\mathbf u_{(i,j)_k}$$

一般的**消息传递**框架：

$$\mathbf m_i^{(t)} = \sum_{j\in\mathcal N(i)} M_t(\mathbf h_i^{(t)},\mathbf h_j^{(t)},\mathbf e_{ij}),\qquad \mathbf h_i^{(t+1)} = U_t(\mathbf h_i^{(t)},\mathbf m_i^{(t)}),\qquad \hat y = R(\{\mathbf h_i^{(T)}\})$$

读出 $R$ 通常是求和/平均池化。**求和池化**天然保证总能的**广延性**：$E=\sum_i E_i$。

---

## 2. 电子结构指纹：ProDosNet

**[Neporozhnii et al., *PRX Intelligence* 2026 — Navigating the Materials Space with Machine-Learning-Generated Electronic Fingerprints](https://doi.org/10.1103/g86f-dn26)**（预印本 [ChemRxiv 2023](https://doi.org/10.26434/chemrxiv-2023-j1szt-v2)；Voznyy 通讯）✅

- 问题：在已知优秀材料"附近"找新材料需要相似度度量；**结构指纹常常不能转化为性质相似**；电子指纹（DOS、能带）更好，但对 >100,000 种材料逐一计算太贵；
- **ProDosNet**：在**原子分辨 + 轨道分辨的投影态密度（PDOS）**上训练的图卷积网络，以极低成本预测电子结构；
- 为 **Materials Project 全部化合物**生成 PDOS 指纹，并按轨道分辨 PDOS 相似度聚类；
- 演示可找到**电子性质相似但结构截然不同**的材料，用于光伏、催化和电池。

相关项目页：[Lawson Climate Institute 项目 "Accelerated discovery of battery materials using ML-predicted projected density of states"](https://lci.utoronto.ca/project/accelerated-discovery-of-battery-materials-using-ml-predicted-projected-density-of-states/)（博士生 Ihor Neporozhnii）。

📘 PDOS 定义：

$$g_{i,l}(E) = \sum_{n,\mathbf k} w_{\mathbf k}\,\big|\langle \phi_{i,l}|\psi_{n\mathbf k}\rangle\big|^2\,\delta(E-\varepsilon_{n\mathbf k})$$

实际中 $\delta$ 用高斯展宽，并离散成能量网格上的向量；两种材料的相似度可用余弦相似度 $\cos\theta = \frac{\mathbf g_A\cdot\mathbf g_B}{\|\mathbf g_A\|\|\mathbf g_B\|}$ 或 Wasserstein（推土机）距离，后者对能量平移更稳健。⚠️ ProDosNet 实际采用的相似度度量和聚类算法请查原文。

📘 为什么电子指纹更好：许多功能（光吸收、催化 d 带中心、正极氧化还原）直接由带边附近特定元素特定轨道的态决定，而这些态可以在结构完全不同的化合物中出现。

---

## 3. 不需要先知道平衡结构：应变增强与几何优化

**[Dinic et al., *Patterns* 2023 — Strain data augmentation enables machine learning of inorganic crystal geometry optimization](https://doi.org/10.1016/j.patter.2022.100663)** ✅

- 现有 ML 模型需要**已优化的平衡结构**才能准确预测形成能，而新材料的平衡结构未知、需昂贵优化 → 筛选瓶颈；
- 用现成的**弹性数据**对数据集做增强，让模型学习**晶体能量对全局应变的响应**；
- 全局应变的加入也改善了模型对**局部应变**的理解，显著提高畸变结构的能量预测精度；
- 据此构建 **ML 几何优化器**，改善了原子位置被扰动的结构的形成能预测。
- 新闻稿补充：在多伦多大学 SciNet 的 Niagara 超算上计算，NSERC 资助，"能让晶体结构弛豫到更稳定构型"（[U of T News](https://www.utoronto.ca/news/ai-used-discover-clean-energy-materials-faster-and-more-efficiently)）✅。

📘 线弹性能量（Voigt 记号）：

$$E(\boldsymbol\varepsilon) \approx E_0 + \frac{V_0}{2}\,\boldsymbol\varepsilon^{\mathsf T}\mathbf C\,\boldsymbol\varepsilon$$

已知弹性张量 $\mathbf C$ 就能为任意小应变 $\boldsymbol\varepsilon$ 生成"免费"的能量标签。有了可微的 $\hat E(\mathbf r,\mathbf h)$（$\mathbf h$ 为晶格矩阵），几何优化即梯度下降：

$$\mathbf F_i = -\frac{\partial\hat E}{\partial\mathbf r_i},\qquad \boldsymbol\sigma = \frac{1}{V}\frac{\partial\hat E}{\partial\boldsymbol\varepsilon},\qquad \mathbf r_i \leftarrow \mathbf r_i + \alpha\,\mathbf F_i$$

---

## 4. 正极材料筛选与类别不平衡

**[Dinic & Voznyy, *Adv. Theory Simul.* 2023 — Unconstrained ML Screening for New Li-Ion Cathode Materials Enhanced by Class Balancing](https://doi.org/10.1002/adts.202300081)** ✅

- 以往模型训练时同时用锂化和未锂化结构，等于"复现已知"，无法推广到锂化结构未知的材料；
- 训练**无需显式锂化结构即可预测锂化电压**的模型；
- 新增 DFT 数据中**最有价值的是 Li 结合不利的材料**（原始数据集缺这一类）→ 类别平衡；
- 在比以往研究多一个数量级的材料中筛选，DFT 验证最佳候选；加上稳定性与电导约束，预测 **572 种电压 > 3.5 V** 的材料，其中一些**不基于常规过渡金属**。

📘 正极电压公式见 [05](05-batteries-energy-storage.md#voltage)。类别不平衡的标准处理：加权损失 $\mathcal L = \sum_c w_c\sum_{i\in c}\ell_i$，$w_c\propto 1/n_c$；或过采样少数类。本文的做法是**主动补算**少数类数据，这在数据可由计算生成的领域尤其有效。

相关：直接带隙发光/光伏材料的 ML 发现 [Dinic et al., *Comput. Mater. Sci.* 2023](https://doi.org/10.1016/j.commatsci.2023.112580)；综述 [Dinic … Voznyy, *Adv. Funct. Mater.* 2021](https://doi.org/10.1002/adfm.202104195) ✅（总结光电、电池、电催化中的 ML 材料发现及方法、挑战与趋势）；晶体位点特征嵌入探索大化学空间 [Choubisa, *Matter* 2020](https://doi.org/10.1016/j.matt.2020.04.016)；可解释的半导体 ML 发现 [Choubisa, *npj Comput. Mater.* 2023](https://doi.org/10.1038/s41524-023-01066-9)。

---

## 5. 机器学习力场 MLFF / MLIP

### 5.1 基本形式 📘

$$E = \sum_i \varepsilon_\theta(\mathcal N_i),\qquad \mathbf F_i = -\nabla_{\mathbf r_i}E,\qquad \mathcal L = \lambda_E\,\big(E-\hat E\big)^2 + \frac{\lambda_F}{3N}\sum_i\big\|\mathbf F_i-\hat{\mathbf F}_i\big\|^2$$

等变网络满足 $f(\mathbf R\mathbf x) = \mathbf R f(\mathbf x)$（向量输出随旋转一起转），对力/偶极等矢量性质天然正确。

### 5.2 稳定性与可迁移性

**[Duangdangchote & Voznyy et al., *Digital Discovery* 2024 — Stability and transferability of MLFFs for MD applications](https://doi.org/10.1039/d4dd00140k)** ✅：为 MLFF-MD 基准测试 GNN 模型，**引入超越常规力/能量误差的新指标**；以锂离子导体为例，目标是扩大电池离子导体的筛选。

📘 为什么力误差小 ≠ MD 好：MD 是长时间积分，模型在训练分布之外（高温、罕见构型）一旦给出非物理的吸引力，轨迹就会"爆炸"（原子坍缩）。所以需要**稳定性**（无崩溃运行时长）和**可观测量**（扩散系数、RDF）层面的评估。离子电导由 MD 计算：

$$D = \lim_{t\to\infty}\frac{\langle|\mathbf r(t)-\mathbf r(0)|^2\rangle}{6t},\qquad \sigma = \frac{n q^2 D}{k_BT\,H_R},\qquad D(T) = D_0 e^{-E_a/k_BT}$$

（$H_R$：Haven 比）。相关会议摘要：材料图网络辅助发现固态电解质 [ECS 2023](https://doi.org/10.1149/ma2023-01452471mtgabs)。

### 5.3 用电子结构做多任务：半经验轨道电荷

**[Neporozhnii et al., arXiv 2026 — Multitask learning with semiempirical orbital charges enables sample-efficient MLIPs](https://doi.org/10.48550/arxiv.2605.24073)** ✅

- 在完整哈密顿量上多任务训练效果好，但其规模随原子数**平方**增长，大数据集不可行；
- 改用**轨道分辨的半经验电荷**（**GFN1-xTB**，随原子数**线性**增长）作为辅助任务，并实现专门的**等变**电荷预测模型；
- 相对仅能量基线，能量 MAE **降低 58%**，**数据需求减少 5 倍**；相对更强的能量+力联合训练基线，仍降低 **12%**；
- 匹配或优于用昂贵 DFT 原子电荷训练的模型；潜空间自发**按化学性质聚类金属**；电荷只在训练时需要，推理效率不变。

### 5.4 用"广义力"训练原子电荷

**[Davis & Voznyy et al., ChemRxiv 2025 — Training Models of Atomic Charge by Predicting a Generalized Force](https://doi.org/10.26434/chemrxiv-2025-p3wd5)** ✅

- 提议**扰动原子电荷**以增加训练数据多样性，并用相应的**能量导数**标注原子；这些原子级标签**恰好等于概念 DFT 中定义的电负性**；
- 构建两原子晶胞的晶体数据集，**施加外势**控制原子间电荷转移；使外势形式与电荷划分方案匹配，从外势强度算出电负性差，观察到它与电荷转移**近线性**；
- 线性回归拟合这些电负性差，即得**电荷平衡（QEq）模型**参数。

📘 概念 DFT 与 QEq：

$$\mu = \left(\frac{\partial E}{\partial N}\right)_{v} = -\chi,\qquad \eta = \left(\frac{\partial^2E}{\partial N^2}\right)_{v}$$

$$E(\{q\}) = \sum_i\left(\chi_i q_i + \tfrac12 J_i q_i^2\right) + \sum_{i<j}J_{ij}q_iq_j,\quad \text{s.t.}\ \sum_i q_i = Q \;\Rightarrow\; \chi_i + J_iq_i + \sum_{j\ne i}J_{ij}q_j = \lambda\ (\forall i)$$

即**电负性均衡原理**。对两原子体系 $q_A=-q_B=q$，平衡条件给出 $\chi_A-\chi_B = -(J_A+J_B-2J_{AB})\,q$，**电负性差与电荷转移呈线性**——正是摘要观察到的"近线性关系"，斜率即可回归出硬度参数。

---

## 6. ML 的"天花板"：周期表的离散性

**[Wang … Voznyy, ChemRxiv 2025 — How the Discreteness of the Periodic Table Undermines ML Predictions](https://doi.org/10.26434/chemrxiv-2025-vj4fk)**；扩展版 **[Voznyy et al., Research Square 2026 — The Illusion of Chemical Continuity Limits ML Generalization](https://doi.org/10.21203/rs.3.rs-10463738/v1)**（[ChemRxiv v2](https://doi.org/10.26434/chemrxiv-2025-vj4fk/v2)）✅

- 材料信息学的"中心教条"——**标度假说**：化学空间是连续流形，数据足够多时深度学习可逼近任意构效关系；
- 形成能等热力学性质已接近 DFT 精度，但**带隙预测存在不随数据收敛的误差地板（约 0.4 eV）**；
- 用二元半导体数据集和最先进的 GNN（含 coGN 与基础模型嵌入）分析根因：**总能景观平滑可迁移，而带隙流形在拓扑上是不连通的**；
- 因此**加大数据集不能改善预测**，反而出现**负学习**：增加训练集的结构多样性（例如把岩盐数据加进闪锌矿模型）会**降低**对未见化学的预测精度；
- 根源在于**原子轨道的离散量子化和由此导致的能带交叉**，它在性质曲面上制造**不可微的尖点**；
- 结论：对原子坐标的简单回归无法解决本征值现象的内在不连续性，需要更深入地整合量子力学，例如**直接把哈密顿量作为描述符**。

📘 用一行数学理解"尖点"：带隙 $E_g(\mathbf x) = \min_{\mathbf k}\varepsilon_c(\mathbf k;\mathbf x) - \max_{\mathbf k}\varepsilon_v(\mathbf k;\mathbf x)$。当两条能带（例如 Γ 谷与 X 谷）随组成 $\mathbf x$ 交叉时，

$$E_g(\mathbf x) = \min\big(a(\mathbf x),\,b(\mathbf x)\big)$$

即使 $a,b$ 都光滑，$\min$ 在 $a=b$ 处**不可导**（直接→间接带隙转变）。而总能是对所有占据态求和（再加双计数项），交叉时两条带的贡献连续交换，**总能仍然光滑**。这正是"总能好学、带隙难学"的数学原因。

---

## 7. Δ-学习：更好的基线反而更差？

**[Gameel & Voznyy et al., Research Square 2026 — When a better baseline makes delta learning worse](https://doi.org/10.21203/rs.3.rs-11733069/v1)** ✅

- Δ-学习在近似基线的残差上训练，常假设"残差越小越好"；作者表明**基于尺度的启发式不足以选择基线**；
- 用局部 GNN（**GemNet-T、SchNet**）测试分子总能的基线：把线性基线换成拟合同样元素计数的神经网络，**残差尺度变小，但两个网络的测试误差都变大**，GemNet-T 的误差**翻倍以上**；
- 在多种局部结构描述符中，越灵活的基线留下的残差越小、但相对其尺度**越难学**；**半经验基线**残差更大，却改善了域内精度和域外可迁移性；
- 训练前用**尺度归一化的图 Dirichlet 粗糙度**刻画差异，它与归一化预测误差同步变化，可作为目标选择的诊断；
- 提出**基线互补性**原则：好的基线应当捕获下游架构**难以预测**的那部分贡献。
- 配套数据：**[Gameel & Voznyy, Zenodo 2026 — Psi4 total energies of 130,807 QM9 molecules at ωB97M-V/def2-SVPD](https://doi.org/10.5281/zenodo.24203174)**。

📘 图 Dirichlet 能量（粗糙度）：

$$\mathcal E_D(f) = \frac12\sum_{(i,j)\in E} w_{ij}\,(f_i - f_j)^2 = \mathbf f^{\mathsf T}\mathbf L\,\mathbf f$$

（$\mathbf L$：图拉普拉斯）。按信号方差归一化后，它衡量目标在图上"变化有多剧烈"；局部消息传递网络本质上是低通滤波器，擅长学平滑信号。⚠️ 论文中归一化的确切定义请查原文。

---

## 8. 生成：把 GNN 反过来用

**[Therrien, … Voznyy, *Nat. Commun.* 2025 — Using GNN property predictors as molecule generators](https://doi.org/10.1038/s41467-025-59439-1)**（Voznyy 通讯，引用 45）✅

- 利用神经网络的**可逆性**直接生成具有目标电子性质的分子结构：从随机图或已有分子出发，**固定 GNN 权重，对输入（分子图）做梯度上升**，把它推向目标性质；
- 通过精心的图构造**严格执行化合价规则**；
- 方法**完全依赖性质预测器**，不需要在分子结构上额外训练生成模型；
- 生成具有指定 HOMO–LUMO 能隙（DFT 验证）和指定辛醇-水分配系数 logP 的分子；命中率与最先进生成模型相当或更好，**多样性更高**；
- 验证过程中构建了 **1617 个新分子**及其 DFT 性质的数据集，可作为 QM9 训练模型的**分布外测试集**。

📘 形式化：

$$\mathbf A^*,\mathbf X^* = \arg\min_{\mathbf A,\mathbf X}\big(f_\theta(\mathbf A,\mathbf X) - y^\star\big)^2,\qquad \mathbf X\leftarrow\mathbf X - \eta\,\nabla_{\mathbf X}\mathcal L,\ \ \mathbf A\leftarrow\mathbf A - \eta\,\nabla_{\mathbf A}\mathcal L$$

离散的邻接矩阵/原子类型需松弛为连续变量（例如 softmax 参数化），每步后投影回满足化合价的图。⚠️ 论文的具体松弛与约束构造请查原文。与 DeepDream/对抗样本同源：都是对输入求梯度。

### 8.1 OLED 磷光蓝光发射体

**[Davis … Voznyy, ChemRxiv 2026 — Accelerating discovery of phosphorescent blue OLED emitters using chemical foundation models](https://doi.org/10.26434/chemrxiv.15003869/v1)** ✅：在从文献提取的实验数据集上，**基于 MLIP 的发射波长预测不逊于经验 ML**；用 MLIP 筛选**数百万分子**寻找蓝光发射；建议虚拟筛选今后聚焦"ML 代理 DFT 流程"而不是直接拟合实验数据的模型。📘 Ir 配合物的磷光来自强自旋–轨道耦合使 T₁→S₀ 跃迁允许；发射能 ≈ $E(T_1)-E(S_0)$ 可用 ΔSCF（分别优化 T₁ 和 S₀ 几何）计算，这正是 MLIP 能替代 DFT 的环节。

---

## 9. 主动学习与闭环 · Active learning & closed loops <a id="active-learning"></a>

- **ML 在环合成**：[Voznyy, *ACS Nano* 2019](https://doi.org/10.1021/acsnano.9b03864)（见 [01 §4.5](01-colloidal-quantum-dots.md)）；
- **主动学习发现 CO₂ 催化剂**：[Zhong, *Nature* 2020](https://doi.org/10.1038/s41586-020-2242-8)（见 [03 §3.4](03-electrocatalysis.md)）；
- AI+高通量实验加速反应机理发现（特邀报告）[Han … Sargent, ECS 2025](https://doi.org/10.1149/ma2025-01381828mtgabs)。

📘 贝叶斯优化：高斯过程代理给出后验均值 $\mu(\mathbf x)$ 与标准差 $\sigma(\mathbf x)$，用采集函数选下一个实验：

$$\text{UCB}(\mathbf x) = \mu(\mathbf x) + \kappa\,\sigma(\mathbf x),\qquad \text{EI}(\mathbf x) = (\mu - f^*)\,\Phi(z) + \sigma\,\phi(z),\ \ z = \frac{\mu - f^*}{\sigma}$$

$\kappa$ 控制"利用 vs 探索"。在自动驾驶实验室（SDL）中，这一循环由机器人执行合成与表征。

---

## 10. 小结 · Takeaways

1. **数据工程 > 模型堆砌**：应变增强、类别平衡、Δ-学习基线选择，都是在"给模型更合适的学习目标"。
2. **物理先验回归**：PDOS 指纹、轨道电荷多任务、广义力/电负性、哈密顿量描述符——把量子力学结构显式放回模型。
3. **诚实的负面结果**：带隙误差地板和负学习指出"大数据"范式的边界，这对整个材料 ML 社区有方法论意义。
4. **他本人的概括**：2026-03-06 Voznyy 在 McMaster 大学 Brockhouse 材料研究所做研讨会报告 *What AI can and cannot do for materials discovery?*（[活动页](https://brockhouse.mcmaster.ca/events/what-ai-can-and-cannot-do-for-materials-discovery/)）。按活动页的摘要：常规的材料 AI 主要是在已有趋势之间**插值**，并没有学到物理；只靠局部原子环境就够的问题，例如固态电解质中的离子扩散（§5.2），是 MLIP 的"容易"成功；催化中需要描述长程电荷转移，常规 MLIP 在这里完全失效，他提出第四代势函数和"电负性训练"作为对策（对应 §5.4）；最后主张从拟合数据转向**发现规律**：用奇异值分解（SVD）等低秩约束把数据压缩成物理规律，从插值走向外推。
