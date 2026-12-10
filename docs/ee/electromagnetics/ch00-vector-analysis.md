# 第 0 章 绪论与矢量分析

> 本章建立通量、环量与势函数的计算工具。先依据对称性选坐标，再依据积分区域选微元。[课件《绪论与矢量分析》 · PDF 第 2–45 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=2) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 284–292 页（附录一，印刷页 274–282）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=284)

## 0.1 场与正交坐标

标量场 $u(\mathbf r,t)$ 在每个时空点取一个数，例如电位；矢量场 $\mathbf F(\mathbf r,t)$ 还需指定方向，例如电流密度。沿单位方向 $\mathbf n$ 的分量为 $\mathbf F\cdot\mathbf n$，法向通量由该分量决定。叉积 $\mathbf a\times\mathbf b$ 遵循右手法则，其大小等于两矢量张成的平行四边形面积。[课件《绪论与矢量分析》 · PDF 第 3–8 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=3)

若 $q_i$ 为正交坐标，<span class="hl-term">尺度因子</span> $h_i=|\partial\mathbf r/\partial q_i|$ 将坐标增量换成弧长。把位置矢量全微分，得到 $\mathrm d\boldsymbol\ell=\sum_i\mathbf e_i h_i\mathrm dq_i$。坐标面 $q_i=\text{常数}$ 上的面积元是另外两条边长之积；再乘第三条边长即得体积元。

| 坐标与角度 | 三个边长微元（依次） | 三个坐标面的面积微元（依次） | 体积元 |
| --- | --- | --- | --- |
| 直角 $(x,y,z)$ | $\mathrm dx,\mathrm dy,\mathrm dz$ | $\mathrm dy\,\mathrm dz,\ \mathrm dz\,\mathrm dx,\ \mathrm dx\,\mathrm dy$ | $\mathrm dx\,\mathrm dy\,\mathrm dz$ |
| 圆柱 $(s,\phi,z)$ | $\mathrm ds,\ s\,\mathrm d\phi,\ \mathrm dz$ | $s\,\mathrm d\phi\,\mathrm dz,\ \mathrm dz\,\mathrm ds,\ s\,\mathrm ds\,\mathrm d\phi$ | $s\,\mathrm ds\,\mathrm d\phi\,\mathrm dz$ |
| 球 $(r,\theta,\phi)$ | $\mathrm dr,\ r\,\mathrm d\theta,\ r\sin\theta\,\mathrm d\phi$ | $r^2\sin\theta\,\mathrm d\theta\,\mathrm d\phi,\ r\sin\theta\,\mathrm d\phi\,\mathrm dr,\ r\,\mathrm dr\,\mathrm d\theta$ | $r^2\sin\theta\,\mathrm dr\,\mathrm d\theta\,\mathrm d\phi$ |

圆柱半径 $s=\sqrt{x^2+y^2}$，方位角 $\phi$ 自 $+x$ 轴朝 $+y$ 轴起算。球极角 $\theta$ 自 $+z$ 轴起算，$s=r\sin\theta$、$z=r\cos\theta$。三套基底按表中次序均为右手系。圆柱侧面法向为 $\pm\mathbf e_s$，上下底面为 $\pm\mathbf e_z$。[课件《绪论与矢量分析》 · PDF 第 9–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9)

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

## 0.2 梯度、散度与旋度

### 梯度和方向导数

对标量场的全微分逐项比较实际位移的分量，得 $\mathrm du=\nabla u\cdot\mathrm d\boldsymbol\ell$，故 $\nabla u=\sum_i\mathbf e_i h_i^{-1}\partial_i u$。任意单位方向 $\mathbf a$ 上的方向导数为 $\mathbf a\cdot\nabla u$，由柯西–施瓦茨不等式知其最大值为 $|\nabla u|$，达到最大时沿梯度方向。等值面内 $\mathrm du=0$，梯度非零处必垂直于等值面。静电场 $\mathbf E=-\nabla\varphi$ 沿位势下降最快的方向。[课件《绪论与矢量分析》 · PDF 第 16–21 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=16)

<figure>

![等值面与方向导数的几何示意](/images/electromagnetics/directional-derivative.png)

<figcaption>等值面与方向导数的几何示意。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=17">课件《绪论与矢量分析》 · PDF 第 17 页</a>。</figcaption>
</figure>

### 散度与高斯散度定理

通量 $\iint_S\mathbf F\cdot\mathrm d\mathbf S$ 衡量穿过定向曲面的净量。取包围场点的体积趋于零，净外流通量除以体积，给出 $\nabla\cdot\mathbf F$。局部正散度表征净流出，负散度表征净流入。把体积划成微小单元，相邻单元共用面的法向相反，内部通量逐对抵消。

<div class="hl-key hl-formula">

$$
\iiint_V\nabla\cdot\mathbf F\,\mathrm dV=\iint_{\partial V}\mathbf F\cdot\mathrm d\mathbf S.
$$

</div>

在正交坐标单元的两对面上分别累加流出和流入，再除以 $h_1h_2h_3\,\mathrm dq_1\mathrm dq_2\mathrm dq_3$，得到 $\nabla\cdot\mathbf F=\sum_i\partial_i(h_jh_k F_i)/(h_1h_2h_3)$，其中 $(i,j,k)$ 循环取值。用闭面时取外法向。场在内部有奇点时，先挖去小邻域并保留内边界通量，或使用分布形式。[课件《绪论与矢量分析》 · PDF 第 22–28 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=22)

<figure>

![有向曲面上的通量](/images/electromagnetics/surface-flux.png)

<figcaption>有向曲面上的通量。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=22">课件《绪论与矢量分析》 · PDF 第 22 页</a>。</figcaption>
</figure>

<figure>

![正散度、负散度与零散度的局部流动](/images/electromagnetics/divergence-sources.png)

<figcaption>正散度、负散度与零散度的局部流动。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=26">课件《绪论与矢量分析》 · PDF 第 26 页</a>。</figcaption>
</figure>

### 旋度与斯托克斯定理

沿曲面边界的环量是 $\oint_{\partial S}\mathbf F\cdot\mathrm d\boldsymbol\ell$。微小回路的环量除以面积给出 $\nabla\times\mathbf F$ 在该面法向的分量。绕坐标面四边积分并取极限，得 $(\nabla\times\mathbf F)_i=[\partial_j(h_kF_k)-\partial_k(h_jF_j)]/(h_jh_k)$。把小面片的环量相加，共边因方向相反而抵消。[课件《绪论与矢量分析》 · PDF 第 29–36 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=29)

$$
\oint_{\partial S}\mathbf F\cdot\mathrm d\boldsymbol\ell
=\iint_S(\nabla\times\mathbf F)\cdot\mathrm d\mathbf S .
$$

<span class="hl-warn">路径与法向须成右手关系</span>。在去掉 $z$ 轴的空间内，$\mathbf e_\phi/s$ 局部无旋，但环绕 $z$ 轴一周的积分为 $2\pi$，因为跨越该环路的圆盘含奇轴。引入整体单值势之前需核对区域拓扑。

<figure>

![微小有向曲面边界上的环流](/images/electromagnetics/local-circulation.png)

<figcaption>微小有向曲面边界上的环流。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=31">课件《绪论与矢量分析》 · PDF 第 31 页</a>。</figcaption>
</figure>

<figure>

![斯托克斯定理中的曲面分割](/images/electromagnetics/stokes-subdivision.png)

<figcaption>斯托克斯定理中的曲面分割。来源 <a href="https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=36">课件《绪论与矢量分析》 · PDF 第 36 页</a>。</figcaption>
</figure>

## 0.3 拉普拉斯算子与场的确定

将梯度代入散度可得 $\nabla^2u=\nabla\cdot\nabla u$。三坐标系的显式算子见[期末速查表](./exam-cheatsheet#正交坐标算子)。在曲线坐标系中，基矢随位置变化，矢量拉普拉斯量可用 $\nabla(\nabla\cdot\mathbf F)-\nabla\times(\nabla\times\mathbf F)$ 计算。理想平滑场满足
$\nabla\times\nabla u=\mathbf0$、$\nabla\cdot(\nabla\times\mathbf F)=0$；两式都来自混合偏导可交换。另有
$\nabla\cdot(\mathbf A\times\mathbf B)=\mathbf B\cdot(\nabla\times\mathbf A)-\mathbf A\cdot(\nabla\times\mathbf B)$，可用于推导坡印亭定理。[课件《绪论与矢量分析》 · PDF 第 34–41 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=34)

<span class="hl-term">亥姆霍兹分解</span>将场写成 $-\nabla u+\nabla\times\mathbf A$。例如全空间充分光滑且在无穷远足够衰减时，$u$ 和 $\mathbf A$ 可分别由散度与旋度作 $1/(4\pi|\mathbf r-\mathbf r'|)$ 核的体积分。有限域还须给出适当边界与拓扑信息，否则可加入散度、旋度都为零的场，例如常矢量，单靠局部源信息无法确定原场。[课件《绪论与矢量分析》 · PDF 第 37–41 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=37) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 284–292 页（附录一，印刷页 274–282）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=284)

## 本章作业与解析

### 0-A 球面的通量

设 $\mathbf F=k(x\mathbf e_x+y\mathbf e_y+z\mathbf e_z)$，求半径为 $a$、球心在原点的球面净外通量，并用散度定理复核。依据 [课件《绪论与矢量分析》 · PDF 第 24–28 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=24) 设置。

<details>
<summary>展开推导</summary>

球面上 $\mathbf F=ka\mathbf e_r$，故外通量为 $ka\cdot4\pi a^2=4\pi ka^3$。另一方面 $\partial_x(kx)+\partial_y(ky)+\partial_z(kz)=3k$，乘球体积 $4\pi a^3/3$ 得到同一结果。

</details>

### 0-B 以两种方式计算环量

设 $\mathbf F=\Omega(-y\mathbf e_x+x\mathbf e_y)$，沿 $z=0$ 内半径为 $a$ 的圆，按从 $+z$ 方向看逆时针一周，求环量。依据 [课件《绪论与矢量分析》 · PDF 第 30–36 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=30) 设置。

<details>
<summary>展开推导</summary>

圆上 $\mathbf F=\Omega a\mathbf e_\phi$，线积分得 $2\pi\Omega a^2$。直角坐标下旋度只有 $z$ 分量，$\partial_x(\Omega x)-\partial_y(-\Omega y)=2\Omega$。所选圆盘取 $+\mathbf e_z$，通过圆盘的旋度通量为 $2\Omega\pi a^2$。若反转环路，圆盘法向和两种积分的符号同时反转。

</details>
