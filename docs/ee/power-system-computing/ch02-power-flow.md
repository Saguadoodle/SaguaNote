# 第 2 章 电力系统潮流计算

> 潮流计算由网架和运行约束求稳态节点电压，再求支路功率和损耗。复习课 03:30–10:57 讨论节点分类、两种坐标下的功率方程、牛顿法一次迭代及有功与无功分解。 [教材第 1–7 节，印刷页 36–85 / PDF 页 44–93](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 1. 节点分类与功率方程

各节点统一以注入网络为正，$P_i=P_{Gi}-P_{Li}$、$Q_i=Q_{Gi}-Q_{Li}$。用 $V_i=\lvert U_i\rvert$ 表示电压幅值，用 $\delta_i$ 表示电压相角。

| 节点 | 给定量 | 待求量 | 极坐标方程 |
| --- | --- | --- | --- |
| PQ | P、Q | 相角、幅值 | 有功和无功 |
| PV | P、幅值 | 相角、Q | 有功 |
| 平衡 | 相角、幅值 | P、Q | 收敛后回算 |

$n$ 个节点中有一个平衡节点、$m$ 个 PQ 节点时，极坐标法有 $n-1$ 个相角与 $m$ 个幅值未知量。直角坐标法对每个非平衡节点同时求 $e_i,f_i$，共 $2(n-1)$ 个未知量。PV 节点列有功及 $e_i^2+f_i^2=V_{i,\mathrm{sp}}^2$ 约束。<span class="hl-warn">无功越限判定使用发电机无功</span>，即先把该节点负荷加回到计算的净注入。机组触及限值时固定 $Q_G$，节点按 PQ 处理并重组方程。 [教材第 2 节，印刷页 36–39 / PDF 页 44–47](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

从 $I=YU$ 与 $S_i=U_i I_i^*$ 出发，写 $Y_{ij}=G_{ij}+jB_{ij}$。在<span class="hl-term">直角坐标</span>中，$U_i=e_i+jf_i$，电流为 $A_i+jC_i$：

$$
\begin{aligned}
A_i&=\sum_j(G_{ij}e_j-B_{ij}f_j),\\
C_i&=\sum_j(B_{ij}e_j+G_{ij}f_j),\\
P_i&=e_iA_i+f_iC_i,\qquad Q_i=f_iA_i-e_iC_i.
\end{aligned}
$$

在极坐标中，$U_i=V_i e^{j\delta_i}$，$U_iI_i^*=\sum_j V_iV_j(G_{ij}-jB_{ij})e^{j\delta_{ij}}$，其中 $\delta_{ij}=\delta_i-\delta_j$。取实、虚部得到

$$
\begin{aligned}
P_i&=V_i\sum_j V_j(G_{ij}\cos\delta_{ij}+B_{ij}\sin\delta_{ij}),\\
Q_i&=V_i\sum_j V_j(G_{ij}\sin\delta_{ij}-B_{ij}\cos\delta_{ij}).
\end{aligned}
$$

两式的求和包含平衡节点。平衡节点只从修正方程的行和列中移去。 [教材第 2 节，式 2-10、2-12，印刷页 39 / PDF 页 47](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 2. 高斯–塞德尔法

从 $I_i=S_i^*/U_i^*$ 解出本节点电压。在一轮计算中，已经更新的电压立即参与后续节点计算：

$$
U_i^{(k+1)}=\frac{1}{Y_{ii}}\left[
\frac{P_i-jQ_i}{(U_i^{(k)})^*}
-\sum_{j<i}Y_{ij}U_j^{(k+1)}
-\sum_{j>i}Y_{ij}U_j^{(k)}
\right].
$$

平衡节点保持已知复电压。PV 点用当前混合状态估算 $Q_i=\Im(U_i I_i^*)$，完成复电压更新后保留其相角，将幅值归一至给定值。每轮检查电压修正与功率残差。该法每轮运算简单，弱网或重载条件下可能收敛较慢。 [教材第 3 节，印刷页 39–42 / PDF 页 47–50](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![高斯–塞德尔法潮流计算流程](/images/power-system-computing/ch02/gauss-seidel-flowchart.png)

<figcaption>图 2-3　高斯–塞德尔法潮流计算流程。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 42 / PDF 页 50</a>。</figcaption>
</figure>

## 3. 牛顿–拉夫逊法

设计算值向量为 $s(x)$，给定值为 $s_{\mathrm{sp}}$，残差 $r=s_{\mathrm{sp}}-s(x)$。由 $s(x+\Delta x)\approx s(x)+J\Delta x$，求解 $J\Delta x=r$ 后更新状态。平启动给未知角度 $0$ 和未知幅值 $1$ p.u.，保留平衡和 PV 的指定电压量。每轮按新状态重算偏导及残差。 [教材第 4 节，印刷页 42–55 / PDF 页 50–63](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![牛顿法潮流计算流程](/images/power-system-computing/ch02/newton-flowchart.png)

<figcaption>图 2-5　牛顿法潮流计算流程。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 48 / PDF 页 56</a>。</figcaption>
</figure>

### 直角坐标偏导

令 $\mathbf{1}_{ij}$ 为克罗内克符号。由 $A_i,C_i$ 对 $e_j,f_j$ 的线性关系及乘积求导规则：

$$
\begin{aligned}
P_{i,e_j}&=\mathbf{1}_{ij}A_i+e_iG_{ij}+f_i B_{ij},\\
P_{i,f_j}&=\mathbf{1}_{ij}C_i-e_i B_{ij}+f_iG_{ij},\\
Q_{i,e_j}&=-\mathbf{1}_{ij}C_i+f_iG_{ij}-e_i B_{ij},\\
Q_{i,f_j}&=\mathbf{1}_{ij}A_i-f_i B_{ij}-e_iG_{ij}.
\end{aligned}
$$

PV 节点的电压平方约束行只有本节点的 $2e_i,2f_i$ 两个局部偏导。矩阵各行随节点类型选择 $P,Q,V^2$。

### 极坐标偏导及教材口径

本节取 $J=\partial(P,Q)/\partial(\delta,V)$，子块依次为 $H,N,M,L$。记 $p_{ij}=G_{ij}\cos\delta_{ij}+B_{ij}\sin\delta_{ij}$，$q_{ij}=G_{ij}\sin\delta_{ij}-B_{ij}\cos\delta_{ij}$。当 $j\ne i$ 时，$\partial\delta_{ij}/\partial\delta_j=-1$，因此 $\partial p_{ij}/\partial\delta_j=q_{ij}$、$\partial q_{ij}/\partial\delta_j=-p_{ij}$。对本节点角度求导则需汇总非对角项，幅值对角导数还要计入自项中的平方。

| 子块 | 非对角元 | 对角元 |
| --- | --- | --- |
| H | $V_iV_jq_{ij}$ | $-Q_i-B_{ii}V_i^2$ |
| N | $V_ip_{ij}$ | $P_i/V_i+G_{ii}V_i$ |
| M | $-V_iV_jp_{ij}$ | $P_i-G_{ii}V_i^2$ |
| L | $V_iq_{ij}$ | $Q_i/V_i-B_{ii}V_i$ |

例如 $Q_i=-B_{ii}V_i^2+\sum_{j\ne i}V_i V_j q_{ij}$，对 $\delta_i$ 求导得到 $\sum_{j\ne i}V_iV_jp_{ij}=P_i-G_{ii}V_i^2$。对 $V_i$ 求导时，自项给出 $-2B_{ii}V_i$，合并得 $L_{ii}=Q_i/V_i-B_{ii}V_i$。有功行取所有非平衡节点，无功行取 PQ 节点。角度列取非平衡节点，幅值列取 PQ 节点。

<div class="hl-key">

教材式 2-67 至 2-70 的雅可比矩阵对**不平衡量**求导，且用相对幅值修正 $\Delta V_j/V_j$。若 $D_V=\operatorname{diag}(V_{\rm PQ})$，则

$$
J_{\mathrm{书}}=-\begin{bmatrix}H&ND_V\\M&LD_V\end{bmatrix},
\quad
J_{\mathrm{书}}
\begin{bmatrix}\Delta\delta\\D_V^{-1}\Delta V\end{bmatrix}=-r .
$$

<mark>幅值列逐列乘当前幅值，并同步处理雅可比矩阵和右端的符号。</mark> 教材的 $K$ 块在本节记号下为 $-M$。 [教材第 4 节，印刷页 52–53 / PDF 页 60–61](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

</div>

> 用相对幅值修正解完线性方程后，应先乘回当前幅值再相加。角度修正用弧度计算。

### 两节点平启动与一次修正

节点 1 为 $1\angle0$ 的平衡节点。节点 2 经 $j0.20$ 接至节点 1，其负荷为 $0.8+j0.3$ p.u.，无发电。故 $P_{\mathrm{sp}}=-0.8,\ Q_{\mathrm{sp}}=-0.3$，且

$$
P_2=5V\sin\delta,\qquad Q_2=5V^2-5V\cos\delta.
$$

1. 代入 $V^{(0)}=1,\ \delta^{(0)}=0$，有 $P^{(0)}=Q^{(0)}=0$，$r=(-0.8,-0.3)^\mathsf T$。
2. 当前偏导分别为 $H=5,\ N=0,\ M=0,\ L=5$。解得 $\Delta\delta=-0.16$ rad、$\Delta V=-0.06$ p.u.。
3. 更新为 $\delta=-9.1673^\circ,\ V=0.94$。回代得 $P_2=-0.748796,\ Q_2=-0.221968$，残差约为 $(-0.051204,-0.078032)$。继续迭代时，以该电压作为下一轮起点。

端口电流 $I_{ij}=y_{ij}(U_i-U_j)+y_{i0}U_i$，$S_{ij}=U_i I_{ij}^*$。含非标准变比时使用[第 1 章](./ch01-network-models)的端口方程。在上述一步修正后的电压下，$S_{12}\approx0.748796+j0.360032$，$S_{21}\approx-0.748796-j0.221968$。两端和的有功为零，净无功吸收约 $0.138064$，与 $0.20|I_{12}|^2$ 相符。

## 4. 有功–无功分解

输电网络电抗占主导、相角差较小时，$P$ 对角度变化较敏感，$Q$ 对幅值变化较敏感。略去交叉块 $N,M$，再将主块近似为节点电压对角因子与常数电纳矩阵的乘积，即得

$$
B'\Delta\delta=\operatorname{diag}(V)^{-1}\Delta P,\qquad
B''\Delta V=\operatorname{diag}(V)^{-1}\Delta Q .
$$

$B'$ 取非平衡节点，$B''$ 取 PQ 节点。教材式 2-85、2-86 对普通支路给出：

$$
\begin{aligned}
B'_{ij}&=-\frac{X_{ij}}{R_{ij}^2+X_{ij}^2},
& B'_{ii}&=\sum_{j\sim i}\frac{X_{ij}}{R_{ij}^2+X_{ij}^2},\\
B''_{ij}&=-\frac1{X_{ij}},
& B''_{ii}&=\sum_{j\sim i}\frac1{X_{ij}}-b_{i0}.
\end{aligned}
$$

对角求和仍计入通往被删行列节点的支路。$B'$ 略去充电及非标准变比影响。$B''$ 略去线路电阻，保留无功相关的对地电纳及分接头等值贡献，$b_{i0}$ 按并联导纳虚部计。依次解有功修正、更新角度、重算无功残差、解无功修正，再检查两组残差。两套常数矩阵各分解一次。 [教材第 5 节，印刷页 55–62 / PDF 页 63–70](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![有功和无功交替校正的潮流计算流程](/images/power-system-computing/ch02/fast-decoupled-flowchart.png)

<figcaption>图 2-7　有功和无功交替校正的潮流计算流程。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 5 节，印刷页 58 / PDF 页 66</a>。</figcaption>
</figure>

::: warning 收敛条件

线路电阻相对较大、电压偏低或系统重载时，耦合项的影响增大。分解法可能需要更多迭代或失去收敛。完整牛顿法保留交叉导数，在雅可比矩阵非奇异且初值充分接近解时具有局部二次收敛。

:::

## 5. 负荷特性与交直流接口

给定电压变化时的静态特性 $P_L(V),Q_L(V)$ 后，指定净注入也随 $V$ 变化。若用计算功率减指定净注入的雅可比矩阵，负荷导数与计算网络功率导数相加。交直流联合潮流需同时满足交流母线平衡、换流器关系、直流网络方程与控制限值。交替顺序法先求交流电压，再更新直流量及换流器在交流侧的 $P,Q$，直至接口残差满足容差。统一法在同一方程组内求解两侧状态与控制变量。 [教材第 6–7 节，印刷页 62–85 / PDF 页 70–93](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 本章作业与解析

<figure>

![例 2-1 与例 2-2 共用的五节点电力系统](/images/power-system-computing/ch02/newton-example.png)

<figcaption>图 2-6　例 2-1 与例 2-2 共用的五节点电力系统。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 49 / PDF 页 57</a>。</figcaption>
</figure>

- **例 2-1、例 2-2。** 在图 2-6 中，节点 1、2、3 为 PQ，4 为 PV，5 为平衡。两例共用同一 $Y$。直角坐标为八阶，极坐标为七阶。先将给定发电减负荷，再对照首轮残差与更新。教材例 2-2 的节点 1 无功行按给定减计算应为 $-0.14-(-0.2019)=+0.0619$，节点 4 有功行应为 $0.35-0.0275=0.3225$。印刷页 53 个别算式的负号与相邻算式、例 2-1 的给定量不一致。 [教材第 4 节，印刷页 48–55 / PDF 页 56–63](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
- **习题 2-1 至 2-3。** 雅可比矩阵随运行状态变化，比原始导纳矩阵多出节点类型所决定的行列选择，仍保留邻接稀疏性。精确偏导提高局部收敛阶，每轮须更新和分解。分解法依据角度/幅值灵敏度的主导关系略去交叉块，保留两组常数矩阵，采用逐节点电压归一的残差并交替更新。 [教材第 5 节与章末习题，印刷页 55–59、85 / PDF 页 63–67、93](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![习题 2-5 的四节点网络及节点功率方向](/images/power-system-computing/ch02/exercise-2-5.png)

<figcaption>图 2-27　习题 2-5 的四节点网络及节点功率方向。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 章习题，印刷页 85 / PDF 页 93</a>。</figcaption>
</figure>

### 习题 2-5　四节点潮流

四条支路为 1–2、1–3、1–4、2–4，串联阻抗依次为 $0.11+j0.40$、$0.07+j0.35$、$0.12+j0.51$、$0.08+j0.40$ p.u.。1–3 在节点 1 侧设分接头 $1.1:1$，其余三条支路每端充电电纳依次为 $j0.015,j0.019,j0.014$ p.u.。图中从节点流出的 $S_1,S_2$ 为负荷，分别按 $-0.32-j0.20$、$-0.56-j0.16$ 计入指定注入。节点 3 指定 $P_3=0.5,\ V_3=1.10$，节点 4 指定 $1.05\angle 0$。求两种算法的潮流。 [教材第 2 章习题，印刷页 85 / PDF 页 93](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

按四端口印模累加 $Y$，牛顿矩阵行取 $(P_1,P_2,P_3,Q_1,Q_2)$。由平启动求得第一轮角度增量 $(-0.03479,-0.11994,0.11792)$ rad，幅值增量 $(0.06353,0.00481)$ p.u.。分解法按同一完整网络重算残差，分别采用三阶 $B'$ 和二阶 $B''$。以两组残差最大绝对值小于 $10^{-5}$ 为停止条件，两法得到下列共同解，表中显示量按更严容差求得，便于回算：

| 节点 | 幅值 p.u. | 相角 ° | 注入功率 p.u. |
| --- | ---: | ---: | --- |
| 1 | 1.04853 | −2.2816 | $-0.32000-j0.20000$ |
| 2 | 0.99097 | −6.9750 | $-0.56000-j0.16000$ |
| 3 | 1.10000 | 5.8117 | $0.50000+j0.39117$ |
| 4 | 1.05000 | 0 | $0.41973+j0.05571$ |

全网有功损耗约 $0.03973$ p.u.。逐支路潮流由上述端电压代入各自的端口导纳回算。

<figure>

![习题 2-7 的三节点网络](/images/power-system-computing/ch02/exercise-2-7.png)

<figcaption>图 2-29　习题 2-7 的三节点网络。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 章习题，印刷页 86 / PDF 页 94</a>。</figcaption>
</figure>

### 习题 2-7　三节点首次修正

三条阻抗 $Z_{12}=10+j20$、$Z_{13}=15+j38$、$Z_{23}=28+j45$，单位为 Ω。节点 2、3 分别吸收 $20+j15$ 与 $25+j18$ MVA。节点 1 为平衡节点。题目要求形成 $Y$、首次雅可比矩阵及首次修正。图和题文给出平衡节点类型，未给出电压数值。以下以 110 kV（线电压）平启动示例，功率用三相 MW/Mvar，与公式 $S=UI^*$ 的电压及导纳基准一致。 [教材第 2 章习题，印刷页 85–86 / PDF 页 93–94](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

令 $y_{ij}=1/Z_{ij}$，$Y_{ii}=\sum_{j\sim i}y_{ij}$、$Y_{ij}=-y_{ij}$。平启动三个复电压相同，因此计算注入为零。以 $(\delta_2,\delta_3,V_2,V_3)$ 为状态，首轮方程为

$$
\begin{bmatrix}
677.841&-193.841&3.296&-1.096\\
-193.841&469.336&-1.096&2.085\\
-362.612&120.612&6.162&-1.762\\
120.612&-229.360&-1.762&4.267
\end{bmatrix}\Delta x
=\begin{bmatrix}-20\\-25\\-15\\-18\end{bmatrix}.
$$

修正量约为 $(-0.027624,-0.042112,-5.517629,-7.980461)^\mathsf T$，前两项为 rad、后两项为 kV。若选其他平启动幅值，可按 $H,M\propto V^2$、$N,L\propto V$ 重建首轮方程。
