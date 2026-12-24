# 第 -1 章 高等数学基础

先看物理量沿什么区域累加，再选微元。沿线求电压取切向分量，穿面求电流取法向分量，求总电荷则按电荷所在的线、面或体选取微元。

## 1. 矢量运算、偏导数与高频不定积分

两非零矢量夹角为 $\alpha$。点积取一个矢量在另一个方向的投影再乘后者的模。叉积的模是平行四边形面积，右手四指从 $\mathbf A$ 转向 $\mathbf B$，拇指给出单位法向 $\mathbf n$（共线时叉积为零）。


<div class="hl-key hl-formula">

$$
\begin{aligned}
\mathbf A\cdot\mathbf B&=AB\cos\alpha\\
\mathbf A\times\mathbf B&=AB\sin\alpha\,\mathbf n\\
\mathrm du&=\nabla u\cdot\mathrm d\boldsymbol\ell
\end{aligned}
$$

</div>


这里 $A,B$ 表示模。对可微电位 $u$，求 $\partial_x u$ 时固定 $y,z$。实际移动时三个方向的变化相加，得到全微分 $\mathrm du=u_x\,\mathrm dx+u_y\,\mathrm dy+u_z\,\mathrm dz$，下标表示偏导。

下表取 $a>0$，前四行省略积分常数，径向变量取正值。

| 积分 | 结果 |
| --- | --- |
| $\int\frac{\mathrm ds}{s}$ | $\ln s$ |
| $\int\frac{\mathrm dr}{r^2}$ | $-1/r$ |
| $\int\frac{\mathrm dx}{(x^2+a^2)^{3/2}}$ | $\frac{x}{a^2\sqrt{x^2+a^2}}$ |
| $\int\frac{x\,\mathrm dx}{(x^2+a^2)^{3/2}}$ | $-\frac1{\sqrt{x^2+a^2}}$ |
| $\int_0^\pi\sin\theta\,\mathrm d\theta$ | $2$ |
| $\int_0^{2\pi}\mathrm d\phi$ | $2\pi$ |

[课件《绪论与矢量分析》 · PDF 第 3–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=3)

## 2. 二重积分（直角坐标与极坐标换元）

先把区域 $D$ 投影到 $x$ 轴得到 $[a,b]$。固定 $x$，沿竖线从下界到上界累加，得到 $\int_a^b\int_{y_1(x)}^{y_2(x)} f(x,y)\,\mathrm dy\,\mathrm dx$。竖线穿过多段时分段求和。

圆盘用极坐标。高数教材常用 $r$ 或 $\rho$ 表示极径，本课用 $s$，以区别球径向坐标 $r$ 和体电荷密度 $\rho$。扇形小块的两边长为 $\mathrm ds$ 和 $s\,\mathrm d\phi$，故雅可比因子为 $s$。记 $D'$ 为换元后的区域。


<div class="hl-key hl-formula">

$$
\begin{aligned}
\iint_D f\,\mathrm dS
&=\iint_{D'} f(s\cos\phi,s\sin\phi)\\
&\qquad{}\times s\,\mathrm ds\,\mathrm d\phi
\end{aligned}
$$

</div>


半径 $a$ 的整圆盘取 $0\le s\le a$，$0\le\phi<2\pi$。取 $f=\sigma$ 得圆盘电荷，取 $f=J_z$ 得沿 $+z$ 穿过导体截面的电流。[课件《绪论与矢量分析》 · PDF 第 9–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9)

## 3. 三重积分（直角、柱坐标与球坐标换元）

总电荷 $Q=\iiint_V\rho\,\mathrm dV$。体元等于三个正交方向的实际边长之积。球坐标中，极角 $\theta$ 从正 $z$ 轴量起，纬圈半径为 $r\sin\theta$，故方位边长为 $r\sin\theta\,\mathrm d\phi$。

| 区域与积分限 | 体元 |
| --- | --- |
| 长方体，$x,y,z$ 各取两端坐标之间 | $\mathrm dx\,\mathrm dy\,\mathrm dz$ |
| 圆柱，$0\le s\le a$，$0\le z\le L$，全周 | $s\,\mathrm ds\,\mathrm d\phi\,\mathrm dz$ |
| 球体，$0\le r\le a$，$0\le\theta\le\pi$，全周 | $r^2\sin\theta\,\mathrm dr\,\mathrm d\theta\,\mathrm d\phi$ |

**薄壳法**只在被积量沿整个壳层恒定时直接降维。球壳先积两角得 $2\times2\pi$，柱壳先积全周和高度得 $2\pi L$。


<div class="hl-key hl-formula">

$$
\begin{aligned}
\text{球壳}\quad\mathrm dV&=4\pi r^2\,\mathrm dr\\
\text{柱壳}\quad\mathrm dV&=2\pi sL\,\mathrm ds
\end{aligned}
$$

</div>


<div class="fig-grid-2">

<figure>

![球壳与等高圆柱壳的厚度及体元](/images/electromagnetics/ch-1-shell-elements.png)

<figcaption>球壳与柱壳的体元（自绘，见第 3 节）</figcaption>
</figure>

<figure>

![切向线元与按右手定则定向的面元](/images/electromagnetics/ch-1-line-surface.png)

<figcaption>切向与正法向（自绘，见第 4、5 节）</figcaption>
</figure>

</div>

[课件《绪论与矢量分析》 · PDF 第 9–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9)

## 4. 曲线积分（第一类弧长与第二类矢量线积分）

沿路径的单位切向为 $\mathbf t$，则 $\mathrm d\boldsymbol\ell=\mathbf t\,\mathrm d\ell$。将路径反向，弧长仍为正，切向反转。

| 类型 | 积分与应用 |
| --- | --- |
| 第一类，反向同值 | $\int_L f\,\mathrm d\ell$，取线密度 $\lambda$ 求电荷 |
| 第二类，反向变号 | $\int_L\mathbf F\cdot\mathrm d\boldsymbol\ell$，取切向分量 |

静电压 $U_{ab}=\int_a^b\mathbf E\cdot\mathrm d\boldsymbol\ell=\varphi_a-\varphi_b$。稳恒磁场的安培环量 $\oint_C\mathbf H\cdot\mathrm d\boldsymbol\ell$ 等于穿过回路的有向自由电流。


<div class="hl-key hl-formula">

$$
\begin{aligned}
\mathbf F=-\nabla u&\iff\text{线积分与路径无关}\\
&\iff\forall C,\ \oint_C\mathbf F\cdot\mathrm d\boldsymbol\ell=0
\end{aligned}
$$

</div>


这里场在连通开域内连续，$u$ 单值，$C$ 遍取域内分段光滑闭路。若场连续可微且域单连通，也可用旋度为零判定。[第 0 章 · 梯度与旋度](./ch00-vector-analysis)

## 5. 曲面积分（第一类面积与第二类矢量通量积分）

| 类型 | 积分与应用 |
| --- | --- |
| 第一类，与定向无关 | $\iint_S f\,\mathrm dS$，取面密度 $\sigma$ 求电荷 |
| 第二类，反向变号 | $\iint_S\mathbf F\cdot\mathrm d\mathbf S$，取法向分量 |


<div class="hl-key hl-formula">

$$
\begin{aligned}
\mathrm d\mathbf S&=\mathbf n\,\mathrm dS\\
\iint_S\mathbf F\cdot\mathrm d\mathbf S
&=\iint_S(\mathbf F\cdot\mathbf n)\,\mathrm dS
\end{aligned}
$$

</div>


闭面取外法向，开面指定正向。依次代入 $\mathbf D,\mathbf B,\mathbf J,\mathbf S$ 得电位移通量、磁通、电流和能流功率。最后一个粗体 $\mathbf S$ 表示坡印廷矢量。

| 面与方向 | 有向面元 | 面积 |
| --- | --- | --- |
| 球面向外 | $\mathbf e_r r^2\sin\theta\,\mathrm d\theta\,\mathrm d\phi$ | $4\pi r^2$ |
| 柱侧向外 | $\mathbf e_s s\,\mathrm d\phi\,\mathrm dz$ | $2\pi sL$ |
| 圆盘向上 | $\mathbf e_z s\,\mathrm ds\,\mathrm d\phi$ | $\pi a^2$ |

柱侧面积不含端盖。仅当法向分量在全表面相同时，才可直接乘总面积。[第 0 章 · 三种正交坐标系](./ch00-vector-analysis#_3-三种正交坐标系)

## 6. 多重积分转换桥梁（牛顿–莱布尼茨 / 格林 / 高斯 / 斯托克斯）

函数及场取连续一阶可微，边界分段光滑。平面区域取左侧为内部的绕向，空间曲面按右手定则让四指沿边界正向弯曲，拇指指向正法向。

| 定理 | 边界与内部的关系 |
| --- | --- |
| 牛顿–莱布尼茨 | $u(b)-u(a)=\int_a^b u'(x)\,\mathrm dx$ |
| 格林 | $\oint_{\partial D}(P\,\mathrm dx+Q\,\mathrm dy)$<br>$=\iint_D(\partial_x Q-\partial_y P)\,\mathrm dS$ |
| 高斯 | $\iint_{\partial V}\mathbf F\cdot\mathrm d\mathbf S$<br>$=\iiint_V\nabla\cdot\mathbf F\,\mathrm dV$ |
| 斯托克斯 | $\oint_{\partial S}\mathbf F\cdot\mathrm d\boldsymbol\ell$<br>$=\iint_S(\nabla\times\mathbf F)\cdot\mathrm d\mathbf S$ |

格林公式是平面上的环量关系。闭面通量对应散度，边界环量对应旋度，详见[第 0 章 绪论与矢量分析](./ch00-vector-analysis)。

## 7. 电磁场多重积分实战速查与精炼练习

| 几何与已知量 | 优选坐标与微元 |
| --- | --- |
| 球体 $\rho(r)$ | 球坐标，$4\pi r^2\,\mathrm dr$ |
| 实心柱 $\rho(s)$ | 柱坐标，$2\pi sL\,\mathrm ds$ |
| 圆盘 $\sigma(s)$ | 极坐标，$2\pi s\,\mathrm ds$ |
| 同轴间隙 $E_s$ | 柱坐标，$\mathbf e_s\,\mathrm ds$ |
| 磁芯截面 $B_\phi$ | 柱坐标，$\mathbf e_\phi\,\mathrm ds\,\mathrm dz$ |

### 本章作业与解析

以下为自编练习，分别对应[静电场](./ch01-electrostatics)与[恒定磁场](./ch03-magnetostatics)。

::: details -1-A 非均匀带电球

半径 $a$ 的球内 $\rho=kr$，$k$ 为常数，求总电荷。

每层球壳上密度相同。乘以壳体积，再从球心积到球面。


<div class="hl-key hl-formula">

$$
Q=\int_0^a kr\cdot4\pi r^2\,\mathrm dr
=4\pi k\frac{a^4}{4}=\pi ka^4
$$

</div>


平均密度为 $3ka/4$，其绝对值小于表面密度的绝对值（$k\ne0$）。
:::

::: details -1-B 同轴圆柱间电压

内外半径 $0<a<b$，介电常数 $\varepsilon$ 恒定。忽略端部效应，$E_s=\rho_l/(2\pi\varepsilon s)$，其中 $\rho_l$ 是内导体线电荷密度。求内对外电压。

沿径向外移，点积只留下 $E_s\,\mathrm ds$。


<div class="hl-key hl-formula">

$$
U_{ab}=\int_a^b E_s\,\mathrm ds
=\frac{\rho_l}{2\pi\varepsilon}\ln\frac ba
$$

</div>


内导体带正电时电位更高，结果为正。
:::

::: details -1-C 矩形截面环形磁芯

内外半径 $0<a<b$，轴向高 $h$，绕组 $N$ 匝通电流 $I$。给定 $B_\phi=\mu_0 NI/(2\pi s)$，求沿正方位角穿过截面的单匝磁通。

固定 $\phi$，沿高度积分得 $h$，再从内缘积到外缘。按本课记法，题中单匝磁链 $\Psi_1$ 等于磁通 $\Phi$。


<div class="hl-key hl-formula">

$$
\begin{aligned}
\Psi_1=\Phi&=\int_a^b\int_0^h B_\phi\,\mathrm dz\,\mathrm ds\\
&=\frac{\mu_0 NIh}{2\pi}\ln\frac ba
\end{aligned}
$$

</div>


若每匝均交链全部磁通，总磁链为 $\Psi=N\Phi$。
:::
