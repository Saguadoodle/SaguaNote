# 第 3 章 恒定磁场

> 由稳恒电流求磁场，再按边界、磁位或电感几何选解法。复习着重磁位适用域、内外自感、互感及虚位移约束。[课件《恒定磁场》 · PDF 第 3–65 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=3) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 112–159 页（第 3 章，印刷页 102–149）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=112)

## 3.1 毕奥–萨伐尔定律与安培环路

以 $\mathbf R=\mathbf r-\mathbf r'$ 表示源点指向场点的位移，$R$ 为其长度。将电流元分别沿线、面、体累加。直导线的两端角在场点量取，以场点至导线的垂线为基准，分别量至两个端点的连线，垂足在段内时两角均取正，径距 $\rho=s$。磁力线切向与磁感应强度平行，分量为零时使用叉积式。环路按右手规则计入交链电流。（课件《恒定磁场》PDF 第 5–6、9–10、13、76–77、79 页）

取 $\mathbf e_R$ 从源回路 $l'$ 指向受力回路 $l$。把源电流产生的磁场代入受力积分，便得到双重积分。计算薄电流层自身受力时用两侧磁场的平均值。（《恒定磁场》PDF 第 5、61 页）

<div class="hl-key hl-formula">

**安培力定律（两载流回路）**

$$
\mathbf F=\frac{\mu_0}{4\pi}\oint_l\oint_{l'}\frac{I\,\mathrm d\boldsymbol\ell\times(I'\,\mathrm d\boldsymbol\ell'\times\mathbf e_R)}{R^2}
$$

**安培力定律（载流回路）**

$$
\mathbf F=\oint_l I\,\mathrm d\boldsymbol\ell\times\mathbf B
$$

**安培力定律（面电流元受力）**

$$
\mathrm d\mathbf F=\mathbf K\,\mathrm dS\times\mathbf B
$$


</div>

<div class="hl-key hl-formula">

**毕奥–萨伐尔定律（线电流）**

$$
\mathbf B=\frac{\mu_0}{4\pi}\int_l\frac{I\,\mathrm d\boldsymbol\ell'\times\mathbf R}{R^3}
$$

**毕奥–萨伐尔定律（面电流）**

$$
\mathbf B=\frac{\mu_0}{4\pi}\int_S\frac{\mathbf K\times\mathbf R}{R^3}\,\mathrm dS'
$$

**毕奥–萨伐尔定律（体电流）**

$$
\mathbf B=\frac{\mu_0}{4\pi}\int_V\frac{\mathbf J\times\mathbf R}{R^3}\,\mathrm dV'
$$

**有限长直导线的磁感应强度**

$$
B_\phi=\frac{\mu_0 I}{4\pi\rho}(\sin\varphi_1+\sin\varphi_2)
$$

**磁通连续性原理（磁场高斯定律）**

$$
\nabla\cdot\mathbf B=0,\quad\oint_S\mathbf B\cdot\mathrm d\mathbf S=0
$$

**磁力线微分方程**

$$
\mathbf B\times\mathrm d\boldsymbol\ell=\mathbf0,\quad\frac{B_x}{\mathrm dx}=\frac{B_y}{\mathrm dy}=\frac{B_z}{\mathrm dz}
$$

**真空安培环路定律（积分形式）**

$$
\oint_L\mathbf B\cdot\mathrm d\boldsymbol\ell=\mu_0\sum_k I_k
$$

**真空安培环路定律（微分形式）**

$$
\nabla\times\mathbf B=\begin{cases}\mu_0\mathbf J&\mathbf J\ne\mathbf0\\\mathbf0&\mathbf J=\mathbf0\end{cases}
$$

</div>

在无限均匀线性介质中，线电流元 $I\mathrm d\boldsymbol\ell'$ 对场点的贡献为
$\mathrm d\mathbf B=\mu I\,\mathrm d\boldsymbol\ell'\times\mathbf R/(4\pi R^3)$，其中 $\mathbf R$ 由源点指向场点。对于面与体电流，用 $\mathbf K\mathrm dS'$ 与 $\mathbf J\mathrm dV'$ 分别代替 $I\mathrm d\boldsymbol\ell'$。例如半径 $a$ 的圆环在轴上各电流元的横向分量相互抵消，轴向投影使分子成为 $a\,\mathrm d\ell'$，而分母固定为 $(a^2+z^2)^{3/2}$，故 $B_z=\mu Ia^2/[2(a^2+z^2)^{3/2}]$。[课件《恒定磁场》 · PDF 第 5–8 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=5)

<figure>

![毕奥–萨伐尔积分中的直导线与场点](/images/electromagnetics/biot-savart-wire.png)

<figcaption>毕奥–萨伐尔积分中的直导线与场点。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=6">课件《恒定磁场》 · PDF 第 6 页（图 3.1.2）</a>。</figcaption>
</figure>

<figure>

![圆形载流回路轴线上的磁场](/images/electromagnetics/biot-savart-loop.png)

<figcaption>圆形载流回路轴线上的磁场。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=7">课件《恒定磁场》 · PDF 第 7 页（图 3.1.4）</a>。</figcaption>
</figure>

磁感应强度 $\mathbf B$ 的净闭面通量为零；当自由电流不随时间变化时磁场强度 $\mathbf H$ 的环量等于有向包围自由电流。用高斯和斯托克斯定理分别过渡至微分形式：

<div class="hl-key hl-formula">

**磁通连续性原理（积分与微分形式）**

$$
\oint_S\mathbf B\cdot\mathrm d\mathbf S=0,\quad\nabla\cdot\mathbf B=0
$$

**安培环路定律（媒质一般形式，积分与微分式）**

$$
\oint_L\mathbf H\cdot\mathrm d\boldsymbol\ell=\sum_k I_k,\quad\nabla\times\mathbf H=\mathbf J
$$

</div>

这里 $\sum_k I_k=\int_S\mathbf J_{\rm f}\cdot\mathrm d\mathbf S$，按环向右手定向代数求和，$\mathbf J$ 仅计自由电流。（《恒定磁场》PDF 第 13、23、26、77、79 页）

对于无限长轴对称导体，$\mathbf H=H_\phi(s)\mathbf e_\phi$。选过场点的同心圆得 $2\pi sH_\phi=I_{\mathrm{enc}}$。均匀载流圆导体内 $I_{\mathrm{enc}}=I s^2/a^2$；外侧包围全部 $I$。环流为零只约束积分值，局部场仍可由环外电流产生。[课件《恒定磁场》 · PDF 第 9–16 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=9) · [课件《恒定磁场》 · PDF 第 23–26 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=23)

<figure>

![不同安培环路对电流的交链](/images/electromagnetics/ampere-loops.png)

<figcaption>不同安培环路对电流的交链。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=13">课件《恒定磁场》 · PDF 第 13 页（图 3.2.11）</a>。</figcaption>
</figure>

## 3.2 磁化、本构与界面

微小电流环的面积方向由右手规则确定。单位体积磁矩的宏观平均给出磁化强度，表面磁化电流采用磁体外法向 $\mathbf e_n$。

| 比较项 | 电偶极子 | 磁偶极子 |
| --- | --- | --- |
| 偶极矩 | $q\mathbf l$，由负电荷指向正电荷 | $I\mathbf S$，沿回路正法向 |
| 单位体积偶极矩 | 极化强度 $\mathbf P$ | 磁化强度 $\mathbf M$ |
| 等效体源 | $-\nabla\cdot\mathbf P$ | $\nabla\times\mathbf M$ |
| 表面等效源 | $\rho_{sP}=\mathbf P\cdot\hat{\mathbf n}$ | $\mathbf J_{SM}=\mathbf K_m=\mathbf M\times\hat{\mathbf n}$ |

**均匀磁化讨论。** 分子环流的面积方向按右手确定，表面取磁体外法向 $\hat{\mathbf n}=\mathbf e_n$。若 $\mathbf M$ 处处相同，内部相邻环流抵消，表面仍可有电流。若只是线性各向同性材料的 $\chi_m$ 为常数，则 $\mathbf J_M=\chi_m\nabla\times\mathbf H=\chi_m\mathbf J$，故磁化率非零且有传导电流处必有体磁化电流。（《恒定磁场》PDF 第 17–22 页）

### 恒定磁场基本方程总表（课件第 26 页）

| 规律 | 真空 | 磁介质 |
| --- | --- | --- |
| 磁通连续 | $\nabla\cdot\mathbf B=0$ | $\nabla\cdot\mathbf B=0$ |
| 安培环路定律 | $\nabla\times\mathbf B=\mu_0\mathbf J$ | $\nabla\times\mathbf H=\mathbf J$ |
| 磁感应强度 | $\mathbf B=\mu_0\mathbf H$ | $\mathbf B=\mu_0(\mathbf H+\mathbf M)$ |

界面取 $\mathbf n$ 由 1 指向 2，切向单位矢量为 $\mathbf t$，将自由面电流投影到 $\mathbf t\times\mathbf n$ 得有符号量 $K$。无自由面电流时，由法向磁感应强度连续与切向磁场强度连续消元，得到相对法线的折射关系。（课件《恒定磁场》PDF 第 21–24、27 页）

<div class="hl-key hl-formula">

**分子磁矩（磁偶极矩）**

$$
\mathbf p_m=i\,\Delta\mathbf S,\quad\mathbf m=I\,\mathrm d\mathbf S
$$

**磁化强度矢量**

$$
\mathbf M=\lim_{\Delta V\to 0}\frac{\sum_i\mathbf m_i}{\Delta V}
$$

**体磁化电流密度**

$$
\mathbf J_M=\mathbf J_m=\nabla\times\mathbf M
$$

**面磁化电流密度**

$$
\mathbf J_{SM}=\mathbf K_m=\mathbf M\times\hat{\mathbf n}
$$

**磁场强度定义**

$$
\mathbf H=\mathbf B/\mu_0-\mathbf M
$$

**安培环路定律（微分形式）**

$$
\nabla\times\mathbf H=\mathbf J
$$

**线性磁化关系**

$$
\mathbf M=\chi_m\mathbf H
$$

**磁介质本构关系**

$$
\mathbf B=\mu_0(1+\chi_m)\mathbf H=\mu\mathbf H
$$

**法向磁感应强度连续**

$$
B_{1n}=B_{2n}
$$

**切向磁场强度跃变**

$$
H_{1t}-H_{2t}=K
$$

**无自由面电流时的磁场折射定律**

$$
K=0:\quad H_{1t}=H_{2t},\quad\frac{\tan\alpha_1}{\tan\alpha_2}=\frac{\mu_1}{\mu_2}
$$

</div>

磁化强度 $\mathbf M$ 为单位体积磁偶极矩。体磁化电流为 $\nabla\times\mathbf M$，一个磁体在外法向 $\mathbf n$ 的表面具有磁化面电流 $\mathbf M\times\mathbf n$。从真空形式 $\nabla\times(\mathbf B/\mu_0)=\mathbf J_{\mathrm f}+\nabla\times\mathbf M$ 移项，定义 $\mathbf H=\mathbf B/\mu_0-\mathbf M$。各向同性线性媒质中 $\mathbf M=\chi_m\mathbf H$，$\mathbf B=\mu_0(1+\chi_m)\mathbf H$。磁性材料趋于饱和或存在磁滞时，使用实际 $B$–$H$ 特性。[课件《恒定磁场》 · PDF 第 17–25 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=17) · [课件《恒定磁场》 · PDF 第 71–72 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=71)

<figure>

![磁偶极子和磁化时的取向](/images/electromagnetics/magnetic-dipole.png)

<figcaption>磁偶极子和磁化时的取向。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=21">课件《恒定磁场》 · PDF 第 21 页（图 3.2.14–3.2.15）</a>。</figcaption>
</figure>

法向 $\mathbf n$ 从 1 到 2。扁柱给 $B_{2n}=B_{1n}$，小环路给 $\mathbf n\times(\mathbf H_2-\mathbf H_1)=\mathbf K_{\mathrm f}$。无自由面电流时 $H_t$ 连续，若角度从共同法线量起，$\tan\theta_i=\mu_i H_t/B_n$，故 $\tan\theta_1/\tan\theta_2=\mu_1/\mu_2$。对高磁导率铁磁体，若铁侧 $B$ 有限，空气侧切向 $H$ 趋零，空气中的场线近似法向。[课件《恒定磁场》 · PDF 第 26–28 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=26)

<figure>

![铁磁媒质与空气界面的磁场折射](/images/electromagnetics/magnetic-refraction.png)

<figcaption>铁磁媒质与空气界面的磁场折射。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=28">课件《恒定磁场》 · PDF 第 28 页（图 3.3.3）</a>。</figcaption>
</figure>

## 3.3 标量磁位、矢量磁位与镜像

在库仑规范下将磁矢位代入安培环路定律，利用旋度的旋度恒等式得到泊松方程。均匀无界介质中按源的维数选择积分。连续规范下切向旋度条件采用上节投影。此处面电流密度 $\mathbf K$ 与第 2 章记号相同。平行平面场取 $\mathbf A=A_z\mathbf e_z$，令 $\mathbf t=\mathbf n\times\mathbf e_z$，则 $K=K_z$。以下 $R$ 表示源点与场点间距。（课件《恒定磁场》PDF 第 29–31、74 页）

<div class="hl-key hl-formula">

**磁矢位定义**

$$
\mathbf B=\nabla\times\mathbf A
$$

**库仑规范**

$$
\nabla\cdot\mathbf A=0
$$

**磁矢位泊松方程**

$$
\nabla^2\mathbf A=-\mu\mathbf J
$$

**无源区磁矢位拉普拉斯方程**

$$
\mathbf J=\mathbf0\Rightarrow\nabla^2\mathbf A=\mathbf0
$$

**体电流磁矢位**

$$
\mathbf A=\frac\mu{4\pi}\int_V\frac{\mathbf J}{R}\,\mathrm dV'
$$

**面电流磁矢位**

$$
\mathbf A=\frac\mu{4\pi}\int_S\frac{\mathbf K}{R}\,\mathrm dS'
$$

**线电流磁矢位**

$$
\mathbf A=\frac\mu{4\pi}\int_l\frac{I\,\mathrm d\boldsymbol\ell'}{R}
$$

**磁矢位连续条件**

$$
\mathbf A_1=\mathbf A_2
$$

**磁矢位旋度的切向条件**

$$
\frac{(\nabla\times\mathbf A_1)_t}{\mu_1}-\frac{(\nabla\times\mathbf A_2)_t}{\mu_2}=K
$$

**二维磁矢位边界条件**

$$
A_{1z}=A_{2z},\quad\frac{\partial_n A_{1z}}{\mu_1}-\frac{\partial_n A_{2z}}{\mu_2}=K_z
$$

</div>

在无自由电流的单连通子域，$\nabla\times\mathbf H=0$，可令 $\mathbf H=-\nabla\varphi_m$，磁位单位安培。由法向磁通关系有 $\nabla\cdot(\mu\nabla\varphi_m)=0$。包围载流导体的多连通域可能有 $\oint\mathbf H\cdot\mathrm d\boldsymbol\ell\ne0$，此时可切开域、在切面保留磁位跃变，或直接采用矢量磁位。[课件《恒定磁场》 · PDF 第 38–44 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=38)

由 $\nabla\cdot\mathbf B=0$ 引入 $\mathbf B=\nabla\times\mathbf A$。$\mathbf A$ 可添加梯度而保持 $\mathbf B$。在均匀 $\mu$ 区采用库仑规范 $\nabla\cdot\mathbf A=0$，则从 $\nabla\times\nabla\times\mathbf A=\mu\mathbf J_{\mathrm f}$ 得
$\nabla^2\mathbf A=-\mu\mathbf J_{\mathrm f}$。无限均匀介质的局域源可用
$\mathbf A=(\mu/4\pi)\int\mathbf J_{\mathrm f}(\mathbf r')\mathrm dV'/R$。磁通由 $\Phi=\oint_{\partial S}\mathbf A\cdot\mathrm d\boldsymbol\ell$ 给出。平行平面情形 $\mathbf A=A_z(x,y)\mathbf e_z$，故 $\mathbf B\cdot\nabla A_z=0$，等 $A_z$ 轮廓是磁感应线。[课件《恒定磁场》 · PDF 第 29–36 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=29)

当电流 $I$ 平行于两介质的无限界面并位于 $\mu_1$ 一侧，可用 $I$ 加镜像 $I'$ 求介质 1；介质 2 内改用实线位置的等效 $I''$。在平面上匹配 $H_t$、$B_n$，以介质 1 有 $I-I'$ 的切向系数、$I+I'$ 的法向系数计，故 $I-I'=I''$，$\mu_1(I+I')=\mu_2 I''$。得

$$
I'=\frac{\mu_2-\mu_1}{\mu_1+\mu_2}I,\qquad
I''=\frac{2\mu_1}{\mu_1+\mu_2}I .
$$

$\mu_2=\mu_1$ 时镜像消失；$\mu_2\to\infty$ 时镜像与实电流同向，使介质 1 的 $H_t$ 抵消。<span class="hl-warn">镜像的符号须由磁边界推得</span>，且每个等效源组仅在指定场域内有效。[课件《恒定磁场》 · PDF 第 45–47 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=45)

<figure>

![高磁导率平面的同向镜像电流](/images/electromagnetics/magnetic-image.png)

<figcaption>高磁导率平面的同向镜像电流。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=46">课件《恒定磁场》 · PDF 第 46 页（图 3.6.2）</a>。</figcaption>
</figure>

以下标量磁位关系适用于本节的无自由电流区。取 $B$ 点为零位，绕交链电流多行进 $k$ 圈时，积分增加 $kI$。可设置磁屏障面切开多连通域，使磁位单值。均匀区域内由磁通连续得拉普拉斯方程，无自由面电流且取一致参考时可衔接两侧磁位。（课件《恒定磁场》PDF 第 38、40 页）

<div class="hl-key hl-formula">

**标量磁位定义**

$$
\mathbf H=-\nabla\varphi_m
$$

**磁标位参考点积分**

$$
\varphi_{mA}=\int_A^B\mathbf H\cdot\mathrm d\boldsymbol\ell
$$

**磁标位多值性**

$$
\varphi'_{mA}=\varphi''_{mA}+kI
$$

**磁标位拉普拉斯方程**

$$
\nabla^2\varphi_m=0
$$

**磁标位分界面条件**

$$
\varphi_{m1}=\varphi_{m2},\quad\mu_1\partial_n\varphi_{m1}=\mu_2\partial_n\varphi_{m2}
$$

</div>

### 圆筒磁屏蔽

长圆筒置于横向均匀场中，内外半径为 $a,b$。高磁导率筒壁给磁通提供低磁阻路径。以腔内场 $H_1$ 除以未加屏蔽时的场 $H_0$，比值越小，屏蔽越强。静电屏蔽靠导体表面电荷重排使无电荷空腔等位，有限磁导率筒内仍有残余磁场。（《恒定磁场》PDF 第 42–43 页）

<div class="hl-key hl-formula">

**圆筒磁屏蔽系数**

$$
K=\frac{H_1}{H_0}=\frac{4\mu_r}{(\mu_r+1)^2-(a/b)^2(\mu_r-1)^2}
$$

**薄壁强屏蔽近似**

$$
K\approx\frac{2b}{\mu_r(b-a)}
$$


</div>

近似要求 $b-a\ll b$ 且 $\mu_r(b-a)\gg 2b$。镜像法中，普通介质按上式的镜像电流系数计算；空气源靠近高磁导率铁时 $I'\approx I$、$I''\approx0$，铁内源靠近空气时 $I'\approx-I$、$I''\approx2I$。（《恒定磁场》PDF 第 45–47 页）

## 3.4 内外自感与互感

线性单回路以总磁链定义自感。两组细线圈各匝近似重合时，按参考绕向对磁矢位积分，再乘两组匝数，得到诺伊曼公式。（课件《恒定磁场》PDF 第 48、55 页）

<div class="hl-key hl-formula">

**自感定义**

$$
L=\frac\Psi I
$$

**互感定义（线性互易系统，仅回路一励磁）**

$$
M_{21}=\frac{\Psi_{21}}{I_1}=M_{12}
$$

**单匝回路互感（课件第 52 页，磁链等于磁通）**

$$
M_{21}=\frac{\Phi_{21}}{I_1}=M_{12}
$$

**含匝数的诺伊曼互感公式**

$$
M_{12}=\frac{\mu N_1N_2}{4\pi}\oint_{L_1}\oint_{L_2}\frac{\mathrm d\boldsymbol\ell_1\cdot\mathrm d\boldsymbol\ell_2}{R_{12}}
$$

</div>

<span class="hl-term">磁链</span>是各匝所交链的有向磁通之和。线性介质中，自感 $L=\Psi/I$ 与电流幅值无关。计算时先设电流及参考方向，求 $\mathbf B$，然后按导体内外分别计算磁链，最后除以电流。对于均匀直流圆导体，导体内部半径 $s$ 的薄磁通带只有面积比例 $s^2/a^2$ 的电流与之交链；在内导体外的磁通交链全部电流。

$\Psi_{21}$ 为回路一在回路二产生的磁链，改变一组参考绕向会改变互感符号。（《恒定磁场》PDF 第 52 页）

<div class="hl-key hl-formula">

**均匀直流内导体单位长度内自感**

$$
L'_{\rm in}=\frac{\mu_{\rm i}}{8\pi}
$$

**同轴线单位长度外自感**

$$
L'_{\rm out}=\frac{\mu_{\rm o}}{2\pi}\ln\frac ba
$$


</div>

设同轴内半径 $a$、外导体内半径 $b$，外导体作薄回流层。单位长度内、外自感分别为

$$
\begin{aligned}
L'_{\mathrm{in}}&=I^{-1}\int_0^a\frac{s^2}{a^2}\frac{\mu_{\mathrm i} I s}{2\pi a^2}\,\mathrm ds=\frac{\mu_{\mathrm i}}{8\pi},\\
L'_{\mathrm{out}}&=I^{-1}\int_a^b\frac{\mu_{\mathrm o} I}{2\pi s}\,\mathrm ds=\frac{\mu_{\mathrm o}}{2\pi}\ln\frac b a .
\end{aligned}
$$

若外导体有厚度和分布回流，须在该层按实际包围电流计算其磁链或磁能。高频电流趋于表面时，均匀直流内自感公式不再适用。[课件《恒定磁场》 · PDF 第 48–51 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=48) · [课件《恒定磁场》 · PDF 第 58–60 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=58)

<figure>

![同轴内导体中的磁通与交链截面](/images/electromagnetics/coaxial-inner-inductance.png)

<figcaption>同轴内导体中的磁通与交链截面。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=49">课件《恒定磁场》 · PDF 第 49 页（图 3.7.2–3.7.3）</a>。</figcaption>
</figure>

<figure>

![同轴电缆的磁场储能区域](/images/electromagnetics/coaxial-outer-inductance.png)

<figcaption>同轴电缆的磁场储能区域。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=60">课件《恒定磁场》 · PDF 第 60 页（图 3.8.2）</a>。</figcaption>
</figure>

互感先为两个回路定正向。设回路 1 通 $I_1$，对回路 2 的有向跨面计算 $\Phi_{21}$，求 $\Psi_{21}$，令 $M_{21}=\Psi_{21}/I_1$。线性互易媒质中 $M_{12}=M_{21}=M$；在无限均匀介质中将 $\mathbf A_1$ 的线积分代入 $\oint_{C_2}\mathbf A_1\cdot\mathrm d\boldsymbol\ell_2$ 得诺伊曼公式

$$
M=\frac{\mu}{4\pi}\oint_{C_1}\oint_{C_2}
\frac{\mathrm d\boldsymbol\ell_1\cdot\mathrm d\boldsymbol\ell_2}{|\mathbf r_1-\mathbf r_2|}.
$$

调换任意一个回路参考方向，$M$ 的符号翻转。[课件《恒定磁场》 · PDF 第 52–56 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=52)

<figure>

![两对传输线之间的磁通交链](/images/electromagnetics/mutual-two-circuits.png)

<figcaption>两对传输线之间的磁通交链。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=53">课件《恒定磁场》 · PDF 第 53 页（图 3.7.6）</a>。</figcaption>
</figure>

## 3.5 磁能、磁共能与虚位移

线性互易系统中，各对回路的互能只计一次。单回路由储能反求电感。局域稳恒源在全空间积分时边界项消失。令 $g$ 表示广义坐标，固定磁链时电源功为零，固定电流时使用磁共能，在线性条件下磁共能等于磁能。均匀外场对小线圈产生转矩。各向同性线性介质中，法拉第通量管的纵向张应力与侧压力大小均为磁能密度。（课件《恒定磁场》PDF 第 58–59、62–63、65 页）

<div class="hl-key hl-formula">

**多回路磁场能量**

$$
W_m=\tfrac12\sum_i I_i\Psi_i
$$

**自感与互感储能展开**

$$
W_m=\tfrac12\sum_i L_i I_i^2+\sum_{i < j}M_{ij}I_i I_j
$$

**能量法求自感**

$$
L=\frac{2W_m}{I^2}
$$

**磁能密度**

$$
w_m=\tfrac12\mathbf H\cdot\mathbf B=\tfrac12\mu H^2=\frac{B^2}{2\mu}
$$

**磁能的场量与磁矢位积分**

$$
W_m=\int_Vw_m\,\mathrm dV=\tfrac12\int_V\mathbf A\cdot\mathbf J\,\mathrm dV
$$

**安培力定律（载流回路）**

$$
\mathbf F=\oint_l I\,\mathrm d\boldsymbol\ell\times\mathbf B
$$

**安培力定律（面电流元受力）**

$$
\mathrm d\mathbf F=\mathbf K\,\mathrm dS\times\mathbf B
$$

**磁场虚位移功能方程**

$$
\mathrm dW=\sum_i I_i\,\mathrm d\Psi_i=\mathrm dW_m+f\,\mathrm dg
$$

**恒电流虚位移力**

$$
f_I=\left.\partial_g W_m\right|_I
$$

**恒磁链虚位移力**

$$
f_\Psi=-\left.\partial_g W_m\right|_\Psi
$$

**载流回路转矩**

$$
\mathbf T=\mathbf m\times\mathbf B
$$

**法拉第磁通管张力与侧压力大小**

$$
f=\tfrac12 BH=\tfrac12\mu H^2=\frac{B^2}{2\mu}
$$

</div>

在线性无耗媒质中 $W_m=\frac12\int\mathbf B\cdot\mathbf H\,\mathrm dV$。电路表达为
$W_m=\frac12L_1 I_1^2+\frac12 L_2 I_2^2+MI_1I_2$，来自 $\frac12\sum I_i\Psi_i$ 和磁链叠加。用电源交换功与机械功平衡，$\mathrm dW_m=\sum_i I_i\,\mathrm d\Psi_i-F_x\mathrm dx$。定义磁共能 $W'_m=\sum_i I_i\Psi_i-W_m$，全微分给 $\mathrm dW'_m=\sum_i\Psi_i\,\mathrm dI_i+F_x\mathrm dx$。由此得到

$$
F_x=-\left.\frac{\partial W_m}{\partial x}\right|_{\boldsymbol\Psi}
=\left.\frac{\partial W'_m}{\partial x}\right|_{\mathbf I}.
$$

线性系统中共能与能量数值相等。固定电流下，如果只改变互感，则 $F_x=I_1I_2\,\mathrm dM/\mathrm dx$；若自感也随 $x$ 变，须加两个自感项。取位移 $x$ 为气隙宽，忽略漏磁和铁心磁阻时 $L=\mu_0N^2 A/x$，因此 $F_x<0$，表示气隙趋于减小。[课件《恒定磁场》 · PDF 第 58–65 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=58) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 146–150 页（第 3 章第 9 节，印刷页 136–140）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=146)

<figure>

![磁路气隙中的试棒与虚位移坐标](/images/electromagnetics/magnetic-force.png)

<figcaption>磁路气隙中的试棒与虚位移坐标。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=64">课件《恒定磁场》 · PDF 第 64 页（图 3.8.5）</a>。</figcaption>
</figure>

## 3.6 磁路与铁磁质磁特性

铁芯引导磁通沿闭合路径通过各段。忽略漏磁和边缘效应，截面上取平均场，则 $\Phi=BS$，沿长度 $l$ 的磁压为 $Hl$。用 $B=\mu H$ 消去场量得到磁阻。串联各段通过相同磁通，磁压相加；并联各支路磁压相同，磁通相加。（《恒定磁场》§3.9，PDF 第 66–72 页）

<div class="hl-key hl-formula">

**磁通**

$$
\Phi=\int_S\mathbf B\cdot\mathrm d\mathbf S
$$

**磁动势**

$$
F_m=NI
$$

**磁压**

$$
U_m=\int_a^b\mathbf H\cdot\mathrm d\boldsymbol\ell
$$

**均匀磁路段磁阻**

$$
R_m=\frac{U_m}{\Phi}=\frac{l}{\mu S}
$$

**磁路欧姆定律**

$$
\Phi=\frac{F_m}{R_m}
$$

**磁路基尔霍夫第一定律**

$$
\sum_i\Phi_i=0
$$

**磁路基尔霍夫第二定律**

$$
\sum_k H_k l_k=\sum_i N_i I_i
$$


</div>

节点取流出为正，由闭面净磁通为零得到第一定律。沿闭合路径按右手方向计线圈安匝，由安培环路定律得到第二定律。以等截面铁芯和气隙串联为例，即使气隙很短，其磁导率低，也可能承担大部分磁压。

**磁滞回线与基本磁化曲线。** 反复改变励磁时，磁通密度随场强沿不同路径往返。撤去场强后保留剩磁 $B_r$，使磁通密度回零所需的反向场强幅值为矫顽力 $H_c$。回线面积表示单位体积每周期的磁滞损耗。连接不同幅度对称回线的正顶点得到基本磁化曲线。进入饱和区后，增加安匝带来的磁通增量变小。

| 材料 | 回线与矫顽力 | 用途 |
| --- | --- | --- |
| 软磁材料 | 回线窄，矫顽力小 | 反复磁化的变压器铁芯 |
| 硬磁材料 | 回线宽，矫顽力大 | 需要保持磁化的永磁体 |

非线性磁路可先由给定磁通算各段 $B_k=\Phi_k/S_k$，查基本磁化曲线得 $H_k$，再累加磁压求安匝。已知安匝时反复调整磁通，直到磁压和满足回路方程。

## 本章作业与解析

### 3-A 无自由电流区的环量

长直电流 $I$ 在 $z$ 轴上。求 $s>0$ 的 $\mathbf H$，辨析整个除轴空间能否取单值 $\varphi_m$。依据 [课件《恒定磁场》 · PDF 第 13–15 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=13) 与 [课件《恒定磁场》 · PDF 第 38–40 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=38) 设置。

<details>
<summary>展开推导</summary>

安培环路给 $\mathbf H=I\mathbf e_\phi/(2\pi s)$。沿局部方位弧长 $s\mathrm d\phi$ 有 $\mathrm d\varphi_m=-I\mathrm d\phi/(2\pi)$，所以 $\varphi_m=-I\phi/(2\pi)+C_0$。绕轴一周电流产生的环量为 $I$，势的计算值改变 $-I$。取含 $z$ 轴的半平面为切面后，可在其余开域中用单支磁位。

</details>

### 3-B 直导线与矩形线圈的互感

长直导线与矩形 $N$ 匝线圈共面。两条平行于导线的边距导线 $a,b$（$b>a$），各长 $\ell$。若回路正向的面法向与直线电流在矩形内的磁场同向，求互感。改编自 [《工程电磁场课程教学习题课》 · 第三章例 10](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)。

<details>
<summary>展开推导</summary>

矩形窄带面积为 $\ell\,\mathrm ds$，$B=\mu I/(2\pi s)$。每匝磁通 $\Phi=\mu I\ell\ln(b/a)/(2\pi)$，故 $M=N\Phi/I=\mu N\ell\ln(b/a)/(2\pi)$。若将线圈正向反转，$M$ 变负。令 $b\to a$ 后面积趋零，互感亦趋零。

</details>
