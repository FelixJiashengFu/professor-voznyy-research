# 01 · 胶体量子点：表面化学、陷阱态与光电器件
# Colloidal Quantum Dots: surface chemistry, traps, and optoelectronic devices

> 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实。所有论文链接均为 DOI。

Voznyy 在 2011–2018 年任职于 Ted Sargent 的 Nanomaterials for Energy 组期间，最核心的贡献是**用第一性原理计算把胶体量子点（CQD）的表面化学和电子结构联系起来**：哪些表面构型产生陷阱态、陷阱如何随充电动态生成、掺杂类型如何由化学计量比决定、Stokes 位移从何而来。这些理论随后指导了一大批 PbS CQD 太阳能电池、LED、激光和红外探测器的实验工作（本仓库索引中 QD 标签下 116 篇期刊论文）。

---

## 1. 问题背景 · Why it matters

📘 CQD 是溶液合成的直径约 2–10 nm 的半导体纳米晶（PbS、CdSe、InAs、InSb、Ag₂Te 等），表面包覆配体。其吸引力在于：

- **带隙可调**：通过尺寸调控吸收/发射，从可见光一直到短波红外（SWIR, 1–2.5 µm），硅无法覆盖的 >1100 nm 区域尤其重要；
- **溶液加工**：可旋涂、喷涂、喷墨打印，适合低成本大面积器件，也能与硅 CMOS 读出电路单片集成（红外相机）。

但纳米晶的比表面积巨大（3 nm PbS 中约 1/3 原子在表面），**表面决定一切**：未钝化的悬挂键或错误的表面化学计量会在带隙中产生"陷阱态"，导致非辐射复合、开路电压损失和迁移率下降。

这一领域前 25 年的里程碑（合成与组装、光学与电学性质、材料加工、光电应用）见综述 [Kim, Voznyy, Zhitomirsky & Sargent, *Adv. Mater.* 2013](https://doi.org/10.1002/adma.201301947)（Voznyy 第 2 作者，引用 >500）✅。

---

## 2. 化学原理 · Chemistry principles

### 2.1 量子限域 Quantum confinement 📘

在有效质量近似下，载流子被限制在半径 $R$ 的球中，最低能级为

$$E_{1s} = \frac{\hbar^2 \pi^2}{2 m^* R^2}$$

把电子、空穴和二者库仑作用合起来就是 **Brus 方程**（推导见 [`math/derivations.md#brus`](../math/derivations.md#brus)）：

$$E_g(R) \approx E_g^{\text{bulk}} + \frac{\hbar^2\pi^2}{2R^2}\left(\frac{1}{m_e^*}+\frac{1}{m_h^*}\right) - \frac{1.786\,e^2}{4\pi\varepsilon_0\varepsilon_r R} - 0.248\,E^*_{\text{Ry}}$$

PbS 的激子玻尔半径约 18 nm，远大于常见 QD 尺寸，属于**强限域**，所以带隙对尺寸极敏感：

$$\frac{\partial E_g}{\partial R} \approx -\frac{\hbar^2\pi^2}{\mu R^3} \quad\Rightarrow\quad \sigma_E \approx \left|\frac{\partial E_g}{\partial R}\right|\sigma_R = 2\,\Delta E_{\text{conf}}\,\frac{\sigma_R}{R}$$

这条式子解释了为什么**单分散性（monodispersity）**如此关键：尺寸 5% 的涨落在小 QD 中会造成几十 meV 的吸收峰展宽（见 §4.5 的机器学习合成工作）。

### 2.2 配体的共价键分类 Covalent Bond Classification（L/X/Z）📘

| 类型 | 电子数 | 例子 | 与 QD 表面的作用 |
|---|---|---|---|
| **X 型** | 1 电子（与表面原子各出一个电子成键，形式上为阴离子） | 羧酸根 RCOO⁻、硫醇盐 RS⁻、卤素 Cl⁻/Br⁻/I⁻ | 补偿表面多余金属阳离子的正电荷 |
| **L 型** | 2 电子给体（中性 Lewis 碱） | 胺 RNH₂、膦 R₃P | 配位表面金属空轨道 |
| **Z 型** | 2 电子受体（中性 Lewis 酸） | Pb(OOCR)₂、CdCl₂ | 与表面硫族阴离子的孤对作用 |

PbS、CdSe 纳米晶通常是**富金属**的（例如 Pb:S > 1），多出的阳离子电荷由 X 型配体补偿，整体保持电中性。这一"电荷平衡"思想是 Voznyy 掺杂模型（§3.2）的出发点。

### 2.3 卤化物钝化与混合钝化 Halide & hybrid passivation

- 📘 卤素离子半径小，能钻进有机长链配体无法到达的表面位点（例如 PbS 的(111)/(100)晶面之间的沟槽），与 Pb 形成稳定 Pb–X 键。
- ⚠️ 代表工作 [Ip et al., *Nat. Nanotechnol.* 2012](https://doi.org/10.1038/nnano.2012.127)（Voznyy 第 4 作者，引用 >1400）提出"混合钝化"：先用卤化物（Cl⁻）在溶液中钝化，再用短有机配体做固态交换，降低陷阱密度。具体效率数字请查原文。
- 同期配套工作：溶液相卤素钝化的全无机 CQD 光伏 [Ning et al., *Adv. Mater.* 2012](https://doi.org/10.1002/adma.201202942)；空气稳定 n 型 CQD 固体 [Ning et al., *Nat. Mater.* 2014](https://doi.org/10.1038/nmat4007)；分子卤化物钝化 [Lan et al., *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201503657)；溶剂极性调控卤素钝化获 10.6% 认证效率 [Lan et al., *Nano Lett.* 2016](https://doi.org/10.1021/acs.nanolett.6b01957)（✅ 效率数字取自标题）。
- **卤化物同时钝化与 n 型掺杂** [Zhitomirsky et al., *Adv. Mater.* 2012](https://doi.org/10.1002/adma.201202825) ✅：在惰性气氛中做可控的卤化物处理，卤素离子既钝化表面，又**取代表面的硫族位点**使薄膜成为 n 型；迁移率 0.1 cm² V⁻¹ s⁻¹，多数电子浓度可在 $10^{16}$–$10^{18}$ cm⁻³ 之间系统调节。这正是 §3.2 "电荷-轨道平衡"模型要解释的现象。
- **拟卤素** [Sun et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201700749)（Voznyy 第 2 作者）✅：拟卤素是卤素的多原子类似物，能像卤素一样与 QD 表面强结合并取代卤素原子；用硫氰酸根（SCN⁻）做混合钝化，场效应晶体管测得的陷阱态密度降到对照的四分之一，载流子输运距离变长，因而能做出当时最厚的 CQD 吸收层，激子峰处 EQE 达 80%。
- **按晶面分别钝化** [Kim et al., *Adv. Mater.* 2019](https://doi.org/10.1002/adma.201805580) ✅：大尺寸（窄带隙、红外）CQD 会露出小尺寸 QD 上没有的非极性 (100) 晶面，小 QD 的表面化学因此不能照搬；用不同的阳离子和阴离子分别钝化 (100) 与 (111) 晶面，胶体稳定性和 PLQY 都提高，Stokes 位移降至约 47 meV、Urbach 尾约 29 meV（对照 §3.5），红外光伏效率比对照提高约 50%，激子峰处 EQE 约 70%。
- **红外 CQD 的配体选择** [Ip et al., *ACS Nano* 2015](https://doi.org/10.1021/acsnano.5b02164)（Voznyy 第 4 作者）✅：先用细致平衡模型找出最适合给硅、薄膜和溶液加工电池"补吸红外"的 CQD 带隙（激子峰 1.3 μm）；计算研究表明，这种尺寸需要与 0.95 μm 带隙 PbS 不同的配体方案：只有在溶液相使用短链溴硫醇，才能防止后续固态处理中 QD 熔合，同时保留较高的价带边态密度以利空穴输运。所得电池是当时带隙低于 1 eV 的溶液加工材料中 AM1.5 效率最高的。

---

## 3. Voznyy 的理论贡献 · Theory contributions

### 3.1 陷阱态的真正来源：不是"悬挂键"那么简单

**[Voznyy, *J. Phys. Chem. C* 2011 — Mobile Surface Traps in CdSe Nanocrystals with Carboxylic Acid Ligands](https://doi.org/10.1021/jp205784g)**（独著）✅

- 对真实的富 Cd 的 CdSe 纳米晶（羧酸 X 型配体）做从头计算；
- 发现 **Cd 和 Se 悬挂键本身不一定产生陷阱**，陷阱反而可能来自**配体**，位于价带顶附近；
- 部分配体能在表面**迁移**，伴随陷阱能级的**光谱扩散** → 首次给出解释发射波长/寿命涨落和**闪烁（blinking）**的原子级图像。

📘 背景：传统观点认为未配位原子的悬挂键在带隙中给出能级。Voznyy 的结论之所以成立，是因为纳米晶表面会**重构**：Se 悬挂键的孤对能级通常落在价带内（离子性半导体中阴离子 p 态构成价带），Cd 的空 s 轨道落在导带内，只要整体电荷平衡，就不在带隙中。

### 3.2 掺杂的"电荷-轨道平衡"模型 Charge-orbital balance

**[Voznyy et al., *ACS Nano* 2012 — A Charge-Orbital Balance Picture of Doping in Colloidal Quantum Dot Solids](https://doi.org/10.1021/nn303364d)**（一作）✅

核心论断：在离子性半导体 CQD 薄膜中，**掺杂类型可以通过把每个组分（无机离子和有机配体）的氧化态加总来预测**，且基本与微观成键几何无关。实验上用场效应晶体管 + Rutherford 背散射 + XPS 验证，载流子浓度覆盖 $10^{16}$ 到 $>10^{18}\ \mathrm{cm^{-3}}$，并通过改变化学计量比实现 **p ↔ n 可逆切换**。

用公式表达（📘 对摘要思想的形式化）：

$$\delta = \sum_{\text{cations } i} N_i Z_i \;-\; \sum_{\text{anions } j} N_j |Z_j|, \qquad Z_{\mathrm{Pb}}=+2,\; Z_{\mathrm{S}}=-2,\; Z_{\mathrm{X^-}}=-1$$

- $\delta > 0$：阳离子"多出"的电子无处可去 → 填入导带 → **n 型**；
- $\delta < 0$：电子不足 → 价带出现空穴 → **p 型**；
- 理想情况下载流子浓度 $|n-p| \approx |\delta| / V$。

例：一颗 Pb₁₄₀S₁₀₀ 的 QD 带 80 个油酸根（X 型）：$\delta = 140\times2 - 100\times2 - 80 = 0$ → 本征。若配体交换后只剩 60 个 X 型配体而无其他阴离子补偿：$\delta=+20$ → 每颗 QD 多 20 个电子，强 n 型（实际会被陷阱/氧化部分补偿）。⚠️ 该数值例为示意，非论文数据。

这一框架解释了：为什么**碘化物处理得到 n 型**（I⁻ 取代 O₂ 相关的 p 型掺杂物）、为什么**暴露在空气中 PbS 变 p 型**（氧/羟基充当受主），以及为什么可以做**梯度掺杂**结（[Ning et al., *Adv. Mater.* 2013 — Graded Doping](https://doi.org/10.1002/adma.201204502)）。

### 3.3 动态陷阱：陷阱可以被"创造"和"消灭"

**[Voznyy et al., *J. Phys. Chem. Lett.* 2013 — Dynamic Trap Formation and Elimination in Colloidal Quantum Dots](https://doi.org/10.1021/jz400125r)**（一作）✅

- PbS 和 CdSe QD 在**被掺杂/充电**时会响应性地形成表面缺陷；
- 陷阱是**动态实体**——不是传统"能被填充或清空的固定能级"，而是可以被创造和摧毁；
- 机理：表面**原子二聚体（dimer）的形成或断裂**；二聚体的成键/反键能级可以落入带隙；
- 解决方案：一类**低电子亲和能的阳离子**可稳定表面，抑制动态陷阱形成，实现"无陷阱掺杂"。

📘 直观理解：给 QD 加一个电子后，如果两个相邻表面阴离子（如 S–S）或阳离子（如 Cd–Cd）靠近形成二聚体能降低总能量，体系就会自发重构，把电子"捕获"到二聚体的局域轨道中。这类似于体相半导体中的 DX 中心或自陷激子。

### 3.4 荧光闪烁的原子模型

**[Voznyy & Sargent, *Phys. Rev. Lett.* 2014 — Atomistic Model of Fluorescence Intermittency of Colloidal Quantum Dots](https://doi.org/10.1103/physrevlett.112.157401)** ✅

- 反直觉结论：**表面空位反而提高荧光产率**（相对于无空位表面）；
- 空位的**动态聚集**会暂时关闭荧光（"off" 态）→ 闪烁；
- 用外来阳离子**填充空位**可稳定之，抑制闪烁、提高量子产率——解释了当时的实验观察（如 Cd 处理的 PbS、ZnS 壳等）。

### 3.5 Stokes 位移之谜

PbS QD 的吸收峰与发射峰之差（Stokes 位移）可达 ~200 meV，远大于暗-亮激子劈裂和振动弛豫的估计。Voznyy 先后给出两个层面的解释：

1. **[Voznyy et al., arXiv 2016 — Passivation-sensitive exciton finestructure produces excess Stokes shifts](https://doi.org/10.48550/arxiv.1608.05113)** ✅：Stokes 位移与**表面钝化程度**相关；表面耦合会使暗/亮跃迁**重新排序和劈裂**，即使没有深陷阱也会增大 Stokes 位移；预测可通过**核的化学计量比控制**消除 PbS 的 Stokes 位移。
2. **[Voznyy et al., *Nano Lett.* 2017 — Origins of Stokes Shift in PbS Nanocrystals](https://doi.org/10.1021/acs.nanolett.7b01843)** ✅：多分散体系中 QD 之间的**能量转移**（主要由**团聚**引起）足以解释超额 Stokes 位移；极度稀释、高黏度溶剂或更好的分散能基本消除它。结论：**系综多分散性是溶液中 Stokes 位移的主要来源**，并会传导到薄膜的 Stokes 位移和太阳能电池的 **开路电压亏损**。

📘 数学：能量转移遵循 Förster 机制（推导见 [`math/derivations.md#fret`](../math/derivations.md#fret)），

$$k_{\text{FRET}} = \frac{1}{\tau_D}\left(\frac{R_0}{r}\right)^6,\qquad R_0^6 = \frac{9\ln 10\,\kappa^2\,\Phi_D\,J}{128\,\pi^5\,n^4\,N_A}$$

团聚使 $r$ 从稀溶液的 ~100 nm 降到接触距离 ~5 nm，$k_{\text{FRET}}$ 增大约 $20^6\approx 6\times10^7$ 倍，激发能迅速流向团簇中最大（带隙最小）的 QD，发射红移。

📘 带隙分布与 Voc 损失：若带隙服从标准差为 $\sigma$ 的高斯分布，辐射极限下的开路电压降低约

$$\Delta V_{oc} \approx \frac{\sigma^2}{2 k_B T\, q}$$

例如 $\sigma = 50$ meV 时 $\Delta V_{oc}\approx 48$ mV（300 K）。这给出了"改进单分散性 → 提高 Voc"的定量依据。

相关评论：**[Singh & Voznyy, *Chem* 2019 — It's a Trap! Fused Quantum Dots Are Undesired Defects in Thin-Film Solar Cells](https://doi.org/10.1016/j.chempr.2019.06.015)**：配体交换时 QD 之间的"熔合"会形成局部小带隙区域，充当能量/电荷陷阱。⚠️ 详细论点见原文。

### 3.6 魔数团簇与核-壳结构

- **[Voznyy et al., *J. Phys. Chem. C* 2016 — Magic-Size CdSe Clusters with Complementary Passivation](https://doi.org/10.1021/acs.jpcc.5b10908)** ✅：对约 1.5 nm 的四面体 CdSe 魔数团簇（羧基 + 胺配体）做 DFT：配体堆积极为致密，**每个悬挂键都被覆盖**；Z 型金属羧酸盐的结合强烈依赖过量胺；计算得到的 Cd₃₅Se₂₀ 吸收谱与实验吻合，并分辨出第一激子峰的 **0.2 eV 自旋–轨道劈裂**。
- 亚纳米 Cd₁₄Se₁₃ 团簇结构 [Bootharaju et al., *Chem* 2022](https://doi.org/10.1016/j.chempr.2022.06.025)。
- 抑制俄歇复合：原子尺度设计 CdSe/CdS 核壳 [Jain et al., *Nano Lett.* 2016](https://doi.org/10.1021/acs.nanolett.6b03059)；小带阶钙钛矿壳延长俄歇寿命 [Quintero-Bermudez et al., *ACS Nano* 2017](https://doi.org/10.1021/acsnano.7b06363)；梯度合金化 InAs/CdSe/CdS [Sagar et al., *Chem. Mater.* 2020](https://doi.org/10.1021/acs.chemmater.0c01788)。
- ⚠️ 晶体结构层面：铅硫族化物胶体 QD 中的晶体对称性破缺与空位 [Bertolotti et al., *Nat. Mater.* 2016](https://doi.org/10.1038/nmat4661)（Voznyy 第 7 作者，引用约 150）。OpenAlex 没有这篇的摘要，核对时出版社页面也暂时无法访问，这里只按标题概括，方法与结论请以原文为准。

📘 俄歇复合：体相速率 $R_{\text{Auger}} = C\,n^3$；在 QD 中双激子俄歇寿命近似与体积成正比 $\tau_{XX}\propto V$（"通用体积标度"）。软化限域势（梯度合金、小带阶壳）可降低动量守恒的弛豫，从而减慢俄歇过程。

---

## 4. 技术原理：从 QD 到器件 · Device principles

### 4.1 CQD 固体中的电荷输运 📘

QD 之间靠隧穿跳跃输运。两种常用速率模型：

- **Miller–Abrahams**：$\nu_{ij} = \nu_0\, e^{-2\beta d_{ij}}\,\exp\!\left(-\frac{\max(\Delta E_{ij},0)}{k_BT}\right)$，$d$ 为 QD 间距（由配体长度决定），$\beta$ 为隧穿衰减常数；
- **Marcus**：$k = \frac{2\pi}{\hbar}|H_{ab}|^2\frac{1}{\sqrt{4\pi\lambda k_BT}}\exp\!\left[-\frac{(\Delta G+\lambda)^2}{4\lambda k_BT}\right]$。

迁移率 $\mu = qD/(k_BT)$（Einstein 关系），三维立方格子 $D = a^2 k/6$；扩散长度 $L_D = \sqrt{D\tau}$。

由此得出器件设计的三根"杠杆"——**都出现在 Voznyy 参与的论文里**：

| 杠杆 | 物理量 | 代表论文 |
|---|---|---|
| 缩短配体（减小 $d$） | $e^{-2\beta d}$ | 有机-无机杂化墨水 [Liu, *Nat. Mater.* 2016](https://doi.org/10.1038/nmat4800)；酸辅助配体交换 [Jo, *Nano Lett.* 2018](https://doi.org/10.1021/acs.nanolett.8b01470) |
| 减小能量无序（减小 $\Delta E$） | 单分散、无团聚 | 2D 基质工程 [Xu, *Nat. Nanotechnol.* 2018](https://doi.org/10.1038/s41565-018-0117-z)；钙钛矿单层桥 [Sun, *Joule* 2020](https://doi.org/10.1016/j.joule.2020.05.011) |
| 减少陷阱（增大 $\tau$） | 钝化 | 互相钝化获纪录扩散长度 [Carey, *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201405782)；配体辅助重构降低陷阱 [Sun, *Nano Lett.* 2020](https://doi.org/10.1021/acs.nanolett.0c00638) |

"迁移率不变区"概念见 [Zhitomirsky et al., *Nat. Commun.* 2014](https://doi.org/10.1038/ncomms4803)；扩散长度测量方法见 [Zhitomirsky et al., *ACS Nano* 2013](https://doi.org/10.1021/nn402197a)。系统综述：**[Voznyy et al., *Nat. Rev. Mater.* 2017 — Engineering charge transport by heterostructuring solution-processed semiconductors](https://doi.org/10.1038/natrevmats.2017.26)**（一作）。

### 4.2 太阳能电池 Photovoltaics 📘

$$J(V) = J_0\left(e^{qV/n k_BT}-1\right) - J_{\text{ph}},\qquad V_{oc} = \frac{n k_BT}{q}\ln\!\left(\frac{J_{sc}}{J_0}+1\right),\qquad \text{PCE} = \frac{J_{sc}V_{oc}\,FF}{P_{\text{in}}}$$

Shockley–Queisser 极限（推导见 [`math/derivations.md#sq`](../math/derivations.md#sq)）。CQD 电池的主要损失：$V_{oc}$ 亏损（陷阱 + 带隙分布，见 §3.5）和 $J_{sc}$ 受限于扩散长度与吸收深度的矛盾。

器件架构演进（均为 Voznyy 合著）：耗尽异质结 → 梯度掺杂 [Ning 2013](https://doi.org/10.1002/adma.201204502) → n 型墨水 [Ning, *ACS Nano* 2014](https://doi.org/10.1021/nn503569p) → 双面结 [Liu, *Adv. Mater.* 2016](https://doi.org/10.1002/adma.201506213) → 体同质结 [Choi, *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-019-13437-2) → 正交墨水多层器件 [Lee, *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-020-18655-7)；红外/串联：混合 QD 电池 [Yang, *Nat. Commun.* 2017](https://doi.org/10.1038/s41467-017-01362-1)、多带隙 QD 集合 [Sun, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-06342-7)、钙钛矿/CQD 串联 [Manekkathodi, *J. Mater. Chem. A* 2019](https://doi.org/10.1039/c9ta11462a)、热光伏 [Kiani, *ACS Energy Lett.* 2016](https://doi.org/10.1021/acsenergylett.6b00314)。

界面、传输层与制造（均为 Voznyy 合著）：

- **牢固的自组装单层** [Kim et al., *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b03677) ✅：自组装单层（SAM）可以局部改变界面能级，但必须经受住后续制备 CQD 固体所需的各种溶剂和配体处理。作者在无水环境中沉积并牢固锚定芳香族 SAM（R-SAM），再按 QD 量子限域电子能级调节整流界面的能级对齐，得到当时 CQD 光伏的纪录效率 10.7%，重复性也优于对照。
- **氯钝化 ZnO 电子传输层** [Choi et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201702350)（OpenAlex 标注 Voznyy 为通讯作者之一）✅：最好的 CQD 电池用 ZnO 作电子传输层，但 ZnO 的表面缺陷和不利的能带对齐限制了器件；用可溶于有机溶剂的氯盐处理预先合成的 ZnO 纳米颗粒，表面陷阱密度下降、能带对齐改善，电荷提取更好，最佳效率 11.6%，平均 11.4 ± 0.2%。
- **在潮湿空气中制造** [Kirmani et al., *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201801661) ✅：潮湿环境会阻碍空穴传输层在大气制备中需要的氧掺杂，从而压低效率；加入一步简单的氧掺杂后，不受季节湿度影响，可在高湿度下以工业可行的速度印刷出 PCE > 10% 的电池，墨水用量只是常规的一小部分，器件在空气中稳定一年以上。
- **一步涂布的 QD 墨水** [Fischer et al., *Adv. Mater.* 2013](https://doi.org/10.1002/adma.201302147) ✅：在溶液相把配体交换成与输运兼容的短链配体，得到分散在二甲亚砜中、1-硫代甘油封端的 PbS QD（PLQY 24%），可以无损失地单步大面积涂布；原理验证电池效率 2.1%。
- ⚠️ **CQD/有机杂化电池** [Baek et al., *Nat. Energy* 2019](https://doi.org/10.1038/s41560-019-0492-1)（Voznyy 第 6 作者）：OpenAlex 没有摘要。按标题，近红外敏化小分子在 CQD 与有机材料组成的杂化电池中起中介作用；数据请以原文为准。

### 4.3 发光：LED 与激光 📘

LED 外量子效率分解：

$$\text{EQE} = \gamma_{\text{balance}} \times \eta_{\text{rad}} \times \chi_{\text{spin}} \times \eta_{\text{out}}$$

激光：受激发射需要粒子数反转。对于 $g$ 重简并的带边态，阈值要求平均每个 QD 激子数 $\langle N\rangle > g/2$；PbS 带边 8 重简并（含自旋、4 个 L 谷）→ $\langle N\rangle > 4$，而俄歇复合会在 ~100 ps 内消耗多激子，这正是 CQD 激光难的原因。相关：微秒持续激光 [Adachi, *Nat. Commun.* 2015](https://doi.org/10.1038/ncomms9694)；**晶面选择外延实现 CQD 固体连续波激光** [Fan et al., *Nature* 2017](https://doi.org/10.1038/nature21424)；氯化实现高亮 CQD LED [Li, *Nat. Photon.* 2018](https://doi.org/10.1038/s41566-018-0105-8)；高效近红外 QD LED [Gong, *Nat. Photon.* 2016](https://doi.org/10.1038/nphoton.2016.11)；**偶极-偶极作用辅助 QD 自组装获高效 LED** [Xu et al., *Nat. Photon.* 2024](https://doi.org/10.1038/s41566-023-01344-4)。

- **发射可连续调节的纳米片 LED** [Fan et al., *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b01233) ✅：胶体纳米片（准二维量子阱）的 PL 线宽约 10 nm，是已知最窄的，但发射波长只能随原子层厚度离散变化。把 CdSe 纳米片与 CdS 合金化，就能在保持原子级厚度控制的同时连续调节发射；LED 的开启电压低于带隙（发射 2.4 eV 的器件 2.1 V 开启），电致发光半高宽约 12.5 nm，是当时胶体半导体 LED 中最窄的。
- **偏振可控的 QD-等离激元激光** [Guan et al., *ACS Nano* 2020](https://doi.org/10.1021/acsnano.9b09466) ✅：在 Ag 纳米颗粒晶格上共形涂覆 CdSe-CdS 核壳 QD 薄膜，形成波导-表面晶格共振（W-SLR）杂化模式；这些模式在非零波矢处的边带带来定向激光，偏振是径向还是角向由 QD 膜厚决定。

### 4.4 红外光电探测器（III–V 与无重金属 QD）📘

$$\mathcal{R} = \text{EQE}\frac{q\lambda}{hc},\qquad D^* = \frac{\mathcal{R}\sqrt{A\,\Delta f}}{i_n},\qquad \text{NEP} = \frac{i_n}{\mathcal{R}}$$

出于 RoHS（限制 Pb、Cd、Hg）要求，近年工作转向 **InAs/InSb/Ag₂Te**：

- 快速近红外探测 III–V CQD [Sun et al., *Adv. Mater.* 2022](https://doi.org/10.1002/adma.202203039)
- 卤化物驱动的 InSb 合成控制 [Muhammad et al., *Adv. Mater.* 2023](https://doi.org/10.1002/adma.202306147)
- 二元羧酸去除 InSb 表面氧化物 [Zhang et al., *Angew.* 2024](https://doi.org/10.1002/anie.202316733)
- 控制金属卤化物反应活性实现 InSb 均匀生长 [Imran et al., *Adv. Mater.* 2025](https://doi.org/10.1002/adma.202420273)
- 卤化锌实现高单分散 Ag₂Te QD [Yuan et al., *Nano Energy* 2025](https://doi.org/10.1016/j.nanoen.2025.111026)
- 极性晶面正交钝化 InSb QD SWIR 探测器 [Hu et al., *Adv. Mater.* 2026](https://doi.org/10.1002/adma.75563)
- Voznyy 个人会议报告：改善 In 基 III–V QD 单分散性与去氧化 [MATSUS 2025](https://doi.org/10.29363/nanoge.matsusspring.2025.523)
- 可逆溶解得到单分散 InSb QD [Dinic et al., *JACS* 2026](https://doi.org/10.1021/jacs.6c18284)（详见下文）

📘 III–V QD 的难点：共价性强（In–Sb/As 键），前驱体反应活性高、成核与生长难以分离；表面易氧化形成 In₂O₃ 等氧化层（陷阱）；极性晶面 (111)In 与 (111)Sb 需要不同的钝化策略（"正交钝化"）。

**[Dinic et al., *JACS* 2026 — Reversible Dissolution of Covalent III–V Nanocrystals Enables Monodisperse InSb Quantum Dots](https://doi.org/10.1021/jacs.6c18284)**（2026-12-07 在线发表，Voznyy 第 5 作者）✅ 正面回应了上面"成核与生长难以分离"的难点：

- 一般认为 III–V 的共价键很牢、生长不可逆，所以通常不考虑有"溶解"参与的成核-生长模型；本文发现，**过量的 In 基 Z 型配体会充当化学刻蚀剂**，增大临界核尺寸、减少成核数目；
- 单体因此集中到更少的生长位点上，不必升高温度就能长出更大的 QD；
- 以吸光度作为颗粒浓度的代理量，作者观察到单体耗尽；在存在溶解的情况下，单体耗尽会引发 **Ostwald 熟化**，这是持续成核和颗粒聚并之外导致多分散的另一种机制；
- 提高前驱体溶液中 InCl₃ 的浓度，可以继续长大而不进入 Ostwald 熟化区，在 245 °C 的生长温度下得到带隙对应约 1400 nm 的高单分散 InSb CQD。

📘 用 §4.5 的经典成核理论看，$r^* = 2\gamma V_m/(k_BT\ln S)$：刻蚀降低溶液的有效过饱和度 $S$，$r^*$ 变大、成核势垒升高，成核数目随之减少。这只是对上述机制的示意性解读（⚠️ 推断，摘要中没有这个公式）；推导见 [`math/derivations.md#nucleation`](../math/derivations.md#nucleation)。

CQD 也能做气体传感器：[Liu et al., *Adv. Mater.* 2014](https://doi.org/10.1002/adma.201304366)（Voznyy 第 3 作者）✅ 在纸基底上用溶液法制备 PbS CQD 的柔性 NO₂ 传感器，室温下灵敏度高、响应快且可完全恢复；作者将其归因于去除表面配体后气体分子容易接触 QD 表面，以及 NO₂ 与 PbS CQD 之间合适的结合能。

### 4.5 机器学习指导合成 · ML-guided synthesis

**[Voznyy et al., *ACS Nano* 2019 — Machine Learning Accelerates Discovery of Optimal Colloidal Quantum Dot Synthesis](https://doi.org/10.1021/acsnano.9b03864)**（一作，引用约 200）✅

- 用"机器学习在环（ML-in-the-loop）"从已有实验数据学习、提出下一批实验参数，最终指向能得到纪录单分散 PbS QD 的合成区域；
- 关键化学发现：加入**减缓生长的前驱体油胺（oleylamine）**，让**成核压过生长**；
- 结果：纪录大带隙 PbS（激子峰 **611 nm**，HWHM **145 meV**）；950 nm 处 HWHM **55 meV**、1500 nm 处 **24 meV**，优于此前最好的 75 和 26 meV。

📘 经典成核理论（LaMer 机制）：

$$\Delta G(r) = -\frac{4}{3}\pi r^3\,\frac{k_BT\ln S}{V_m} + 4\pi r^2\gamma,\quad r^* = \frac{2\gamma V_m}{k_BT\ln S},\quad \Delta G^* = \frac{16\pi\gamma^3V_m^2}{3(k_BT\ln S)^2}$$

成核速率 $J\propto\exp(-\Delta G^*/k_BT)$ 对过饱和度 $S$ 极度敏感。若生长被抑制（单体消耗变慢），可以维持更短、更集中的"成核爆发"，随后进入**尺寸聚焦**区（扩散控制生长时小颗粒长得快于大颗粒），从而窄化分布。油胺的作用与此一致（⚠️ 对机理的这种解读是基于摘要的推断）。

早期自动化合成先例：分离成核与生长阶段的自动化 PbS 合成 [Pan et al., *ACS Nano* 2013](https://doi.org/10.1021/nn404397d)。

---

## 5. 小结与开放问题 · Takeaways & open questions

1. **表面 = 器件**：Voznyy 的系列理论把"陷阱"从静态悬挂键图像推进到**电荷平衡 + 动态重构**图像，可操作的设计规则是"控制化学计量比、选对阳离子、避免团聚/熔合"。
2. **单分散是第一性指标**：Stokes 位移 → 能量无序 → Voc 亏损，这条链条把合成与器件性能定量联系起来，也直接催生了 ML 合成优化。
3. 开放问题：III–V/无毒 QD 的表面氧化与极性晶面钝化；如何把 DFT 级别的表面模型扩展到真实尺寸（数千原子）——这也是 Voznyy 后来转向 **ML 势函数**（见 [04](04-machine-learning-materials.md)）的动机之一（⚠️ 推断）。
