# 期末核心公式与定理速查表

> 公式采用本课程的场量约定。界面法向从区域 1 指向 2；球极角 $\theta$ 从 $+z$ 量起，圆柱径向记为 $s$；正弦场用 $e^{j\omega t}$ 有效值相量。[《2023 电磁场总复习》 · 四部分复习提纲](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [课件《绪论与矢量分析》 · PDF 第 9–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9) · [课件《时变电磁场》 · PDF 第 19–21 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=19)

## 考前单页提要

打印时可优先选首页复看此提要。完整算子和适用条件在后续各表。

| 求解对象 | 起式与方向核对 |
| --- | --- |
| 对称静电场 | 先判球/柱/面对称，再写 $\iint\mathbf D\cdot\mathrm d\mathbf S=Q_{\mathrm f}$，最后逐区除以有效面积及 $\varepsilon$。 |
| 恒定电场 | $\nabla\cdot\mathbf J=0,\ \mathbf J=\gamma\mathbf E$。先解 $J_n$，再用 $D_{2n}-D_{1n}$ 求面电荷。 |
| 对称磁场 | $\oint\mathbf H\cdot\mathrm d\boldsymbol\ell=I_{\mathrm f}$，有向包围电流决定环量。薄磁通带仅与部分内导体电流交链。 |
| 时变场 | $\nabla\times\mathbf E=-\partial_t\mathbf B$、$\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D$。相量法把 $\partial_t$ 换成 $j\omega$。 |
| 端口计算 | $C=Q/U,\ G=I/U,\ L=\Psi/I,\ M=\Psi_{21}/I_1$。带撇号的场参数按单位长度。 |
| 力与能流 | 固定 $Q,\Psi$ 对场能取负导数；固定 $U,I$ 对共能取正导数。瞬时 $\mathbf S=\mathbf E\times\mathbf H$，平均用 $\operatorname{Re}(\dot{\mathbf E}\times\dot{\mathbf H}^{*})$。 |

## 正交坐标算子

写 $\partial_i$ 表示对坐标 $q_i$ 求偏导。表中 $F_i$ 按单位基底取分量；循环下标 $(i,j,k)$ 分别为 $(1,2,3),(2,3,1),(3,1,2)$。[课件《绪论与矢量分析》 · PDF 第 20–21 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=20) · [课件《绪论与矢量分析》 · PDF 第 27–28 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=27) · [课件《绪论与矢量分析》 · PDF 第 33–41 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=33)

| 直角 $(x,y,z)$ | 圆柱 $(s,\phi,z)$ | 球 $(r,\theta,\phi)$ |
| --- | --- | --- |
| $h=(1,1,1)$ | $h=(1,s,1)$ | $h=(1,r,r\sin\theta)$ |
| $\mathrm dV=\mathrm dx\,\mathrm dy\,\mathrm dz$ | $\mathrm dV=s\,\mathrm ds\,\mathrm d\phi\,\mathrm dz$ | $\mathrm dV=r^2\sin\theta\,\mathrm dr\,\mathrm d\theta\,\mathrm d\phi$ |

| 算子 | 三种坐标共用的尺度因子式 |
| --- | --- |
| 梯度分量 | $(\nabla u)_i=h_i^{-1}\partial_i u$ |
| 散度 | $\nabla\cdot\mathbf F=\sum_i\partial_i(h_jh_kF_i)/(h_1h_2h_3)$ |
| 旋度分量 | $(\nabla\times\mathbf F)_i=[\partial_j(h_kF_k)-\partial_k(h_jF_j)]/(h_jh_k)$ |
| 标量拉普拉斯 | $\nabla^2u=\sum_i\partial_i[(h_jh_k/h_i)\partial_i u]/(h_1h_2h_3)$ |

为便于直接代入，下列三组式的圆括号内顺序与各自基底一致。用 $\mathbf C=\nabla\times\mathbf F$。

**直角坐标**

$$
\begin{aligned}
\nabla u&\ \leftrightarrow\ (\partial_xu,\partial_yu,\partial_zu),\\
\nabla\cdot\mathbf F&=\partial_xF_x+\partial_yF_y+\partial_zF_z,\\
C_x&=\partial_yF_z-\partial_zF_y,\\
C_y&=\partial_zF_x-\partial_xF_z,\\
C_z&=\partial_xF_y-\partial_yF_x,\\
\nabla^2u&=\partial_x^2u+\partial_y^2u+\partial_z^2u .
\end{aligned}
$$

**圆柱坐标**

$$
\begin{aligned}
\nabla u&\ \leftrightarrow\ (\partial_su,s^{-1}\partial_\phi u,\partial_zu),\\
\nabla\cdot\mathbf F&=s^{-1}\partial_s(sF_s)+s^{-1}\partial_\phi F_\phi+\partial_zF_z,\\
C_s&=s^{-1}\partial_\phi F_z-\partial_zF_\phi,\\
C_\phi&=\partial_zF_s-\partial_sF_z,\\
C_z&=s^{-1}[\partial_s(sF_\phi)-\partial_\phi F_s],\\
\nabla^2u&=s^{-1}\partial_s(s\partial_su)+s^{-2}\partial_\phi^2u+\partial_z^2u .
\end{aligned}
$$

**球坐标**

$$
\begin{aligned}
\nabla u&\ \leftrightarrow\ \left(\partial_ru,\frac{\partial_\theta u}{r},
  \frac{\partial_\phi u}{r\sin\theta}\right),\\
\nabla\cdot\mathbf F&=\frac{\partial_r(r^2F_r)}{r^2}
 +\frac{\partial_\theta(\sin\theta F_\theta)+\partial_\phi F_\phi}{r\sin\theta},\\
C_r&=\frac{\partial_\theta(\sin\theta F_\phi)-\partial_\phi F_\theta}{r\sin\theta},\\
C_\theta&=\frac{(\partial_\phi F_r)/\sin\theta-\partial_r(rF_\phi)}{r},\\
C_\phi&=\frac{\partial_r(rF_\theta)-\partial_\theta F_r}{r},\\
\nabla^2u&=\frac{\partial_r(r^2\partial_ru)}{r^2}
 +\frac{\partial_\theta(\sin\theta\partial_\theta u)}{r^2\sin\theta}
 +\frac{\partial_\phi^2u}{r^2\sin^2\theta}.
\end{aligned}
$$

高斯散度定理将 $\iiint_V\nabla\cdot\mathbf F\,\mathrm dV$ 变为 $\iint_{\partial V}\mathbf F\cdot\mathrm d\mathbf S$；斯托克斯定理将 $\iint_S\nabla\times\mathbf F\cdot\mathrm d\mathbf S$ 变为 $\oint_{\partial S}\mathbf F\cdot\mathrm d\boldsymbol\ell$。由整体边界和局部散度、旋度定场时，检查奇点与区域连通性。[课件《绪论与矢量分析》 · PDF 第 24–28 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=24) · [课件《绪论与矢量分析》 · PDF 第 30–41 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=30)

## 四类场对照

下表的 $\rho_{\mathrm f}$ 为自由体电荷密度，$\sigma_{\mathrm f}$ 为自由面电荷密度，$\mathbf J$ 为自由电流密度，$\mathbf K_{\mathrm f}$ 为自由面电流密度。[课件《静电场（一）》 · PDF 第 63–69 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=63) · [课件《恒定电场》 · PDF 第 9–15 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=9) · [课件《恒定磁场》 · PDF 第 26–29 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=26) · [课件《时变电磁场》 · PDF 第 8–9 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=8)

| 场 | 源和旋度条件 | 边界条件 | 位与本构 |
| --- | --- | --- | --- |
| 静电场 | $\nabla\cdot\mathbf D=\rho_{\mathrm f}$，$\nabla\times\mathbf E=0$ | $\Delta D_n=\sigma_{\mathrm f}$，$\Delta\mathbf E_t=0$ | $\mathbf E=-\nabla\varphi$，$\mathbf D=\varepsilon\mathbf E$ |
| 恒定电场（电源外） | $\nabla\cdot\mathbf J=0$，$\nabla\times\mathbf E=0$ | $\Delta J_n=0$，$\Delta\mathbf E_t=0$ | $\mathbf E=-\nabla\varphi$，$\mathbf J=\gamma\mathbf E$ |
| 恒定磁场 | $\nabla\cdot\mathbf B=0$，$\nabla\times\mathbf H=\mathbf J$ | $\Delta B_n=0$，$\mathbf n\times\Delta\mathbf H=\mathbf K_{\mathrm f}$ | $\mathbf B=\nabla\times\mathbf A=\mu\mathbf H$；无自由电流的单连通域可用 $\varphi_m$ |
| 时变电磁场 | 电、磁分别有高斯约束；两条旋度式含感应项和全电流 | $\Delta D_n=\sigma_{\mathrm f}$，$\Delta B_n=0$；$\Delta\mathbf E_t=0$，$\mathbf n\times\Delta\mathbf H=\mathbf K_{\mathrm f}$ | $\mathbf E=-\nabla\varphi-\partial_t\mathbf A$，$\mathbf B=\nabla\times\mathbf A$ |

## 高斯定理、镜像与静电比拟

线性介质中对最终电荷分布积分，电通量管压力取大小。（课件《静电场（二）》PDF 第 35–44 页）

<div class="hl-key hl-formula">

**静电能**

$$
W_e=\tfrac12\int\varphi\,\mathrm dq
$$

**电通量管张力**

$$
f_e=\tfrac12\mathbf D\cdot\mathbf E
$$

</div>

**高斯三步法**。① 判电荷、介质与边界共同具有的对称性。② 写封闭通量与实际包围电荷，球用 $4\pi r^2D_r$，柱用 $2\pi s\ell D_s$。③ 逐区求场，检查法向跃变量。例：均匀带电球内外 $E_r$ 分别与 $r$、$r^{-2}$ 成比例；无限线荷 $E_s=\lambda/(2\pi\varepsilon s)$。[课件《静电场（一）》 · PDF 第 14–19 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=14)

| 镜像构型 | 镜像量与有效区 |
| --- | --- |
| 点荷距接地平面 $h$ | $-q$，镜像在界面另一侧 $h$ 处。同侧叠加两项。 |
| 点荷对介质平面 | 入射侧用 $q'=q(\varepsilon_1-\varepsilon_2)/(\varepsilon_1+\varepsilon_2)$；透射侧在实源位置用 $q''=2\varepsilon_2q/(\varepsilon_1+\varepsilon_2)$。 |
| 点荷距接地球心 $b>a$ | $q'=-aq/b$，球心到镜像 $a^2/b$。孤立中性球另加中心补偿电荷 $-q'$。 |
| 线荷距接地圆柱轴 $b>a$ | $\lambda'=-\lambda$，镜像轴距 $a^2/b$，由圆柱零位确定势的加性常数。 |
| 等半径 $a$ 双线，中心距 $d$ | 两轴在 $x=\pm\sqrt{(d/2)^2-a^2}$；外部势为 $\lambda\ln(R_-/R_+)/(2\pi\varepsilon)$。 |
| 平行线流对磁介质平面 | 源侧 $I'=I(\mu_2-\mu_1)/(\mu_1+\mu_2)$，透射侧 $I''=2\mu_1I/(\mu_1+\mu_2)$；高 $\mu_2$ 极限为同向反射。 |

对照 [课件《静电场（二）》 · PDF 第 5–24 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=5) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 45–50 页（第 1 章第 6 节，印刷页 35–40）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=45) · [课件《恒定磁场》 · PDF 第 45–47 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=45)

| 静电比拟的静电量 | 传导量 | 适用条件 |
| --- | --- | --- |
| $\varphi,\mathbf E$ | 相同的 $\varphi,\mathbf E$ | 电极几何、电压和边界条件对应。 |
| $\varepsilon,\mathbf D,Q$ | $\gamma,\mathbf J,I$ | 两场分别无自由体电荷、无体电流源。 |
| $C$、部分 $C_{ij}$ | $G$、部分 $G_{ij}$ | 全部介质有同一 $\gamma_i/\varepsilon_i$ 时，电导按该比值缩放电容。 |
| $D_n=0$ 或连续 | $J_n=0$ 或连续 | 分别对应绝缘边界与两导电介质的分界。 |

对于实际漏电介质，$\sigma_{\mathrm f}=J_n(\varepsilon_2/\gamma_2-\varepsilon_1/\gamma_1)$，两侧电导率均为正。折射角相对法线时，$\tan\theta_1/\tan\theta_2$ 在无面源条件下分别为 $\varepsilon_1/\varepsilon_2$、$\gamma_1/\gamma_2$ 或 $\mu_1/\mu_2$。[课件《恒定电场》 · PDF 第 10–17 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=10) · [课件《静电场（一）》 · PDF 第 65–69 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=65) · [课件《恒定磁场》 · PDF 第 27–28 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=27)

## 典型几何中的电容、电导和电感

深埋球用半径 $a$，细长直立管用长度 $l$ 和直径 $d$。截线法向位于电流面内。土壤对空气取 $I'=I, I''=0$。（课件《恒定电场》PDF 第 4–5、12–17、24–25 页）

<div class="hl-key hl-formula">

**体电流密度**

$$
\mathbf J=\rho\mathbf v
$$

**面电流密度**

$$
\mathbf K=\sigma\mathbf v
$$

**截线电流**

$$
I=\int_l K_n\,\mathrm dl
$$

**电位连续**

$$
\varphi_1=\varphi_2
$$

**法向电流连续**

$$
\gamma_1\partial_n\varphi_1=\gamma_2\partial_n\varphi_2
$$

**镜像电流**

$$
I'=\frac{\gamma_1-\gamma_2}{\gamma_1+\gamma_2}I
$$

**透射电流**

$$
I''=I-I'
$$

**球形电极接地电阻**

$$
R_a=\frac1{4\pi\gamma a}
$$

**管形电极接地电阻**

$$
R_l\approx\frac{\ln(4l/d)}{2\pi\gamma l}
$$

</div>

下表默认线性、各向同性，忽略几何端部或边缘。$a,b$ 表示内、外半径，$\ell$ 表示有效长度。[课件《静电场（二）》 · PDF 第 25–33 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=25) · [课件《恒定电场》 · PDF 第 17–26 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=17) · [课件《恒定磁场》 · PDF 第 48–56 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=48)

| 模型 | 结果 | 条件 |
| --- | --- | --- |
| 平行板，面积 $A$、距 $d$ | $C=\varepsilon A/d,\ G=\gamma A/d$ | 均匀填充。 |
| 同轴圆柱 | $C'=2\pi\varepsilon/\ln(b/a)$，$G'=2\pi\gamma/\ln(b/a)$ | 单位长度、均匀夹层。 |
| 两等半径圆柱 | $C'=\pi\varepsilon/\operatorname{arcosh}(d/2a)$，$G'=(\gamma/\varepsilon)C'$ | 平行、轴距 $d>2a$，均匀无限域。 |
| 同心球 | $C=4\pi\varepsilon ab/(b-a)$，$G=4\pi\gamma ab/(b-a)$ | 均匀填充；$b\to\infty$ 得孤立球。 |
| 地表半球 | $G=2\pi\gamma a$，$U_{\mathrm{step}}=\dfrac{I}{2\pi\gamma}\dfrac{\ell_s}{r(r+\ell_s)}$ | 均质半空间，$\ell_s$ 为径向跨距，$r\ge a$。 |
| 圆线与同轴外部电感 | $L'_{\mathrm{in}}=\mu_{\mathrm i}/(8\pi)$，$L'_{\mathrm{out}}=\mu_{\mathrm o}\ln(b/a)/(2\pi)$ | 实心内导体直流均匀；外导体薄壁回流。 |
| 理想长螺线管 | $L=\mu N^2A/\ell$ | 长度远大于横向尺寸。 |
| 直导线和矩形 $N$ 匝线圈 | $M=\pm\mu N\ell\ln(b/a)/(2\pi)$ | 平行两边长 $\ell$、距长线 $a,b$，符号由法向定。 |

$C=Q/U$ 的四步为假定 $Q$、求 $\mathbf E$、积分得 $U$、取比；$G=I/U$ 可用同一程序换成电流通量。多端口部分量由导纳或感应系数矩阵求，互有支路为负的非对角元，对参考导体的支路为行和。[课件《静电场（二）》 · PDF 第 26–33 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=26) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 97–101 页（第 2 章第 4 节，印刷页 87–91）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=97)

## 恒定磁场与磁路

真空用磁感应强度，介质用磁场强度计自由电流。磁化表面取外法向。磁路节点按流出计正，回路按绕向计安匝。[第 3 章 §3.1–3.2、§3.6](./ch03-magnetostatics)

<div class="hl-key hl-formula">

**安培力定律**

$$
\mathbf F=\oint_l I\,\mathrm d\boldsymbol\ell\times\mathbf B
$$

**真空安培环路定律**

$$
\oint_L\mathbf B\cdot\mathrm d\boldsymbol\ell=\mu_0\sum_k I_k,\quad\nabla\times\mathbf B=\mu_0\mathbf J
$$

**介质安培环路定律**

$$
\oint_L\mathbf H\cdot\mathrm d\boldsymbol\ell=\sum_k I_k,\quad\nabla\times\mathbf H=\mathbf J
$$

**体磁化电流密度**

$$
\mathbf J_M=\mathbf J_m=\nabla\times\mathbf M
$$

**面磁化电流密度**

$$
\mathbf J_{SM}=\mathbf K_m=\mathbf M\times\hat{\mathbf n}
$$

**磁动势**

$$
F_m=NI
$$

**磁阻**

$$
R_m=\frac{l}{\mu S}
$$

**磁路欧姆定律**

$$
\Phi=F_m/R_m
$$

**节点磁通守恒**

$$
\sum_i\Phi_i=0
$$

**回路磁压平衡**

$$
\sum_k H_k l_k=\sum_iN_iI_i
$$


</div>

## 麦克斯韦方程组与能流

沿用第 4 章记号，$\mathbf E_e$ 为局外场。恒定时净流出功率等于电源功率减去焦耳损耗。下式上点表示有效值，波浪号场量表示峰值。（课件《时变电磁场》PDF 第 16、19–20 页）

<div class="hl-key hl-formula">

**恒定场坡印亭定理**

$$
\oint_S\mathbf S\cdot\mathrm d\mathbf S=\int_V(\mathbf E_e\cdot\mathbf J-J^2/\gamma)\,\mathrm dV
$$

**复坡印亭矢量**

$$
\tilde{\mathbf S}=\dot{\mathbf E}\times\dot{\mathbf H}^*=\tfrac12\tilde{\mathbf E}\times\tilde{\mathbf H}^*
$$

</div>

<div class="hl-key hl-formula">

**全电流定律**

$$
\oint_L\mathbf H\cdot\mathrm d\boldsymbol\ell=\int_S(\mathbf J+\partial_t\mathbf D)\cdot\mathrm d\mathbf S
$$

**法拉第定律（固定回路）**

$$
\oint_L\mathbf E\cdot\mathrm d\boldsymbol\ell=-\int_S\partial_t\mathbf B\cdot\mathrm d\mathbf S
$$

**磁通连续性原理**

$$
\oint_S\mathbf B\cdot\mathrm d\mathbf S=0
$$

**电位移高斯定理**

$$
\oint_{\partial V}\mathbf D\cdot\mathrm d\mathbf S=\int_V\rho_{\rm f}\,\mathrm dV
$$

</div>

| 微分形式 | $e^{j\omega t}$ 相量形式 |
| --- | --- |
| $\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D$ | $\nabla\times\dot{\mathbf H}=\dot{\mathbf J}+j\omega\dot{\mathbf D}$ |
| $\nabla\times\mathbf E=-\partial_t\mathbf B$ | $\nabla\times\dot{\mathbf E}=-j\omega\dot{\mathbf B}$ |
| $\nabla\cdot\mathbf B=0$ | $\nabla\cdot\dot{\mathbf B}=0$ |
| $\nabla\cdot\mathbf D=\rho_{\mathrm f}$ | $\nabla\cdot\dot{\mathbf D}=\dot\rho_{\mathrm f}$ |

固定回路用积分式；有运动边界时 $\mathcal E=\oint(\mathbf E+\mathbf v\times\mathbf B)\cdot\mathrm d\boldsymbol\ell=-\mathrm d\Phi/\mathrm dt$。线性无色散媒质的瞬时功率式为 $\nabla\cdot(\mathbf E\times\mathbf H)=-\mathbf J\cdot\mathbf E-\partial_t(w_e+w_m)$，实数本构时有效值复能流为 $\tilde{\mathbf S}=\dot{\mathbf E}\times\dot{\mathbf H}^*$。[课件《时变电磁场》 · PDF 第 3–9 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=3) · [课件《时变电磁场》 · PDF 第 15–23 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=15)

### 正弦动态位与自由空间短电流元

取有效值相量，$\beta=2\pi/\lambda$。似稳近似要求传播相移很小，短电流元按均匀电流计算。[第 4 章 §4.5](./ch04-time-varying-fields)

<div class="hl-key hl-formula">

**复数达朗贝尔方程（磁矢位）**

$$
\nabla^2\dot{\mathbf A}+\beta^2\dot{\mathbf A}=-\mu\dot{\mathbf J}
$$

**复数达朗贝尔方程（电位）**

$$
\nabla^2\dot\varphi+\beta^2\dot\varphi=-\dot\rho/\varepsilon
$$

**似稳条件**

$$
\beta r\ll1,\quad r\ll\lambda
$$

**电偶极子辐射电阻**

$$
R_r=80\pi^2(\Delta l/\lambda)^2
$$


</div>

## 虚位移与符号防错

均匀无界介质中，磁矢位积分按体、面、线源择一。方括号表示区域 2 减区域 1，标量磁位取无自由面电流且参考一致的情形。电、磁通量管应力均取大小。（课件《恒定磁场》PDF 第 10、29–31、38–40、59–65 页）

<div class="hl-key hl-formula">

**磁力线微分方程**

$$
\mathbf B\times\mathrm d\boldsymbol\ell=\mathbf0
$$

**磁偶极转矩**

$$
\mathbf T=\mathbf m\times\mathbf B
$$

**体电流磁矢位**

$$
\frac{4\pi}\mu\mathbf A=\int_V\frac{\mathbf J}R\,\mathrm dV
$$

**面电流磁矢位**

$$
\frac{4\pi}\mu\mathbf A=\int_S\frac{\mathbf K}R\,\mathrm dS
$$

**线电流磁矢位**

$$
\frac{4\pi}\mu\mathbf A=\int_l\frac{I\,\mathrm d\boldsymbol\ell}R
$$

**磁矢位边界条件**

$$
\mathbf A_1=\mathbf A_2,\quad\mathbf n\times[\mu^{-1}\nabla\times\mathbf A]=\mathbf K_{\rm f}
$$

**磁标位边界条件**

$$
[\varphi_m]=0,\quad[\mu\partial_n\varphi_m]=0
$$

**磁通管张力与磁能密度**

$$
f_m=w_m=\tfrac12\mathbf H\cdot\mathbf B=\frac{B^2}{2\mu}
$$

</div>

| 约束 | 固定的量 | 线性系统广义力 |
| --- | --- | --- |
| 静电隔离 | $Q$ | $F_x=-\partial_x[Q^2/(2C)]\big\rvert_Q$ |
| 静电接恒压源 | $U$ | $F_x=+\partial_x[CU^2/2]\big\rvert_U$ |
| 磁场固定磁链 | $\Psi$ | $F_x=-\partial_x[\Psi^2/(2L)]\big\rvert_\Psi$ |
| 磁场固定电流 | $I$ | $F_x=+\partial_x[LI^2/2]\big\rvert_I$ |
| 双回路固定电流 | $I_1,I_2$ | $F_x=I_1^2L_1'/2+I_2^2L_2'/2+I_1 I_2 M'$，此处撇号为对 $x$ 求导。 |

<span class="hl-warn">先写广义位移的正方向。</span> $x$ 为极板间距或气隙宽时，吸引力给 $F_x<0$。还应检查：

- 取电位差时用 $\varphi(A)-\varphi(B)=\int_A^B\mathbf E\cdot\mathrm d\boldsymbol\ell$。折射角相对法线，互感符号随任一个回路参考方向翻转。
- 界面跳量一律按“侧 2 减侧 1”。回路正向与曲面法向成右手关系，封闭面法向朝外。
- 计算复功率时取磁场相量的共轭。有效值直接相乘，峰值相量的乘积须乘 $1/2$。
- 线性系统固定源量才能使用表中的二次能量。能量有多个回路时须保留互感项；磁链 $\Psi$ 已计匝数。

对照 [课件《静电场（二）》 · PDF 第 40–45 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=40) · [课件《恒定磁场》 · PDF 第 58–65 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=58) · [课件《时变电磁场》 · PDF 第 15–23 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=15)
