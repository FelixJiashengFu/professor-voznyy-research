# 数学推导 · Mathematical Derivations

> 📘 本文件是教科书级推导，服务于理解各深度解析中的公式。每节注明在哪些章节/论文中用到。
> These are textbook derivations supporting the formulas used throughout Lumen & Lattice.

目录：

1. [Brus 方程（量子限域）](#brus)
2. [尺寸分布 → 光谱展宽 → Voc 损失](#voc-disorder)
3. [Shockley–Queisser 极限](#sq)
4. [跳跃输运：Miller–Abrahams 与 Marcus](#hopping)
5. [Förster 共振能量转移](#fret)
6. [经典成核理论](#nucleation)
7. [Nernst、Butler–Volmer 与 Tafel](#bv)
8. [计算氢电极与 OER 最小过电位](#che)
9. [Debye 屏蔽长度](#debye)
10. [Nernst–Einstein 关系与 MSD](#ne)
11. [正极平均电压](#voltage)
12. [电负性均衡（QEq）](#qeq)
13. [GNN 的输入梯度与反演生成](#gnn)
14. [带隙的不可微性](#cusp)

---

## 1. Brus 方程 <a id="brus"></a>

*用于：[01 §2.1](../docs/01-colloidal-quantum-dots.md)*

**(a) 球形无限深势阱中的粒子。** 径向方程对 $l=0$ 令 $u(r)=rR(r)$：

$$-\frac{\hbar^2}{2m^*}u''(r) = Eu(r),\quad u(0)=u(R)=0\ \Rightarrow\ u = \sin(kr),\ kR = n\pi$$

$$E_{n} = \frac{\hbar^2 k^2}{2m^*} = \frac{\hbar^2 n^2\pi^2}{2m^*R^2}\qquad(n=1:\ E_{1s} = \hbar^2\pi^2/2m^*R^2)$$

**(b) 电子 + 空穴（强限域）。** 强限域下动能 $\propto R^{-2}$ 远大于库仑 $\propto R^{-1}$，可把库仑当一阶微扰：

$$E_g(R) = E_g^{\text{bulk}} + \frac{\hbar^2\pi^2}{2R^2}\Big(\frac1{m_e^*}+\frac1{m_h^*}\Big) - \Big\langle\frac{e^2}{4\pi\varepsilon_0\varepsilon_r|\mathbf r_e-\mathbf r_h|}\Big\rangle_{1s,1s}$$

对两个 1s 波函数 $\psi = \frac{1}{\sqrt{2\pi R}}\frac{\sin(\pi r/R)}{r}$ 求期望值得系数 1.786：

$$\Big\langle\frac{1}{|\mathbf r_e-\mathbf r_h|}\Big\rangle = \frac{1.786}{R}$$

再加上关联修正 $-0.248E^*_{\text{Ry}}$（$E^*_{\text{Ry}} = \mu e^4/[2(4\pi\varepsilon_0\varepsilon_r\hbar)^2]$），即得 Brus 方程。

**(c) 有效质量近似的局限。** 小 QD 中能带非抛物性（PbS 尤其显著）、介电失配、表面配体都会偏离 Brus 结果，所以实践中用经验 sizing curve（激子峰波长 ↔ 直径）。

---

## 2. 尺寸分布 → 光谱展宽 → Voc 损失 <a id="voc-disorder"></a>

*用于：[01 §3.5、§4.5](../docs/01-colloidal-quantum-dots.md)*

**(a) 展宽。** 令 $\Delta E(R) = A/R^2$（限域能），则

$$\frac{d\Delta E}{dR} = -\frac{2A}{R^3} = -\frac{2\Delta E}{R}\ \Rightarrow\ \sigma_E \approx \frac{2\Delta E}{R}\sigma_R$$

例：$\Delta E = 0.6$ eV（小 PbS），$\sigma_R/R = 5\%$ → $\sigma_E = 60$ meV。

**(b) 带隙高斯分布下的 Voc。** 辐射极限下 $V_{oc} = \frac{k_BT}{q}\ln\frac{J_{sc}}{J_0}$，而 $J_0 \propto \int a(E)\,\phi_{bb}(E)\,dE$，$\phi_{bb}\propto E^2 e^{-E/k_BT}$。若吸收边 $a(E)$ 是按高斯分布 $P(E_g) = \frac{1}{\sqrt{2\pi}\sigma}e^{-(E_g-\bar E_g)^2/2\sigma^2}$ 加权的阶跃函数之和，近似有

$$J_0 \propto \int P(E_g)\,e^{-E_g/k_BT}dE_g = e^{-\bar E_g/k_BT}\,e^{\sigma^2/2(k_BT)^2}$$

（高斯积分：$\int e^{-(x-\mu)^2/2\sigma^2 - x/\tau}dx\propto e^{-\mu/\tau + \sigma^2/2\tau^2}$）。代入得

$$\Delta V_{oc} = \frac{k_BT}{q}\cdot\frac{\sigma^2}{2(k_BT)^2} = \frac{\sigma^2}{2k_BT\,q}$$

即 Rau 等人的结果：$\sigma=50$ meV、300 K 时约 48 mV。

---

## 3. Shockley–Queisser 极限 <a id="sq"></a>

*用于：[01 §4.2](../docs/01-colloidal-quantum-dots.md)、[02](../docs/02-halide-perovskites.md)*

**细致平衡**：理想电池吸收所有 $E>E_g$ 光子，只有辐射复合。

$$J(V) = q\big[\Phi_{\text{sun}}(E_g) - \Phi_{bb}(E_g, T_c)\,e^{qV/k_BT_c}\big],\qquad \Phi(E_g) = \int_{E_g}^\infty \phi(E)\,dE$$

黑体光子通量（单位面积、半球）：$\phi_{bb}(E) = \frac{2\pi}{h^3c^2}\frac{E^2}{e^{E/k_BT}-1}$。

- $J_{sc} = q\Phi_{\text{sun}}(E_g)$；$J_0 = q\Phi_{bb}(E_g)$；$V_{oc} = \frac{k_BT}{q}\ln\frac{J_{sc}}{J_0}$；
- 最大功率点：$\frac{d(JV)}{dV}=0 \Rightarrow e^{qV_m/k_BT}\big(1+\frac{qV_m}{k_BT}\big) = \frac{J_{sc}}{J_0}+1$；
- AM1.5G 下最优 $E_g\approx1.34$ eV，效率约 33.7%。PbS CQD（~1.3 eV）和 MAPbI₃（~1.6 eV）都靠近最优区；红外 CQD（~1 eV）适合做串联底电池。

---

## 4. 跳跃输运 <a id="hopping"></a>

*用于：[01 §4.1](../docs/01-colloidal-quantum-dots.md)*

**(a) Miller–Abrahams。** 隧穿概率 $\propto|\psi(d)|^2\propto e^{-2\beta d}$，$\beta = \sqrt{2m^*\Phi_B}/\hbar$（$\Phi_B$：配体势垒高度）；向上跳需吸收声子，概率 $e^{-\Delta E/k_BT}$：

$$\nu_{ij} = \nu_0 e^{-2\beta d_{ij}}\times\begin{cases}e^{-\Delta E_{ij}/k_BT} & \Delta E_{ij}>0\\ 1 & \Delta E_{ij}\le0\end{cases}$$

数值感：$\Phi_B = 1$ eV、$m^*=m_e$ → $\beta\approx5.1\ \mathrm{nm^{-1}}$；配体从 1.8 nm（油酸）换成 0.5 nm（短硫醇），$e^{-2\beta d}$ 提高约 $e^{2\times5.1\times1.3}\approx 6\times10^5$ 倍。

**(b) Marcus。** 两个抛物线自由能面（重组能 $\lambda$）的交点给出活化能：

$$G_a(x) = \lambda x^2,\quad G_b(x) = \lambda(x-1)^2 + \Delta G\ \Rightarrow\ x^\ddagger = \frac{\lambda+\Delta G}{2\lambda},\quad \Delta G^\ddagger = \frac{(\lambda+\Delta G)^2}{4\lambda}$$

非绝热极限（Fermi 黄金规则 + 经典核）：

$$k = \frac{2\pi}{\hbar}|H_{ab}|^2\frac{1}{\sqrt{4\pi\lambda k_BT}}\exp\left[-\frac{(\Delta G+\lambda)^2}{4\lambda k_BT}\right]$$

**(c) 迁移率。** 无偏随机行走：$D = \frac{1}{2d}\sum_j\nu_{ij}r_{ij}^2$。简单立方格子（$d=3$，6 个近邻，每个方向速率 $\nu$，间距 $a$）：$D = \frac{6\nu a^2}{6} = \nu a^2$；若用总跳跃速率 $k=6\nu$ 表示则 $D = a^2k/6$（即 [01 §4.1](../docs/01-colloidal-quantum-dots.md) 的写法）。Einstein 关系 $\mu = qD/k_BT$；扩散长度 $L_D=\sqrt{D\tau}$。

---

## 5. Förster 共振能量转移 <a id="fret"></a>

*用于：[01 §3.5](../docs/01-colloidal-quantum-dots.md)、[02 §3.3](../docs/02-halide-perovskites.md)*

点偶极–偶极相互作用 $V = \frac{\kappa\,\mu_D\mu_A}{4\pi\varepsilon_0 n^2 r^3}$，代入 Fermi 黄金规则 $k = \frac{2\pi}{\hbar}|V|^2\rho$，用供体发射谱与受体吸收谱的重叠积分代替态密度 $\rho$，并用实验可测量（$\tau_D$、$\Phi_D$、消光系数 $\varepsilon_A$）替换跃迁偶极，得

$$k_{\text{FRET}} = \frac{1}{\tau_D}\Big(\frac{R_0}{r}\Big)^6,\quad R_0^6 = \frac{9\ln10\,\kappa^2\Phi_D}{128\pi^5n^4N_A}J,\quad J = \int F_D(\lambda)\varepsilon_A(\lambda)\lambda^4d\lambda$$

转移效率 $E = \frac{1}{1+(r/R_0)^6}$。QD 的 $R_0$ 通常 5–10 nm，与紧密堆积 QD 间距相当，所以**团聚体内转移几乎完全**。

---

## 6. 经典成核理论 <a id="nucleation"></a>

*用于：[01 §4.5](../docs/01-colloidal-quantum-dots.md)*

半径 $r$ 晶核的自由能：体积项（每单位体积 $\Delta g_v = k_BT\ln S/V_m$）与表面项（表面能 $\gamma$）竞争：

$$\Delta G(r) = -\frac43\pi r^3\Delta g_v + 4\pi r^2\gamma,\quad \frac{d\Delta G}{dr}=0\Rightarrow r^* = \frac{2\gamma}{\Delta g_v},\quad \Delta G^* = \frac{16\pi\gamma^3}{3\Delta g_v^2}$$

成核速率 $J = J_0\exp(-\Delta G^*/k_BT)\propto\exp\!\big[-\frac{16\pi\gamma^3V_m^2}{3k_B^3T^3(\ln S)^2}\big]$。

**尺寸聚焦**（扩散控制生长，Gibbs–Thomson 溶解度 $c_r = c_\infty e^{2\gamma V_m/rk_BT}$）：

$$\frac{dr}{dt}\propto\frac{1}{r}\Big(\frac{1}{r^*}-\frac{1}{r}\Big)\cdot\text{const}$$

当单体浓度高（$r^*$ 小）时，$dr/dt$ 对小颗粒更大 → 分布变窄；单体耗尽后 $r^*$ 增大 → Ostwald 熟化、分布变宽。抑制生长、拉长成核/聚焦阶段是提高单分散性的策略之一。

---

## 7. Nernst、Butler–Volmer 与 Tafel <a id="bv"></a>

*用于：[03](../docs/03-electrocatalysis.md)、[05](../docs/05-batteries-energy-storage.md)*

**Nernst**：$\Delta G = -nFE$，$\Delta G = \Delta G^0 + RT\ln Q \Rightarrow E = E^0 - \frac{RT}{nF}\ln Q$。每 pH 单位移动 59 mV（25 °C，质子耦合 1:1）。

**Butler–Volmer**（单步、单电子，传递系数 $\alpha$）：

$$j = j_0\left[\exp\Big(\frac{\alpha_aF\eta}{RT}\Big) - \exp\Big(-\frac{\alpha_cF\eta}{RT}\Big)\right]$$

大 $|\eta|$ 时一项可忽略：$\eta = \frac{RT}{\alpha F}\ln\frac{j}{j_0}$，即 **Tafel 方程** $\eta = b\log_{10}(j/j_0)$，$b = 2.303RT/\alpha F$（$\alpha=0.5$ 时约 118 mV/dec）。Tafel 斜率可辅助判断速控步。

---

## 8. 计算氢电极与 OER 最小过电位 <a id="che"></a>

*用于：[03 §1–2](../docs/03-electrocatalysis.md)*

在 $U=0$ V vs RHE：$\mu(\mathrm{H^+}) + \mu(e^-) = \frac12\mu(\mathrm{H_2})$。电位 $U$ 下电子化学势移动 $-eU$，因此每个"$\mathrm{H^+}+e^-$"转移步

$$\Delta G_i(U) = \Delta G_i(0) - eU$$

OER 四步 $\Delta G_1..\Delta G_4$ 之和固定为 $4\times1.23 = 4.92$ eV。所有步都"下坡"所需的最小电位 $U_L = \max_i\Delta G_i/e$，过电位 $\eta = U_L - 1.23$。

利用标度关系 $\Delta G_{\mathrm{OOH}} = \Delta G_{\mathrm{OH}} + 3.2$：步 2+3 之和 $=\Delta G_{\mathrm{OOH}}-\Delta G_{\mathrm{OH}} = 3.2$ eV。二者最均衡时各 1.6 eV，故

$$U_L \ge 1.6\ \text{V}\ \Rightarrow\ \eta_{\min}\approx 0.37\ \text{V}$$

---

## 9. Debye 屏蔽长度 <a id="debye"></a>

*用于：[03 §3.2](../docs/03-electrocatalysis.md)*

Poisson：$\nabla^2\phi = -\rho/\varepsilon$；Boltzmann：$c_i = c_i^\infty e^{-z_ie\phi/k_BT}$。小 $\phi$ 线性化（Debye–Hückel）：

$$\rho = \sum_iz_iec_i^\infty\Big(1 - \frac{z_ie\phi}{k_BT}\Big) = -\frac{e^2\phi}{k_BT}\sum_iz_i^2c_i^\infty\ \Rightarrow\ \nabla^2\phi = \frac{\phi}{\lambda_D^2},\quad \lambda_D = \sqrt{\frac{\varepsilon k_BT}{2N_Ae^2I}}$$

（$I = \frac12\sum z_i^2c_i$，mol/m³）。水中 25 °C：$\lambda_D\approx 0.304/\sqrt{I[\mathrm{M}]}$ nm。

---

## 10. Nernst–Einstein 与 MSD <a id="ne"></a>

*用于：[04 §5.2](../docs/04-machine-learning-materials.md)、[05 §3](../docs/05-batteries-energy-storage.md)*

Einstein：三维随机行走 $\langle\Delta r^2\rangle = 6Dt$。电场 $E$ 下漂移速度 $v=\mu E$；涨落-耗散给出 $\mu = qD/k_BT$。电导率 $\sigma = nq\mu$：

$$\sigma = \frac{nq^2D}{k_BT}$$

实际离子运动相关时引入 Haven 比 $H_R = D^*/D_\sigma$。温度依赖 $D = D_0e^{-E_a/k_BT}$ → $\ln(\sigma T)$ 对 $1/T$ 作图斜率 $-E_a/k_B$。

---

## 11. 正极平均电压 <a id="voltage"></a>

*用于：[04 §4](../docs/04-machine-learning-materials.md)、[05 §1.1](../docs/05-batteries-energy-storage.md)*

电池反应 $\mathrm{Li}_{x_1}\mathrm{M} + (x_2-x_1)\mathrm{Li}\to\mathrm{Li}_{x_2}\mathrm{M}$。开路电压 $V = -\frac{\mu_{\mathrm{Li}}^{\text{cathode}} - \mu_{\mathrm{Li}}^{\text{anode}}}{e}$。在 $x_1\to x_2$ 区间积分：

$$\bar V = \frac{1}{x_2-x_1}\int_{x_1}^{x_2}V\,dx = -\frac{\Delta G_r}{(x_2-x_1)F}\approx-\frac{E(\mathrm{Li}_{x_2}\mathrm{M}) - E(\mathrm{Li}_{x_1}\mathrm{M}) - (x_2-x_1)E(\mathrm{Li})}{(x_2-x_1)e}$$

最后一步用 0 K DFT 总能近似 $\Delta G_r$（$\Delta(PV)$ 与 $T\Delta S$ 对固相反应很小）。

---

## 12. 电负性均衡（QEq）<a id="qeq"></a>

*用于：[04 §5.4](../docs/04-machine-learning-materials.md)*

原子能量按电荷二阶展开：$E_i(q_i) = E_i^0 + \chi_iq_i + \frac12J_iq_i^2$（$\chi_i$ = 电负性，$J_i$ = 化学硬度的两倍）。加上原子间库仑 $J_{ij}q_iq_j$，在总电荷约束下用 Lagrange 乘子 $\lambda$：

$$\frac{\partial}{\partial q_i}\Big[E(\{q\}) - \lambda\Big(\sum_jq_j - Q\Big)\Big] = 0\ \Rightarrow\ \chi_i + J_iq_i + \sum_{j\ne i}J_{ij}q_j = \lambda$$

即平衡时所有原子"有效电负性"相等。这是一个线性方程组 $\mathbf J\mathbf q = \lambda\mathbf 1 - \boldsymbol\chi$。两原子情形见 [04 §5.4](../docs/04-machine-learning-materials.md)。

---

## 13. GNN 的输入梯度与反演生成 <a id="gnn"></a>

*用于：[04 §8](../docs/04-machine-learning-materials.md)*

训练：$\min_\theta\sum_n\mathcal L(f_\theta(G_n), y_n)$，对 $\theta$ 求梯度。反演：固定 $\theta$，对输入求梯度：

$$\mathcal L(G) = \big(f_\theta(G) - y^\star\big)^2,\qquad \nabla_{\mathbf X}\mathcal L = 2\big(f_\theta(G)-y^\star\big)\frac{\partial f_\theta}{\partial\mathbf X}$$

链式法则穿过每层消息传递：$\frac{\partial\mathbf h^{(t+1)}}{\partial\mathbf h^{(t)}}$ 依赖邻接矩阵 $\mathbf A$；若把 $\mathbf A$ 松弛为连续权重 $\tilde A_{ij}\in[0,1]$（如 $\tilde A = \text{sigmoid}(\mathbf W)$），也可对 $\mathbf W$ 求梯度。每步后需"取整/投影"回合法分子图（满足化合价 $\sum_jA_{ij}b_{ij}\le v_i$）。因为不训练生成器，**生成能力完全来自预测器学到的构效关系**——这也意味着预测器在分布外的误差会直接变成"幻觉分子"，因此需要 DFT 验证（论文用 1617 个新分子做了这一步）。

---

## 14. 带隙的不可微性 <a id="cusp"></a>

*用于：[04 §6](../docs/04-machine-learning-materials.md)*

设两条导带谷能量 $a(\mathbf x)$、$b(\mathbf x)$ 随组成/结构参数 $\mathbf x$ 光滑变化，$E_c(\mathbf x) = \min(a,b) = \frac{a+b}{2} - \frac{|a-b|}{2}$。$|a-b|$ 在 $a=b$ 处有尖点，方向导数左右不等：

$$\nabla E_c = \begin{cases}\nabla a & a<b\\ \nabla b & a>b\end{cases}$$

光滑激活函数网络（如 SiLU、softplus）只能用有限个参数逼近这种尖点，误差在交叉附近集中；当训练数据中不同结构类型（闪锌矿 vs 岩盐）的交叉位置不同，模型被迫在冲突的局部梯度间折中，表现为"加数据反而更差"的负学习。相比之下总能 $E = \sum_n^{\text{occ}}\varepsilon_n + E_{\text{dc}}$ 对占据带求和，交叉时两带只是交换标签，和不变，所以光滑。
