# 第 4 章 复杂电力系统潮流分布计算

复杂电网中多台电源和多条通路同时决定各母线的运行电压。先用元件等值电路建立节点导纳矩阵，再用节点指定量建立非线性功率方程。本章全部电压、功率与导纳采用同一套标幺基准，$P_i=P_{Gi}-P_{Di}$、$Q_i=Q_{Gi}-Q_{Di}$ 以注入网络为正，已显式放入导纳矩阵的并联元件不再重复计入指定功率。

## 节点导纳矩阵与非标准变比

对普通支路 $y_{ij}=1/Z_{ij}$，从 $i$ 流向 $j$ 的电流为 $y_{ij}(\dot U_i-\dot U_j)$。把与节点 $i$ 相连的所有支路电流和对地电流相加，得到 $\dot I_i=Y_{ii}\dot U_i+\sum_{j\ne i}Y_{ij}\dot U_j$。普通支路使两端对角元各增加 $y_{ij}$，两个互导纳各增加 $-y_{ij}$；每端充电导纳仅加到本端对角元。同一对节点的并联支路逐项累加，互易网络的 $Y$ 一般为复对称矩阵。

若理想变压器放在 $i$ 侧，实数标幺变比 $t$ 定义为外端电压与串联阻抗侧电压的比，内部电压为 $\dot U_i/t$。串联电流为 $y(\dot U_i/t-\dot U_j)$，外侧电流再除以 $t$，故该支路贡献为

$$
\begin{bmatrix}
\dot I_i\\ \dot I_j
\end{bmatrix}
=
\begin{bmatrix}
y/t^2 & -y/t\\
-y/t & y
\end{bmatrix}
\begin{bmatrix}\dot U_i\\\dot U_j\end{bmatrix}.
$$

等效 $\Pi$ 型的横支路为 $y/t$，两端对地支路分别为 $y(1/t^2-1/t)$ 和 $y(1-1/t)$。若有额外励磁支路，按照它接在理想变换元件的哪一侧另行入阵。

| 拓扑变化 | 对 $Y$ 的操作 |
| --- | --- |
| 增减对地支路 | 在所接节点的对角元加减其导纳 |
| 增减普通支路 | 在两端的 $2\times2$ 子块加减支路贡献 |
| 改变阻抗或变比 | 先扣除旧贡献，再叠加新贡献。实数变比置于哪一侧决定哪个自导纳含 $t^{-2}$ |
| 添加新节点 | 扩展对应行列，再叠加新支路贡献 |

<figure>

![非标准变比变压器的理想变比支路和 Pi 型等值](/images/power-system-analysis/ch04/tap-pi.png)

<figcaption>图 4-1　非标准变比变压器的 Π 型等值。来源 韦钢《电力系统分析基础》第 2 版 §4.2，PDF p.117（书内 p.109），原图 4-5。</figcaption>
</figure>

[04-1_第4章_复杂电力系统潮流分布计算_讲义1 PDF p.5–9](https://drive.google.com/file/d/1QNG1liEuA-YggOn-xjaUegzFXSXlRIvh/view) · [韦钢《电力系统分析基础》第 2 版 §4.2，例 4-1](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 节点类型与潮流方程

| 节点 | 已知 | 待求 | 处理 |
| --- | --- | --- | --- |
| PQ | $P_i,Q_i$ | $U_i,\theta_i$ | 两个功率方程 |
| PV | $P_i,U_i$ | $Q_i,\theta_i$ | 极坐标只列有功方程。求解后核对发电机无功区间 |
| 平衡 | $U_i,\theta_i$ | $P_i,Q_i$ | 为所在连通区域提供相角参考，由计算得其净注入及所承担的损耗 |

设 $Y_{ij}=G_{ij}+jB_{ij}$、$\dot U_i=U_ie^{j\theta_i}$、$\theta_{ij}=\theta_i-\theta_j$。由 $S_i=\dot U_i(\sum_jY_{ij}\dot U_j)^*=\sum_j U_iU_j(G_{ij}-jB_{ij})e^{j\theta_{ij}}$，分离实虚部得

$$
\begin{aligned}
P_i&=\sum_j U_iU_j(G_{ij}\cos\theta_{ij}+B_{ij}\sin\theta_{ij}),\\
Q_i&=\sum_j U_iU_j(G_{ij}\sin\theta_{ij}-B_{ij}\cos\theta_{ij}).
\end{aligned}
$$

直角坐标令 $\dot U_i=e_i+jf_i$，$\dot I_i=a_i+jb_i$。从 $Y\dot U$ 得 $a_i=\sum_j(G_{ij}e_j-B_{ij}f_j)$、$b_i=\sum_j(B_{ij}e_j+G_{ij}f_j)$，再由 $S_i=(e_i+jf_i)(a_i-jb_i)$ 得
$$
P_i=e_i a_i+f_i b_i,\qquad Q_i=f_i a_i-e_i b_i,\qquad U_i^2=e_i^2+f_i^2 .
$$

设总节点数 $n$、PQ 节点数 $m$。直角坐标在每个非平衡节点列 $P$ 和 $Q$ 或 $U^2$，共有 $2(n-1)$ 个方程。极坐标的未知量仅为非平衡节点的相角和 PQ 节点的幅值，共 $n-1+m$ 个。若 PV 的发电无功超限，按限值固定 $Q_G$，用 $Q_{\rm spec}=Q_{G,\rm lim}-Q_D$ 改列 PQ 节点并释放电压幅值。

[04-1_第4章_复杂电力系统潮流分布计算_讲义1 PDF p.8–15](https://drive.google.com/file/d/1QNG1liEuA-YggOn-xjaUegzFXSXlRIvh/view) · [04-2_第4章_复杂电力系统潮流分布计算_讲义2 PDF p.2–3、p.20–21](https://drive.google.com/file/d/1dPZvuv65U2LZsBDllMDRQjVwUZz0_Y3f/view) · [韦钢《电力系统分析基础》第 2 版 §4.2–4.3](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 牛顿–拉夫逊法

令 $g(x)$ 收录所需的计算功率，失配 $\Delta w=w_{\rm spec}-g(x)$，令下一步 $x^{+}=x+\Delta x$。由 $g(x+\Delta x)\simeq g(x)+J\Delta x$，求解 $J\Delta x=\Delta w$。这里 $J$ 取计算功率的导数，课件按失配函数求导时矩阵符号相反。对极坐标，采用绝对电压幅值修正：

$$
\begin{bmatrix}H&N\\ M&L\end{bmatrix}
\begin{bmatrix}\Delta\theta\\ \Delta U\end{bmatrix}
=\begin{bmatrix}\Delta P\\\Delta Q\end{bmatrix},
\qquad
H=P_\theta,\;N=P_U,\;M=Q_\theta,\;L=Q_U.
$$

为便于写矩阵元素，令 $A_{ij}=G_{ij}\cos\theta_{ij}+B_{ij}\sin\theta_{ij}$、$C_{ij}=G_{ij}\sin\theta_{ij}-B_{ij}\cos\theta_{ij}$。有 $\partial A_{ij}/\partial\theta_{ij}=-C_{ij}$、$\partial C_{ij}/\partial\theta_{ij}=A_{ij}$。非对角项对 $\theta_j$ 求导时多一个负号，对 $U_j$ 求导则省去 $U_j$。对角项需先将 $G_{ii}U_i^2$、$-B_{ii}U_i^2$ 与其他项分开求导，得到下表。

| 子块 | $i\ne j$ | $i=j$ |
| --- | --- | --- |
| $H$ | $U_iU_j C_{ij}$ | $-Q_i-B_{ii}U_i^2$ |
| $N$ | $U_i A_{ij}$ | $P_i/U_i+G_{ii}U_i$ |
| $M$ | $-U_iU_j A_{ij}$ | $P_i-G_{ii}U_i^2$ |
| $L$ | $U_i C_{ij}$ | $Q_i/U_i-B_{ii}U_i$ |

课件以 $\Delta U/U$ 为变量时，第 $j$ 个幅值列需乘以 $U_j$。直角坐标可直接对 $e_i a_i+f_i b_i$、$f_i a_i-e_i b_i$ 使用乘积法则。例如 $\partial P_i/\partial e_j=\mathbf 1_{i=j}a_i+e_i G_{ij}+f_i B_{ij}$，PV 幅值行仅有本节点的 $2e_i,2f_i$ 两项。

1. 组装 $Y$，设平坦初值（未知角取 0、未知幅值取 1），保留指定电压和参考角。
2. 计算失配并用当前电压重新形成雅可比矩阵，解修正方程，更新电压。
3. 重复计算，直到最大指定方程失配小于容差。由解回算各支路电流与功率、平衡节点功率及 PV 节点无功，并核查电压和设备约束。

光滑方程在非奇异解附近可二次收敛，初值偏远和雅可比近奇异时可能发散。PV 到 PQ 转换会改变方程结构，须用转换后的模型判断收敛。

[04-2_第4章_复杂电力系统潮流分布计算_讲义2 PDF p.2–3、p.18–22](https://drive.google.com/file/d/1dPZvuv65U2LZsBDllMDRQjVwUZz0_Y3f/view) · [韦钢《电力系统分析基础》第 2 版 §4.3](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## P-Q 分解法

高压网中常有 $R\ll X$、支路相角差小、节点净无功相比自导纳的量级满足 $|Q_i|\ll U_i^2|B_{ii}|$。因此省去 $N,M$，并令 $H_{ij}\simeq-U_iU_jB_{ij}$、$L_{ij}\simeq-U_iB_{ij}$。例如对角 $H_{ii}=-Q_i-B_{ii}U_i^2\simeq-B_{ii}U_i^2$，从而按课件的电纳符号约定，有

$$
D_P^{-1}\Delta P=-B'D_P\Delta\theta,\qquad
D_Q^{-1}\Delta Q=-B''\Delta U.
$$

$D_P$ 和 $D_Q$ 是相应节点幅值的对角阵，$B'$ 取 $B=\operatorname{Im}Y$ 除去平衡节点的子矩阵，$B''$ 取其 PQ 节点子矩阵。先分解两个常数阵，每轮重新计算完整的 $P,Q$ 失配。先解有功方程，除去 $D_P$ 得相角修正并更新相角。用新相角计算无功失配，再解无功方程修正 PQ 幅值。网络或节点类型修改后，需更新受影响的阵和分解。

| 方法 | 每轮代价 | 收敛特征 |
| --- | --- | --- |
| 牛顿–拉夫逊法 | 重建、分解高阶雅可比 | 解附近二次收敛 |
| P-Q 分解法 | 重复使用两个低阶矩阵的因子 | 通常线性收敛，迭代可更多。高 $R/X$、重载、大相角或强耦合时近似可能失效 |

[04-2_第4章_复杂电力系统潮流分布计算_讲义2 PDF p.5–19、p.23–26](https://drive.google.com/file/d/1dPZvuv65U2LZsBDllMDRQjVwUZz0_Y3f/view) · [韦钢《电力系统分析基础》第 2 版 §4.4](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 本章作业与解析

### 讲义 2 p.25 双母线题：按统一基准求一次修正

图中有平衡母线 $\dot U_1=1\angle0$、线路 $X=0.1$、两端电纳各 $j0.1$。2 号母线发电 $15+j10\,\mathrm{MVA}$、负荷 $20+j20\,\mathrm{MVA}$，为 PQ 节点。为统一题图混用的有名值与标幺值，本解析补设 $S_B=100\,\mathrm{MVA}$，取平坦初值求一次极坐标修正。

<figure>

![双母线题中的发电与负荷功率、串联电抗和两端充电支路](/images/power-system-analysis/ch04/two-bus-exercise.png)

<figcaption>图 4-2　双母线牛顿法练习的参数。来源 04-2《复杂电力系统潮流分布计算》讲义 2，PDF p.25。</figcaption>
</figure>

1. $\dot U_2^{(0)}=1$，$Y_{22}=-j9.9$、$Y_{21}=j10$，所以 $P_2^{(0)}=0$、$Q_2^{(0)}=-0.1$。指定注入为 $-0.05-j0.10$。
2. 初始 $H_{22}=10$、$L_{22}=9.8$，$M_{22}=N_{22}=0$，初始失配为 $(-0.05,0)$。求得 $\Delta\theta_2=-0.005\,\mathrm{rad}$、$\Delta U_2=0$。
3. 第一次修正为 $1\angle(-0.005\,\mathrm{rad})$，下一轮须重新计算失配。课件选项给出的数值与这里的补设基准及充电支路模型有差异，选项对照时应先核对题意采用的功率基准和并联电纳。

[04-2_第4章_复杂电力系统潮流分布计算_讲义2 PDF p.20–21、p.25](https://drive.google.com/file/d/1dPZvuv65U2LZsBDllMDRQjVwUZz0_Y3f/view)

### 教材例 4-1：特殊变比撤除时更新自导纳和互导纳

按教材图 4-4，2–4 支路的串联阻抗为 $j0.015$，2 端实数变比为 $t=1.05$。保留其他支路，求撤除理想变压器（令 $t=1$）对节点矩阵的影响。

1. $y=-j66.6667$，支路原贡献为 $Y_{22}^{(24)}=y/t^2=-j60.4686$、$Y_{44}^{(24)}=y$、$Y_{24}^{(24)}=Y_{42}^{(24)}=-y/t=j63.4921$。
2. 因此 $Y_{22}$ 增加 $y(1-1/t^2)\simeq-j6.1980$，两互导纳各增加 $-y(1-1/t)\simeq j3.1746$，$Y_{44}$ 的增量为零。其他节点的行列无需修改。

[04-1_第4章_复杂电力系统潮流分布计算_讲义1 PDF p.7](https://drive.google.com/file/d/1QNG1liEuA-YggOn-xjaUegzFXSXlRIvh/view) · [韦钢《电力系统分析基础》第 2 版 §4.2，例 4-1，PDF p.116–118](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)
