# 第 4 章 时变电磁场

> 本章以电磁感应与电荷守恒为起点，依次建立麦克斯韦方程、边界、动态位与功率守恒。平面波和趋肤效应用于说明从准静态近似到传播问题的过渡。[课件《时变电磁场》 · PDF 第 2–37 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=2) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 160–191 页（第 4 章，印刷页 150–181）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=160)

## 4.1 感生与动生电动势

在固定回路 $C$ 中，先按所选曲面法向确定回路正向，再对磁通求时间导数，得 $\mathcal E=\oint_C\mathbf E\cdot\mathrm d\boldsymbol\ell=-\int_S\partial_t\mathbf B\cdot\mathrm d\mathbf S$。负号表示感应效应抵抗造成磁通变化的趋势。移动细线回路各元速度为 $\mathbf v$ 时，单位电荷另受 $\mathbf v\times\mathbf B$，故

$$
\mathcal E
=\oint_{C(t)}(\mathbf E+\mathbf v\times\mathbf B)\cdot\mathrm d\boldsymbol\ell
=-\frac{\mathrm d}{\mathrm dt}\iint_{S(t)}\mathbf B\cdot\mathrm d\mathbf S .
$$

左侧可分感生项与动生项。右侧使用移动积分面的全导数；计算时可任选一个等价式。对固定线圈 $N$ 匝用磁链 $\Psi=N\Phi$。[课件《时变电磁场》 · PDF 第 3–5 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=3)

<figure>

![回路正向与变化的穿链磁通](/images/electromagnetics/faraday-flux.png)

<figcaption>回路正向与变化的穿链磁通。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=3">课件《时变电磁场》 · PDF 第 3 页（图 4.1.1）</a>。</figcaption>
</figure>

<figure>

![旋转线圈切割磁感线的动生电动势模型](/images/electromagnetics/motional-emf.png)

<figcaption>旋转线圈切割磁感线的动生电动势模型。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=4">课件《时变电磁场》 · PDF 第 4 页（图 4.1.2）</a>。</figcaption>
</figure>

## 4.2 位移电流与麦克斯韦方程组

跨越同一充电导线环路的曲面，有的穿导线，有的穿电容间隙。只积分传导电流会得出两个数值。对 $\nabla\cdot\mathbf D=\rho_{\mathrm f}$ 取时间导数并与 $\nabla\cdot\mathbf J=-\partial_t\rho_{\mathrm f}$ 相加，得 $\nabla\cdot(\mathbf J+\partial_t\mathbf D)=0$。因此同边界曲面有相等的全电流通量。<span class="hl-term">位移电流密度</span>是 $\partial_t\mathbf D$，在绝缘介质里也可存在。[课件《时变电磁场》 · PDF 第 6–8 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=6)

<figure>

![同一安培环路跨越导线或电容间隙的两个曲面](/images/electromagnetics/ampere-surfaces.png)

<figcaption>同一安培环路跨越导线或电容间隙的两个曲面。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=6">课件《时变电磁场》 · PDF 第 6 页（图 4.1.4）</a>。</figcaption>
</figure>

<figure>

![平板电容器中的位移电流与环向磁场](/images/electromagnetics/displacement-capacitor.png)

<figcaption>平板电容器中的位移电流与环向磁场。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=7">课件《时变电磁场》 · PDF 第 7 页（图 4.1.5）</a>。</figcaption>
</figure>

积分式使用固定曲面、区域和右手方向。由散度及斯托克斯定理得到微分式。取正弦峰值相量约定 $\mathbf E(t)=\operatorname{Re}(\tilde{\mathbf E}e^{j\omega t})$，每个 $\partial_t$ 替换为 $j\omega$，本构另由媒质给定。[课件《时变电磁场》 · PDF 第 8–9 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=8) · [课件《时变电磁场》 · PDF 第 19–21 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=19)

| 方程 | 固定曲面上的积分式 | 微分式 | 峰值相量式 |
| --- | --- | --- | --- |
| 全电流定律 | $\oint_{\partial S}\mathbf H\cdot\mathrm d\boldsymbol\ell=\iint_S(\mathbf J+\partial_t\mathbf D)\cdot\mathrm d\mathbf S$ | $\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D$ | $\nabla\times\tilde{\mathbf H}=\tilde{\mathbf J}+j\omega\tilde{\mathbf D}$ |
| 法拉第定律 | $\oint_{\partial S}\mathbf E\cdot\mathrm d\boldsymbol\ell=-\iint_S\partial_t\mathbf B\cdot\mathrm d\mathbf S$ | $\nabla\times\mathbf E=-\partial_t\mathbf B$ | $\nabla\times\tilde{\mathbf E}=-j\omega\tilde{\mathbf B}$ |
| 磁通连续 | $\iint_{\partial V}\mathbf B\cdot\mathrm d\mathbf S=0$ | $\nabla\cdot\mathbf B=0$ | $\nabla\cdot\tilde{\mathbf B}=0$ |
| 电荷高斯定律 | $\iint_{\partial V}\mathbf D\cdot\mathrm d\mathbf S=\iiint_V\rho_{\mathrm f}\,\mathrm dV$ | $\nabla\cdot\mathbf D=\rho_{\mathrm f}$ | $\nabla\cdot\tilde{\mathbf D}=\tilde\rho_{\mathrm f}$ |

两条旋度式描述磁场环流由电流和变化电位移产生、电场环流由变化磁通产生。散度式约束磁通无净闭面源以及自由电荷对应的电通量。各向同性即时线性媒质取 $\mathbf B=\mu\mathbf H$、$\mathbf D=\varepsilon\mathbf E$；若传导与外加源并存，$\mathbf J=\gamma\mathbf E+\mathbf J_{\mathrm i}$。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 166–174 页（第 4 章第 3–5 节，印刷页 156–164）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=166)

## 4.3 时变界面与理想导体

对静止界面取 $\mathbf n$ 由 1 到 2，在场量有有限一侧极限、源仅含通常面电荷/面电流时，扁柱与狭长环路收缩给

$$
\begin{aligned}
\mathbf n\cdot(\mathbf D_2-\mathbf D_1)&=\sigma_{\mathrm f},&
\mathbf n\cdot(\mathbf B_2-\mathbf B_1)&=0,\\
\mathbf n\times(\mathbf E_2-\mathbf E_1)&=\mathbf0,&
\mathbf n\times(\mathbf H_2-\mathbf H_1)&=\mathbf K_{\mathrm f}.
\end{aligned}
$$

理想电导体内 $\mathbf E=0$，所以 $\partial_t\mathbf B=0$。<span class="hl-warn">外侧 $B_n=0$ 还要求内部初始磁通为零</span>，或仅考虑非零频率的稳态相量。取法向由理想导体指向外部，在内部场为零的模型中，外侧 $E_t=0$、$B_n=0$、$D_n=\sigma_{\mathrm f}$、$\mathbf n\times\mathbf H=\mathbf K_{\mathrm f}$。[课件《时变电磁场》 · PDF 第 9 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=9) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 171–172 页（第 4 章第 4 节，印刷页 161–162）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=171)

<figure>

![理想导体与介质交界面上的场量](/images/electromagnetics/pec-boundary.png)

<figcaption>理想导体与介质交界面上的场量。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=9">课件《时变电磁场》 · PDF 第 9 页（图 4.2.1）</a>。</figcaption>
</figure>

## 4.4 坡印亭定理与复能流

对 $\mathbf S=\mathbf E\times\mathbf H$ 取散度，并代入两个旋度方程。对即时、线性、无色散且参数不随时间变化的介质，$\mathbf E\cdot\partial_t\mathbf D=\partial_t w_e$、$\mathbf H\cdot\partial_t\mathbf B=\partial_t w_m$，其中 $w_e=\mathbf E\cdot\mathbf D/2$，$w_m=\mathbf H\cdot\mathbf B/2$。因此

<div class="hl-key hl-formula">

$$
\nabla\cdot\mathbf S=-\mathbf E\cdot\mathbf J-\partial_t(w_e+w_m).
$$

</div>

对体积积分得到净外流功率。源外的 $\mathbf E\cdot\mathbf J=\gamma E^2$ 为耗散；若有外加电流，$-\int\mathbf E\cdot\mathbf J_{\mathrm i}\,\mathrm dV$ 是其向场提供的功率。理想同轴线中，$\mathbf E$ 径向、$\mathbf H$ 周向，$\mathbf S$ 沿轴。由 $E_s=U/[s\ln(b/a)]$ 与 $H_\phi=I/(2\pi s)$ 得 $\int_a^b S_z\,2\pi s\,\mathrm ds=UI$。直流有损圆导线表面，轴向电场和周向磁场给径向内流 $\mathbf S$。[课件《时变电磁场》 · PDF 第 15–18 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=15)

<figure>

![同轴电缆中电场、磁场与轴向功率流](/images/electromagnetics/poynting-coax.png)

<figcaption>同轴电缆中电场、磁场与轴向功率流。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=17">课件《时变电磁场》 · PDF 第 17 页（图 4.4.1）</a>。</figcaption>
</figure>

<figure>

![有损导线附近的功率流与欧姆损耗](/images/electromagnetics/poynting-wire.png)

<figcaption>有损导线附近的功率流与欧姆损耗。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=18">课件《时变电磁场》 · PDF 第 18 页（图 4.4.3）</a>。</figcaption>
</figure>

采用峰值相量，复能流为 $\tilde{\mathbf S}=\frac12\tilde{\mathbf E}\times\tilde{\mathbf H}^*$。对实数 $\varepsilon,\mu$，令 $\overline w_e=\varepsilon|\tilde{\mathbf E}|^2/4$、$\overline w_m=\mu|\tilde{\mathbf H}|^2/4$，代入旋度方程及其共轭：
$\nabla\cdot\tilde{\mathbf S}=-\frac12\tilde{\mathbf E}\cdot\tilde{\mathbf J}^*-j2\omega(\overline w_m-\overline w_e)$。实部给平均功率，虚部联系电磁储能之差和源的无功交换，外法向按流出为正。若用 RMS 相量，复能流的 $1/2$ 省去，储能的分母变为 $2$。[课件《时变电磁场》 · PDF 第 19–23 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=19)

## 4.5 动态位、波动与电路近似

令 $\mathbf B=\nabla\times\mathbf A$，由法拉第式得 $\nabla\times(\mathbf E+\partial_t\mathbf A)=0$，因而局部 $\mathbf E=-\nabla\varphi-\partial_t\mathbf A$。在无界均匀、用显式总电流作源的介质中，选洛伦兹规范 $\nabla\cdot\mathbf A+\mu\varepsilon\partial_t\varphi=0$。代入高斯与全电流方程，交叉梯度项消去：

$$
(\nabla^2-\mu\varepsilon\partial_t^2)\varphi=-\rho_{\mathrm f}/\varepsilon,
\qquad
(\nabla^2-\mu\varepsilon\partial_t^2)\mathbf A=-\mu\mathbf J .
$$

在无反射、均匀无耗的无限域，势量采用迟滞源 $t-R/v$ 的积分，其中 $v=1/\sqrt{\mu\varepsilon}$。例如 $\varphi=(4\pi\varepsilon)^{-1}\int \rho_{\mathrm f}(\mathbf r',t-R/v)\,\mathrm dV'/R$，$\mathbf A$ 同理以 $\mu\mathbf J$ 替换 $\rho_{\mathrm f}/\varepsilon$。源时变项消失时回到泊松方程。[课件《时变电磁场》 · PDF 第 10–14 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=10)

无源、均匀无耗区有 $\nabla\cdot\mathbf E=0$，取法拉第式的旋度并代入全电流式即得 $\nabla^2\mathbf E=\mu\varepsilon\partial_t^2\mathbf E$。沿 $+z$ 的平面波采用 $e^{-jkz}$，$k=\omega\sqrt{\mu\varepsilon}$。用旋度式得 $\tilde{\mathbf H}=\mathbf e_z\times\tilde{\mathbf E}/\eta$，$\eta=\sqrt{\mu/\varepsilon}$，两场横向正交且同相。均匀良导体 $\gamma\gg\omega\varepsilon$ 时，将 $\mathbf J=\gamma\mathbf E$ 代入得到传播指数 $\sqrt{j\omega\mu(\gamma+j\omega\varepsilon)}\simeq(1+j)/\delta$，其中 $\delta=\sqrt{2/(\omega\mu\gamma)}$ 为幅值降至 $e^{-1}$ 的趋肤深度。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 192–198 页（第 5 章第 1–2 节，印刷页 182–188）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=192) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 208–211 页（第 5 章第 6 节，印刷页 198–201）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=208)

<figure>

![电偶极子在不同时刻的电场线](/images/electromagnetics/radiating-dipole.png)

<figcaption>电偶极子在不同时刻的电场线。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=27">课件《时变电磁场》 · PDF 第 27 页（图 4.6.3）</a>。</figcaption>
</figure>

当装置尺寸远小于工作波长、寄生储能与传播时延可忽略，可按主导机制采用电准静态或磁准静态近似。电准静态近似保留电荷和位移电流，磁准静态近似保留感生电场与导体电流并检验位移电流可忽略的条件。把场能、源功和损耗积分到端口，得到 $C,L,R$；传播延迟显著的长线按每单位长度的 $R',L',G',C'$ 使用分布参数模型。[课件《时变电磁场》 · PDF 第 22–24 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=22) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 185–188 页（第 4 章第 9 节，印刷页 175–178）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=185)

## 本章作业与解析

### 4-A 圆平板电容中的磁场

圆极板半径 $a$、板距 $d$，介质无传导。给定 $u(t)$，忽略边缘，求极板间 $s<a$ 处的 $H_\phi$，以及极板所包围的位移电流。来源 [课件《时变电磁场》 · PDF 第 7 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=7)。

<details>
<summary>展开推导</summary>

近似 $E=u/d$ 沿极板法向，$J_d=\varepsilon\dot u/d$。半径 $s$ 的同心环有 $2\pi s H_\phi=\pi s^2\varepsilon\dot u/d$，故 $H_\phi=\varepsilon s\dot u/(2d)$。以 $s=a$ 算总位移电流为 $\varepsilon\pi a^2\dot u/d=C\dot u$，与导线上给极板充电的电流相等。方向用所选电场正向和右手法则确定。

</details>

### 4-B 求解平面波的磁场与平均功率

无耗均匀介质中 $\mathbf E=E_0\cos(\omega t-kz)\mathbf e_x$，求 $\mathbf H$ 与平均能流；$E_0$ 为峰值。依据 [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 192–195 页（第 5 章第 1 节，印刷页 182–185）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=192) 设置。

<details>
<summary>展开推导</summary>

$\nabla\times\tilde{\mathbf E}=-jk\tilde E_x\mathbf e_y$。由法拉第式 $\tilde H_y=(k/\omega\mu)\tilde E_x=\tilde E_x/\eta$。瞬时能流为 $\mathbf e_z E_0^2\cos^2(\omega t-kz)/\eta$，周期平均为 $\mathbf e_z E_0^2/(2\eta)$；电、磁平均能量密度相等，复能流虚部为零。

</details>
