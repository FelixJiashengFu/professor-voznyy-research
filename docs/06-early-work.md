# 06 · 早期工作（2003–2011）：合金、表面与纳米结构的电子理论
# Early Work: electronic theory of alloys, surfaces and nanostructures

> 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实。

这一时期奠定了 Voznyy 后来全部工作的方法论：**"真实表面/真实无序 + 第一性原理"**。三个阶段：

| 时期 | 单位 / 导师 | 主题 |
|---|---|---|
| 2000–2004 | 切尔诺夫策国立大学（乌克兰），博士导师 V. Deibuk | III 族氮化物合金的带隙弯曲（bowing） |
| 2005–2008 | 舍布鲁克大学（加拿大）Quantum Semiconductors & Nanotechnology 组（J. J. Dubowski） | 硫醇自组装单层（SAM）在 GaAs/Au 上的结构与吸附 |
| 2008–2011 | 加拿大国家研究委员会 NRC，Quantum Theory Group（P. Hawrylak） | 石墨烯量子点、CdSe 纳米晶激子/双激子精细结构 |

（时期与单位来自 [CV](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf)；导师姓名中 Deibuk 来自 CV，Dubowski 与 Hawrylak 据合作论文的末位作者推断 ⚠️。）

---

## 1. III 族氮化物合金的光学弯曲（博士工作）

**[Voznyy, *SPQEO* 2003 — Chemical bonding and optical bowing in III-nitrides solid solutions](https://doi.org/10.15407/spqeo6.02.115)**（独著）✅：用**修正虚晶近似（VCA）下的模型经验赝势法**，考虑位置无序和组分无序；在不同离子性模型中分析化学键变化；弯曲主要由**组分无序、体积形变效应和价电荷再分布**引起，并建立弯曲值与材料基本参数的联系。

**[Voznyy & Deibuk, *Semiconductors* 2004 — The role of alloying effects in the formation of electronic structure of unordered Group III nitride solid solutions](https://doi.org/10.1134/1.1682332)** ✅：用 **32 原子超胞**的模型经验赝势法研究纤锌矿氮化物合金；带隙弯曲参数 **AlGaN 0.44、InGaN 2.72、InAlN 4.16 eV**；**组分无序是弯曲的主要来源**，键长弛豫会**削弱**组分无序和体积形变的效应。

📘 数学：

$$E_g(x) = x\,E_g^{AN} + (1-x)\,E_g^{BN} - b\,x(1-x)$$

以 InGaN 为例（$E_g^{\mathrm{GaN}}=3.4$、$E_g^{\mathrm{InN}}\approx0.7$ eV），$b=2.72$ eV 时 $x=0.5$ 处带隙比线性插值低 $b/4\approx0.68$ eV——这对蓝绿光 LED 的组分设计至关重要。

📘 经验赝势法：

$$V(\mathbf r) = \sum_{\mathbf G}\big[V^S(G)S^S(\mathbf G) + iV^A(G)S^A(\mathbf G)\big]e^{i\mathbf G\cdot\mathbf r}$$

$V(G)$ 为拟合实验带结构的形状因子，$S(\mathbf G)$ 为结构因子。VCA 用平均势 $\bar V = xV_A + (1-x)V_B$ 代表合金，**天然抓不住无序导致的弯曲**；超胞方法显式放置不同原子，才能得到组分无序的贡献——这正是论文的关键。

---

## 2. 自组装单层：硫醇在 GaAs 与 Au 上（舍布鲁克）

### 2.1 GaAs(001)

| 论文 | 结论 ✅ |
|---|---|
| [Voznyy & Dubowski, *J. Phys. Chem. B* 2006](https://doi.org/10.1021/jp064675l) | 低覆盖度下烷基硫醇盐在富 As 的 GaAs(001) 上的化学吸附（周期性超胞 DFT）：吸附位、倾角及方向由 **As 悬挂键与 S 3p 轨道的强方向性**以及前三个 CH₂ 的空间排斥决定；电荷转移小、总能强烈依赖倾角、S–As 键长 **2.28 Å** → **高度共价**；结合能 **2.1 eV** 与实验一致 |
| [Voznyy & Dubowski, *MRS Proc.* 2006](https://doi.org/10.1557/proc-0950-d04-44) | 会议论文（摘要取自 Crossref）：周期性超胞 DFT 研究低覆盖度下烷基硫醇在 GaAs(001) 上的吸附。从物理吸附前驱态到化学吸附，S–H 键断裂后 H 原子留在表面，明显影响脱附产物和能量，与已有实验一致；硫醇与 GaAs 的结合不弱于与贵金属表面的结合；硫醇盐结合能在富 Ga 表面高于富 As 表面，并强烈依赖表面重构、吸附位与覆盖度，可用电子计数规则是否满足、表面原子轨道再杂化以及吸附带来的额外电子引起的应变弛豫来解释 |
| [Voznyy & Dubowski, *J. Phys. Chem. C* 2008](https://doi.org/10.1021/jp075968x) | 真空中 H₂S 与硫醇吸附动力学：确认需要**物理吸附前驱态**（能量论证 + MD 模拟物理吸附→化学吸附的转变）；偏好形成 **S–Ga 键**，源于 S 孤对与空 Ga 悬挂键重叠形成弱的非解离化学吸附态；物理吸附能与转变势垒与金上非常相似，主要区别是 **S–H 断裂后 H 留在 GaAs 表面** |
| [Voznyy & Dubowski, *Langmuir* 2008](https://doi.org/10.1021/la8010635) | 提出以**烷基硫醇密堆积结构为起点、调整表面重构去适应它**的建模新思路：SAM 沿 [110] 沟槽吸附，**倾角 19°、扭转角 ±45°**，与实验一致；分子同时与 Ga 和 As 键合，仅覆盖 **50%** 表面位点 |
| [Dubowski et al., *Appl. Surf. Sci.* 2010](https://doi.org/10.1016/j.apsusc.2010.03.090) | GaAs(001) 烷基硫醇 SAM 的自组装与钝化，面向生物功能化 |

### 2.2 Au(111)

| 论文 | 结论 ✅ |
|---|---|
| [Voznyy & Dubowski, *Langmuir* 2009](https://doi.org/10.1021/la8043347) | 以密堆积为起点找到与 Au(111) $(3\times2\sqrt3)$ 超胞相容的六种原型结构，其中五种只能适配**重构**表面；结合 DFT、掠入射 X 射线衍射图与 STM 模拟，评估了"硫醇盐–吸附原子"和"硫醇盐–吸附原子–硫醇盐"模型，并提出**每个晶胞含四个 Au 吸附原子**的新 c(4×2) 模型 |
| [Voznyy et al., *JACS* 2009](https://doi.org/10.1021/ja902629y) | 高分辨 STM + DFT 解析甲硫醇盐在 Au(111) 上的低/高覆盖度结构：所有结构的基本单元都是**两个硫醇盐由一个金吸附原子连接**（RS–Au–SR）；排列方式取决于其**立体化学**，可形成 (3×4) 或 (3×4√3) 局部有序；并讨论与常见 (√3×√3)R30° 相及长链 c(4×2) 相的联系 |
| [Maksymovych, Voznyy, Dougherty, Sorescu, Yates, *Prog. Surf. Sci.* 2010](https://doi.org/10.1016/j.progsurf.2010.05.001) | 综述：**金吸附原子是有机硫分子 SAM 的关键结构组元**（引用 ~330） |
| [Maksymovych et al., *JACS* 2013](https://doi.org/10.1021/ja4000905)；[Li et al., *J. Chem. Phys.* 2013](https://doi.org/10.1063/1.4806969) | 苯硫醇盐与甲硫醇盐–吸附原子物种的杂化；乙硫醇盐条纹相 STM |
| [Mezour et al., *Chem. Mater.* 2016](https://doi.org/10.1021/acs.chemmater.6b03527) | 偶极诱导能带对齐控制 SAM 界面上 C₆₀ 的组织 |

📘 为什么这些工作对后来的 QD 研究重要：**"配体–表面"结合的真实图景往往伴随表面重构和吸附原子**，不能用理想终止表面 + 简单悬挂键去理解。这一观点直接延续到 [01 §3](01-colloidal-quantum-dots.md) 的"悬挂键不一定是陷阱"。

📘 SAM 倾角的几何起源：烷基链横截面约 18.4 Å²，而 Au(111) √3 格子每个吸附位约 21.6 Å²；链倾斜 $\theta$ 使有效截面匹配：$\cos\theta \approx 18.4/21.6 \Rightarrow \theta\approx 32°$，这就是 Au 上 SAM 约 30° 倾角的来源。GaAs 上位点密度不同，所以倾角不同（论文得 19°）。

---

## 3. 石墨烯量子点与 CdSe 纳米晶（NRC）

### 3.1 三角形锯齿边石墨烯量子点

**[Voznyy et al., *Phys. Rev. B* 2011 — Effect of edge reconstruction and passivation on zero-energy states and magnetism in triangular graphene quantum dots with zigzag edges](https://doi.org/10.1103/physrevb.83.165417)**（一作）✅

- 与纳米带类似，**H 钝化的理想锯齿边**比五元环-七元环（5-7）重构锯齿边能量更有利；但**无 H 时重构边更稳定**，因此延迟的 H 钝化可能把量子点"锁"在不利构型；
- 两种 H 钝化边形态都在费米能级处产生一带态；与纳米带不同，这一准简并带在研究的所有尺寸下都产生**净自旋极化**；
- 5-7 锯齿边的零能带更宽，导致**净磁化消失**。

📘 紧束缚模型与 Lieb 定理：

$$H = -t\sum_{\langle ij\rangle,\sigma}\big(c^\dagger_{i\sigma}c_{j\sigma} + \text{h.c.}\big) + U\sum_i n_{i\uparrow}n_{i\downarrow}$$

二部晶格（A/B 子格）上半填充 Hubbard 模型的基态自旋 $S = \tfrac12|N_A - N_B|$（Lieb 定理）。每边 $N$ 个原子的三角形锯齿 GQD 有 $|N_A-N_B| = N-1$，因而有 $N-1$ 个零能态和非零总自旋。5-7 重构破坏了二部性，零能态展宽、磁性消失——与论文结论一致。

相关：分数填充简并壳的磁性与关联 [Güçlü et al., *PRL* 2009](https://doi.org/10.1103/physrevlett.103.246805)；三角形石墨烯量子环 [Potasz et al., *PRB* 2011](https://doi.org/10.1103/physrevb.83.174441)；综述半导体与石墨烯量子点的电子与光学性质 [Sheng et al., *Front. Phys.* 2011](https://doi.org/10.1007/s11467-011-0200-5)。

### 3.2 CdSe 纳米晶的激子与双激子

- 激子与双激子光谱的精细结构及尺寸依赖 [Korkusiński, Voznyy, Hawrylak, *PRB* 2010](https://doi.org/10.1103/physrevb.82.245304)
- 含俄歇耦合的高激发纳米结构理论：激子–双激子混合 [Korkusiński, Voznyy, Hawrylak, *PRB* 2011](https://doi.org/10.1103/physrevb.84.155327)
- 魔数 Cd₃P₂ 纳米颗粒的带隙发光 [Wang et al., *JPCC* 2009](https://doi.org/10.1021/jp907642b)

📘 组态相互作用（CI）哈密顿量：

$$H = \sum_i\varepsilon_i c_i^\dagger c_i + \frac12\sum_{ijkl}V_{ijkl}\,c_i^\dagger c_j^\dagger c_k c_l$$

电子-空穴**交换**项劈裂激子为暗态与亮态（精细结构）；**俄歇耦合**项 $\langle X|V|XX\rangle$ 把单激子与双激子组态混合，是后来理解多激子产生和俄歇复合（[01 §3.6](01-colloidal-quantum-dots.md)）的理论基础。

---

## 4. 从早期到 Sargent 组的桥梁

**[Voznyy, *J. Phys. Chem. C* 2011 — Mobile Surface Traps in CdSe Nanocrystals with Carboxylic Acid Ligands](https://doi.org/10.1021/jp205784g)**（独著）是 NRC 时期最后的论文之一，也是转入胶体量子点表面化学的起点：它把 SAM 研究中"配体–表面键 + 吸附物迁移"的经验，与 NRC 的纳米晶电子结构理论合在一起，详见 [01 §3.1](01-colloidal-quantum-dots.md)。
