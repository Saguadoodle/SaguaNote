# 第 3 章 电力系统故障分析的计算机算法

> 故障条件由端口边界给出，网络响应由节点阻抗矩阵给出。三相对称故障使用正序网络，简单不对称故障联立各序网络。 [教材第 1–5 节，印刷页 87–121 / PDF 页 95–129](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 1. 故障前状态与等值网络

给定故障位置、类型和阻抗。先把故障点加入网络，线路中点按距离重新分段。根据题意取故障前潮流状态或给定电压。计算初始对称短路电流时，发电机通常用次暂态电动势及次暂态电抗，等值为诺顿电流源并联内导纳。采用恒阻抗负荷时，以故障前吸收功率和电压换算负荷导纳 $S_L^*/|U^{\mathrm{pre}}|^2$。根据题设也可略去负荷。 [教材第 1 节，印刷页 87–88 / PDF 页 95–96](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 2. 三相对称短路

<span class="hl-term">附加网络</span>保留各元件阻抗并将独立电源置零。故障电流 $I_f$ 取由电网流入故障支路为正，因此附加注入为 $-I_f$。求解 $Yz_f=e_f$ 得到故障节点对应的自阻抗、互阻抗。故障点的后态端电压也等于 $Z_f I_f$，联立得

$$
\begin{aligned}
U_f^{\mathrm{post}}&=U_f^{\mathrm{pre}}-Z_{ff}I_f=Z_fI_f,\\
I_f&=\frac{U_f^{\mathrm{pre}}}{Z_{ff}+Z_f},\\
U_i^{\mathrm{post}}&=U_i^{\mathrm{pre}}-Z_{if}I_f.
\end{aligned}
$$

<figure>

![对称短路的故障前网络与附加网络](/images/power-system-computing/ch03/fault-superposition.png)

<figcaption>图 3-3　对称短路的故障前网络与附加网络。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 88 / PDF 页 96</a>。</figcaption>
</figure>

<figure>

![三相对称短路计算流程](/images/power-system-computing/ch03/balanced-fault-flowchart.png)

<figcaption>图 3-6　三相对称短路计算流程。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 90 / PDF 页 98</a>。</figcaption>
</figure>

::: tip 对称短路计算顺序

录入网络、运行方式与故障点 → 建正序导纳矩阵并分解 → 求故障前电压与阻抗列 → 求故障电流 → 更新指定节点电压 → 用端口模型回算支路电流。金属性短路用 $U_f^{\rm post}=0$ 检验。

:::

普通串联支路由端电压差除以串联阻抗。有充电电纳或分接头时保留实际端口项。图 3-5 中阻抗归算至 $q$ 侧，因此图示方向的串联电流为 $(kU_p-U_q)/z_{pq}$。 [教材第 2 节，印刷页 88–94 / PDF 页 96–102](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![普通线路及变压器支路电流计算等值电路](/images/power-system-computing/ch03/branch-current.png)

<figcaption>图 3-5　普通线路及变压器支路电流计算等值电路。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 89 / PDF 页 97</a>。</figcaption>
</figure>

### 教材例 3-1　从一列阻抗到各支路电流

图 3-7(c) 的节点 1、2 分别经 $j0.20,j4.0$ 接参考点，经 $j0.51,j0.59$ 连至节点 3。节点 3 经 $j1.43$ 连故障节点 4。忽略负荷，按例题采用故障前电压 $1$ p.u. 的简化假设。对 $Yz_4=e_4$ 作分解与回代，得 $z_4\approx j(0.173,0.536,0.615,2.045)^\mathsf T$。于是 $I_f\approx-j0.4890$，故障后节点电压约为 $(0.915,0.738,0.699,0)$。用相邻节点的电压差回算，1→3 和 2→3 电流约为 $-j0.4235$ 与 $-j0.0655$，两者之和等于 3→4 电流。数值按图示支路阻抗直接计算，与教材按三位有效数字因子表回代的结果略有差别。
[教材第 2 节，例 3-1，印刷页 89–91 / PDF 页 97–99](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 3. 零序网络与互感

三相零序电流同相，星形接地中性点流过 $3I_0$，故每相零序等值串入 $3Z_n$。不接地星形端缺少返回通路，三角形绕组可有内部环流，其外部线路端零序电流为零。常用忽略励磁支路的等值中，接地星形–三角形变压器从接地星形侧看形成零序对地支路，三角形线路端开路。两侧均为接地星形时应检查中性点阻抗、绕组构造和有无三角形第三绕组，再采用相应零序等值。

<figure>

![并联短路口与串联断口的零序试验电压接法](/images/power-system-computing/ch03/zero-sequence-port.png)

<figcaption>图 3-13　并联短路口与串联断口的零序试验电压接法。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 96 / PDF 页 104</a>。</figcaption>
</figure>

<figure>

![两条线路的零序互感](/images/power-system-computing/ch03/mutual-coupling.png)

<figcaption>图 3-14　两条线路的零序互感。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 97 / PDF 页 105</a>。</figcaption>
</figure>

对于两条有互感线路，若端口方向与参数极性匹配，有

$$
\begin{bmatrix}u_1\\u_2\end{bmatrix}=
\begin{bmatrix}z_1&z_m\\z_m&z_2\end{bmatrix}
\begin{bmatrix}i_1\\i_2\end{bmatrix}.
$$

先求该支路阻抗块的逆，再以关联矩阵装配到 $Y_0$。反转其中一个支路方向时，互感项变号。 [教材第 3 节，印刷页 95–105 / PDF 页 103–113](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 4. 简单不对称故障与复合序网

取 $\alpha=e^{j2\pi/3}$，三相量与序量之间的变换写成

$$
\begin{bmatrix}I_a\\I_b\\I_c\end{bmatrix}
=T\begin{bmatrix}I_0\\I_1\\I_2\end{bmatrix},\quad
T=\begin{bmatrix}1&1&1\\1&\alpha^2&\alpha\\1&\alpha&\alpha^2\end{bmatrix},
\quad T^{-1}=\tfrac13 T^*.
$$

这里 $T^*$ 表示共轭转置，电压使用同一变换。故障前运行三相对称时，正序开路电压为 $E$，负序、零序开路电压为零。记三序故障口自阻抗为 $Z_1,Z_2,Z_0$，则 $U_1=E-Z_1 I_1$、$U_2=-Z_2 I_2$、$U_0=-Z_0 I_0$。将相量边界变换为序量后消去 $I_2,I_0$，可写成教材式 3-56、3-57 的形式：

$$
I_1=\frac{E}{Z_1+Z_\Delta},\qquad I_2=k_2 I_1,\quad I_0=k_0 I_1.
$$

### 横向边界与金属性故障

| 类型 | 相量边界 | 序网连接与附加阻抗 |
| --- | --- | --- |
| 三相接地 | $U_a=U_b=U_c=0$ | 正序单独，$Z_\Delta=0$ |
| a 相接地 | $U_a=0,\ I_b=I_c=0$ | 三序串联，$Z_\Delta=Z_2+Z_0$ |
| b、c 相间短路 | $I_a=0,\ I_b=-I_c,\ U_b=U_c$ | 负序接正序，零序开路，$Z_\Delta=Z_2$ |
| b、c 两相接地 | $I_a=0,\ U_b=U_c=0$ | 正序接负序与零序并联，$Z_\Delta=Z_2Z_0/(Z_2+Z_0)$ |

- **单相接地。** 由逆变换得 $I_0=I_1=I_2=I_a/3$。若 $a$ 相经 $Z_f$ 接地，$U_a=3Z_fI_1=U_0+U_1+U_2$，代入可得 $Z_\Delta=Z_2+Z_0+3Z_f$。
- **两相短路。** 由 $I_a=0$、$I_b=-I_c$ 得 $I_0=0,\ I_2=-I_1$。$U_b=U_c$ 给出 $U_1=U_2$。若 $Z_{bc}$ 表示跨接两相的总阻抗，则 $U_b-U_c=Z_{bc}I_b$，从而 $Z_\Delta=Z_2+Z_{bc}$。教材图 3-26 用两段相等的 $z_f$ 表示，故 $Z_{bc}=2z_f$。
- **两相接地。** 金属性接地由逆变换得 $U_1=U_2=U_0$，且 $I_1+I_2+I_0=0$。于是 $I_2=-Z_0I_1/(Z_2+Z_0)$、$I_0=-Z_2I_1/(Z_2+Z_0)$。若 $b,c$ 各经相同 $z_f$ 接公共点，公共点经 $z_g$ 接地，则 $U_b=z_f I_b+z_g(I_b+I_c)$，$U_c=z_f I_c+z_g(I_b+I_c)$。对两式作差并与 $I_a=0$ 联立，得到 $Z_\Delta=z_f+(Z_2+z_f)\parallel(Z_0+z_f+3z_g)$。 [教材第 4 节，印刷页 105–110 / PDF 页 113–118](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![单相接地边界与串联复合序网](/images/power-system-computing/ch03/single-line-ground.png)

<figcaption>图 3-24　单相接地边界与串联复合序网。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 108 / PDF 页 116</a>。</figcaption>
</figure>

<figure>

![两相接地边界与并联复合序网](/images/power-system-computing/ch03/double-line-ground.png)

<figcaption>图 3-25　两相接地边界与并联复合序网。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 108 / PDF 页 116</a>。</figcaption>
</figure>

<figure>

![两相短路的相量边界](/images/power-system-computing/ch03/line-to-line.png)

<figcaption>图 3-26　两相短路的相量边界。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 109 / PDF 页 117</a>。</figcaption>
</figure>

### 纵向故障

把断点两侧作为串联端口，定义 $\Delta U=U_p-U_q$ 与 $p\to q$ 的通过电流。先在三相均开路的网络求端口激励 $E=U^{\mathrm{open}}_{p1}-U^{\mathrm{open}}_{q1}$。在互易网络中，端口阻抗为 $Z_{pp}+Z_{qq}-2Z_{pq}$。单相断开时设 $I_a=0,\ \Delta U_b=\Delta U_c=0$，故序网连接与金属性两相接地同型。两相断开时设 $I_b=I_c=0,\ \Delta U_a=0$，故三序串联。实际完好相若有串联阻抗，使用相应的 $\Delta U_\phi=z_fI_\phi$。

<figure>

![单相断开的串联端口](/images/power-system-computing/ch03/open-conductor.png)

<figcaption>图 3-27　单相断开的串联端口。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 109 / PDF 页 117</a>。</figcaption>
</figure>

<figure>

![两相断开的串联端口](/images/power-system-computing/ch03/two-open-conductors.png)

<figcaption>图 3-28　两相断开的串联端口。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 109 / PDF 页 117</a>。</figcaption>
</figure>

> 纵向端口的开路电压应结合端口定义计算。还可以完整网络的故障前支路电流为起点，采用等效串联电压源和叠加法表达同一故障。

### 计算流程与多重故障

1. 建各序网络，明确电源及绕组接法，求故障前状态或开路端口激励。
2. 按横向或纵向端口求各序端口自阻抗，选取相应边界。
3. 用复合序网或线性方程组求端口序量。回算各序节点电压和元件电流。
4. 恢复相量，核对故障边界和网络守恒。

<figure>

![简单不对称故障计算流程](/images/power-system-computing/ch03/unbalanced-fault-flowchart.png)

<figcaption>图 3-30　简单不对称故障计算流程。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 111 / PDF 页 119</a>。</figcaption>
</figure>

多重故障还需保留各故障口之间的转移阻抗，用同一序网端口矩阵联系不同故障，联立各口边界。<span class="hl-warn">互阻抗通常非零</span>，各故障口不能独立求解再直接相加。 [教材第 4–5 节，印刷页 110–121 / PDF 页 118–129](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 5. 同组阻抗手算

取 $E=1\angle0$，$Z_1=Z_2=j0.20$，$Z_0=j0.40$，均为标幺值。

| 故障 | 分母 | 正、负、零序电流 |
| --- | --- | --- |
| 三相金属性短路 | $j0.20$ | $-j5,\ 0,\ 0$ |
| b、c 金属性相间短路 | $j0.40$ | $-j2.5,\ j2.5,\ 0$ |
| a 相金属性接地 | $j0.80$ | $-j1.25,\ -j1.25,\ -j1.25$ |
| a 相经 $j0.10$ 接地 | $j1.10$ | $-j0.90909,\ -j0.90909,\ -j0.90909$ |
| b、c 金属性两相接地 | $j(0.20+0.20\times0.40/0.60)$ | $-j3,\ j2,\ j1$ |

三相短路的 $a$ 相电流为 $-j5$。相间短路有 $I_a=0$、$I_b=-2.5\sqrt3$、$I_c=+2.5\sqrt3$。单相金属性接地有 $I_a=-j3.75$。经阻抗接地时 $I_a=-j2.72727$，$U_a=j0.10I_a=0.27273$，两个非故障相的故障电流为零。两相接地时三个序电压均为 $0.4$，所以 $U_b=U_c=0$，电流序量之和为零，满足 $I_a=0$。<mark>以原相量边界核对每一种序网解。</mark>

## 本章作业与解析

- **习题 3-1。** 两类流程均从网络及故障前状态出发，再由端口方程回算网络分布。不对称故障增加各序建模、复合序网联立及相量复原。
- **习题 3-2。** 式 3-56、3-57 用 $Z_\Delta,k_2,k_0$ 表示故障边界的约化结果。由故障类型和阻抗写相量边界，变换为序量后代入端口方程，可得到上述系数。断线使用跨断口的电压差。 [教材第 4 节及章末习题，印刷页 110–112、121 / PDF 页 118–120、129](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![习题 3-4 与 3-5 的网络与电抗标幺值](/images/power-system-computing/ch03/exercise-3-4-5.png)

<figcaption>图 3-40　习题 3-4 与 3-5 的网络与电抗标幺值。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 5 节后习题，印刷页 122 / PDF 页 130</a>。</figcaption>
</figure>

### 习题 3-4　三相短路与电流分布

图 3-40 中忽略负荷，电源取同相参考，$E_1=1.08$、$E_2=1.20$。左右电源内阻抗与变压器合成 $j0.274$、$j3.23$。三条 220 kV 线路 L1、L2、L3 电抗为 $j0.137、j0.098、j0.082$，$a$ 至故障点 $f$ 的变压器为 $j0.219$。节点按左母线、右母线、$a,f$ 排序。诺顿注入为 $(E_1/(j0.274),E_2/(j3.23),0,0)^\mathsf T$，对每条支路按节点印模组 $Y$ 后求开路电压及 $Z$ 的故障列。所得 $U_f^{\rm pre}\approx1.090599$、$I_f\approx-j2.047064$。

故障后电压依次为 $(0.577824,0.507795,0.448307,0)$。电源到对应母线、L1 左向右、L2 左向 $a$、L3 右向 $a$、T3 从 $a$ 到 $f$ 的电流依次为 $-j$ 乘以 $1.832759、0.214305、0.511159、1.321600、0.725464、2.047064$。$a$ 点入流之和等于 $I_f$。 [教材第 5 节后习题，印刷页 121–122 / PDF 页 129–130](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

### 习题 3-5　两相接地与单相断线

沿用习题 3-4 的网络数据。线路零序电抗取正序电抗的三倍，T1、T2 为接地星形–三角形，T3 为不接地星形–三角形。以下计算按负序阻抗等于正序、T1/T2 零序漏抗等于图示漏抗处理，并采用同一侧的相位参考。零序网络的左右对地支路分别为 $j0.118$、$j0.230$，T3 的高压侧零序开路。 [教材第 5 节后习题，印刷页 121–122 / PDF 页 129–130](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

- **a 点 b、c 两相接地。** 取节点 $a$ 为横向口，解三序阻抗列后，把 $E,Z_1,Z_2,Z_0$ 代入并联序网。各序电压按 $U_i^{\rm post}=U_i^{\rm pre}-Z_{ia}I$ 回算，并检查 $U_b=U_c=0$。
- **L2 在 a 侧 a 相断线。** 断口设在 $a$ 节点与 L2 的 $a$ 侧端点之间，断口电流正向取 $a$ 流入 L2。将 L2 端点单列为节点，断开三相求开路端口电压和三序端口阻抗。按同型并联序网求通过电流，复核 $\Delta U_b=\Delta U_c=0,\ I_a=0$。若需要各支路电流，在计算网络电压后对三序分别使用端口方程，再按 $T$ 复原。

| 端口 | 正序开路电压 | 正、负序端口阻抗 | 零序端口阻抗 | 正、负、零序电流 |
| --- | ---: | --- | --- | --- |
| a 点横向口 | 1.090599 | $j0.313762$ | $j0.217813$ | $-j2.465596,\ j1.010279,\ j1.455317$ |
| L2 串联口 | 0.004515 | $j0.311845$ | $j0.728443$ | $-j0.008516,\ j0.005963,\ j0.002553$ |

上表按 p.u. 表示。按同一相位参考，横向口 $I_b=-3.010196+j2.182976,\ I_c=3.010196+j2.182976$，$U_a=0.950963$。纵向口 $I_b=-0.012539+j0.003829,\ I_c=0.012539+j0.003829$，$\Delta U_a=0.005579$。两种情形都满足 $I_a=0$。
