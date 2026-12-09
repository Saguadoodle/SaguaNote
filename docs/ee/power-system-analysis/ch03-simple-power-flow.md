# 第 3 章 简单电力系统潮流计算

潮流计算给定电源和负荷工况，求母线电压幅值、相角、支路功率及损耗。本章以三相总功率和线电压为有名值计算口径，支路统一按箭头方向记功率，负荷取吸收为正。各分册按 PDF 页序引用，第 1 部分 B 前段复习 A 末段的开式网，第 2 部分 B 承接 A 的闭式网。

## 电压降落、电压损耗与电压偏移

若串联支路 $Z=R+jX$ 的受端功率为 $S_2=P_2+jQ_2$，取受端线电压相量 $\dot U_2$ 为参考。用等效电流 $\dot I_{\rm eq}=\sqrt3\dot I_{\rm phase}=S_2^*/\dot U_2^*$，欧姆定律给出

$$
\begin{aligned}
\dot U_1-\dot U_2
 &=Z\,\frac{S_2^*}{\dot U_2^*}
   =\frac{(R+jX)(P_2-jQ_2)}{U_2}\\
 &=\frac{P_2R+Q_2X}{U_2}
   +j\frac{P_2X-Q_2R}{U_2}
   =\Delta U+j\delta U .
\end{aligned}
$$

<figure>

![串联阻抗的电压降落相量与首末端电压](/images/power-system-analysis/ch03/voltage-phasors.png)

<figcaption>图 3-1　串联元件两端的电压相量。来源 03-1《简单电力系统潮流计算》第 1 部分 A，PDF p.8。</figcaption>
</figure>

| 量 | 计算 | 含义 |
| --- | --- | --- |
| 电压降落 | $\dot U_1-\dot U_2$ | 两端相量之差，含纵分量 $\Delta U$ 和横分量 $\delta U$ |
| 电压损耗 | $U_1-U_2$ | 两端幅值之差，小相角且纵分量相对较小时近似为 $\Delta U$ |
| 电压偏移率 | $(U-U_N)/U_N$ | 单个节点相对额定电压的偏差 |

准确的送端幅值 $U_1=\sqrt{(U_2+\Delta U)^2+\delta U^2}$，相角差 $\theta_{12}=\operatorname{atan2}(\delta U,U_2+\Delta U)$。高压线路通常 $X\gg R$，且在常见功率因数和较小相角下，$QX$ 主要影响幅值、$PX$ 主要影响相角。配电线路 $R$ 较大时应保留 $PR$。

[03-1_第3章_简单电力系统潮流计算_第1部分A PDF p.6–21](https://drive.google.com/file/d/1ZVJ3h79IsWaZf6A5lgLLSy3IeNMe1CAl/view) · [韦钢《电力系统分析基础》第 2 版 §3.2](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 线路与变压器的功率损耗

串联阻抗上的损耗为 $\Delta S_Z=3I_{\rm phase}^2Z=Z|S_2|^2/U_2^2$。若已知的是串联支路首端功率，同样可用首端的 $|S_1|^2/U_1^2$，两式都等于 $3I_{\rm phase}^2$。对接地导纳 $Y=G+jB$，支路吸收功率为 $\Delta S_Y=U^2Y^*=U^2(G-jB)$。因此线路充电的无功是负吸收，变压器励磁支路 $G_T-jB_T$ 的无功是正吸收。

线路 $\Pi$ 型应先把受端充电功率加到受端负荷，得串联支路受端功率；然后加串联损耗；最后用送端电压计算送端充电功率，得到从送端母线输入的功率。变压器按折算电压侧处理串联阻抗与励磁支路，理想变压器保持两侧复功率相同。归到同一侧时，不能混用折算前电压与折算后阻抗。

[03-1_第3章_简单电力系统潮流计算_第1部分A PDF p.22–34](https://drive.google.com/file/d/1ZVJ3h79IsWaZf6A5lgLLSy3IeNMe1CAl/view) · [韦钢《电力系统分析基础》第 2 版 §3.2](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 辐射形开式网的回代和前推

先画一相等值图，按功率方向编号。以额定电压初始化未知节点，把每条并联导纳的功率用当前母线电压计算并加到该节点的负荷，此和为运算负荷。对含不同电压等级的网络，每经过一台理想变压器都要换算电压幅值，或统一折算后计算，再恢复实际线电压。

| 已知条件 | 回代与前推步骤 |
| --- | --- |
| 末端 $\dot U,S$ | 从末端并联支路开始，加支路损耗和沿途负荷，用电压降落式逐段求上游 $\dot U$ 和功率。单一路径且末端数据齐全时可直接计算 |
| 首端 $\dot U$、节点负荷 $S$ | 用当前电压从叶节点回代支路功率，再从电源向下游前推电压。以前推的新电压更新并联功率和损耗 |
| 首端 $\dot U,S$ | 从送端母线功率扣除本端并联功率，以串联首端电流求末端电压，再扣除损耗与末端并联功率，得到可供下游的功率 |
| 给定两端电压相量 | 根据两端电压差求 $I_{\rm eq}=(\dot U_1-\dot U_2)/Z$，再求两端注入。若只给两端幅值，还须有功率、相角或可调参数条件来闭合方程 |

可用电流形式前推：先由回代获得支路等效电流，再令 $\dot U_j^{(k+1)}=\dot U_i^{(k+1)}-Z_{ij}\dot I_{{\rm eq},ij}^{(k)}$。以最大电压变化和功率不平衡同时校核收敛。重载、电压过低或电压相关负荷较强时，需检查迭代收敛和运行约束。

[03-1_第3章_简单电力系统潮流计算_第1部分A PDF p.35–44](https://drive.google.com/file/d/1ZVJ3h79IsWaZf6A5lgLLSy3IeNMe1CAl/view) · [03-2_第3章_简单电力系统潮流计算_第1部分B PDF p.3–25](https://drive.google.com/file/d/17F2f9ekzpSi5VvUrJ5eU_fsCDrbwfNjw/view) · [韦钢《电力系统分析基础》第 2 版 §3.3](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 两端供电、闭式环网与功率分点

设路径 A 到 B 含多个负荷节点 $i$，$Z_{Ai},Z_{iB}$ 是沿路径的两段阻抗，$Z_\Sigma=Z_{Ai}+Z_{iB}$。用额定电压 $U_N$ 近似各点幅值，先忽略损耗求初步分布。设 $\dot I_A$ 是从 A 流入路径的等效电流，过负荷 $i$ 后电流减去 $S_i^*/U_N$。沿路列电压差可得
$$
\dot U_A-\dot U_B=Z_\Sigma\dot I_A-\sum_i Z_{iB}\frac{S_i^*}{U_N}.
$$
解出 $\dot I_A$，乘共轭并用 $S_A\simeq U_N\dot I_A^*$，得到
$$
S_A\simeq
\sum_i S_i\frac{Z_{iB}^*}{Z_\Sigma^*}
+U_N\frac{(\dot U_A-\dot U_B)^*}{Z_\Sigma^*},
\qquad S_B\simeq\sum_iS_i-S_A.
$$

第一项是基本分布，第二项是由两端电势差产生的循环功率，A、B 端的循环项互为相反数。普通环网可在同一电源点拆开成两端电压相同的网络，循环项为零。若各段 $X/R$ 相等，则阻抗的相位相同，初步分布系数可用任一同类参数的长度加权比表示。

<figure>

![两端供电网络中有功与无功在不同母线形成分点](/images/power-system-analysis/ch03/power-division.png)

<figcaption>图 3-2　支路功率反向与功率分点。来源 03-3《简单电力系统潮流计算》第 2 部分 A，PDF p.10。</figcaption>
</figure>

沿 A 到 B 按 $S_{\rm 下游}=S_{\rm 上游}-S_{\rm 负荷}$ 扫描，流向从两侧汇入的节点为功率分点。有功与无功可分别换向。分点不重合时，课件要求选择电压较低点进行电压校核，手算常以无功分点作为拆分候选。拆分处两侧负荷应按初步流入量分摊，再对两侧开式网计入损耗，复核公共点电压和功率是否闭合。

<figure>

![含变压器的环形网络例题所标出的支路潮流及各点电压](/images/power-system-analysis/ch03/ring-flow.png)

<figcaption>图 3-3　含变压器环网的潮流结果。来源 03-4《简单电力系统潮流计算》第 2 部分 B，PDF p.16，原图 3-25。</figcaption>
</figure>

若并联变压器变比不等，同一母线的电压折算到另一侧会得到不同的等效电势。沿选定方向将环路电势代数相加，在相同电压基准下有 $\dot I_{\rm cir}=\Delta\dot E/Z_\Sigma$。即使无外部负荷，也可有循环电流。不同电压等级因变压器连成的电磁环网，还要考察低压支路过载、无功环流和开环后的转供。环网自然分布由复阻抗决定，若用定电压近似最小化 $\sum R_{ij}|S_{ij}|^2/U_N^2$，经济分布由电阻决定。以两条并联通道为例，令 $S_2=S_D-S_1$，对 $P_1,Q_1$ 分别求极值，得 $R_1 S_1=R_2 S_2$。

[03-3_第3章_简单电力系统潮流计算_第2部分A PDF p.5–19](https://drive.google.com/file/d/17ENDkWJ6W9CnXArwdPFwT5o0l32YhL26/view) · [03-4_第3章_简单电力系统潮流计算_第2部分B PDF p.1–30](https://drive.google.com/file/d/1oNDAbaXpjAzO474EH4yRXeHzGzDiqyXA/view) · [韦钢《电力系统分析基础》第 2 版 §3.4–3.5](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 功率损耗与电能损耗

功率损耗为某一时刻的损耗，电能损耗是统计周期内的累积。若线路 $R$ 近似恒定，
$$
\Delta W=\int_0^T3R I(t)^2\,\mathrm dt
=\Delta P_{\max}\tau,\qquad
\tau=\int_0^T\left[\frac{I(t)}{I_{\max}}\right]^2\,\mathrm dt .
$$
损耗率为 $\Delta W/W_{\rm 供电}$。$\tau$ 是按电流平方折算的最大负荷损耗时间，可按实测负荷曲线或课件表值估算。降损措施包括就地无功补偿、优化运行方式、合理配置变压器及增大载流导体截面。估算变压器年损耗时还要计入投入期间的铁耗。

[03-5_第3章_简单电力系统潮流计算_第3部分 PDF p.2–13](https://drive.google.com/file/d/1SlwAMta_Q8hcmYKi6WhW_998j7ZkPxL6/view) · [韦钢《电力系统分析基础》第 2 版 §3.6](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 本章作业与解析

### 第 1 部分 A p.30 例：80 km 线路的送端状态

110 kV 线路长 80 km，$r_0=0.21\,\Omega/\mathrm{km}$、$x_0=0.409\,\Omega/\mathrm{km}$、$b_0=2.74\times10^{-6}\,\mathrm{S/km}$。受端为 $110\angle 0^\circ\,\mathrm{kV}$，负荷 10 MW、功率因数 0.95 滞后。求送端电压、送端功率并确定相量关系。忽略电导。

<figure>

![例题线路的两端充电支路、串联阻抗和各截面功率](/images/power-system-analysis/ch03/line-example.png)

<figcaption>图 3-4　80 km 线路算例的 Π 型等值。来源 03-1《简单电力系统潮流计算》第 1 部分 A，PDF p.30。</figcaption>
</figure>

1. $Z=16.8+j32.72\,\Omega$，$B/2=1.096\times10^{-4}\,\mathrm S$。负荷 $Q_D=10\tan(\arccos0.95)=3.287\,\mathrm{Mvar}$。扣去受端充电 $1.326\,\mathrm{Mvar}$，串联支路受端为 $10+j1.961\,\mathrm{MVA}$。
2. $\Delta U+j\delta U=2.110+j2.675\,\mathrm{kV}$。以受端相量在实轴为起点，依次向右画纵分量、向上画横分量，送端相量的末端在 $112.110+j2.675$，故 $\dot U_1=112.142\angle 1.367^\circ\,\mathrm{kV}$。
3. 串联损耗为 $(16.8+j32.72)(10^2+1.961^2)/110^2=0.144+j0.281\,\mathrm{MVA}$。送端充电为 $1.378\,\mathrm{Mvar}$，送端输入 $10.144+j0.863\,\mathrm{MVA}$。

[03-1_第3章_简单电力系统潮流计算_第1部分A PDF p.30](https://drive.google.com/file/d/1ZVJ3h79IsWaZf6A5lgLLSy3IeNMe1CAl/view)

### 第 1 部分 A p.33 作业（2）：恒阻抗负荷的末端电压

标幺送端 $\dot U_1=1\angle0^\circ$，线路 $Z=j0.3$，受端负荷 $P_D=0.5 U_2^2$、$Q_D=0.2 U_2^2$。求受端幅值与相角。

1. 负荷导纳 $Y_L=0.5-j0.2$，故 $\dot I=Y_L\dot U_2$。
2. $\dot U_1=[1+j0.3(0.5-j0.2)]\dot U_2=(1.06+j0.15)\dot U_2$。
3. $\dot U_2=1/(1.06+j0.15)=0.9341\angle-8.05^\circ$，代回电压方程可检查结果。

[03-1_第3章_简单电力系统潮流计算_第1部分A PDF p.33](https://drive.google.com/file/d/1ZVJ3h79IsWaZf6A5lgLLSy3IeNMe1CAl/view)

### 第 2 部分 B 例 3-3：在含变压器的环网中定位功率分点

取课件例 3-3 的环网计算阶段。环网为 A–B–C–A，电源 A 为 $231\angle0^\circ\,\mathrm{kV}$，基准线电压 220 kV、容量 100 MVA。B 接双绕组变压器供下游 D，C 接三绕组变压器供两个负荷。由课件 p.9–12 的元件归算，环内支路标幺阻抗为 $Z_{AB}=0.03+j0.155$、$Z_{BC}=0.0198+j0.1036$、$Z_{CA}=0.0248+j0.1300$，B、C 已计及相关变压器、充电支路的运算负荷分别为 $S_B=0.38926+j0.15483$、$S_C=0.504+j0.2274$。求环网初步分布，说明后续节点电压如何求出。

1. 在 A 拆成电压相同的两个电源端，以 A–B–C–A 为正向。两个电源端无电势差，$S_{AB}=[S_B(Z_{BC}+Z_{CA})^*+S_C Z_{CA}^*]/(Z_{AB}+Z_{BC}+Z_{CA})^*\simeq0.4027+j0.1687$。
2. $S_{BC}=S_{AB}-S_B\simeq0.0134+j0.0138$。由 A 经 CA 直送 C 的 $S_{AC}=S_C-S_{BC}\simeq0.4906+j0.2136$，两个方向的有功和无功都在 C 汇合。因此在 C 分别给两个辐射网分配对应的初步运算负荷。
3. 计及串联损耗时应将运算负荷中的线路并联功率与串联支路功率区分。用 $S_{2,\rm series}$ 回代，逐段扣除压降，再按各变压器变比还原实际电压。按课件 p.14–16 的一次手算，$U_B$ 约 222.2 kV、$U_C$ 约 222.0 kV、$U_D$ 约 113 kV。图 3-3 的支路功率以 MW 和 Mvar 表示，可用 100 MVA 基准与标幺值对照。

[03-4_第3章_简单电力系统潮流计算_第2部分B PDF p.6–16，例 3-3](https://drive.google.com/file/d/1oNDAbaXpjAzO474EH4yRXeHzGzDiqyXA/view)
