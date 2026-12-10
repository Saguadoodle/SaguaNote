# 第 6 章 电力系统小干扰稳定分析

> 小干扰稳定以运行平衡点附近的动态模态为对象。先区分第 167 页的一般分析过程与第 172 页的恒阻抗负荷简化计算，再按所用模型选择判据。 [教材第 1–5 节，印刷页 166–189 / PDF 页 174–197](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 1. 平衡点线性化与特征值

系统的状态为 $x$，代数变量为 $y$。在平衡点 $(x_0,y_0)$ 满足 $f(x_0,y_0)=0,\ g(x_0,y_0)=0$。对微分和代数方程作一阶泰勒展开：

$$
\Delta\dot x=f_x\Delta x+f_y\Delta y,\qquad
0=g_x\Delta x+g_y\Delta y .
$$

若 $g_y$ 可逆，$\Delta y=-g_y^{-1}g_x\Delta x$。将代数量消去，得到<span class="hl-term">状态矩阵</span>

$$
\Delta\dot x=A\Delta x,\qquad A=f_x-f_y g_y^{-1}g_x.
$$

右特征向量满足 $Av=\lambda v$，其对应的模态时间因子为 $e^{\lambda t}$。若 $\lambda=\sigma\pm j\omega$，则包络为 $e^{\sigma t}$，频率 $f_d=|\omega|/(2\pi)$，阻尼比 $\zeta=-\sigma/\sqrt{\sigma^2+\omega^2}$。在剔除公共参考角的结构零根后，<mark>所有动态模态的实部严格为负时，平衡点局部渐近稳定</mark>。任一正实部模态导致局部不稳定。<span class="hl-warn">实部为零时需区分公共参考角、等幅模态、重根和高阶项</span>，纯虚根仅在没有相应非半单退化时给出线性有界振荡。 [教材第 1 节，印刷页 166–167 / PDF 页 174–175](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

### 模态手算

$\lambda=-0.4\pm j4$，实部给出包络 $e^{-0.4t}$，振荡频率为 $4/(2\pi)\approx0.6366$ Hz，阻尼比 $0.4/\sqrt{0.16+16}\approx0.0995$。该模态衰减。将实部改为 $+0.4$，频率相同，包络改为 $e^{0.4t}$，因此出现不稳定模态。

## 2. 通用状态矩阵分析

教材印刷页 167 所列一般过程可写成：

1. 对发电机、原动机、调节器和动态负荷建立微分方程，对网络及设备端口建立代数方程。
2. 求给定方式的潮流及元件平衡状态。
3. 在平衡点计算偏导，将代数变量消去形成 $A$。实现时用线性求解计算 $g_y^{-1}g_x$ 的作用。
4. 处理角度参考自由度，计算特征值并检查其实部、频率和阻尼比。依据研究目的可进一步用模态向量分析状态参与程度。

::: info 线性化条件

偏导取于同一个运行平衡点。控制器切换、限幅状态改变或网络代数雅可比矩阵奇异时，应按实际有效方程重新建模。

:::

[教材第 1 节，印刷页 167 / PDF 页 175](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 3. 单机无穷大系统

在无损、恒内电动势模型中，$P_e=P_{\max}\sin\delta$，$P_{\max}=\mathcal E U_\infty/X$。在平衡点 $P_m=P_{\max}\sin\delta_0$，增量功率为 $K_s\Delta\delta$，其中 $K_s=P_{\max}\cos\delta_0$。固定 $P_m$，由转子运动方程得

$$
\begin{aligned}
\Delta\dot\delta&=\omega_s\Delta\omega,\\
2H\Delta\dot\omega&=-K_s\Delta\delta-D\Delta\omega,\\
0&=\lambda^2+\frac{D}{2H}\lambda+\frac{\omega_s K_s}{2H}.
\end{aligned}
$$

$K_s$ 决定微小角偏移下的恢复作用，$D$ 决定能量衰减。$K_s>0$ 且 $D>0$ 时两根实部均为负。$K_s<0$ 时根的乘积为负，出现正实根。$K_s>0,\ D=0$ 时线性模型给出等幅振荡。

## 4. 恒阻抗负荷简化模型及式 6-26

假设发电机为恒内电动势经典模型、负荷为恒阻抗，并沿所设运行过渡方向研究由同步恢复能力不足导致的非周期失稳。由潮流 $U,S$ 求各机的内电动势与转子角。将每台机内电动势增设为节点，负荷导纳并入 $Y_{NN}$，再消去原网络，得到 [第 4 章](./ch04-generator-load-models)的 $Y_{\rm red}$。

对 $P_{ei}$ 求 $\delta_j$ 的偏导构成同步功率系数矩阵 $K$。当 $i\ne j$ 时，式 6-12 的系数可写成

$$
\begin{aligned}
K_{ij}&=\mathcal E_i\mathcal E_j
 \bigl[G_{ij}\sin(\delta_{i0}-\delta_{j0})\\
 &\qquad-B_{ij}\cos(\delta_{i0}-\delta_{j0})\bigr],\\
K_{ii}&=-\sum_{j\ne i}K_{ij}.
\end{aligned}
$$

在无阻尼简化模型中，以 $T_J=\operatorname{diag}(T_{Ji})$ 表示惯性时间常数，联立转子方程得 $\lambda^2 T_J\Delta\delta=-\omega_s K\Delta\delta$。由于 $K\mathbf 1=0$，绝对角整体平移对应结构零因子。把角度变量改为参考机角及相对角，其特征多项式中的首个非零阶候选项来自 $\lambda^2$ 系数。教材式 6-25 提取该系数，利用各惯性时间常数为正，把非周期临界判据化为式 6-26：

$$
\rho=\det\begin{bmatrix}
T_{J1} & K_{12} & \cdots & K_{1n_G}\\
T_{J2} & K_{22} & \cdots & K_{2n_G}\\
\vdots & \vdots & \ddots & \vdots\\
T_{Jn_G} & K_{n_G2} & \cdots & K_{n_Gn_G}
\end{bmatrix}.
$$

第一列为惯性时间常数，余下列来自 $K$ 的第 2 至第 $n_G$ 列。在教材模型与失稳假设下，从已知稳定运行点逐渐改变潮流，保持发电机内电动势幅值并重算转角和 $K$。以 $\rho$ 从正变负的过渡定位非周期稳定边界，$\rho=0$ 为候选临界点。在振荡失稳、控制器参与显著或全谱判定时，按一般过程计算相关特征值。 [教材第 2 节，式 6-12、6-25、6-26，印刷页 168–172 / PDF 页 176–180](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

| 分析环节 | 一般过程 | 经典恒阻抗模型 |
| --- | --- | --- |
| 运行点 | 潮流与详细设备平衡方程 | 潮流、机内电动势、负荷等值导纳 |
| 消元 | 线性化后消代数变量 | 扩充机内节点，再消去原网络 |
| 形成矩阵 | 各微分–代数偏导形成 A | 约化导纳给出 K，配惯性时间常数 |
| 局部判别 | 检查各相关根的实部和模态 | 按式 6-26 定位非周期临界；振荡模态可由状态矩阵求得 |

<figure>

![同步功率系数与阻尼算例的两机网络](/images/power-system-computing/ch06/two-machine-example.png)

<figcaption>图 6-1　同步功率系数与阻尼算例的两机网络。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 175 / PDF 页 183</a>。</figcaption>
</figure>

### 教材例 6-1　阻尼与相对运动

两台机组的 $X_d'$ 均为 $0.2$、$T_J$ 均为 $10$ s，联络电抗 $0.4$，两台机组的内电动势幅值均为 $1.0$，初始相对功角 $28.36^\circ$。由 $K_{11}=-K_{12}=\cos28.36^\circ/(0.2+0.4+0.2)\approx1.1$，有 $\rho=10(1.1)-10(-1.1)=22$。采用教材 $\omega_s=314$ rad/s，设两机有同阻尼 $D$，相对模式满足 $\lambda^2+(D/10)\lambda+69.08=0$，共同模式为 $0$ 及 $-D/10$。计算结果如下：

| 两机各自的阻尼 D | 相对模式 | 共同速度模式 | 判断 |
| ---: | --- | ---: | --- |
| 0 | $\pm j8.31144$ | 0 | 相对运动等幅振荡 |
| 10 | $-0.5\pm j8.29638$ | −1 | 相对运动衰减 |
| −10 | $+0.5\pm j8.29638$ | +1 | 相对运动发散 |

教材印刷页 175 的第三种工况列出了负号实部，按其给出的状态矩阵及 $D=-10$ 代回应为正号，与发散判断一致。该例同时说明，$\rho$ 保持正值时，负阻尼仍能造成振荡失稳。 [教材第 2 节，例 6-1，印刷页 175 / PDF 页 183](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 5. 两机等值、多机近似与功率极限

对简单两机系统，取 $\delta_{12}=\delta_1-\delta_2$，将两机的加速度相减。忽略阻尼时，恢复项与 $(1/T_{J1})\,dP_{e1}/d\delta_{12}-(1/T_{J2})\,dP_{e2}/d\delta_{12}$ 同号。其零点给出指定过渡方案下的非周期临界候选。当机组可合理划为内部近似同调的两群时，可聚合群内机组并求等值两机系统，从而估计功率极限与储备。对复杂系统应复核群内外振荡模态及假设。 [教材第 3–4 节，印刷页 175–185 / PDF 页 183–193](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![两机系统接线与归算至内电动势的等值电路](/images/power-system-computing/ch06/two-machine-equivalent.png)

<figcaption>图 6-2　两机系统接线与归算至内电动势的等值电路。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 177 / PDF 页 185</a>。</figcaption>
</figure>

<figure>

![两机电磁功率随相对转角变化的曲线](/images/power-system-computing/ch06/two-machine-power-angle.png)

<figcaption>图 6-3　两机电磁功率随相对转角变化的曲线。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 178 / PDF 页 186</a>。</figcaption>
</figure>

<figure>

![发电机按两群合并的网络关系](/images/power-system-computing/ch06/grouped-machines.png)

<figcaption>图 6-6　发电机按两群合并的网络关系。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 183 / PDF 页 191</a>。</figcaption>
</figure>

## 本章作业与解析

- **习题 6-1。** 对给定运行点计算 $A$，明确平衡方程及单位基准，处理公共角度自由度，再用实部判断局部稳定性。仅报告振荡频率时应同时说明该模态是衰减、等幅还是增长。
- **习题 6-2 与 6-3。** 过渡潮流法沿给定出力变化重新求平衡点并寻找极限，恒阻抗小扰动法在各平衡点求约化导纳、同步系数及行列式。常规潮流收敛仅说明求到了代数解。讨论稳定储备时应写清过渡方向及极限约束。 [教材第 2–4 节及章末习题，印刷页 167–185、189 / PDF 页 175–193、197](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
