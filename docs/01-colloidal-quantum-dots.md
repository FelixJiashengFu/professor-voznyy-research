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

无机配体交换在原子尺度上发生了什么？[Protesescu et al., *JACS* 2015](https://doi.org/10.1021/ja510862c)（Voznyy 第 3 作者）✅ 以油酸根封端的 CdSe 纳米晶和硫代锡酸盐（K₄SnS₄、K₄Sn₂S₆、K₆Sn₂S₇）为模型，结合溶液 ¹H NMR、溶液与固态 ¹¹⁹Sn NMR、远红外与 X 射线吸收谱、元素分析和 DFT 发现：X 型的油酸根→硫代锡酸根交换之后，纳米晶仍保持**富 Cd** 的化学计量比，即化学计量的 CdSe 核加上表面 Cd 吸附原子，后者正是硫代锡酸根末端 S 原子的结合位点；SnS₄⁴⁻ 和 Sn₂S₇⁶⁻ 结合后保留（畸变的）四面体 SnS₄ 构型，而 Sn₂S₆⁴⁻ 因为刚性的 Sn₂S₂ 环，在多数溶剂中更不稳定，也更难适应纳米晶表面。

### 2.3 卤化物钝化与混合钝化 Halide & hybrid passivation

- 📘 卤素离子半径小，能钻进有机长链配体无法到达的表面位点（例如 PbS 的(111)/(100)晶面之间的沟槽），与 Pb 形成稳定 Pb–X 键。
- ⚠️ 代表工作 [Ip et al., *Nat. Nanotechnol.* 2012](https://doi.org/10.1038/nnano.2012.127)（Voznyy 第 4 作者，引用 >1400）提出"混合钝化"：先用卤化物（Cl⁻）在溶液中钝化，再用短有机配体做固态交换，降低陷阱密度。具体效率数字请查原文。
- 同期配套工作：溶液相卤素钝化的全无机 CQD 光伏 [Ning et al., *Adv. Mater.* 2012](https://doi.org/10.1002/adma.201202942)；空气稳定 n 型 CQD 固体 [Ning et al., *Nat. Mater.* 2014](https://doi.org/10.1038/nmat4007)；分子卤化物钝化 [Lan et al., *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201503657)；溶剂极性调控卤素钝化获 10.6% 认证效率 [Lan et al., *Nano Lett.* 2016](https://doi.org/10.1021/acs.nanolett.6b01957)（✅ 效率数字取自标题）。
- **卤化物同时钝化与 n 型掺杂** [Zhitomirsky et al., *Adv. Mater.* 2012](https://doi.org/10.1002/adma.201202825) ✅：在惰性气氛中做可控的卤化物处理，卤素离子既钝化表面，又**取代表面的硫族位点**使薄膜成为 n 型；迁移率 0.1 cm² V⁻¹ s⁻¹，多数电子浓度可在 $10^{16}$–$10^{18}$ cm⁻³ 之间系统调节。这正是 §3.2 "电荷-轨道平衡"模型要解释的现象。
- **拟卤素** [Sun et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201700749)（Voznyy 第 2 作者）✅：拟卤素是卤素的多原子类似物，能像卤素一样与 QD 表面强结合并取代卤素原子；用硫氰酸根（SCN⁻）做混合钝化，场效应晶体管测得的陷阱态密度降到对照的四分之一，载流子输运距离变长，因而能做出当时最厚的 CQD 吸收层，激子峰处 EQE 达 80%。
- **按晶面分别钝化** [Kim et al., *Adv. Mater.* 2019](https://doi.org/10.1002/adma.201805580) ✅：大尺寸（窄带隙、红外）CQD 会露出小尺寸 QD 上没有的非极性 (100) 晶面，小 QD 的表面化学因此不能照搬；用不同的阳离子和阴离子分别钝化 (100) 与 (111) 晶面，胶体稳定性和 PLQY 都提高，Stokes 位移降至约 47 meV、Urbach 尾约 29 meV（对照 §3.5），红外光伏效率比对照提高约 50%，激子峰处 EQE 约 70%。
- **红外 CQD 的配体选择** [Ip et al., *ACS Nano* 2015](https://doi.org/10.1021/acsnano.5b02164)（Voznyy 第 4 作者）✅：先用细致平衡模型找出最适合给硅、薄膜和溶液加工电池"补吸红外"的 CQD 带隙（激子峰 1.3 μm）；计算研究表明，这种尺寸需要与 0.95 μm 带隙 PbS 不同的配体方案：只有在溶液相使用短链溴硫醇，才能防止后续固态处理中 QD 熔合，同时保留较高的价带边态密度以利空穴输运。所得电池是当时带隙低于 1 eV 的溶液加工材料中 AM1.5 效率最高的。
- **金属阳离子钝化的通用策略** [Thon et al., *ACS Nano* 2013](https://doi.org/10.1021/nn4021983)（Voznyy 第 3 作者）✅：此前已知 Cd 阳离子钝化 PbS 表面的硫族位点能降低陷阱密度；本文把溶液相金属阳离子钝化推广到多种金属，把阳离子的选择与薄膜陷阱态密度、少数载流子迁移率和光伏效率联系起来。DFT 支持的模型是：**电子亲和能最浅、表面成键构型最能"随机应变"**的金属，即使用量不到一个单层，也能同时消除深陷阱和浅陷阱。这与 §3.3 用低电子亲和能阳离子稳定表面的做法一致。

---

## 3. Voznyy 的理论贡献 · Theory contributions

### 3.1 陷阱态的真正来源：不是"悬挂键"那么简单

**[Voznyy, *J. Phys. Chem. C* 2011 — Mobile Surface Traps in CdSe Nanocrystals with Carboxylic Acid Ligands](https://doi.org/10.1021/jp205784g)**（独著）✅

- 对真实的富 Cd 的 CdSe 纳米晶（羧酸 X 型配体）做从头计算；
- 发现 **Cd 和 Se 悬挂键本身不一定产生陷阱**，陷阱反而可能来自**配体**，位于价带顶附近；
- 部分配体能在表面**迁移**，伴随陷阱能级的**光谱扩散** → 首次给出解释发射波长/寿命涨落和**闪烁（blinking）**的原子级图像。

📘 背景：传统观点认为未配位原子的悬挂键在带隙中给出能级。Voznyy 的结论之所以成立，是因为纳米晶表面会**重构**：Se 悬挂键的孤对能级通常落在价带内（离子性半导体中阴离子 p 态构成价带），Cd 的空 s 轨道落在导带内，只要整体电荷平衡，就不在带隙中。

实验对照（均为 Voznyy 合著）：

- [Katsiev et al., *Adv. Mater.* 2013](https://doi.org/10.1002/adma.201304166) ✅ 用光电子能谱直接测出一系列 PbS CQD 固体完整的带隙内电子结构；卤化物钝化的薄膜带隙中部态大幅减少，与器件性能的明显提升相对应。
- [Carey et al., *ACS Nano* 2014](https://doi.org/10.1021/nn505343e) ✅ 发现陷阱还可能来自"杂质"：固态配体交换时会生成同时含油酸铅和短链导电配体的高分子量络合物，它难溶，会被埋进 CQD 活性层；成膜时加一步酸处理就能把它打散洗掉，电池串联电阻降低、填充因子提高。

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

用配体和分子"加减电子"来控制掺杂的两条实验路线（均为 Voznyy 合著）：

- [Yuan et al., *Adv. Mater.* 2013](https://doi.org/10.1002/adma201302802) ✅：通过设计交联 CQD 的双齿配体控制薄膜的净掺杂，不必在不同工艺步骤之间切换气氛，在同一环境中即可完成；掺杂浓度可相差一个数量级，借此做出梯度掺杂电池，在最大功率点同时保持较高的电流和电压。
- [Kirmani et al., *ACS Energy Lett.* 2016](https://doi.org/10.1021/acsenergylett.6b00429) ✅：用一系列金属有机络合物做**分子掺杂**，有效电离能低的给出 n 型，电子亲和能高的给出 p 型。光电子能谱显示两个区间：低浓度时掺杂高效；高浓度时还会形成大的表面偶极，给载流子流动造成势垒。在低浓度区对吸收层做 p 型掺杂、移除带隙中部的电子，电池效率比未掺杂的提高 25%。

📘 两者都可以放进上面的 $\delta$ 记账里理解：交联配体和分子掺杂剂改变的都是 QD 得失的净电子数（⚠️ 这是本库的解读，摘要中没有这样表述）。

### 3.3 动态陷阱：陷阱可以被"创造"和"消灭"

**[Voznyy et al., *J. Phys. Chem. Lett.* 2013 — Dynamic Trap Formation and Elimination in Colloidal Quantum Dots](https://doi.org/10.1021/jz400125r)**（一作）✅

- PbS 和 CdSe QD 在**被掺杂/充电**时会响应性地形成表面缺陷；
- 陷阱是**动态实体**——不是传统"能被填充或清空的固定能级"，而是可以被创造和摧毁；
- 机理：表面**原子二聚体（dimer）的形成或断裂**；二聚体的成键/反键能级可以落入带隙；
- 解决方案：一类**低电子亲和能的阳离子**可稳定表面，抑制动态陷阱形成，实现"无陷阱掺杂"。

📘 直观理解：给 QD 加一个电子后，如果两个相邻表面阴离子（如 S–S）或阳离子（如 Cd–Cd）靠近形成二聚体能降低总能量，体系就会自发重构，把电子"捕获"到二聚体的局域轨道中。这类似于体相半导体中的 DX 中心或自陷激子。

温度也能"制造"陷阱：[Sabatini et al., *ACS Nano* 2019](https://doi.org/10.1021/acsnano.9b02834) ✅ 研究 CQD 连续波（CW）激光阈值为何远高于飞秒阈值，发现在 CW 激发达到的温度下，有一个亚皮秒、效率很高的复合过程。DFT 与分子动力学模拟表明：能级随热振动起伏的晶体缺陷，在高温下畸变足够大时会伸入带隙、成为电子陷阱（"自补偿缺陷陷阱"）。双轴应变 CQD 的飞秒阈值更低，达到同样的透明/增益水平时发热更少，因而受这种陷阱的影响更小；作者还提出了避开这类陷阱的 CQD 设计方法。可与上面的动态陷阱对照阅读。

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
- 对称性破缺的定量测量：[Bertolotti et al., *Chemistry Squared* 2018](https://doi.org/10.28954/2018.csq.02.001) ✅ 用同步辐射 X 射线全散射和"同质核-壳"模型分析经典路线与硫脲路线合成的 PbS CQD，发现与尺寸相关的伸长，最多达立方岩盐结构一条体对角线的 0.7%，即菱面体晶格畸变；驱动力被归于油酸根（造成表面拉伸应变）与 Pb(II) 孤对电子的共同作用，Pb 沿 [111] 的位移在 0.0–0.1 Å 之间，大小随合成条件而变。
- 光激发下的晶格：[Krawczyk et al., *J. Phys. Chem. C* 2021](https://doi.org/10.1021/acs.jpcc.1c07064) ✅ 用超快电子衍射观察 2.4–8.7 nm 的 PbS QD 在强光激发后的原子运动：出现短程、非热的晶格畸变和无序，尺寸越小越明显，含氯表面比纯有机配体表面弱，说明起源在表面；无序优先沿 (100) 方向发生，提示局域电荷在 {111} 与 {100} 两类晶面终端之间分布不均。
- 厚壳也挡不住俄歇辅助的陷阱捕获：[Jain et al., *J. Phys. Chem. Lett.* 2017](https://doi.org/10.1021/acs.jpclett.7b01503)（Voznyy 第 2 作者）✅ 对总直径最大 10 nm 的 CdSe/CdS 核壳 QD 做原子模拟：2 nm 壳时捕获寿命可短至 1 ps，要完全抑制需要约 6 nm 厚的壳；效率最高的复合通道经过**浅的空陷阱**，因此可以通过掺杂或外加电化学势把陷阱填满来抑制。结论：要高效发光，即使是厚壳 QD 也必须彻底消除表面陷阱。
- 团簇的层级自组装：[Han et al., *JACS* 2020](https://doi.org/10.1021/jacs.0c04764) ✅ 用带芳香环和两个成键位点的刚性平面配体，合成 1.2 nm 的硫桥联铜团簇：一级结构是顺/逆时针手性的"帽"和"核"分子，二者组成团簇；帽-核之间的 C–H···π 作用使团簇只形成两种对映异构体（二级结构）；对映体交替排列、靠氢键自组装成三级结构。团簇在空气中稳定，Cu 的氧化态分布在 Cu(0) 到 Cu(I) 之间。⚠️ 同一方向的 [Han et al., *Nat. Mater.* 2022](https://doi.org/10.1038/s41563-022-01223-3)（纳米团簇介晶相形成的多尺度层级结构）没有可用摘要，这里只列标题。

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

直接测量与改善输运（均为 Voznyy 合著）：

- [Proppe et al., *Nano Lett.* 2018](https://doi.org/10.1021/acs.nanolett.8b03020)（OpenAlex 标注 Voznyy 为通讯作者之一）✅：把小带隙 QD 以已知间距掺进大带隙 QD 基质作为"受体"，用超快瞬态吸收（而不是在强耦合薄膜中往往很弱的 PL）直接测激发到达受体的速率。金属卤化物交换的 PbS QD 固体（对应 12% 效率的电池）扩散长度达到纪录的约 300 nm，光激发后的点间跳跃时间为 8 ps；小 QD（直径约 3.2 nm）组成的固体点间电荷转移快 5 倍、陷阱密度低 10 倍（对照直径约 5.5 nm）。
- [Carey et al., *ACS AMI* 2015](https://doi.org/10.1021/acsami.5b06890) ✅：结合固态与溶液相配体交换的优点，用一种中等长度、一步化学处理即可切断的硫代酰胺配体，得到均匀密堆积区域比配体交换薄膜大 3 倍的 QD 固体。
- [Biondi et al., *Adv. Mater.* 2021](https://doi.org/10.1002/adma.202101056)（OpenAlex 标注 Voznyy 为通讯作者之一）✅：合成出的 QD 晶面取向随机，限制了点间耦合；在胶体相重构 QD 表面，让 QD 倾向于通过 (100):(100) 晶面耦合，空穴迁移率提高 10 倍；对应的光电二极管在 1550 nm 处 EQE 70%（对照 45%），比探测率 $D^*$ > 10¹² Jones，0.01 mm² 的器件响应时间 7 ns，是当时溶液加工短波红外探测器中最快的。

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
- **富勒烯电子传输层的协同掺杂** [Yuan et al., *Adv. Mater.* 2014](https://doi.org/10.1002/adma.201404411)（Voznyy 第 2 作者）✅：先确定当时最佳 CQD 电池里限制性能的复合主要发生在 TiO₂:CQD 结处，再在该异质界面插入高度 n 掺杂的 PCBM 层，以维持耗尽区、保证电流提取，总效率达到纪录的 8.9%。
- **不用紫外激活的电子传输层** [Choi et al., *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201801720) ✅：ZnO 载流子浓度低，需要紫外光"激活"，这使 CQD 无法放在钙钛矿或硅后面做叠层。溶胶-凝胶法制备的 Al/Cl 共掺 ZnO（CAZO）中，Al 异价掺杂提供强 n 型，Cl 表面钝化改善电子提取的能带对齐；在硅带隙以外的波长 EQE 达 73%，不经紫外激活就额外贡献 0.92% 的红外光电转换效率，而常规 ZnO 器件在同样条件下不到 0.01 个百分点。
- **聚合物薄膜的上下表面** [Zhong et al., *J. Mater. Chem. A* 2022](https://doi.org/10.1039/d1ta09544g) ✅：共轭聚合物薄膜的上、下表面聚集态不同，分别用来构筑有机光伏和 CQD 光伏的异质结界面，会明显影响器件性能指标（摘要只有两句，细节以原文为准）。
- **在空气中最大功率点连续工作** [Choi et al., *Adv. Mater.* 2020](https://doi.org/10.1002/adma.201906497) ✅：此前 CQD 光伏的稳定性只在暗态储存或惰性气氛光照下报道过；在空气中连续工作的失效来自 QD 与表面钝化的快速氧化。在 QD 表面额外引入碘化钾（KI）作为屏蔽层，未封装器件在空气中连续工作 300 h 后仍保持 >80% 的初始效率，而无 KI 的器件 21 h 内就损失同样多；KI 还改善了钝化，效率 12.6%（对照 11.4%）。

红外 CQD 墨水与叠层（均为 Voznyy 合著）。硅和钙钛矿吸收不了 1100 nm 以上的光，小带隙 CQD 可以作为"补红外"的后电池，但大尺寸 QD 的配体交换和成膜都更难：

- [Kiani et al., *Appl. Phys. Lett.* 2016](https://doi.org/10.1063/1.4966217) ✅：以往红外 CQD 电池靠浪费且复杂的逐层工艺；为金属碘化物封端的 CQD 设计快干溶剂混合物，一步沉积出 >200 nm 厚、平均粗糙度 <1 nm、带隙约 1 eV 的吸收层；电池在空气中稳定，全光谱效率 3.5%，透过模拟硅电池滤光后为 0.4%。
- [Fan et al., *ACS AMI* 2017](https://doi.org/10.1021/acsami.7b11449)（Voznyy 第 3 作者）✅：红外带隙 CQD 墨水在溶液交换中容易团聚、熔合。先把油酸换成中链铵和氯离子的混合体系，再用短卤素与拟卤素"重新包壳"并转入极性溶剂；激子峰保持尖锐，硅滤光后的效率为 0.76 个百分点，是此前一步溶液加工红外 CQD 电池的 1.9 倍。
- [Jo et al., *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201703627)（OpenAlex 标注 Voznyy 为通讯作者之一）✅：多分散带来的能量无序限制 $V_{oc}$，而配体交换和成膜会让这种展宽更严重。在溶液交换中加入反应活性经过设计的添加剂，提高低活性组分的浓度可以防止 QD 熔合和刻蚀；激子峰 1.28 eV 的薄膜，$V_{oc}$ 为 0.7 V（对照 0.61 V），效率 10.9%（对照 10.1%）。
- [Kim et al., *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201803830)（Voznyy 第 3 作者）✅：最佳 CQD 电池在背面空穴提取结附近的准中性区复合严重；梯度结构能拓宽背结耗尽区，但现有材料所用溶剂互不正交。用丁胺这种中性给体配体充当相转移催化剂，得到可分散在非极性溶剂中的 CQD 墨水，从而实现梯度结构并调节背结能带对齐；带隙约 1.3 eV 的红外电池效率 12.3%。把约 1 eV 的 CQD 放在 1.58 eV 钙钛矿滤光片后，额外增加 5 个百分点，是溶液加工活性层的最高增量，为四端叠层超过 23% 提供了路径。
- [Liu et al., *ACS Energy Lett.* 2019](https://doi.org/10.1021/acsenergylett.9b00388) ✅：直径 >4 nm、吸收远超硅带隙的 CQD 用常规配体交换会失败；加入短链羧酸作为"位阻控制剂"，降低用卤化铅阴离子取代原配体的净能垒，交换更完全、堆积更密、单分散性更好，陷阱密度只有此前最好交换方法的一半，激子峰处的红外光子-电子转换效率创纪录。
- [Zhao et al., *Nano Energy* 2019](https://doi.org/10.1016/j.nanoen.2019.103876)（Voznyy 第 3 作者）✅（OpenAlex 无摘要，摘要取自 Semantic Scholar）：溶液相交换包含配体交换和相转移两个速率差别很大的过程，作者推测二者失配会破坏表面、留下未钝化位点；改用高浓度的烷基封端 CQD 溶液，让交换和相转移在几秒（而不是几分钟到几小时）内完成：PLQY 从 22% 升到 32%，带尾从 38 meV 收窄到 17 meV，$V_{oc}$ 为 0.670 V（对照 0.650 V），效率 12.1%（对照 11.0%）。

### 4.3 发光：LED 与激光 📘

LED 外量子效率分解：

$$\text{EQE} = \gamma_{\text{balance}} \times \eta_{\text{rad}} \times \chi_{\text{spin}} \times \eta_{\text{out}}$$

激光：受激发射需要粒子数反转。对于 $g$ 重简并的带边态，阈值要求平均每个 QD 激子数 $\langle N\rangle > g/2$；PbS 带边 8 重简并（含自旋、4 个 L 谷）→ $\langle N\rangle > 4$，而俄歇复合会在 ~100 ps 内消耗多激子，这正是 CQD 激光难的原因。相关：微秒持续激光 [Adachi, *Nat. Commun.* 2015](https://doi.org/10.1038/ncomms9694)；**晶面选择外延实现 CQD 固体连续波激光** [Fan et al., *Nature* 2017](https://doi.org/10.1038/nature21424)；氯化实现高亮 CQD LED [Li, *Nat. Photon.* 2018](https://doi.org/10.1038/s41566-018-0105-8)；高效近红外 QD LED [Gong, *Nat. Photon.* 2016](https://doi.org/10.1038/nphoton.2016.11)；**偶极-偶极作用辅助 QD 自组装获高效 LED** [Xu et al., *Nat. Photon.* 2024](https://doi.org/10.1038/s41566-023-01344-4)。

- **发射可连续调节的纳米片 LED** [Fan et al., *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b01233) ✅：胶体纳米片（准二维量子阱）的 PL 线宽约 10 nm，是已知最窄的，但发射波长只能随原子层厚度离散变化。把 CdSe 纳米片与 CdS 合金化，就能在保持原子级厚度控制的同时连续调节发射；LED 的开启电压低于带隙（发射 2.4 eV 的器件 2.1 V 开启），电致发光半高宽约 12.5 nm，是当时胶体半导体 LED 中最窄的。
- **偏振可控的 QD-等离激元激光** [Guan et al., *ACS Nano* 2020](https://doi.org/10.1021/acsnano.9b09466) ✅：在 Ag 纳米颗粒晶格上共形涂覆 CdSe-CdS 核壳 QD 薄膜，形成波导-表面晶格共振（W-SLR）杂化模式；这些模式在非零波矢处的边带带来定向激光，偏振是径向还是角向由 QD 膜厚决定。
- **全 QD 红外 LED** [Yang et al., *ACS Nano* 2015](https://doi.org/10.1021/acsnano.5b05617)（Voznyy 第 2 作者）✅：空穴传输层、电子传输层和发光层全部由量子调谐的 CQD 构成，分别调节各层的带隙和能带位置；发射波长可在 1220–1622 nm 之间调节，1350 nm 器件的峰值 EQE 达 1.6%，开启电压低至 1.2 V，优于此前的全无机 CQD LED。
- **设计激光出射方向** [Guan et al., *Nano Lett.* 2020](https://doi.org/10.1021/acs.nanolett.9b05342) ✅：同样把 CdSe-CdS 核壳 QD 共形涂覆在 Ag 纳米颗粒方格阵列上，以布里渊区 Δ 点附近的 W-SLR 作光学反馈，由 CdS 壳层的增益在偏离法线的角度出射激光；改变晶格周期，可让 Γ 或 M 等其他高对称点与壳层发射重叠，从而调节激光方向；加厚 QD 层会引入更高阶的 W-SLR 模式，可选的出射角更多。
- **非对称应变提升发射方向性** [Yang et al., *Sci. Adv.* 2022](https://doi.org/10.1126/sciadv.abl8219)（OpenAlex 标注 Voznyy 为通讯作者之一）✅：QD LED 的内量子效率已接近 100%，外量子效率要再提高，主要靠更好的光取出。生长**非对称的压应变壳**可以解除带边简并，让具有面内偶极矩的激子占绝大多数；背焦面成像测得面内偶极比例为 88%，明显高于常规静水压应变 QD 的 70%。
- **千瓦每平方厘米下的色转换** [Wang et al., *Chem. Mater.* 2017](https://doi.org/10.1021/acs.chemmater.7b00164) ✅：高亮度下俄歇复合会压低多激子的 PLQY。用薄壳 CdSe/CdS 降低激发波长处的吸收截面以减少俄歇损失，再长一层薄 ZnS 作更高的导带势垒，最后用二氧化硅基质把 QD 隔开、抑制点间能量转移：薄膜在低激发下的 PLQY 从 20% 提高到 65%；在 1 kW/cm² 激发下 PLQY 仍 >50%，绝对功率转换效率 28%，是强光照下 QD 的最高值。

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

PbS CQD 红外探测器的器件结构（均为 Voznyy 合著；晶面耦合带来的快速探测器见 §4.1）：

- **量子漏斗** [Kim et al., *Nat. Commun.* 2015](https://doi.org/10.1038/ncomms8772) ✅：把复合材料中常用的离心浇铸用到纳米颗粒上（"离心胶体浇铸"），首次一步做出带隙梯度的纳米颗粒薄膜：QD 按带隙分层，载流子高效地"漏"向能量最低的一层；由此一步沉积出首个量子梯度光电二极管，梯度增强的电场使其归一化探测率在当时的 CQD 探测器中最高。
- **硅/CQD 异质结** [Masala et al., *Adv. Mater.* 2015](https://doi.org/10.1002/adma.201503212) ✅：在晶体硅与 CQD 之间做出异质结，用专门的界面修饰克服两种半导体固有的能带失配，高效收集 CQD 层中产生的红外光生载流子，得到灵敏的近红外探测器。

### 4.5 机器学习指导合成 · ML-guided synthesis

**[Voznyy et al., *ACS Nano* 2019 — Machine Learning Accelerates Discovery of Optimal Colloidal Quantum Dot Synthesis](https://doi.org/10.1021/acsnano.9b03864)**（一作，引用约 200）✅

- 用"机器学习在环（ML-in-the-loop）"从已有实验数据学习、提出下一批实验参数，最终指向能得到纪录单分散 PbS QD 的合成区域；
- 关键化学发现：加入**减缓生长的前驱体油胺（oleylamine）**，让**成核压过生长**；
- 结果：纪录大带隙 PbS（激子峰 **611 nm**，HWHM **145 meV**）；950 nm 处 HWHM **55 meV**、1500 nm 处 **24 meV**，优于此前最好的 75 和 26 meV。

📘 经典成核理论（LaMer 机制）：

$$\Delta G(r) = -\frac{4}{3}\pi r^3\,\frac{k_BT\ln S}{V_m} + 4\pi r^2\gamma,\quad r^* = \frac{2\gamma V_m}{k_BT\ln S},\quad \Delta G^* = \frac{16\pi\gamma^3V_m^2}{3(k_BT\ln S)^2}$$

成核速率 $J\propto\exp(-\Delta G^*/k_BT)$ 对过饱和度 $S$ 极度敏感。若生长被抑制（单体消耗变慢），可以维持更短、更集中的"成核爆发"，随后进入**尺寸聚焦**区（扩散控制生长时小颗粒长得快于大颗粒），从而窄化分布。油胺的作用与此一致（⚠️ 对机理的这种解读是基于摘要的推断）。

早期自动化合成先例：分离成核与生长阶段的自动化 PbS 合成 [Pan et al., *ACS Nano* 2013](https://doi.org/10.1021/nn404397d)。

合成化学的其他线索（均为 Voznyy 合著）：

- [Green et al., *J. Mater. Chem. C* 2020](https://doi.org/10.1039/d0tc03252b) ✅：在 PbS QD 的胶体合成中加入乙二醇醚，可以不同程度地抑制亚稳团簇中间体的形成，从而在反应进行到底时仍能控制纳米晶尺寸，与上文用添加剂调控成核和生长的思路相近。
- [Chen et al., *JACS* 2022](https://doi.org/10.1021/jacs.2c07423)（Voznyy 第 4 作者）✅：在不含 Br、Ag 和表面活性剂的溶液中生长五重孪晶 Au 纳米棒，低过饱和度更有利于各向异性生长。时间分辨电镜显示，吸附原子沿 {100} 侧面与 {111} 端面之间的邻晶面**不对称地扩散**；由经典理论推导的生长模型表明两种模式同时进行：径向在 {100} 侧面逐层生长，纵向生长则靠吸附原子跨晶面扩散到 {111} 端面。也就是说，形状各向异性来自单体在不同晶面"并入"速率的差别，而不是通常认为的"沉积"速率差别。
- [Li et al., *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-07422-4)（Voznyy 第 4 作者）✅：提出"脉冲轴向外延"，在 ZnS 纳米线中堆叠多个 CdS QD；成核顺序由不同原子并入催化剂颗粒的能量差决定，因此能精确调节 QD 的尺寸、数目、间距和晶相。纳米线包裹实现了对缺陷晶面的选择性钝化，光催化产氢速率比单纯 CdS QD 高一个数量级。

---

## 5. 小结与开放问题 · Takeaways & open questions

1. **表面 = 器件**：Voznyy 的系列理论把"陷阱"从静态悬挂键图像推进到**电荷平衡 + 动态重构**图像，可操作的设计规则是"控制化学计量比、选对阳离子、避免团聚/熔合"。
2. **单分散是第一性指标**：Stokes 位移 → 能量无序 → Voc 亏损，这条链条把合成与器件性能定量联系起来，也直接催生了 ML 合成优化。
3. 开放问题：III–V/无毒 QD 的表面氧化与极性晶面钝化；如何把 DFT 级别的表面模型扩展到真实尺寸（数千原子）——这也是 Voznyy 后来转向 **ML 势函数**（见 [04](04-machine-learning-materials.md)）的动机之一（⚠️ 推断）。
