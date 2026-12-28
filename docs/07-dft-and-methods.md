# 07 · 计算方法：密度泛函理论及其在 Voznyy 工作中的用法
# Methods: Density Functional Theory and how it is used in this body of work

> 📘 本章是教科书级背景，用于读懂前面各章的计算部分。据 CV，Voznyy 2019–2024 年在多伦多大学讲授研究生课程 **CHM 1453 Density Functional Theory**（[CV](https://ukrdiaspora.nauka.gov.ua/media/user_uploaded/documents/Voznyy_CV_2025.pdf)）。各论文使用的具体软件、泛函、参数请以原文方法部分为准。

---

## 1. 从多体问题到 Kohn–Sham 方程

**Born–Oppenheimer 近似**下，电子哈密顿量

$$\hat H = -\frac12\sum_i\nabla_i^2 + \sum_i v_{\text{ext}}(\mathbf r_i) + \sum_{i<j}\frac{1}{|\mathbf r_i - \mathbf r_j|}\quad(\text{原子单位})$$

**Hohenberg–Kohn 定理**：(1) 基态密度 $n(\mathbf r)$ 唯一决定 $v_{\text{ext}}$（差一常数），从而决定一切基态性质；(2) 存在能量泛函 $E[n]$，在真实基态密度处取最小。

**Kohn–Sham** 引入无相互作用参考体系，把难处理的部分全部塞进交换关联能 $E_{xc}$：

$$E[n] = T_s[n] + \int v_{\text{ext}}n\,d\mathbf r + \frac12\iint\frac{n(\mathbf r)n(\mathbf r')}{|\mathbf r-\mathbf r'|}d\mathbf r\,d\mathbf r' + E_{xc}[n]$$

变分得到 KS 方程（自洽求解）：

$$\left[-\frac12\nabla^2 + v_{\text{ext}}(\mathbf r) + v_H(\mathbf r) + v_{xc}(\mathbf r)\right]\psi_i = \varepsilon_i\psi_i,\qquad n(\mathbf r) = \sum_i^{\text{occ}}|\psi_i(\mathbf r)|^2,\qquad v_{xc} = \frac{\delta E_{xc}}{\delta n}$$

## 2. 交换关联泛函的"雅各布天梯"

| 阶 | 形式 | 例子 | 本库相关用途 |
|---|---|---|---|
| LDA | $E_{xc}[n]$ | PW92 | 早期体相计算 |
| GGA | $E_{xc}[n,\nabla n]$ | **PBE** | 大多数材料数据库（Materials Project）与 ML 训练数据的默认 |
| meta-GGA | + 动能密度 $\tau$ | SCAN, r²SCAN | 更好的形成能 |
| 杂化 | 混入精确交换 $E_x^{\text{HF}}$ | PBE0, **HSE06**, B3LYP | 带隙、缺陷能级 |
| 范围分离杂化 + 非局域关联 | | **ωB97M-V** | 分子总能（见 Gameel & Voznyy 的 QM9 ωB97M-V 数据集） |

**带隙问题**：KS 本征值差 $\varepsilon_{\text{LUMO}}-\varepsilon_{\text{HOMO}}$ 系统性低估基本带隙，原因是近似泛函缺少导数不连续 $\Delta_{xc}$：$E_g = \varepsilon_{N+1}^{KS} - \varepsilon_N^{KS} + \Delta_{xc}$。PBE 对半导体通常低估 30–50%。这对 [04 §6](04-machine-learning-materials.md) 讨论的"带隙 ML 误差地板"也有影响：训练标签本身就带有泛函误差。

**自旋–轨道耦合（SOC）**：$\hat H_{\text{SOC}} = \xi(r)\,\hat{\mathbf L}\cdot\hat{\mathbf S}$。对含 Pb、Bi、I 的钙钛矿，SOC 会把导带底降低约 1 eV（PBE 不含 SOC 时"凑巧"得到接近实验的带隙，是误差抵消）；Voznyy 在 CdSe 魔数团簇中分辨出约 0.2 eV 的 SOC 劈裂（[01 §3.6](01-colloidal-quantum-dots.md)）。

**DFT+U**（Dudarev）：$E_{\text{DFT+U}} = E_{\text{DFT}} + \frac{U-J}{2}\sum_\sigma\mathrm{Tr}\big[\rho^\sigma - \rho^\sigma\rho^\sigma\big]$，修正过渡金属 d 电子的自相互作用误差（正极电压、氧化物催化剂）。

**色散修正**：$E_{\text{disp}} = -\sum_{i<j}\sum_{n=6,8}s_n\frac{C_n^{ij}}{r_{ij}^n}f_{\text{damp}}(r_{ij})$（DFT-D3）。准二维钙钛矿中有机间隔层的范德华稳定化必须靠它（[02 §3.2](02-halide-perovskites.md)）。

## 3. 数值实现

- **平面波基组**：$\psi_{n\mathbf k}(\mathbf r) = \sum_{\mathbf G}c_{n,\mathbf k+\mathbf G}e^{i(\mathbf k+\mathbf G)\cdot\mathbf r}$，截断 $\frac12|\mathbf k+\mathbf G|^2 < E_{\text{cut}}$；
- **赝势 / PAW**：用光滑赝波函数替代核附近剧烈振荡的部分；
- **布里渊区采样**：Monkhorst–Pack $k$ 网格；QD/团簇等零维体系只需 Γ 点，但需足够真空层；
- **高斯基组**（分子）：如 def2-SVPD；混合高斯/平面波方法适合含上千原子的纳米晶。

## 4. 缺陷计算 <a id="defect"></a>

形成能：

$$E_f[X^q]\,(E_F) = E_{\text{tot}}[X^q] - E_{\text{tot}}[\text{bulk}] - \sum_i n_i\mu_i + q\,(E_F + E_{\text{VBM}} + \Delta V_{\text{align}}) + E_{\text{corr}}$$

- $n_i$：加入（+）或移除（−）的原子数；$\mu_i$：受生长条件约束的化学势（见 [02 §1.3](02-halide-perovskites.md)）；
- $\Delta V_{\text{align}}$：势对齐；$E_{\text{corr}}$：有限尺寸带电缺陷的静电修正（Makov–Payne、Freysoldt–Neugebauer–Van de Walle）。Makov–Payne 一阶项 $E_{\text{corr}}\approx\frac{q^2\alpha_M}{2\varepsilon L}$。

**热力学跃迁能级**：

$$\varepsilon(q/q') = \frac{E_f[X^q]\,(E_F=0) - E_f[X^{q'}]\,(E_F=0)}{q'-q}$$

落在带隙中部（距带边 ≫ $k_BT$）为深能级（复合中心），靠近带边为浅能级。Shockley–Read–Hall 复合速率：

$$R_{\text{SRH}} = \frac{np - n_i^2}{\tau_p(n+n_1) + \tau_n(p+p_1)},\qquad n_1 = n_i e^{(E_t-E_i)/k_BT}$$

深能级（$E_t\approx E_i$）使 $n_1,p_1$ 小、$R$ 最大——这就是"深陷阱有害、浅陷阱无害"的定量依据。

## 5. 动力学与反应路径

- **NEB（微动弹性带）**：沿反应坐标放置图像 $\{\mathbf R_k\}$，力 $\mathbf F_k = -\nabla E(\mathbf R_k)|_\perp + k_{\text{spr}}(|\mathbf R_{k+1}-\mathbf R_k| - |\mathbf R_k-\mathbf R_{k-1}|)\hat\tau_k$，收敛后得最小能量路径与势垒；
- **过渡态理论**：$k = \nu\exp(-E_a/k_BT)$（谐波 TST 中 $\nu=\prod_i^{3N}\nu_i^{\text{IS}}/\prod_i^{3N-1}\nu_i^{\text{TS}}$）；
- **从头算分子动力学（AIMD）**：Born–Oppenheimer MD，用于离子迁移、物理吸附→化学吸附转变（[06 §2](06-early-work.md)）等；代价高，是 MLFF 的替代目标（[04 §5](04-machine-learning-materials.md)）。

## 6. 电荷分析与光谱

- **Bader 电荷**：按电子密度零通量面划分原子区域 $\nabla n\cdot\hat{\mathbf n}=0$；
- **Mulliken / Löwdin / Hirshfeld / DDEC**：不同划分方案给出不同数值——这正是 [04 §5.4](04-machine-learning-materials.md) 中"电荷划分方案要与外势形式匹配"的原因；
- **光吸收**（独立粒子近似，Fermi 黄金规则）：$\varepsilon_2(\omega)\propto\frac{1}{\omega^2}\sum_{c,v,\mathbf k}|\langle c\mathbf k|\hat{\mathbf e}\cdot\mathbf p|v\mathbf k\rangle|^2\delta(E_c-E_v-\hbar\omega)$；激子效应需 BSE 或 TDDFT；
- **ΔSCF**：分别计算激发态与基态总能之差（如 T₁–S₀ 磷光能量，[04 §8.1](04-machine-learning-materials.md)）。

## 7. 半经验与机器学习层级

| 层级 | 代价标度 | 例子 | 本库用途 |
|---|---|---|---|
| 经验赝势 / 紧束缚 | $O(N^3)$，小前因子 | EPM、TB | III-N 合金、石墨烯 QD（[06](06-early-work.md)） |
| 半经验 DFTB / xTB | $O(N^3)$，很小前因子 | **GFN1-xTB** | 轨道电荷辅助任务、Δ-学习基线（[04 §5.3, §7](04-machine-learning-materials.md)） |
| KS-DFT | $O(N^3)$ | PBE、HSE | 主力 |
| MLIP | $O(N)$ | SchNet、GemNet、等变网络 | 大体系 MD、高通量筛选 |

## 8. 合作项目里的计算 · Computation in collaborations

Voznyy 也参与了能源材料以外的合作。下面 4 篇的摘要都没有写明各作者的分工；下面只照摘要复述，提到计算的地方加粗（均为 Voznyy 合著）：

- **¹⁹F NMR 标签** [Frere et al., *JACS* 2024](https://doi.org/10.1021/jacs.3c09730) ✅：把氟或三氟甲基报告基团嵌入吡啶酮，借助吡啶酮的极化性和快速互变异构，放大 ¹⁹F 化学位移对局部环境的敏感度。在甲醇/水比例从纯甲醇到纯水的混合溶剂中测遍所有单氟和三氟甲基取代的 2-吡啶酮，4-氟-2-吡啶酮和 6-(三氟甲基)-2-吡啶酮（6-TFP）最敏感，超过常规 CF₃ 报告基团；用巯基反应性的 6-TFP 衍生物标记刺激性 G 蛋白 α 亚基（Gsα）和人血清白蛋白（HSA），比常规标签更好地分辨出多个功能状态。
- **酶的构象态** [Suleiman et al., *RSC Chem. Biol.* 2024](https://doi.org/10.1039/d4cb00176a) ✅：用前驱体 5-氟邻氨基苯甲酸-(苯基-¹³C₆)，把 ¹³C 富集的 5-氟色氨酸生物合成进同二聚体酶氟乙酸脱卤酶（FAcD，一种水解氟乙酸 C–F 键的嗜热 α/β 水解酶）；二维 ¹⁹F–¹³C TROSY 谱完全分辨了 apo 酶和底物类似物溴乙酸饱和状态下的全部 9 个色氨酸残基，apo 样品中还有许多次要共振峰。每个色氨酸在变构通讯中的作用用**计算的刚性传递变构分析**来验证。
- **聚血清素纳米颗粒** [Jeon et al., *Nanomaterials* 2022](https://doi.org/10.3390/nano12122027) ✅：血清素聚合时所用缓冲液的组分会并入聚合物骨架，**DFT 计算**也支持这一点；不同缓冲液合成的纳米颗粒弹性没有显著差别，但薄膜表面的官能团受溶剂分子影响而不同。
- **云母上的无应力 VO₂ 薄膜** [Ekström et al., *Mater. Des.* 2023](https://doi.org/10.1016/j.matdes.2023.111864) ✅：在云母上实现了非层状材料 VO₂ 的范德华外延。薄膜呈面外 010 织构，继承衬底晶畴的三种面内取向；晶格参数不随厚度变化，说明膜与衬底结合弱、界面应力完全弛豫；面内晶畴尺寸随厚度出现极小值。**从头计算**提示，VO₂ 的成核与范德华外延涉及云母表面钾原子周围微妙的极化效应，钾原子也直接参与其中；薄膜的电导-温度回滞窄，且对晶畴尺寸敏感。
