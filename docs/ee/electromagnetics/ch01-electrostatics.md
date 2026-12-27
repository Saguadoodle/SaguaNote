# 第 1 章 静电场

> 复习顺序为对称场、高斯定理、介质与边界、镜像和电轴、电容及静电力。[课件《静电场（一）》 · PDF 第 3–79 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=3) · [课件《静电场（二）》 · PDF 第 1–54 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=1) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 11–83 页（第 1 章，印刷页 1–73）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=11)

## 1.0 静电场物理量总览与计算关系一图流

### 1.0.1 计算关系一图流

<figure>

[![自由电荷、场量、介质与电容、储能及受力的计算关系](/images/electromagnetics/ch01-quantities-map.png)](/images/electromagnetics/ch01-quantities-map.png)

<figcaption>图 1.0　静电场物理量与计算关系。点击查看原图。依据章首《静电场（一）》第 3–79 页与《静电场（二）》第 1–54 页整理。图中束缚面电荷取单个介质体的外法线，界面条件取共同法线。</figcaption>
</figure>

1. **高斯对称法。** $Q_{\mathrm f}\to\mathbf D\to\mathbf E\to U\to C\to W_e\to F_x$。先用对称性将闭面通量化为法向分量乘面积，再沿场线积分求电压。计算力前确定极板是否接电源。见 1.2、1.6、1.7。
2. **边值法与镜像法。** 源与边界条件 $\to\varphi\to\mathbf E\to\mathbf D\to\sigma_{\mathrm f}$。镜像电荷须满足真实边界条件。由电位取负梯度，再在导体外侧取 $\sigma_{\mathrm f}=\mathbf n\cdot\mathbf D$，法线由导体指向介质。见 1.3–1.5。

### 1.0.2 全章物理量统筹表

下表沿用 1.1–1.7 的符号。下标 $\mathrm f$ 和 $\mathrm b$ 分别表示自由与束缚。$R$ 为源点到场点的距离，$\mathbf n$ 为单位法向量。介质本构简式按线性各向同性条件书写。

<div class="em-quantities">

| 分类 | 符号 | 名称 | 性质 | SI 单位 | 物理含义与核心计算式 |
| --- | --- | --- | --- | --- | --- |
| 场源与电荷 | $q,Q_{\mathrm f}$ | 点电荷、自由电荷总量 | 标量 | C | 对自由电荷微元求和，$Q_{\mathrm f}=\int\mathrm dq_{\mathrm f}$。 |
| 场源与电荷 | $\rho_v$ | 体电荷密度 | 标量 | C/m³ | 单位体积电荷，$\mathrm dq=\rho_v\mathrm dV$，自由部分记为 $\rho_{\mathrm f}$。 |
| 场源与电荷 | $\sigma_s$ | 面电荷密度 | 标量 | C/m² | 单位面积电荷，$\mathrm dq=\sigma_s\mathrm dS$，自由部分记为 $\sigma_{\mathrm f}$。 |
| 场源与电荷 | $\lambda$ | 线电荷密度 | 标量 | C/m | 单位长度电荷，$\mathrm dq=\lambda\mathrm d\ell$。 |
| 场源与电荷 | $\rho_{\mathrm b}$ | 束缚体电荷密度 | 标量 | C/m³ | 极化不均匀时可出现，$\rho_{\mathrm b}=-\nabla\cdot\mathbf P$。 |
| 场源与电荷 | $\sigma_{\mathrm b}$ | 束缚面电荷密度 | 标量 | C/m² | 单个介质体表面的贡献为 $\mathbf P\cdot\mathbf n$，取外法线。 |
| 核心场量 | $\mathbf E$ | 电场强度 | 矢量 | V/m | 单位正试探电荷受力，$\mathbf E=-\nabla\varphi$。 |
| 核心场量 | $\mathbf D$ | 电位移 | 矢量 | C/m² | 闭面外通量等于所包自由电荷，$\nabla\cdot\mathbf D=\rho_{\mathrm f}$。 |
| 核心场量 | $\varphi$ | 电位 | 标量 | V | 单位正电荷的势能，相对零位点 $O$ 有 $\varphi_a=\int_a^O\mathbf E\cdot\mathrm d\boldsymbol\ell$。 |
| 核心场量 | $U_{ab}$ | 电压 | 标量 | V | 电场将单位正电荷从 $a$ 移到 $b$ 所做的功，$U_{ab}=\varphi_a-\varphi_b$。 |
| 电介质参数 | $\varepsilon_0$ | 真空介电常数 | 标量 | F/m | 真空中 $\mathbf D=\varepsilon_0\mathbf E$。 |
| 电介质参数 | $\varepsilon$ | 绝对介电常数 | 标量 | F/m | 介质中 $\mathbf D=\varepsilon\mathbf E$。 |
| 电介质参数 | $\varepsilon_r$ | 相对介电常数 | 标量 | 1 | 相对真空的比值，$\varepsilon_r=\varepsilon/\varepsilon_0$。 |
| 电介质参数 | $\chi_e$ | 电极化率 | 标量 | 1 | 衡量极化响应，$\chi_e=\varepsilon_r-1$。 |
| 电介质参数 | $\mathbf P$ | 极化强度 | 矢量 | C/m² | 单位体积的电偶极矩，$\mathbf P=\varepsilon_0\chi_e\mathbf E$。 |
| 宏观电路、能量与受力 | $C$ | 电容 | 标量 | F | 两极间单位电压对应的正极电荷量，$C=Q/U$。 |
| 宏观电路、能量与受力 | $C'$ | 单位长度电容 | 标量 | F/m | 均匀长线忽略端部效应时 $C'=C/\ell$。 |
| 宏观电路、能量与受力 | $P_{ij}$ | 电位系数 | 标量 | F⁻¹ | 其余非参考导体净电荷为零时，$\varphi_i=P_{ij}Q_j$。 |
| 宏观电路、能量与受力 | $K_{ij}$ | 电容系数矩阵元素 | 标量 | F | 由各导体电位求电荷，$Q_i=\sum_jK_{ij}\varphi_j$。 |
| 宏观电路、能量与受力 | $C_{ij},C_{i0}$ | 部分电容 | 标量 | F | 导体间支路取 $C_{ij}=-K_{ij}$（$i\ne j$），对参考导体取 $C_{i0}=\sum_jK_{ij}$。 |
| 宏观电路、能量与受力 | $w_e$ | 静电能密度 | 标量 | J/m³ | 单位体积储能，$w_e=\frac12\mathbf E\cdot\mathbf D$。 |
| 宏观电路、能量与受力 | $W_e$ | 静电能 | 标量 | J | 对全场积分 $W_e=\int_V w_e\,\mathrm dV$，两端电容储能为 $CU^2/2$。 |
| 宏观电路、能量与受力 | $\mathbf F$ | 静电力 | 矢量 | N | 试探电荷在外场中受力 $\mathbf F=q_0\mathbf E$。 |
| 宏观电路、能量与受力 | $F_x$ | 静电力分量 | 标量 | N | 沿所选正向的力，恒电荷时 $F_x=-(\partial W_e/\partial x)_Q$。 |

</div>

### 1.0.3 易混概念速辨

1. **真空、绝对与相对介电常数（1.3、1.6）。** $\varepsilon=\varepsilon_0\varepsilon_r$，其中 $\varepsilon_r$ 无量纲。固定几何、均匀充满介质的孤立两极电容器，固定 $Q$ 时 $C$ 正比于 $\varepsilon$，场强和相对负极的电位均按 $1/\varepsilon$ 缩放。固定 $U$ 时电位分布和场强不变，$Q=CU$ 随电容增大。
2. **场强、电位移与极化强度（1.3）。** $\mathbf E$ 决定试探电荷受力，单位为 V/m。$\mathbf D$ 的通量用于计算自由电荷，$\mathbf P$ 描述介质极化，两者单位均为 C/m²，由 $\mathbf D=\varepsilon_0\mathbf E+\mathbf P$ 联系。
3. **介电常数与电导率。** $\varepsilon$（F/m）联系电位移与场强。电导率 $\gamma$（S/m）描述传导能力，欧姆介质中电流密度为 $\mathbf J=\gamma\mathbf E$。[课件《恒定电场》 · PDF 第 18 页，电容与电导类比](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=18)
4. **虚位移的约束（1.7）。** 隔离时，机械功来自储能减少，$F_x=-(\partial W_e/\partial x)_Q$。恒压时电源做功 $U\,\mathrm dQ=U^2\mathrm dC$，扣除储能增量后得 $F_x=+(\partial W_e/\partial x)_U$。两者代入各自约束后均为 $\frac12 U^2\mathrm dC/\mathrm dx$。

## 1.1 真空静电场与库仑定律

以 $\mathbf r'$ 表示源点、$\mathbf R=\mathbf r-\mathbf r'$ 表示从源点指向场点的矢量。真空中点电荷 $q$ 的电场为 $q\mathbf R/(4\pi\varepsilon_0 R^3)$，试探电荷 $q_0$ 受力为 $q_0\mathbf E$。按线性叠加，对体电荷分布用 $\mathrm dq=\rho_v(\mathbf r')\mathrm dV'$ 积分；面或线分布则分别换为 $\sigma_s\mathrm dS'$ 或 $\lambda\mathrm d\ell'$。场强为矢量，积分前可用对称性消去相反的分量。[课件《静电场（一）》 · PDF 第 3–13 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=3)

电位差为 $\varphi(A)-\varphi(B)=\int_A^B\mathbf E\cdot\mathrm d\boldsymbol\ell$，所以 $\mathbf E=-\nabla\varphi$。有限分布可从无穷远取零位；无限长单线的径向积分为对数，需用有限参考半径。均匀带电环轴线上各源点到场点距离相同，故可先求 $\varphi(z)=Q/(4\pi\varepsilon\sqrt{a^2+z^2})$，再取 $E_z=-\mathrm d\varphi/\mathrm dz$，与矢量积分的轴向分量一致。[课件《静电场（一）》 · PDF 第 20–33 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=20)

<figure>

![带电圆环的轴线场点与场分量](/images/electromagnetics/ring-axis.png)

<figcaption>带电圆环的轴线场点与场分量。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=29">课件《静电场（一）》 · PDF 第 29 页</a>。</figcaption>
</figure>

## 1.2 高斯定理求对称场强三步法

1. **判对称性。** 结合电荷、媒质与边界判定场的方向及大小依赖的坐标。球对称时 $\mathbf E=E_r(r)\mathbf e_r$，无限长轴对称柱体时 $\mathbf E=E_s(s)\mathbf e_s$。
2. **列闭面通量和包围电荷。** 选过场点的同心球或同轴闭圆柱。圆柱端面与径向场垂直，只有侧面贡献通量。对体电荷须积分至高斯面的半径或电荷分布边界，以较小者为准。
3. **逐区解场并检查边界。** 均匀介质中 $\mathbf D=\varepsilon\mathbf E$，将 $Q_{\mathrm f,\mathrm{in}}$ 分别除以 $\varepsilon\,4\pi r^2$ 或 $\varepsilon\,2\pi s\ell$。在分界面用自由面电荷与法向 $D$ 的跳量复核。

由点电荷的径向场通过包围其电荷的球面可得通量 $q/\varepsilon_0$，以微元所张的立体角推广至任意闭面，外部点电荷的净立体角为零。结合叠加可得一般通量式。<span class="hl-warn">高斯定理对任意闭面成立；只有足够对称时才可由一个通量直接解出一点的场强。</span> [课件《静电场（一）》 · PDF 第 14–19 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=14) · [课件《静电场（二）》 · PDF 第 48–51 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=48)

<div class="hl-key hl-formula">

$$
\iint_{\partial V}\mathbf D\cdot\mathrm d\mathbf S=Q_{\mathrm f,\mathrm{in}},
\qquad \nabla\cdot\mathbf D=\rho_{\mathrm f}.
$$

</div>

<figure>

![线电荷的同轴圆柱高斯面](/images/electromagnetics/gaussian-cylinder.png)

<figcaption>线电荷的同轴圆柱高斯面。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=16">课件《静电场（一）》 · PDF 第 16 页</a>。</figcaption>
</figure>

<figure>

![均匀带电球的高斯面与内外场强曲线](/images/electromagnetics/gaussian-sphere.png)

<figcaption>均匀带电球的高斯面与内外场强曲线。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=18">课件《静电场（一）》 · PDF 第 18 页</a>。</figcaption>
</figure>

例如无限长均匀带电实心柱半径 $a$、体密度 $\rho_{\mathrm f}$。单位长度内的包围电荷为 $\rho_{\mathrm f}\pi s^2$（$s<a$）或 $\rho_{\mathrm f}\pi a^2$（$s>a$），从而 $E_s$ 分别是 $\rho_{\mathrm f}s/(2\varepsilon)$ 与 $\rho_{\mathrm f}a^2/(2\varepsilon s)$。内外在无面电荷处连续；若只有柱面带电，则内区场为零。

## 1.3 电介质极化、导体与界面

<span class="hl-term">极化强度</span> $\mathbf P$ 是单位体积的电偶极矩。一个有界介质体的束缚电荷体密度为 $-\nabla\cdot\mathbf P$，外法向为 $\mathbf n$ 的表面束缚电荷为 $\mathbf P\cdot\mathbf n$。把体束缚电荷代入 $\varepsilon_0\nabla\cdot\mathbf E=\rho_{\mathrm f}+\rho_{\mathrm b}$，移项得 $\mathbf D=\varepsilon_0\mathbf E+\mathbf P$。线性各向同性介质中 $\mathbf P=\varepsilon_0\chi_e\mathbf E$，故 $\mathbf D=\varepsilon\mathbf E$。[课件《静电场（一）》 · PDF 第 44–57 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=44)

<figure>

![外场作用前后的电介质极化示意](/images/electromagnetics/dielectric-polarization.png)

<figcaption>外场作用前后的电介质极化示意。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=49">课件《静电场（一）》 · PDF 第 49 页</a>。</figcaption>
</figure>

取 $\mathbf n$ 从介质 1 指向 2。跨界面缩小扁圆柱，侧面积趋零而顶底面贡献 $D_{2n}-D_{1n}$；跨界面缩小矩形环路，两条短边贡献趋零，得切向连续。[课件《静电场（一）》 · PDF 第 63–69 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=63)

$$
\mathbf n\cdot(\mathbf D_2-\mathbf D_1)=\sigma_{\mathrm f},\qquad
\mathbf n\times(\mathbf E_2-\mathbf E_1)=\mathbf0 .
$$

无自由面电荷时，若 $\theta_i$ 为场线相对共同法线的角度，$\tan\theta_i=E_t/E_{in}=\varepsilon_iE_t/D_n$，因此 $\tan\theta_1/\tan\theta_2=\varepsilon_1/\varepsilon_2$（分母非零时）。有自由面电荷时改用原始跳跃式。静电平衡导体内部 $\mathbf E=\mathbf0$，其表面为等位面且外侧 $D_n=\sigma_{\mathrm f}$（法向朝外）。对接地导体空腔，内源可在内壁引起感应电荷，外部在无其他源时由零位边界与唯一性确定为零场。[课件《静电场（一）》 · PDF 第 34–43 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=34)

<figure>

![跨界面的切向电场环路](/images/electromagnetics/electric-tangent-loop.png)

<figcaption>跨界面的切向电场环路。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=66">课件《静电场（一）》 · PDF 第 66 页</a>。</figcaption>
</figure>

<figure>

![跨界面的法向电位移通量面](/images/electromagnetics/electric-normal-pillbox.png)

<figcaption>跨界面的法向电位移通量面。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=67">课件《静电场（一）》 · PDF 第 67 页</a>。</figcaption>
</figure>

<figure>

![无自由面电荷界面的电场折射](/images/electromagnetics/electric-refraction.png)

<figcaption>无自由面电荷界面的电场折射。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=69">课件《静电场（一）》 · PDF 第 69 页</a>。</figcaption>
</figure>

<figure>

![接地导体空腔对内部电荷的屏蔽](/images/electromagnetics/electrostatic-shield.png)

<figcaption>接地导体空腔对内部电荷的屏蔽。来源 <a href="https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=43">课件《静电场（一）》 · PDF 第 43 页</a>。</figcaption>
</figure>

## 1.4 势方程与唯一性

静电场 $\oint \mathbf E\cdot\mathrm d\boldsymbol\ell=0$。将势函数和本构代入通量方程，得到 $-\nabla\cdot(\varepsilon\nabla\varphi)=\rho_{\mathrm f}$。若 $\varepsilon$ 常数则为泊松方程 $\nabla^2\varphi=-\rho_{\mathrm f}/\varepsilon$；无自由体电荷区化为拉普拉斯方程。分片常数介质逐区解方程，在界面拼接 $\varphi$ 与法向 $D$ 条件。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 29–36 页（第 1 章第 3 节，印刷页 19–26）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=29)

两组解之差 $u$ 满足齐次方程。对 $\nabla\cdot(u\varepsilon\nabla u)$ 积分，得到 $\int_V\varepsilon|\nabla u|^2\mathrm dV=\int_{\partial V}u\varepsilon\partial_nu\,\mathrm dS$。同一电位边界或同一法向通量边界令右端为零，故两解的场相同；纯通量条件下势还差一个参考常数，且通量数据须满足总电荷约束。这是检验镜像构造的依据。[课件《静电场（二）》 · PDF 第 47–54 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=47)

## 1.5 镜像法与电轴法

### 平面与球面

- **接地平面。** 真实点电荷 $q$ 位于 $(0,0,h)$，在 $(0,0,-h)$ 放镜像 $-q$。平面上到两电荷的距离相同，电位为零。上半空间解为 $\varphi=q(1/R_+-1/R_-)/(4\pi\varepsilon)$。由导体外侧法向电场得 $\sigma_{\mathrm f}(s)=-qh/[2\pi(s^2+h^2)^{3/2}]$，对平面积分为 $-q$。[课件《静电场（二）》 · PDF 第 5–10 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=5)
- **两介质平面。** 电荷在介质 1，至界面距离为 $h$，界面无自由面电荷。设介质 1 用同侧实荷加反射点 $q'$，介质 2 用实荷所在位置的等效点 $q''$。界面上的 $\varphi$ 连续与 $D_n$ 连续分别给 $(q+q')/\varepsilon_1=q''/\varepsilon_2$、$q-q'=q''$，解得 $q'=(\varepsilon_1-\varepsilon_2)q/(\varepsilon_1+\varepsilon_2)$ 与 $q''=2\varepsilon_2q/(\varepsilon_1+\varepsilon_2)$。[课件《静电场（二）》 · PDF 第 11–13 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=11)
- **接地球。** 球半径 $a$，实荷距球心 $b>a$，镜像与实荷同轴，$b'=a^2/b$、$q'=-aq/b$。把余弦定理分别用于球面点到两个源的距离，得 $R'=(a/b)R$，于是球面电位为零。孤立中性球再加中心电荷 $-q'$ 以满足球的总电荷约束，球面势随之为常数。[课件《静电场（二）》 · PDF 第 14–17 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=14)

<figure>

![接地平面的真实点电荷与镜像点电荷](/images/electromagnetics/plane-image.png)

<figcaption>接地平面的真实点电荷与镜像点电荷。来源 <a href="https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=6">课件《静电场（二）》 · PDF 第 6 页</a>。</figcaption>
</figure>

<figure>

![接地球的点电荷反演及球面距离关系](/images/electromagnetics/sphere-image.png)

<figcaption>接地球的点电荷反演及球面距离关系。来源 <a href="https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=14">课件《静电场（二）》 · PDF 第 14 页（图 1.7.3）</a>。</figcaption>
</figure>

### 圆柱镜像与两根平行圆柱

与接地圆柱平行的无限线电荷位于距轴 $b>a$ 处。反演线距轴 $a^2/b$，镜像线密度 $-\lambda$；叠加势为 $\lambda\ln(R'/R)/(2\pi\varepsilon)+C_0$。圆柱表面 $R'/R=a/b$，故 $C_0=\lambda\ln(b/a)/(2\pi\varepsilon)$。该参考下远处势趋于常数。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 45–50 页（第 1 章第 6 节，印刷页 35–40）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=45)

<figure>

![两根平行线电荷的等位圆族（图 1-40）](/images/electromagnetics/cylinder-image.png)

<figcaption>两根平行线电荷的等位圆族（图 1-40）。来源 <a href="https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=46">教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 46 页（印刷页 36，图 1-40）</a>。</figcaption>
</figure>

等半径 $a$、轴距 $d>2a$ 的双线，取圆心在 $x=\pm c$，$c=d/2$。两个电轴在 $x=\pm h$，其中 $h=\sqrt{c^2-a^2}$，因为每个圆心到两电轴的距离之积为 $(c-h)(c+h)=a^2$。设 $R_\pm$ 是到正、负电轴的距离，则 $\varphi=\lambda\ln(R_-/R_+)/(2\pi\varepsilon)$。在正圆柱最外点 $x=c+a$，距离比 $(c+a+h)/(c+a-h)=(c+h)/a$。另一圆柱比值互逆，所以电压是正极电位的两倍。

$$
U=\frac{\lambda}{\pi\varepsilon}\operatorname{arcosh}\frac{d}{2a},
\qquad C'=\frac{\pi\varepsilon}{\operatorname{arcosh}(d/2a)}.
$$

<span class="hl-warn">电轴落在导体内部，电位叠加式只用于导体外的求解域。</span> 两柱半径不等时可联立两个圆心的反演距离乘积条件，再由两边界电势差确定 $\lambda$。[课件《静电场（二）》 · PDF 第 18–24 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=18)

<figure>

![平行圆柱的等效电轴及几何定位](/images/electromagnetics/twin-wire-axis.png)

<figcaption>平行圆柱的等效电轴及几何定位。来源 <a href="https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=21">课件《静电场（二）》 · PDF 第 21 页（图 1.7.15）</a>。</figcaption>
</figure>

## 1.6 电容和部分电容

电容四步法：先假定两极各带 $\pm Q$；由对称性或边值问题求场；从正极向负极沿路径积分 $\mathbf E$ 得 $U$；以 $C=Q/U$ 消掉假定的 $Q$。同轴几何中取内外半径 $a,b$、长度 $\ell$，忽略端部。代入 $E_s=Q/(2\pi\varepsilon\ell s)$ 得 $U=Q\ln(b/a)/(2\pi\varepsilon\ell)$，故 $C'=2\pi\varepsilon/\ln(b/a)$。同心球的径向面积改为 $4\pi r^2$，得 $C=4\pi\varepsilon ab/(b-a)$。[课件《静电场（二）》 · PDF 第 25–26 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=25) · [课件《恒定电场》 · PDF 第 18 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=18)

<figure>

![同轴电缆的内外导体与介质](/images/electromagnetics/coaxial-capacitance.png)

<figcaption>同轴电缆的内外导体与介质。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=18">课件《恒定电场》 · PDF 第 18 页（图 2.5.1）</a>。</figcaption>
</figure>

多导体先选参考导体 0。设 $\boldsymbol\varphi=P\mathbf Q$，用逐次独立施加电荷取得电位系数 $P$，求逆 $K=P^{-1}$ 得 $\mathbf Q=K\boldsymbol\varphi$，再由 $C_{ij}=-K_{ij}$（$i\ne j$ 对应互有部分电容）与 $C_{i0}=\sum_jK_{ij}$ 得支路。最后以 $Q_i=C_{i0}\varphi_i+\sum_{j\ne i}C_{ij}(\varphi_i-\varphi_j)$ 复核。浮置导体用指定总电荷关合方程，接地导体则固定电位，两者对应的等效电容可不同。[课件《静电场（二）》 · PDF 第 26–33 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=26)

<figure>

![双线对地的部分电容网络](/images/electromagnetics/partial-capacitance.png)

<figcaption>双线对地的部分电容网络。来源 <a href="https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=30">课件《静电场（二）》 · PDF 第 30 页（图 1.8.4）</a>。</figcaption>
</figure>

## 1.7 静电能与虚位移

线性、随建场缓慢变化的介质中，将源从零按同一比例增至最终值，对建场功积分得 $W_e=\frac12\sum_iQ_i\varphi_i$（导体系统），或 $W_e=\frac12\int_V\mathbf E\cdot\mathbf D\,\mathrm dV$（全场能量）。后式可从 $\nabla\cdot(\varphi\mathbf D)=\mathbf D\cdot\nabla\varphi+\varphi\rho_{\mathrm f}$ 积分得到，截断场域时须保留边界项。[课件《静电场（二）》 · PDF 第 34–39 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=34)

广义位移 $x$ 正向先由自己规定。隔离极板时 $Q$ 固定，$F_x=-\partial W_e/\partial x|_Q$。接恒压源时，$\mathrm dW_{\mathrm{源}}=U\,\mathrm dQ=U^2\mathrm dC$，储能只增加其中一半，故 $F_x=+\partial(CU^2/2)/\partial x|_U$。以平行板间距 $x$ 为位移，$C=\varepsilon A/x$，两种约束均给 $F_x=-\varepsilon A E^2/2$，表示吸引。[课件《静电场（二）》 · PDF 第 40–45 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=40)

<figure>

![平行板间距的虚位移方向](/images/electromagnetics/plate-force.png)

<figcaption>平行板间距的虚位移方向。来源 <a href="https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=42">课件《静电场（二）》 · PDF 第 42 页（图 1.9.5）</a>。</figcaption>
</figure>

## 本章作业与解析

### 1-A 两根接地平板间的电荷层

无限大板在 $x=0,d$ 且均接地。均匀介质 $\varepsilon$ 中 $x=b$（$0<b<d$）有薄电荷层 $\sigma_0$。求两区的电位和场。来源 [《工程电磁场课程教学习题课》 · 第一章例 3](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)。

<details>
<summary>展开推导</summary>

两区无体电荷，势为一次函数。用边界值写成 $\varphi_1=A x,\ \varphi_2=B(d-x)$。势连续给 $Ab=B(d-b)$。取法向 $+\mathbf e_x$，$D_{2x}-D_{1x}=\varepsilon(B+A)=\sigma_0$，故 $A=\sigma_0(d-b)/(\varepsilon d)$、$B=\sigma_0 b/(\varepsilon d)$。分别取负梯度得 $E_{1x}=-A$ 与 $E_{2x}=B$。夹层为正电荷时，场在两侧均指向各自接地板。

</details>

### 1-B 固定电压下的介质拉入

平行板宽 $w$、长 $L$、间距 $d$，板间维持电压 $U$。介电常数为 $\varepsilon$ 的无耗介质板填满间距并伸入长度 $x$，余下区域介电常数 $\varepsilon_0$。忽略边缘场，求介质沿增大 $x$ 的力。改编自 [《工程电磁场课程教学习题课》 · 第一章介质块受力例题](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)。

<details>
<summary>展开推导</summary>

两区域并联，$C(x)=w[\varepsilon x+\varepsilon_0(L-x)]/d$。固定 $U$ 时，$F_x=(U^2/2)\mathrm dC/\mathrm dx=wU^2(\varepsilon-\varepsilon_0)/(2d)$。若两种介质相同，$C$ 随 $x$ 不变，力为零；通常 $\varepsilon>\varepsilon_0$，介质被拉入极板间。

</details>
