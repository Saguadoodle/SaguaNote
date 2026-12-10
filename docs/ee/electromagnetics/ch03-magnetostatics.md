# 第 3 章 恒定磁场

> 由稳恒电流求磁场，再按边界、磁位或电感几何选解法。复习着重磁位适用域、内外自感、互感及虚位移约束。[课件《恒定磁场》 · PDF 第 3–65 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=3) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 112–159 页（第 3 章，印刷页 102–149）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=112)

## 3.1 毕奥–萨伐尔定律与安培环路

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

$$
\begin{aligned}
\iint_{\partial V}\mathbf B\cdot\mathrm d\mathbf S=0
&\quad\Longleftrightarrow\quad \nabla\cdot\mathbf B=0,\\
\oint_{\partial S}\mathbf H\cdot\mathrm d\boldsymbol\ell
=\iint_S\mathbf J_{\mathrm f}\cdot\mathrm d\mathbf S
&\quad\Longleftrightarrow\quad \nabla\times\mathbf H=\mathbf J_{\mathrm f}.
\end{aligned}
$$

</div>

对于无限长轴对称导体，$\mathbf H=H_\phi(s)\mathbf e_\phi$。选过场点的同心圆得 $2\pi sH_\phi=I_{\mathrm{enc}}$。均匀载流圆导体内 $I_{\mathrm{enc}}=I s^2/a^2$；外侧包围全部 $I$。环流为零只约束积分值，局部场仍可由环外电流产生。[课件《恒定磁场》 · PDF 第 9–16 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=9) · [课件《恒定磁场》 · PDF 第 23–26 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=23)

<figure>

![不同安培环路对电流的交链](/images/electromagnetics/ampere-loops.png)

<figcaption>不同安培环路对电流的交链。来源 <a href="https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=13">课件《恒定磁场》 · PDF 第 13 页（图 3.2.11）</a>。</figcaption>
</figure>

## 3.2 磁化、本构与界面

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

## 3.4 内外自感与互感

<span class="hl-term">磁链</span>是各匝所交链的有向磁通之和。线性介质中，自感 $L=\Psi/I$ 与电流幅值无关。计算时先设电流及参考方向，求 $\mathbf B$，然后按导体内外分别计算磁链，最后除以电流。对于均匀直流圆导体，导体内部半径 $s$ 的薄磁通带只有面积比例 $s^2/a^2$ 的电流与之交链；在内导体外的磁通交链全部电流。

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

互感先为两个回路定正向。设回路 1 通 $I_1$，对回路 2 的有向跨面计算 $\Phi_{21}$，求 $\Psi_{21}$，令 $M_{21}=\Psi_{21}/I_1$。线性互易媒质中 $M_{12}=M_{21}=M$；在无限均匀介质中将 $\mathbf A_1$ 的线积分代入 $\oint_{C_2}\mathbf A_1\cdot\mathrm d\boldsymbol\ell_2$ 得聂以曼公式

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
