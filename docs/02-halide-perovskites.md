# 02 · 金属卤化物钙钛矿：缺陷、维度与稳定性
# Metal-Halide Perovskites: defects, dimensionality and stability

> 标记 Legend：✅ 已对照摘要核实 · 📘 教科书背景 · ⚠️ 推断/待核实。

钙钛矿是 Voznyy 引用量最高的方向之一（索引中 PVK 标签约 70 篇期刊论文）。他的角色主要是 **DFT 理论支撑**：解释哪些缺陷是深能级、为什么某些合成路线"天然无陷阱"、有机间隔阳离子如何稳定准二维结构、掺杂物怎样稳定立方黑相 CsPbI₃。2018 年独立建组后，他继续以通讯作者身份研究相稳定性和无铅体系。

---

## 1. 晶体化学 · Crystal chemistry

### 1.1 ABX₃ 结构与容忍因子 📘

钙钛矿 ABX₃：B 位（Pb²⁺、Sn²⁺、Ge²⁺）与六个卤素 X（I⁻/Br⁻/Cl⁻）组成共顶点的 [BX₆]⁴⁻ 八面体网络，A 位（Cs⁺、甲铵 MA⁺、甲脒 FA⁺）填在空隙中。几何稳定性用 **Goldschmidt 容忍因子** 和 **八面体因子** 判断：

$$t = \frac{r_A + r_X}{\sqrt{2}\,(r_B + r_X)},\qquad \mu = \frac{r_B}{r_X}$$

经验上 $0.8 \lesssim t \lesssim 1.0$、$0.44 \lesssim \mu \lesssim 0.90$ 时倾向形成三维钙钛矿。用 Shannon 半径（$r_{\mathrm{Pb}}=1.19$ Å，$r_{\mathrm{I}}=2.20$ Å）估算：

| A 阳离子 | $r_A$ (Å) | $t$ | 室温倾向 |
|---|---|---|---|
| Cs⁺ | 1.88 | **0.85** | 非钙钛矿"黄相" δ-CsPbI₃（正交） |
| MA⁺ | ≈2.17 | 0.91 | 四方/立方钙钛矿 |
| FA⁺ | ≈2.53 | 0.99 | 黑相 α-FAPbI₃，但易转为六方 δ 相 |

📘 所以**全无机 CsPbI₃（带隙 ~1.7 eV，热稳定性好）在室温热力学上更喜欢黄相**，黑相只在高温（约 300 °C 以上）稳定，降温后在湿气下迅速退回黄相。这是 §4 "相稳定"工作的出发点。

### 1.2 电子结构与缺陷容忍 Defect tolerance 📘

- 价带顶（VBM）由 **Pb 6s 与 I 5p 的反键态** 构成，导带底（CBM）主要是 Pb 6p；
- 由于 VBM 是反键态，形成空位等"断键"缺陷时产生的能级倾向于落在**价带内或带边附近**（浅能级），这就是所谓"缺陷容忍"；
- 但并非所有缺陷都浅：**反位缺陷（如 Pb 位上的 I，记作 $\mathrm{I_{Pb}}$）** 和间隙 I 可以形成深能级。

### 1.3 缺陷形成能 · Defect formation energy 📘

DFT 中带电缺陷 $X^q$ 的形成能（详见 [`docs/07`](07-dft-and-methods.md#defect)）：

$$E_f[X^q] = E_{\text{tot}}[X^q] - E_{\text{tot}}[\text{bulk}] - \sum_i n_i\mu_i + q\,(E_F + E_{\text{VBM}} + \Delta V) + E_{\text{corr}}$$

其中 $\mu_i$ 是原子化学势，受生长条件约束。对 MAPbI₃：

$$\mu_{\mathrm{MA}} + \mu_{\mathrm{Pb}} + 3\mu_{\mathrm{I}} = \Delta H_f(\mathrm{MAPbI_3}),\quad \mu_{\mathrm{Pb}}+2\mu_{\mathrm{I}} < \Delta H_f(\mathrm{PbI_2}),\quad \mu_{\mathrm{MA}}+\mu_{\mathrm{I}} < \Delta H_f(\mathrm{MAI})$$

"富碘（I-rich）"对应 $\mu_{\mathrm{I}}$ 接近上限，此时**含碘缺陷（I 间隙、$\mathrm{I_{Pb}}$ 反位）形成能低**；"贫碘（I-poor）"则相反。

---

## 2. 缺陷物理：Voznyy 的理论解释 · Defect theory

### 2.1 为什么氯化物/醋酸铅路线能做出无陷阱钙钛矿

**[Buin et al., *Nano Lett.* 2014 — Materials Processing Routes to Trap-Free Halide Perovskites](https://doi.org/10.1021/nl502612m)**（Voznyy 第 4 作者，引用 >800）✅

- **富碘条件**生长的薄膜易形成高密度**深能级陷阱**（复合中心）；
- 使用**氯化物前驱体**可避免关键缺陷——**Pb 位被 I 取代（反位）**——它是扩散长度短、器件性能差的元凶；
- **最低能表面完全无陷阱**，电子和空穴的离域性保持得非常好，帮助解释多晶钙钛矿薄膜为何表现出色；
- 用 **醋酸铅前驱体** 在贫碘条件下成膜，测得 **600 ± 40 nm** 的长扩散长度，验证了上述图像。

### 2.2 富勒烯钝化反位缺陷、抑制迟滞

**[Xu et al., *Nat. Commun.* 2015 — Perovskite–fullerene hybrid materials suppress hysteresis in planar diodes](https://doi.org/10.1038/ncomms8081)**（引用 ~1200）✅

- 首个一步法制得的钙钛矿–PCBM 杂化固体，PCBM 均匀分布在晶界；
- 理论 + 实验表明 **PCBM 钝化了关键的 PbI₃⁻ 反位缺陷**；
- 提出 PCBM 同时"绑住"富卤反位和未并入的卤素，**抑制电场诱导的阴离子迁移**——这被认为是 J–V 迟滞和二极管行为不稳定的根源；导电 AFM 揭示钙钛矿薄膜的忆阻特性。

📘 离子迁移与迟滞：卤素空位的迁移势垒约 0.1–0.6 eV，离子在偏压扫描时间尺度（秒）内移动，改变内建电场 → 正扫/反扫 J–V 曲线不重合。离子电导遵循 Arrhenius 关系 $\sigma_{\text{ion}}T = A\exp(-E_a/k_BT)$。

### 2.3 接触钝化：氯封端 TiO₂

**[Tan et al., *Science* 2017 — Efficient and stable solution-processed planar perovskite solar cells via contact passivation](https://doi.org/10.1126/science.aai9081)**（Voznyy 第 3 作者，引用 ~2400，为本库被引第二高）✅

- 用**氯封端的 TiO₂ 胶体纳米晶薄膜**作电子选择层，减少界面复合、增强界面结合；
- 低温（<150 °C）全溶液工艺，认证效率 **20.1%（0.049 cm²）** 和 **19.5%（1.1 cm²）**；
- 效率 >20% 的器件在 1 sun、最大功率点连续工作 **500 h 保持 90%**（暗恢复后 97%）。

### 2.4 其他缺陷工程与器件工艺（Voznyy 合著）

| 策略 | 论文 | 要点 |
|---|---|---|
| 异价掺杂（Bi³⁺/Au³⁺/In³⁺） | [Abdelhady, *JPCL* 2016](https://doi.org/10.1021/acs.jpclett.5b02681) ✅ | 利用钙钛矿的**逆溶解度**（升温溶解度下降）原位掺入三价阳离子；Bi³⁺ 带来约 300 meV 带隙调节、电导率提高 $10^4$ 倍，主要载流子由正变负 |
| 等价小离子抑制空位 | [Saidaminov, *Nat. Energy* 2018](https://doi.org/10.1038/s41560-018-0192-2) | 引入小半径等价离子缓解晶格应变、抑制空位，提升空气中稳定性（⚠️ 具体离子见原文） |
| 偶极阳离子带来缺陷容忍 | [Tan, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-05531-8) | 宽带隙钙钛矿中偶极 A 位阳离子的屏蔽作用 |
| 酰胺催化的相选择结晶 | [Kim, *Adv. Mater.* 2018](https://doi.org/10.1002/adma.201706275) | 降低宽带隙钙钛矿缺陷密度 |
| 钙钛矿籽晶生长 | [Zhao, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-04029-7) ✅ | 籽晶既是 Cs 源又是成核中心；稳定效率 **21.5%**、Voc **1.13 V**、FF > 80%；1 sun 下 140 h 保持 60% |
| 背接触原位钝化 | [Tan, *Adv. Mater.* 2019](https://doi.org/10.1002/adma.201807435) | 提升 Voc 与 FF |
| 2D 超薄层封装锡铅晶粒 | [Wei, *Adv. Mater.* 2020](https://doi.org/10.1002/adma.201907058) | 兼顾效率与稳定性 |
| ALD 籽晶层置换成膜 | [Sutherland, *Adv. Mater.* 2014](https://doi.org/10.1002/adma.201403965) ✅ | 先用原子层沉积（ALD）长一层 PbS 籽晶，再依次置换成 PbI₂ 和 CH₃NH₃PbI₃，继承 ALD 的厚度控制与保形性；薄膜增益系数 3200 ± 830 cm⁻¹ |
| 交联、远程掺杂的空穴提取接触 | [Xu, *Adv. Mater.* 2016](https://doi.org/10.1002/adma.201505630) ✅ | 开发可聚合单体与交联工艺，避免交联时损伤下层钙钛矿；交联层与钙钛矿能带对齐，所需的自由载流子由器件顶部的高功函数金属氧化物层"远程掺杂"提供；同时提升稳定性、减小迟滞 |
| 宽带隙 Br/Cl 混合钙钛矿 | [Comin, *J. Mater. Chem. C* 2015](https://doi.org/10.1039/c5tc01718a) ⚠️ | 宽带隙铅卤钙钛矿的结构、光学与电子性质；OpenAlex 的摘要只有一句：混合 Br/Cl 铅基钙钛矿薄膜的颜色可调。细节请以原文为准 |
| 锚定配体实现 B 位掺杂 | [Yang, *JACS* 2019](https://doi.org/10.1021/jacs.9b02565) ✅ | B 位阳离子的空位扩散活化能远高于 A、X 位，掺杂慢、比例低；设计锚定在钙钛矿表面的金属羧酸盐溶液，室温下快速掺入同价和异价阳离子（Sn²⁺、Zn²⁺、Bi³⁺）；降维钙钛矿 1 min 内完成，三维结构中只发生表面吸附；作者用铵的抽出与表面离子对取代来解释 |

无序与输运（均为 Voznyy 合著）：

- [Ashhab et al., *Sci. Rep.* 2017](https://doi.org/10.1038/s41598-017-09442-4)（Voznyy 第 2 作者）✅：在铅卤钙钛矿的紧束缚模型中加入格点能量无序，用逆参与比衡量本征态的空间扩展：无序增强时本征态趋向局域化（可能存在相变），但钙钛矿实际的无序程度落在高度离域的区间，这与它尽管存在固有无序、输运性能仍然很好相符；混合卤素材料的电子态比纯卤素材料更局域，不容易形成扩展的成键态，因此对卤素混合不利。
- [Gong et al., *Nat. Commun.* 2019](https://doi.org/10.1038/s41467-019-09538-7) ✅：文献中钙钛矿单晶的扩散长度从 3 μm 到 3 mm 不等。作者在单晶中外延掺入浓度不同的猝灭剂，测量激发态寿命随猝灭剂间距的变化，从而无接触地得到迁移率和扩散长度，避开了接触电阻和高电场的影响；不同猝灭剂浓度给出自洽的结果（相差在 ±6% 以内），扩散长度为 2.6 μm ± 0.1 μm。

📘 逆参与比 $\mathrm{IPR} = \sum_i |\psi_i|^4$（波函数已归一化）：均匀离域在 $N$ 个格点上时 $\mathrm{IPR} = 1/N$，完全局域在一个格点上时等于 1。

---

## 3. 降维：准二维钙钛矿与能量漏斗 · Reduced dimensionality

### 3.1 结构 📘

Ruddlesden–Popper 准二维钙钛矿 $\mathrm{L}_2\mathrm{A}_{n-1}\mathrm{B}_n\mathrm{X}_{3n+1}$：大体积有机间隔阳离子 L（如苯乙铵 PEA⁺、丁铵 BA⁺）把 $n$ 层八面体切成"量子阱"。

- **量子限域**：阱宽约 $n\times 0.63$ nm，带隙随 $n$ 减小而增大（$n=1$ 的 PEA₂PbI₄ ≈ 2.4 eV，$n=\infty$ 的 MAPbI₃ ≈ 1.6 eV）；
- **介电限域**：有机层介电常数低，屏蔽弱，激子结合能可达数百 meV（$n=1$）；
- **稳定性**：疏水有机层阻挡水分。

### 3.2 配体稳定的降维钙钛矿

**[Quan et al., *JACS* 2016 — Ligand-Stabilized Reduced-Dimensionality Perovskites](https://doi.org/10.1021/jacs.5b11740)**（Voznyy 第 4 作者，引用 ~1500）✅

- DFT 表明：钙钛矿**形成能低**，在湿气中更低，解释了其易分解回前驱体的倾向；
- **PEA 插层引入可观的范德华相互作用**，提高形成能 → 应能改善稳定性；
- 通过化学计量比连续调节维度；获得**首个认证的无迟滞平面钙钛矿电池，认证效率 15.3%**，寿命显著提升。

📘 形成能 $\Delta H_f = E[\mathrm{ABX_3}] - E[\mathrm{AX}] - E[\mathrm{BX_2}]$ 越负越稳定；范德华色散修正（如 DFT-D3、vdW-DF）在有机-无机界面中可贡献 ~0.1 eV/单位的额外稳定化。

### 3.3 能量漏斗：让激发态集中到少数发光域

- **[Yuan et al., *Nat. Nanotechnol.* 2016 — Perovskite energy funnels for efficient light-emitting diodes](https://doi.org/10.1038/nnano.2016.110)**（引用 ~2400）：准二维薄膜中不同 $n$ 的域构成能量梯度，激发能逐级汇集到最小带隙的域发光（⚠️ 具体 EQE 数值见原文）。
- **[Quan et al., *Nano Lett.* 2017 — Tailoring the Energy Landscape in Quasi-2D Halide Perovskites](https://doi.org/10.1021/acs.nanolett.7b00976)** ✅：调控组成，使能量转移**流向最低带隙的少数相，且快于被非辐射中心损失的速度**；在仅 **1.8 mW/cm²** 激发下 PLQY 达 **60%**（比值 0.3 cm²/mW，所需激发功率比先前最好结果低两个数量级）；绿光 LED EQE **7.4%**、亮度 **8400 cd/m²**。
- **[Proppe et al., *JPCL* 2019 — Spectrally Resolved Ultrafast Exciton Transfer in Mixed Perovskite Quantum Wells](https://doi.org/10.1021/acs.jpclett.9b00018)**（Voznyy 第 3 作者）✅：用超快瞬态吸收和二维电子光谱追踪激发后最初几百飞秒：激子在 **150 fs** 内从强限域量子阱"漏"到弱限域量子阱，靠的是相邻量子阱之间强的光谱重叠和取向对齐；这种能量转移比电荷转移（数十至数百皮秒）快几个数量级。Förster 型阱间激子转移和自由载流子电荷转移的模拟都与实验一致，理论激子转移时间为数百飞秒（Förster 转移推导见 [`math/derivations.md#fret`](../math/derivations.md#fret)）。
- **[Elkins et al., *JPCL* 2017 — Biexciton Resonances Reveal Exciton Localization in Stacked Perovskite Quantum Wells](https://doi.org/10.1021/acs.jpclett.7b01621)** ✅：用双量子相干光谱研究准二维 MAₙ₋₁PbₙX₃ₙ₊₁ 中多激子态的形成与局域：在限域最强的畴之间存在阱间的双激子激发态，说明尽管电子/空穴杂化很弱，四体库仑作用仍把相邻量子阱电子耦合起来；与无机半导体量子阱相反，阱越厚退相干时间下降越快，说明低维钙钛矿中激子的离域不受结构不均匀性限制。

📘 漏斗效率的速率方程：设能量转移速率 $k_{\text{ET}}$，非辐射速率 $k_{\text{nr}}$，则到达发光域的比例

$$\eta_{\text{funnel}} = \frac{k_{\text{ET}}}{k_{\text{ET}} + k_{\text{nr}}}$$

而在单一相中，PLQY 由 ABC 复合模型决定：

$$\frac{dn}{dt} = G - An - Bn^2 - Cn^3,\qquad \text{PLQY}(n) = \frac{Bn}{A + Bn + Cn^2}$$

低激发时 $n$ 小，单分子陷阱复合 $A$ 主导，PLQY 低；漏斗把激发态**局部浓缩**到少数域，相当于在发光域中提高了有效 $n$，从而在低功率下也能让双分子辐射复合 $B n$ 胜过 $A$。

### 3.4 蓝光：最难的颜色

| 论文 | 要点 |
|---|---|
| [Xing et al., *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-05909-8) ✅ | 选择阳离子组合调控结晶与层厚分布，提高相单分散性；PLQY **88%（477 nm）**；**490 nm 下最大亮度 2480 cd/m²**，比此前准二维蓝光纪录高一个数量级；高电压下颜色稳定 |
| [Gong et al., *Nat. Mater.* 2018](https://doi.org/10.1038/s41563-018-0081-x) | 电子–声子相互作用与蓝光发射效率（⚠️ 细节见原文） |
| [Wang et al., *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-020-17482-0) | 螯合剂控制 CsPbBr₃ 量子阱生长 |
| [Ma et al., *JACS* 2020](https://doi.org/10.1021/jacs.9b12323) | 氯插入–固定实现窄带稳定蓝光 |
| [Dong et al., *Nat. Nanotechnol.* 2020](https://doi.org/10.1038/s41565-020-0714-5) | 强限域钙钛矿 QD 的"双极壳"表面重构，用于蓝光 LED（引用 ~860，⚠️ 细节见原文） |
| [Liu et al., *JACS* 2022](https://doi.org/10.1021/jacs.1c12556) | 宽带隙钙钛矿 QD 嵌入钙钛矿基质，天蓝 LED |
| [Yuan et al., *Nat. Photon.* 2019](https://doi.org/10.1038/s41566-019-0557-5) | （非钙钛矿）边缘胺化碳点深蓝 LED |

📘 混合卤素（Br/Cl）蓝光材料在光照/电场下发生**卤素分相（Hoke 效应）**，富 Br 区带隙更小，发射红移。这是为什么上表很多工作改用**量子限域**而不是**组分**来调蓝。

另一条加宽带隙的路线是**八面体畸变**：[Wang et al., *JPCL* 2020](https://doi.org/10.1021/acs.jpclett.0c02909) ✅ 合成 (4-Y-C₆H₄CH₂NH₃)₂PbI₄（Y = H、F、Cl、Br、I），再把卤素换成 –CF₃ 基团；CF₃ 取代的材料带隙比卤素取代的大约 0.16 eV，发蓝光。XRD 与 DFT 表明，蓝移来自 PbI₄²⁻ 八面体的角度畸变，根源是相对排列的间隔阳离子上三氟甲基之间的排斥。这条路线不依赖混合卤素，也就没有上面说的分相问题。

### 3.5 其他功能
- 手性准二维钙钛矿的自旋控制 [Long, *Nat. Photon.* 2018](https://doi.org/10.1038/s41566-018-0220-6)；
- 层状钙钛矿中受限偶极取向极化率介导的量子限域 Stark 效应 [Walters, *Nat. Commun.* 2018](https://doi.org/10.1038/s41467-018-06746-5)；
- 线性电光调制 [Sun, *Adv. Mater.* 2020](https://doi.org/10.1002/adma.202006368)、无金属钙钛矿电光调制 [Gao, *ACS AMI* 2021](https://doi.org/10.1021/acsami.1c03406)；
- 降维钙钛矿边缘稳定 [Quan, *Nat. Commun.* 2020](https://doi.org/10.1038/s41467-019-13944-2)；准二维量子阱宽度分布控制 [Proppe, *JACS* 2018](https://doi.org/10.1021/jacs.7b12551)；
- ⚠️ 大面积钙钛矿 LED 用的多功能分子修饰剂 [Wang, *Joule* 2020](https://doi.org/10.1016/j.joule.2020.07.002)（Voznyy 第 10 作者）：OpenAlex 没有摘要，这里只按标题概括；
- ⚠️ 介绍准二维钙钛矿高效太阳能电池与 LED 的短文 [Quan, *SPIE Newsroom* 2016](https://doi.org/10.1117/2.1201608.006639)（Voznyy 第 4 作者）：没有可用摘要，只列标题。

---

## 4. 钙钛矿量子点与全无机钙钛矿 · Perovskite QDs & all-inorganic phases

### 4.1 CsPbX₃ 量子点的表面化学

- **[Yassitepe et al., *Adv. Funct. Mater.* 2016 — Amine-Free Synthesis of CsPbX₃ QDs](https://doi.org/10.1002/adfm.201604580)** ✅：钙钛矿 QD 提纯时降解的原因是**油酸与油胺之间的质子转移**导致配体易脱落；用**季铵卤化物**作前驱体、只用油酸封端，增强胶体稳定性，首次做出基于溶液加工聚合物空穴层的倒置 RGB 钙钛矿 QD LED，蓝/绿 EQE 分别提升 3 倍和 10 倍。
- **[Pan et al., *Adv. Mater.* 2016](https://doi.org/10.1002/adma.201600784)** ✅：两步配体交换，用**卤素离子对配体**取代长链配体，提升绿/蓝 LED EQE。
- **[Kim et al., *ACS AMI* 2015](https://doi.org/10.1021/acsami.5b09084)** ✅：发展溶液化学，实现钙钛矿纳米晶薄膜的一步离心浇铸，致密均匀并保持高亮度 PL。
- 原位无机配体补充保持混合卤素 QD 固体带隙稳定 [Wang, *Adv. Mater.* 2022](https://doi.org/10.1002/adma.202200854)；钙钛矿 QD 嵌入钙钛矿基质的高亮稳定 LED [Liu, *JACS* 2021](https://doi.org/10.1021/jacs.1c02148)。
- **[Castañeda et al., *ACS Nano* 2016](https://doi.org/10.1021/acsnano.6b03908)**（Voznyy 第 5 作者）✅：超快光谱显示铯铅卤钙钛矿 QD 中多激子之间的库仑作用异常强，双激子和三重子（trion）因此发光很弱，这可以解释早期钙钛矿 QD LED 效率低；强限域下双激子俄歇寿命与 QD 体积成线性关系，尺寸超过玻尔半径进入弱限域后变为亚线性（对照 [01 §3.6](01-colloidal-quantum-dots.md) 的 $\tau_{XX}\propto V$）；同体积下俄歇复合比 CdSe 快，双激子结合能最高约 100 meV，是 CdSe QD 的三倍。作者建议用核壳结构，特别是 II 型结构，削弱带边库仑作用。
- **[Kim et al., *Nano Energy* 2020](https://doi.org/10.1016/j.nanoen.2020.104985)**（Voznyy 第 8 作者）✅（OpenAlex 无摘要，摘要取自 Semantic Scholar）：常规做法用甲脒（FA）取代 CsPbI₃ QD 的长链配体，会去掉疏水保护层，让水汽进入；改用短链且疏水的苯乙铵（PEA）阳离子，红外光谱、¹H NMR 和 DFT 计算证实 PEA 只结合在 QD 表面，QD 的尺寸、全无机组成和维度都不变；电池效率 14.1%，在大气中放置 15 天后仍保持 90% 以上的初始性能。
- Voznyy 个人会议报告：CsPbBr₃ 钙钛矿 QD 激子精细结构的第一性原理研究 [nanoGe 2021](https://doi.org/10.29363/nanoge.nfm.2021.168)。

### 4.2 QD-in-perovskite 异质外延

**[Ning et al., *Nature* 2015 — Quantum-dot-in-perovskite solids](https://doi.org/10.1038/nature14563)**：PbS QD 与 MAPbI₃ 晶格匹配，可外延嵌入钙钛矿基质，结合了 QD 的红外吸收/发射与钙钛矿的优异输运（⚠️ 具体数据见原文）。后续：钙钛矿壳层 [Yang, *Nano Lett.* 2015](https://doi.org/10.1021/acs.nanolett.5b03271)、绿色钙钛矿纳米晶嵌入固态晶体基质 [Quan, *Adv. Mater.* 2017](https://doi.org/10.1002/adma.201605945)、层状钙钛矿中 QD 近红外 LED [Gao, *Nat. Photon.* 2020](https://doi.org/10.1038/s41566-019-0577-1)、QD-in-perovskite 场发射 [García de Arquer, *Nat. Commun.* 2017](https://doi.org/10.1038/ncomms14757)。

📘 外延条件：晶格失配 $f = (a_{\text{QD}} - a_{\text{host}})/a_{\text{host}}$ 需足够小（PbS 岩盐 $a=5.94$ Å，与 MAPbI₃ 赝立方 $a\approx6.3$ Å 的 Pb–Pb 距离相近），并需晶面取向匹配。

后续工作（均为 Voznyy 合著）：

- [Yang et al., *ACS Photonics* 2017](https://doi.org/10.1021/acsphotonics.6b00865)（Voznyy 第 2 作者）✅：第一代 dot-in-perovskite LED 的三维钙钛矿基质在实际工作电压下不稳定；改用**二维钙钛矿**作基质，在 QD 配体交换时原位进行烷基铵/烷基胺取代，实现二维钙钛矿钝化。一步成膜即可得到 40 nm 厚的活性层（比多步法的第一代薄 7 倍以上），粗糙度从 31 nm 降到 3 nm；最佳器件 EQE 峰值 >2%，辐亮度约 1 W sr⁻¹ m⁻²，击穿电压提高到 7.5 V，材料用量减少 10 倍。
- [Yang et al., *JACS* 2015](https://doi.org/10.1021/jacs.5b10641)（Voznyy 第 3 作者）✅：用钙钛矿表面配体调控 PbSe QD 的定向排列与熔合，在温和温度下形成 PbSe 纳米线：先做钙钛矿配体交换钝化，再用丁胺原位做铵/胺取代，使 QD 被丁基铵碘化铅包覆，进而在二维钙钛矿基质中形成 PbSe 纳米线超晶格；相邻纳米线的平均间距与单原子层二维钙钛矿的厚度吻合。
- ⚠️ 2021 年 Yu-Hao Deng 在 *Nature* 发表 Matters Arising "Perovskite decomposition and missing crystal planes in HRTEM"，原作者的回复见 [Ning et al., *Nature* 2021](https://doi.org/10.1038/s41586-021-03424-3)（Voznyy 第 6 作者）。两篇都没有摘要；评论引用的唯一一篇 *Nature* 论文是上面的 Ning 2015，被质疑的应是这篇（这是推断），争论的具体内容请读原文。

### 4.3 黑相 CsPbI₃ 的稳定化（Voznyy 独立课题组）

- **[Voznyy, *Joule* 2018 — Black and Stable: A Path to All-Inorganic Halide Perovskite Solar Cells](https://doi.org/10.1016/j.joule.2018.07.001)**（独著评论）：讨论全无机黑相钙钛矿的稳定化路线（⚠️ 具体论点见原文）。
- **[Liu et al., *Nature* 2019 — Lattice anchoring stabilizes solution-processed semiconductors](https://doi.org/10.1038/s41586-019-1239-7)**（Voznyy 第 8 作者）：⚠️ 据标题与领域背景，"晶格锚定"指利用晶格匹配的异质组分相互稳定亚稳相；具体体系请查原文。
- **[Pansa-Ngat et al., *Chem. Mater.* 2022 — Stereoelectronic Effect from B-Site Dopants Stabilizes Black Phase of CsPbI₃](https://doi.org/10.1021/acs.chemmater.2c03159)**（末位/通讯）✅：
    - 单一掺杂物难以大量掺入晶格 → 提出**双掺杂**：同时引入适量 **Ca²⁺ 和 Mn²⁺**；
    - DFT 揭示**掺杂物的立体电子效应**对相稳定的重要性；
    - CaMn 共掺薄膜在室温、40–60% RH 下**保持黑相长达 16 天**，而单掺和未掺样品**几秒内**变回黄相。
- 铋稳定 α-FAPbI₃ 单晶 [Kundu, *ACS Mater. Lett.* 2022](https://doi.org/10.1021/acsmaterialslett.1c00778)；反过来利用正交非钙钛矿 CsPbI₃ 微米线做稳定的 X 射线探测器 [Kundu, *Adv. Opt. Mater.* 2022](https://doi.org/10.1002/adom.202200516)。
- 铯金属卤化物在固-固相变前后混合离子-电子导电的实验与理论研究 [Cheung & Voznyy, ECS 2025](https://doi.org/10.1149/ma2025-02602836mtgabs)。

📘 相稳定的热力学：$\Delta G_{\alpha\to\delta}(T) = \Delta H - T\Delta S$。黑相的熵更高（八面体倾转与 Cs 振动更"软"），因此高温稳定；掺杂通过改变 $\Delta H$（键强、八面体畸变、立体电子效应）或引入应变使 $\Delta G$ 在室温附近变号或增大相变动力学势垒。

---

## 5. 无铅与新型钙钛矿 · Lead-free & beyond

| 体系 | 论文 | 要点 |
|---|---|---|
| 高通量筛选无铅类钙钛矿 | [Jain, Voznyy, Sargent, *JPCC* 2017](https://doi.org/10.1021/acs.jpcc.7b02221) | DFT 高通量筛选光电用无铅候选 |
| AgBi₂I₇ | [Kim, *Angew.* 2016](https://doi.org/10.1002/anie.201603608) | 纯立方相碘铋酸盐薄膜光伏 |
| Rb₃Sb₂I₉ | [Johnston, *Adv. Opt. Mater.* 2019](https://doi.org/10.1002/adom.201901606) | 窄发射纳米颗粒 |
| 二维锡基 | [Yuan, *Sci. Adv.* 2020](https://doi.org/10.1126/sciadv.abb0253)；[Voznyy, *Rare Metals* 2020](https://doi.org/10.1007/s12598-020-01402-8) | 色纯红光 LED；后者为 Voznyy 撰写的亮点评述 |
| Rb₂HfCl₆ 双钙钛矿 | [Wan, *Chem. Mater.* 2023](https://doi.org/10.1021/acs.chemmater.2c02673) | Bi³⁺ 掺杂 + Cs⁺ 合金化增强蓝光 |
| 八面体锗钙钛矿 | [Najarian, *Nature* 2023](https://doi.org/10.1038/s41586-023-06209-y) | 分子间键的同质链"支撑"八面体 Ge 钙钛矿（⚠️ 细节见原文） |
| 二维层状锗卤化物 | [VanOrman, *Adv. Mater.* 2025](https://doi.org/10.1002/adma.202419879) | 窄线宽发射与弱激子-声子耦合 |
| 综述性报告 | [VanOrman … Voznyy, MATSUS 2026](https://doi.org/10.29363/nanoge.matsusfall.2026.277) | 面向光电应用的无铅卤化物钙钛矿 |

📘 无铅替代的化学难点：Sn²⁺/Ge²⁺ 易氧化为 +4 价（$\mathrm{Sn^{2+}\to Sn^{4+}}$ 产生 p 型自掺杂）；Bi³⁺/Sb³⁺ 为三价，需双钙钛矿 $\mathrm{A_2B^+B^{3+}X_6}$ 或低维结构保持电中性，往往带来间接带隙或强局域化。

---

## 6. 高通量实验与数据 · High-throughput experimentation

- 组分梯度薄膜的高通量探索与降解机理 [Moradi, *Commun. Mater.* 2022](https://doi.org/10.1038/s43246-022-00235-5)
- 降维钙钛矿发光与结构的高通量评估 [Anwar, *ACS Cent. Sci.* 2022](https://doi.org/10.1021/acscentsci.2c00041)
- 喷墨打印外延钙钛矿 [Sytnyk, *Adv. Funct. Mater.* 2020](https://doi.org/10.1002/adfm.202004612)

这些工作与 [04 机器学习](04-machine-learning-materials.md) 方向衔接：大规模、标准化的实验数据是训练材料模型的前提。

---

## 7. 小结 · Takeaways

1. **"生长条件 = 化学势 = 缺陷谱"**：Buin 2014 的富碘/贫碘分析是钙钛矿缺陷化学的经典范式。
2. **维度是旋钮**：间隔阳离子同时调节稳定性（范德华）、带隙（量子限域）和能量流向（漏斗）。
3. **相稳定是全无机钙钛矿的核心矛盾**，Voznyy 独立后用 DFT + 双掺杂给出可行方案。
