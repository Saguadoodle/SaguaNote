# 第 0 章 绪论与矢量分析

> [课件《绪论与矢量分析》 · PDF 第 2–45 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=2) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 284–292 页（附录一，印刷页 274–282）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=284)

> 前置微积分与多重积分工具见 [第 -1 章 高等数学基础](./ch-1-calculus-foundation)。

## 1. 场的定义

场描述物理量在空间各点、各时刻的分布。固定时刻，标量场 $u(\mathbf r,t)$ 用等值面表示相同的量值，矢量场 $\mathbf F(\mathbf r,t)$ 用矢量线的切向表示场的方向。[课件《绪论与矢量分析》 · PDF 第 3–8 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=3)

## 2. 场的分类

| 分类依据 | 类型与判据 |
| --- | --- |
| 物理量性质 | 标量场取数值（电位），矢量场取矢量（电场强度） |
| 时间依赖 | 恒定场处处不随时间变化，时变场在某些位置随时间变化 |
| 通量源 | $\nabla\cdot\mathbf F=0$ 为无源场，否则为有源场 |
| 涡旋源 | $\nabla\times\mathbf F=\mathbf 0$ 为无旋场，否则为有旋场 |

各判据独立，均在指定区域内判断。[课件《绪论与矢量分析》 · PDF 第 3–8 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=3)

## 3. 三种正交坐标系

圆柱径向记 $s$（部分图中记 $\rho$），球极角 $\theta$ 从 $+z$ 轴量起，方位角 $\phi$ 从 $+x$ 轴朝 $+y$ 轴量起。[课件《绪论与矢量分析》 · PDF 第 9–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9)

<div class="em-comparison em-coordinates">

| 项目 | 直角 $(x,y,z)$ | 圆柱 $(s,\phi,z)$ | 球 $(r,\theta,\phi)$ |
| --- | --- | --- | --- |
| 范围 | $x,y,z\in\mathbb R$ | $s\ge0,\ z\in\mathbb R$，$0\le\phi<2\pi$ | $r\ge0,\ 0\le\theta\le\pi$，$0\le\phi<2\pi$ |
| 尺度因子 | $(1,1,1)$ | $(1,s,1)$ | $(1,r,r\sin\theta)$ |
| 线元分量 | $(\mathrm dx,\mathrm dy,\mathrm dz)$ | $(\mathrm ds,s\,\mathrm d\phi,\mathrm dz)$ | $(\mathrm dr,r\,\mathrm d\theta,r\sin\theta\,\mathrm d\phi)$ |
| 面元系数 | $(1,1,1)$ | $(s,1,s)$ | $(r^2\sin\theta,r\sin\theta,r)$ |
| 体元 $\mathrm dV$ | $\mathrm dx\,\mathrm dy\,\mathrm dz$ | $s\,\mathrm ds\,\mathrm d\phi\,\mathrm dz$ | $r^2\sin\theta\,\mathrm dr\,\mathrm d\theta\,\mathrm d\phi$ |
| 换算 | $x=s\cos\phi,\ y=s\sin\phi$ | $s=\sqrt{x^2+y^2}$ | $s=r\sin\theta,\ z=r\cos\theta$ |

</div>

按表中基底顺序，线元 $\mathrm d\boldsymbol\ell$ 的各分量为实际边长。固定 $q_i$ 时，正向面元 $\mathrm d\mathbf S_i=\mathbf e_i h_jh_k\,\mathrm dq_j\,\mathrm dq_k$，表中系数为 $h_jh_k$，$(i,j,k)$ 循环取值。

<div class="fig-grid-3">

<figure>

![直角坐标系的坐标面与微元](/images/electromagnetics/cartesian-elements.png)

<figcaption>直角坐标系的坐标面与微元。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9">课件《绪论与矢量分析》 · PDF 第 9 页</a>。</figcaption>
</figure>

<figure>

![圆柱坐标系的坐标面与微元](/images/electromagnetics/cylindrical-elements.png)

<figcaption>圆柱坐标系的坐标面与微元。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=10">课件《绪论与矢量分析》 · PDF 第 10 页</a>。</figcaption>
</figure>

<figure>

![球坐标系的坐标面与微元](/images/electromagnetics/spherical-elements.png)

<figcaption>球坐标系的坐标面与微元。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=12">课件《绪论与矢量分析》 · PDF 第 12 页</a>。</figcaption>
</figure>

</div>

## 4. ∇ 的含义与哈密顿算子

哈密顿算子（又称汉密尔顿算子）具有**矢量性**与**微分性**，基矢指定方向，偏导数作用于右侧的场。[课件《绪论与矢量分析》 · PDF 第 16–21 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=16)

<div class="hl-key hl-formula">

$$
\nabla=\mathbf e_x\frac{\partial}{\partial x}+\mathbf e_y\frac{\partial}{\partial y}+\mathbf e_z\frac{\partial}{\partial z}
$$

</div>

| 运算 | 对象 | 结果 | 物理意义 |
| --- | --- | --- | --- |
| $\nabla u$ | 标量 | 矢量 | 最快增长方向及速率 |
| $\nabla\cdot\mathbf F$ | 矢量 | 标量 | 净外流密度 |
| $\nabla\times\mathbf F$ | 矢量 | 矢量 | 局部环流的轴向与强度 |
| $\nabla^2u$ | 标量 | 标量 | 梯度场的源强 |

以下 $\partial_i$ 表示对坐标 $i$ 求偏导，括号依次列出对应单位基底下的分量。参见[期末速查表](./exam-cheatsheet#正交坐标算子)。

## 5. 梯度

非零梯度垂直于等值面，指向增长最快的方向，模等于最大方向导数。静电场指向电位下降最快的方向。[课件《绪论与矢量分析》 · PDF 第 16–21 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=16)

<div class="hl-key hl-formula">

$$
\begin{aligned}
&\frac{\partial u}{\partial l}=\nabla u\cdot\mathbf e_l,\qquad\mathbf E=-\nabla\varphi\\
\text{直角}\quad &\nabla u\ \leftrightarrow\ (\partial_xu,\partial_yu,\partial_zu)\\
\text{圆柱}\quad &\nabla u\ \leftrightarrow\ (\partial_su,s^{-1}\partial_\phi u,\partial_zu)\\
\text{球}\quad &\nabla u\ \leftrightarrow\ \left(\partial_ru,\frac{\partial_\theta u}{r},
  \frac{\partial_\phi u}{r\sin\theta}\right)
\end{aligned}
$$

</div>

<figure class="fig-compact">

![等值面与方向导数的几何示意](/images/electromagnetics/directional-derivative.png)

<figcaption>等值面与方向导数的几何示意。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=17">课件《绪论与矢量分析》 · PDF 第 17 页</a>。</figcaption>
</figure>

## 6. 散度与高斯定理

散度是体积趋于零时单位体积的净外流通量。正值表示源，负值表示汇，零表示局部无源。高斯定理把体内源强的积分换成闭面的外向通量。[课件《绪论与矢量分析》 · PDF 第 22–28 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=22)

<div class="hl-key hl-formula">

$$
\begin{aligned}
&\iiint_V\nabla\cdot\mathbf F\,\mathrm dV=\iint_{\partial V}\mathbf F\cdot\mathrm d\mathbf S\\
\text{直角}\quad &\nabla\cdot\mathbf F=\partial_xF_x+\partial_yF_y+\partial_zF_z\\
\text{圆柱}\quad &\nabla\cdot\mathbf F=s^{-1}\partial_s(sF_s)+s^{-1}\partial_\phi F_\phi+\partial_zF_z\\
\text{球}\quad &\nabla\cdot\mathbf F=\frac{\partial_r(r^2F_r)}{r^2}
 +\frac{\partial_\theta(\sin\theta F_\theta)+\partial_\phi F_\phi}{r\sin\theta}
\end{aligned}
$$

</div>

<figure class="fig-compact">

![有向曲面上的通量](/images/electromagnetics/surface-flux.png)

<figcaption>有向曲面上的通量。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=22">课件《绪论与矢量分析》 · PDF 第 22 页</a>。</figcaption>
</figure>

<figure class="fig-compact-wide">

![正散度、负散度与零散度的局部流动](/images/electromagnetics/divergence-sources.png)

<figcaption>正散度、负散度与零散度的局部流动。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=26">课件《绪论与矢量分析》 · PDF 第 26 页</a>。</figcaption>
</figure>

## 7. 旋度与斯托克斯定理

旋度的法向分量是微小回路的环量与面积之比的极限，其模为最大环流密度。右手四指沿边界绕行，拇指指向正法向。[课件《绪论与矢量分析》 · PDF 第 29–36 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=29)

<div class="hl-key hl-formula">

$$
\oint_{\partial S}\mathbf F\cdot\mathrm d\boldsymbol\ell=\iint_S(\nabla\times\mathbf F)\cdot\mathrm d\mathbf S
$$

$$
\nabla\times\mathbf F=\begin{vmatrix}\mathbf e_x&\mathbf e_y&\mathbf e_z\\\partial_x&\partial_y&\partial_z\\F_x&F_y&F_z\end{vmatrix}
$$

</div>

记 $\mathbf C=\nabla\times\mathbf F$，按各坐标系依次取分量。

**直角坐标**

$$
\begin{aligned}
C_x&=\partial_yF_z-\partial_zF_y,\\
C_y&=\partial_zF_x-\partial_xF_z,\\
C_z&=\partial_xF_y-\partial_yF_x
\end{aligned}
$$

**圆柱坐标**

$$
\begin{aligned}
C_s&=s^{-1}\partial_\phi F_z-\partial_zF_\phi,\\
C_\phi&=\partial_zF_s-\partial_sF_z,\\
C_z&=s^{-1}[\partial_s(sF_\phi)-\partial_\phi F_s]
\end{aligned}
$$

**球坐标**

$$
\begin{aligned}
C_r&=\frac{\partial_\theta(\sin\theta F_\phi)-\partial_\phi F_\theta}{r\sin\theta},\\
C_\theta&=\frac{(\partial_\phi F_r)/\sin\theta-\partial_r(rF_\phi)}{r},\\
C_\phi&=\frac{\partial_r(rF_\theta)-\partial_\theta F_r}{r}
\end{aligned}
$$

<div class="fig-grid-2">

<figure>

![微小有向曲面边界上的环流](/images/electromagnetics/local-circulation.png)

<figcaption>微小有向曲面边界上的环流。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=31">课件《绪论与矢量分析》 · PDF 第 31 页</a>。</figcaption>
</figure>

<figure>

![斯托克斯定理中的曲面分割](/images/electromagnetics/stokes-subdivision.png)

<figcaption>斯托克斯定理中的曲面分割。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=36">课件《绪论与矢量分析》 · PDF 第 36 页</a>。</figcaption>
</figure>

</div>

## 8. 亥姆霍兹定理

在单连通有界光滑区域内，给定充分光滑矢量场的散度、旋度与边界法向分量即可唯一确定该场。[课件《绪论与矢量分析》 · PDF 第 37–41 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=37)

全空间中充分光滑且在无穷远足够快衰减的场可分解为无旋部分与无散部分。下列恒等式要求二阶偏导连续。[课件《绪论与矢量分析》 · PDF 第 34–41 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=34)

<div class="hl-key hl-formula">

$$
\begin{gathered}
\mathbf F=-\nabla u+\nabla\times\mathbf A\\
\nabla\times(\nabla u)=\mathbf 0,\quad\nabla\cdot(\nabla\times\mathbf A)=0\\
\nabla^2u=\nabla\cdot(\nabla u)
\end{gathered}
$$

</div>

## 9. 麦克斯韦方程组与矢量分析的关系

按亥姆霍兹定理，求 $\mathbf E,\mathbf B$ 需要确定各自的散度、旋度和边界条件；在均匀线性各向同性介质中，可用常数关系 $\mathbf D=\varepsilon\mathbf E$、$\mathbf B=\mu\mathbf H$ 换算。[课件《时变电磁场》 · PDF 第 19–21 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=19)

对固定区域，散度用高斯定理转为闭面通量，旋度用斯托克斯定理转为边界环量。$\rho_{\mathrm f}$ 和 $\mathbf J$ 分别为自由电荷密度和自由电流密度。

<div class="em-comparison em-maxwell">

| 微分形式 | 积分形式 | 场源 |
| --- | --- | --- |
| $\nabla\cdot\mathbf D=\rho_{\mathrm f}$ | $\iint_{\partial V}\mathbf D\cdot\mathrm d\mathbf S=\iiint_V\rho_{\mathrm f}\,\mathrm dV$ | 自由电荷产生电位移通量 |
| $\nabla\cdot\mathbf B=0$ | $\iint_{\partial V}\mathbf B\cdot\mathrm d\mathbf S=0$ | 磁通无源 |
| $\nabla\times\mathbf E=-\partial_t\mathbf B$ | $\oint_{\partial S}\mathbf E\cdot\mathrm d\boldsymbol\ell=-\frac{\mathrm d}{\mathrm dt}\iint_S\mathbf B\cdot\mathrm d\mathbf S$ | 磁通变化激发感应电场 |
| $\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D$ | $\oint_{\partial S}\mathbf H\cdot\mathrm d\boldsymbol\ell=\iint_S(\mathbf J+\partial_t\mathbf D)\cdot\mathrm d\mathbf S$ | 自由电流与位移电流激发磁场 |

</div>

---

**本章作业与解析**

### 0-A 球面的通量

设 $\mathbf F=k(x\mathbf e_x+y\mathbf e_y+z\mathbf e_z)$，求半径为 $a$、球心在原点的球面净外通量，并用散度定理复核。依据 [课件《绪论与矢量分析》 · PDF 第 24–28 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=24) 设置。

<details>
<summary>展开推导</summary>

球面上 $\mathbf F=ka\mathbf e_r$，故外通量为 $ka\cdot4\pi a^2=4\pi ka^3$。另一方面 $\partial_x(kx)+\partial_y(ky)+\partial_z(kz)=3k$，乘球体积 $4\pi a^3/3$ 得到同一结果。

</details>

### 0-B 以两种方式计算环量

设 $\mathbf F=\Omega(-y\mathbf e_x+x\mathbf e_y)$，沿 $z=0$ 平面内以原点为圆心、半径为 $a$ 的圆周，按从 $+z$ 方向看逆时针一周，求环量。依据 [课件《绪论与矢量分析》 · PDF 第 30–36 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=30) 设置。

<details>
<summary>展开推导</summary>

圆上 $\mathbf F=\Omega a\mathbf e_\phi$，线积分得 $2\pi\Omega a^2$。直角坐标下旋度只有 $z$ 分量，$\partial_x(\Omega x)-\partial_y(-\Omega y)=2\Omega$。所选圆盘取 $+\mathbf e_z$，通过圆盘的旋度通量为 $2\Omega\pi a^2$。若反转环路，圆盘法向和两种积分的符号同时反转。

</details>
