# 第 4 章 时变电磁场

> 本章以电磁感应与电荷守恒为起点，依次建立麦克斯韦方程、边界、动态位与功率守恒。平面波和趋肤效应用于说明从准静态近似到传播问题的过渡。[课件《时变电磁场》 · PDF 第 2–37 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=2) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 160–191 页（第 4 章，印刷页 150–181）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=160)

## 4.1 感生与动生电动势

单匝固定回路按右手定则选定磁通方向。各匝磁通相同时用总磁链 $\Psi=N\Phi$，单匝时 $\Psi=\Phi$。将时间导数移入固定曲面，再用斯托克斯定理得到局部关系。（课件《时变电磁场》PDF 第 3、5 页）

<div class="hl-key hl-formula">

**法拉第电磁感应定律**

$$
\mathcal E=-\frac{\mathrm d\Psi}{\mathrm dt},\quad\Psi=N\Phi
$$

**感生电动势（变压器电势）**

$$
\mathcal E=\oint_L\mathbf E\cdot\mathrm d\boldsymbol\ell=-\int_S\partial_t\mathbf B\cdot\mathrm d\mathbf S
$$

</div>

在固定回路 $C$ 中，先按所选曲面法向确定回路正向，再对磁通求时间导数，得 $\mathcal E=\oint_C\mathbf E\cdot\mathrm d\boldsymbol\ell=-\int_S\partial_t\mathbf B\cdot\mathrm d\mathbf S$。负号表示感应效应抵抗造成磁通变化的趋势。移动细线回路各元速度为 $\mathbf v$ 时，单位电荷另受 $\mathbf v\times\mathbf B$，故

<div class="hl-key hl-formula">

**动生电动势（发电机电势）**

$$
\mathcal E_m=\oint_{C(t)}(\mathbf v\times\mathbf B)\cdot\mathrm d\boldsymbol\ell
$$

**全感应电动势（动生与感生之和）**

$$
\begin{gathered}\mathcal E=\oint_{C(t)}(\mathbf v\times\mathbf B)\cdot\mathrm d\boldsymbol\ell\\-\int_{S(t)}\partial_t\mathbf B\cdot\mathrm d\mathbf S\end{gathered}
$$

</div>

两项之和等于穿过移动回路的磁通对时间的全导数取负；计算时可任选一个等价式。对固定线圈 $N$ 匝用磁链 $\Psi=N\Phi$。[课件《时变电磁场》 · PDF 第 3–5 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=3)

<figure>

![回路正向与变化的穿链磁通](/images/electromagnetics/faraday-flux.png)

<figcaption>回路正向与变化的穿链磁通。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=3">课件《时变电磁场》 · PDF 第 3 页（图 4.1.1）</a>。</figcaption>
</figure>

<figure>

![旋转线圈切割磁感线的动生电动势模型](/images/electromagnetics/motional-emf.png)

<figcaption>旋转线圈切割磁感线的动生电动势模型。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=4">课件《时变电磁场》 · PDF 第 4 页（图 4.1.2）</a>。</figcaption>
</figure>

## 4.2 位移电流与麦克斯韦方程组

感生电场的旋度由磁感应强度的时间变化率决定。（课件《时变电磁场》PDF 第 5 页）

<div class="hl-key hl-formula">

**感应电场的旋度方程**

$$
\nabla\times\mathbf E=-\partial_t\mathbf B
$$

</div>

<div class="hl-key hl-formula">

**位移电流密度**

$$
\mathbf J_d=\partial_t\mathbf D
$$

**全电流定律（积分形式）**

$$
\oint_L\mathbf H\cdot\mathrm d\boldsymbol\ell=\int_S(\mathbf J+\mathbf J_d)\cdot\mathrm d\mathbf S
$$

**全电流定律（微分形式）**

$$
\nabla\times\mathbf H=\mathbf J+\mathbf J_d
$$

</div>

跨越同一充电导线环路的曲面，有的穿导线，有的穿电容间隙。只积分传导电流会得出两个数值。对 $\nabla\cdot\mathbf D=\rho_{\mathrm f}$ 取时间导数并与 $\nabla\cdot\mathbf J=-\partial_t\rho_{\mathrm f}$ 相加，得 $\nabla\cdot(\mathbf J+\partial_t\mathbf D)=0$。因此同边界曲面有相等的全电流通量。<span class="hl-term">位移电流密度</span>是 $\partial_t\mathbf D$，在绝缘介质里也可存在。[课件《时变电磁场》 · PDF 第 6–8 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=6)

<figure>

![同一安培环路跨越导线或电容间隙的两个曲面](/images/electromagnetics/ampere-surfaces.png)

<figcaption>同一安培环路跨越导线或电容间隙的两个曲面。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=6">课件《时变电磁场》 · PDF 第 6 页（图 4.1.4）</a>。</figcaption>
</figure>

<figure>

![平板电容器中的位移电流与环向磁场](/images/electromagnetics/displacement-capacitor.png)

<figcaption>平板电容器中的位移电流与环向磁场。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=7">课件《时变电磁场》 · PDF 第 7 页（图 4.1.5）</a>。</figcaption>
</figure>

积分式使用固定曲面、区域和右手方向。由散度及斯托克斯定理得到微分式。取正弦有效值相量约定 $\mathbf E(t)=\sqrt2\operatorname{Re}(\dot{\mathbf E}e^{j\omega t})$，每个 $\partial_t$ 替换为 $j\omega$，本构另由媒质给定。[课件《时变电磁场》 · PDF 第 8–9 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=8) · [课件《时变电磁场》 · PDF 第 19–21 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=19)

| 方程 | 固定曲面上的积分式 | 微分式 | 有效值相量式 |
| --- | --- | --- | --- |
| 全电流定律 | $\oint_{\partial S}\mathbf H\cdot\mathrm d\boldsymbol\ell=\iint_S(\mathbf J+\partial_t\mathbf D)\cdot\mathrm d\mathbf S$ | $\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D$ | $\nabla\times\dot{\mathbf H}=\dot{\mathbf J}+j\omega\dot{\mathbf D}$ |
| 法拉第定律 | $\oint_{\partial S}\mathbf E\cdot\mathrm d\boldsymbol\ell=-\iint_S\partial_t\mathbf B\cdot\mathrm d\mathbf S$ | $\nabla\times\mathbf E=-\partial_t\mathbf B$ | $\nabla\times\dot{\mathbf E}=-j\omega\dot{\mathbf B}$ |
| 磁通连续 | $\iint_{\partial V}\mathbf B\cdot\mathrm d\mathbf S=0$ | $\nabla\cdot\mathbf B=0$ | $\nabla\cdot\dot{\mathbf B}=0$ |
| 电荷高斯定律 | $\iint_{\partial V}\mathbf D\cdot\mathrm d\mathbf S=\iiint_V\rho_{\mathrm f}\,\mathrm dV$ | $\nabla\cdot\mathbf D=\rho_{\mathrm f}$ | $\nabla\cdot\dot{\mathbf D}=\dot\rho_{\mathrm f}$ |

两条旋度式描述磁场环流由电流和变化电位移产生、电场环流由变化磁通产生。散度式约束磁通无净闭面源以及自由电荷对应的电通量。各向同性即时线性媒质取 $\mathbf B=\mu\mathbf H$、$\mathbf D=\varepsilon\mathbf E$；若传导与外加源并存，$\mathbf J=\gamma\mathbf E+\mathbf J_{\mathrm i}$。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 166–174 页（第 4 章第 3–5 节，印刷页 156–164）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=166)

## 4.3 时变界面与理想导体

对于两种线性各向同性介质，无自由面电荷和面电流时，分别以磁场、电场与法线的夹角为 $\alpha,\beta$。由切向场与法向通量连续可得折射定律。理想导体取内场为零、法向朝外，沿面电流对应的磁场切向分量记为 $H_t$。无耗介质中的平面波在理想导体表面发生全反射，平均法向功率为零。（课件《时变电磁场》PDF 第 9 页）

<div class="hl-key hl-formula">

**磁场折射定律**

$$
\frac{\tan\alpha_1}{\tan\alpha_2}=\frac{\mu_1}{\mu_2}
$$

**电场折射定律**

$$
\frac{\tan\beta_1}{\tan\beta_2}=\frac{\varepsilon_1}{\varepsilon_2}
$$

**理想导体表面边界条件**

$$
E_t=0,\quad D_n=\sigma_{\rm f},\quad H_t=K,\quad B_n=0
$$

</div>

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

按课件记局外场为 $\mathbf E_e$。导电区内由 $\mathbf J=\gamma(\mathbf E+\mathbf E_e)$ 得到场对电荷的功率密度。记 $P_e$ 为局外场供给功率，$P_J$ 为焦耳损耗，积分仅计导电部分。取闭面向外为正。恒定时储能变化率为零，静止电荷与静止永磁体之间无净功率传输。有效值相量用上点表示，峰值相量用波浪号表示，峰值为有效值的 $\sqrt2$ 倍。（课件《时变电磁场》PDF 第 16、19–20 页）

<div class="hl-key hl-formula">

**坡印亭矢量**

$$
\mathbf S=\mathbf E\times\mathbf H
$$

**局外场供给功率**

$$
P_e=\int_V\mathbf E_e\cdot\mathbf J\,\mathrm dV
$$

**焦耳损耗功率**

$$
P_J=\int_V\frac{J^2}{\gamma}\,\mathrm dV
$$

**坡印亭定理（含局外场的积分形式）**

$$
\oint_S\mathbf S\cdot\mathrm d\mathbf S=P_e-P_J-\frac{\mathrm d(W_e+W_m)}{\mathrm dt}
$$

**恒定场坡印亭定理**

$$
\oint_S\mathbf S\cdot\mathrm d\mathbf S=\int_V\mathbf E_e\cdot\mathbf J\,\mathrm dV-\int_V\frac{J^2}{\gamma}\,\mathrm dV
$$

**复坡印亭矢量（有效值与峰值）**

$$
\tilde{\mathbf S}=\dot{\mathbf E}\times\dot{\mathbf H}^*=\tfrac12\tilde{\mathbf E}\times\tilde{\mathbf H}^*
$$

**平均功率流密度**

$$
\mathbf S_{\rm av}=\operatorname{Re}(\dot{\mathbf E}\times\dot{\mathbf H}^*)
$$

</div>

对 $\mathbf S=\mathbf E\times\mathbf H$ 取散度，并代入两个旋度方程。对即时、线性、无色散且参数不随时间变化的介质，$\mathbf E\cdot\partial_t\mathbf D=\partial_t w_e$、$\mathbf H\cdot\partial_t\mathbf B=\partial_t w_m$，其中 $w_e=\mathbf E\cdot\mathbf D/2$，$w_m=\mathbf H\cdot\mathbf B/2$。因此

<div class="hl-key hl-formula">

**坡印亭定理（微分形式）**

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

对实数线性无色散参数，周期平均电能密度为 $\overline w_e=\varepsilon\lvert\dot{\mathbf E}\rvert^2/2$，磁能密度为 $\overline w_m=\mu\lvert\dot{\mathbf H}\rvert^2/2$。对磁场旋度方程取共轭，代入叉积散度公式，得 $\nabla\cdot\tilde{\mathbf S}=-\dot{\mathbf E}\cdot\dot{\mathbf J}^*-2j\omega(\overline w_m-\overline w_e)$。实部表示平均功率密度的净流出，虚部反映无功交换。[课件《时变电磁场》 · PDF 第 19–23 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=19)

### 复数坡印亭定理与端口阻抗

采用有效值相量与外法向，取实数、无色散的材料参数。对 $\dot{\mathbf E}\times\dot{\mathbf H}^*$ 取散度，代入两条旋度方程，利用 $\dot{\mathbf E}=\dot{\mathbf J}/\gamma-\dot{\mathbf E}_e$，再将外流功率移到右边。下式源功率和损耗仅在导电区积分。（《时变电磁场》PDF 第 21 页）

<div class="hl-key hl-formula">

**复数坡印亭定理（积分形式）**

$$
\begin{gathered}\int_V\dot{\mathbf E}_e\cdot\dot{\mathbf J}^*\,\mathrm dV=\oint_S\tilde{\mathbf S}\cdot\mathrm d\mathbf S\\+\int_V\frac{J^2}{\gamma}\,\mathrm dV+j\omega\int_V(\mu H^2-\varepsilon E^2)\,\mathrm dV\end{gathered}
$$

**等效电阻（焦耳损耗）**

$$
R=\frac{1}{I^2}\int_V\frac{J^2}{\gamma}\,\mathrm dV
$$

**等效电抗（磁、电储能差）**

$$
X=\frac{\omega}{I^2}\int_V(\mu H^2-\varepsilon E^2)\,\mathrm dV
$$

</div>

这里 $J^2=\dot{\mathbf J}\cdot\dot{\mathbf J}^*$，其余平方同理。若表面净复能流为零，源功率等于 $I^2(R+jX)$，其中 $I$ 为端口电流有效值。辐射时还须计入向外的有功通量。

## 4.5 动态位、波动与电路近似

洛伦兹条件（洛伦兹规范）$\nabla\cdot\mathbf A=-\mu\varepsilon\partial_t\varphi$ 有三层意义。给定适当初始、边界及辐射条件后，散度与旋度共同确定磁矢位；标位与矢位的方程分别以电荷和电流为源；两源的相容性由电荷连续性保证。令 $\Box_v=\nabla^2-v^{-2}\partial_t^2$，其中 $v=1/\sqrt{\mu\varepsilon}$。所得非齐次波动方程称为达朗贝尔方程。静态极限下时间项消失，方程退化为泊松方程。无源区的球对称标位解由 $r\varphi$ 的一维波动方程得到，第一项为发散波，沿径向向外传播，第二项向内传播。对由中心向外入射的情形，第二项为反射波。无限域无回波时仅保留第一项。令 $R$ 为源点至场点距离，$t_r$ 为推迟时刻，固定点源的标位由体积分直接化简。以下相量取有效值，$\omega\ne0$。相量微分对应乘以 $j\omega$。标量正弦量由振幅、频率和初相位确定，向量还须给出方向。（课件《时变电磁场》PDF 第 10–14、19 页）

<div class="hl-key hl-formula">

**动态磁矢位定义**

$$
\mathbf B=\nabla\times\mathbf A
$$

**动态电位与场强关系**

$$
\mathbf E=-\partial_t\mathbf A-\nabla\varphi
$$

**洛伦兹规范**

$$
\nabla\cdot\mathbf A=-\mu\varepsilon\partial_t\varphi
$$

**磁矢位达朗贝尔方程**

$$
\Box_v\mathbf A=-\mu\mathbf J
$$

**电位达朗贝尔方程**

$$
\Box_v\varphi=-\rho/\varepsilon
$$

**静态磁矢位泊松方程**

$$
\nabla^2\mathbf A=-\mu\mathbf J
$$

**静电位泊松方程**

$$
\nabla^2\varphi=-\rho/\varepsilon
$$

**电位齐次波动方程**

$$
\Box_v\varphi=0
$$

**磁矢位齐次波动方程**

$$
\Box_v\mathbf A=\mathbf0
$$

**球对称行波通解**

$$
\varphi=\frac{f_1(t-r/v)}r+\frac{f_2(t+r/v)}r
$$

**推迟时间**

$$
 t_r=t-R/v
$$

**点电荷的推迟电位**

$$
\varphi_q=\frac{q(t_r)}{4\pi\varepsilon R}
$$

**标量推迟位**

$$
\varphi=\frac1{4\pi\varepsilon}\int_V\frac{\rho(\mathbf r',t_r)}R\,\mathrm dV'
$$

**矢量推迟位**

$$
\mathbf A=\frac\mu{4\pi}\int_V\frac{\mathbf J(\mathbf r',t_r)}R\,\mathrm dV'
$$

**正弦场洛伦兹条件**

$$
\nabla\cdot\dot{\mathbf A}=-j\omega\mu\varepsilon\dot\varphi
$$

**由磁矢位求电场相量**

$$
\dot{\mathbf E}=-j\omega\dot{\mathbf A}+\frac{\nabla(\nabla\cdot\dot{\mathbf A})}{j\omega\mu\varepsilon}
$$

</div>

令 $\mathbf B=\nabla\times\mathbf A$，由法拉第式得 $\nabla\times(\mathbf E+\partial_t\mathbf A)=0$，因而局部 $\mathbf E=-\nabla\varphi-\partial_t\mathbf A$。在无界均匀、用显式总电流作源的介质中，选洛伦兹规范 $\nabla\cdot\mathbf A+\mu\varepsilon\partial_t\varphi=0$。代入高斯与全电流方程，交叉梯度项消去：

将上文的波动算子展开，即可看出矢位与标位的传播速度相同。

$$
(\nabla^2-\mu\varepsilon\partial_t^2)\mathbf A=-\mu\mathbf J
$$

$$
(\nabla^2-\mu\varepsilon\partial_t^2)\varphi=-\rho_{\rm f}/\varepsilon
$$

在无反射、均匀无耗的无限域，势量采用迟滞源 $t-R/v$ 的积分，其中 $v=1/\sqrt{\mu\varepsilon}$。例如 $\varphi=(4\pi\varepsilon)^{-1}\int \rho_{\mathrm f}(\mathbf r',t-R/v)\,\mathrm dV'/R$，$\mathbf A$ 同理以 $\mu\mathbf J$ 替换 $\rho_{\mathrm f}/\varepsilon$。源时变项消失时回到泊松方程。[课件《时变电磁场》 · PDF 第 10–14 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=10)

采用峰值记号讨论平面波时，电场与磁场同时乘以相同的换算系数，波阻抗保持不变。无源、均匀无耗区有 $\nabla\cdot\mathbf E=0$，取法拉第式的旋度并代入全电流式即得 $\nabla^2\mathbf E=\mu\varepsilon\partial_t^2\mathbf E$。沿 $+z$ 的平面波采用 $e^{-jkz}$，$k=\omega\sqrt{\mu\varepsilon}$。用旋度式得 $\tilde{\mathbf H}=\mathbf e_z\times\tilde{\mathbf E}/\eta$，$\eta=\sqrt{\mu/\varepsilon}$，两场横向正交且同相。均匀良导体 $\gamma\gg\omega\varepsilon$ 时，将 $\mathbf J=\gamma\mathbf E$ 代入得到传播指数 $\sqrt{j\omega\mu(\gamma+j\omega\varepsilon)}\simeq(1+j)/\delta$，其中 $\delta=\sqrt{2/(\omega\mu\gamma)}$ 为幅值降至 $e^{-1}$ 的趋肤深度。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 192–198 页（第 5 章第 1–2 节，印刷页 182–188）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=192) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 208–211 页（第 5 章第 6 节，印刷页 198–201）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=208)

<figure>

![电偶极子在不同时刻的电场线](/images/electromagnetics/radiating-dipole.png)

<figcaption>电偶极子在不同时刻的电场线。来源 <a href="https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=27">课件《时变电磁场》 · PDF 第 27 页（图 4.6.3）</a>。</figcaption>
</figure>

课件以 $\omega t=0$ 为电偶极子辐射图的相位起点。比较各时刻时，应同时观察电场线的形状和磁场方向。距源越远，场量对应的源时刻越早。（课件《时变电磁场》PDF 第 27–28 页）

当装置尺寸远小于工作波长、寄生储能与传播时延可忽略，可按主导机制采用电准静态或磁准静态近似。电准静态近似保留电荷和位移电流，磁准静态近似保留感生电场与导体电流并检验位移电流可忽略的条件。把场能、源功和损耗积分到端口，得到 $C,L,R$；传播延迟显著的长线按每单位长度的 $R',L',G',C'$ 使用分布参数模型。[课件《时变电磁场》 · PDF 第 22–24 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=22) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 185–188 页（第 4 章第 9 节，印刷页 175–178）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=185)

### 复数推迟位与似稳条件（准静态近似）

以 $e^{j\omega t}$ 为时间因子，二阶时间导数给出 $-\omega^2$，故波动方程化为非齐次亥姆霍兹方程。传播时间 $r/v$ 引入相位滞后，其中 $r$ 为源点到场点的距离，$\beta=\omega/v=2\pi/\lambda$。（《时变电磁场》PDF 第 24 页）

<div class="hl-key hl-formula">

**复数达朗贝尔方程（磁矢位）**

$$
\nabla^2\dot{\mathbf A}+\beta^2\dot{\mathbf A}=-\mu\dot{\mathbf J}
$$

**复数达朗贝尔方程（标量电位）**

$$
\nabla^2\dot\varphi+\beta^2\dot\varphi=-\dot\rho/\varepsilon
$$

**复数磁矢位的推迟解**

$$
\dot{\mathbf A}=\frac{\mu}{4\pi}\int_V\frac{\dot{\mathbf J}(\mathbf r')e^{-j\beta r}}r\,\mathrm dV'
$$

**复数标量电位的推迟解**

$$
\dot\varphi=\frac{1}{4\pi\varepsilon}\int_V\frac{\dot\rho(\mathbf r')e^{-j\beta r}}r\,\mathrm dV'
$$

**似稳条件（准静态近似）**

$$
\beta r\ll 1,\quad r\ll\frac{\lambda}{2\pi}
$$

</div>

当系统最大传播距离满足 $r\ll\lambda$ 且相移可忽略时，取 $e^{-j\beta r}\approx1$。这一步只忽略传播延迟，仍可保留随时间变化的感应效应。

### 电偶极子辐射

取自由空间中电流沿长度 $\Delta l\ll\lambda$ 均匀分布的电流元，极角从轴线量起。（《时变电磁场》PDF 第 30–31 页）

| 区域 | 主导场 | 功率传输 |
| --- | --- | --- |
| 近区，$\Delta l\ll r\ll1/\beta$ | 电场按 $r^{-3}$、磁场按 $r^{-2}$ 衰减 | 似稳项相差四分之一周期，主要往返储能 |
| 远区，$\beta r\gg1$ | 横向电场与磁场同相且相互垂直，均按 $r^{-1}$ 衰减 | 功率沿径向外传，轴向为零，赤道面最强 |

<div class="hl-key hl-formula">

**远区磁场有效值**

$$
H_\phi=\frac{\beta I\Delta l\sin\theta}{4\pi r}
$$

**远区横向电场有效值**

$$
E_\theta=Z_0 H_\phi
$$

**自由空间波阻抗**

$$
Z_0=\sqrt{\mu_0/\varepsilon_0}\approx377\,\Omega
$$

**电偶极子辐射电阻（均匀短电流元）**

$$
R_r=80\pi^2\left(\frac{\Delta l}{\lambda}\right)^2
$$

**平均辐射功率**

$$
P_r=I^2R_r
$$

</div>

把 $Z_0 H_\phi^2$ 乘以球面环带面积 $2\pi r^2\sin\theta\,\mathrm d\theta$，半径因子恰好抵消。由 $\int_0^\pi\sin^3\theta\,\mathrm d\theta=4/3$ 得 $P_r=Z_0(\beta I\Delta l)^2/(6\pi)$。代入 $Z_0\approx120\pi\,\Omega$ 即得辐射电阻。若给定峰值，计算功率前须将电流除以 $\sqrt2$。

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
