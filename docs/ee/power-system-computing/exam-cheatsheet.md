# 期末核心公式与算法速查表

温习顺序为网络装配、稳态潮流、故障端口、元件动态、暂态时域计算和小干扰模态。除另有说明，电气量按同一基准标幺化，相角以 rad 参与求导。

## 1. 网络方程与因子表

| 对象 | 公式及操作 |
| --- | --- |
| 节点方程 | $\boldsymbol I=Y\boldsymbol U$；正方向取注入节点 |
| 支路修改 | 令 $b=e_i-e_j$；新增普通串联支路为 $+ybb^\mathsf T$，切除为 $-ybb^\mathsf T$ |
| 分接头在 i 侧 | 变比 $t:1$，串联导纳在 j 侧；自导纳依次为 $y/t^2,y$，互导纳为 $-y/t$ |
| 阻抗列 | $Yz_k=e_k$ |
| 因子表 | 对角主元倒数 $1/d_k$，下三角 $\ell_{ik}$，上三角规格化 $u_{kj}$ |

$$
c_k=\frac{b_k-\sum_{i<k}\ell_{ki}c_i}{d_k},\qquad
x_k=c_k-\sum_{j>k}u_{kj}x_j .
$$

同一系数矩阵可对多个右端重用因子表。每轮消去关注剩余邻点间新增的填充元。 [教材第 1 章第 1–5 节，印刷页 1–34 / PDF 页 9–42](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 2. 潮流与雅可比矩阵

| 节点 | 给定 | 极坐标待求 | 方程 |
| --- | --- | --- | --- |
| PQ | P、Q | 相角、幅值 | P、Q |
| PV | P、幅值 | 相角，事后回算 Q | P |
| 平衡 | 相角、幅值 | P、Q | 事后回算 |

令 $S_i=U_i(YU)_i^*$，$V_i=|U_i|$。直角坐标 $U_i=e_i+jf_i$，电流 $A_i+jC_i$，有 $P_i=e_iA_i+f_iC_i,\ Q_i=f_iA_i-e_iC_i$。PV 保留 $P$ 并加 $V^2$ 约束。极坐标记 $\delta_{ij}=\delta_i-\delta_j$，定义

$$
p_{ij}=G_{ij}\cos\delta_{ij}+B_{ij}\sin\delta_{ij},\qquad
q_{ij}=G_{ij}\sin\delta_{ij}-B_{ij}\cos\delta_{ij}.
$$

于是 $P_i=\sum_j V_iV_jp_{ij},\ Q_i=\sum_j V_iV_jq_{ij}$。以计算功率偏导与绝对幅值增量组装矩阵：

| 子块 | 非对角元 | 对角元 |
| --- | --- | --- |
| H | $V_iV_jq_{ij}$ | $-Q_i-B_{ii}V_i^2$ |
| N | $V_ip_{ij}$ | $P_i/V_i+G_{ii}V_i$ |
| M | $-V_iV_jp_{ij}$ | $P_i-G_{ii}V_i^2$ |
| L | $V_iq_{ij}$ | $Q_i/V_i-B_{ii}V_i$ |

<div class="hl-key">

令 $r=$ 指定净注入减计算注入。常用写法为 $J\Delta x=r$。教材口径取 $-r$ 为右端，矩阵取残差偏导，下左块为 $K_{\mathrm{书}}=-M$，幅值列乘当前 $V_j$，未知量相应取 $\Delta V_j/V_j$。PV 的发电机无功越限时固定 $Q_G$ 在限值，并改用 PQ 方程。

</div>

直角坐标中记 $\mathbf{1}_{ij}$ 为克罗内克符号。四组偏导为

$$
\begin{aligned}
P_{i,e_j}&=\mathbf{1}_{ij}A_i+e_iG_{ij}+f_iB_{ij},\\
P_{i,f_j}&=\mathbf{1}_{ij}C_i-e_iB_{ij}+f_iG_{ij},\\
Q_{i,e_j}&=-\mathbf{1}_{ij}C_i+f_iG_{ij}-e_iB_{ij},\\
Q_{i,f_j}&=\mathbf{1}_{ij}A_i-f_iB_{ij}-e_iG_{ij}.
\end{aligned}
$$

P–Q 分解法用 $B'\Delta\delta=\Delta P/V$ 和 $B''\Delta V=\Delta Q/V$ 交替更新。$B'$ 非对角为 $-X/(R^2+X^2)$，对角为相邻普通支路贡献之和，略去对地充电及非标准变比影响。$B''$ 非对角为 $-1/X$，对角保留无功相关的对地贡献。有关行列分别取非平衡节点和 PQ 节点。回算支路潮流使用 $S_{ij}=U_i I_{ij}^*$，两端注入之和给出支路净吸收。 [教材第 2 章第 2–5 节，印刷页 38–59 / PDF 页 46–67](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 3. 短路和复合序网

三相短路的电流方向取网络流入故障支路：

$$
I_f=\frac{U_f^{\mathrm{pre}}}{Z_{ff}+Z_f},\qquad
U_i^{\mathrm{post}}=U_i^{\mathrm{pre}}-Z_{if}I_f .
$$

| 横向故障 | 金属性边界 | 正序附加阻抗 |
| --- | --- | --- |
| 三相接地 | 三相端口电压为零 | 0 |
| a 相接地 | $I_b=I_c=0,\ U_a=0$ | $Z_2+Z_0$ |
| b、c 两相短路 | $I_a=0,\ I_b=-I_c,\ U_b=U_c$ | $Z_2$ |
| b、c 两相接地 | $I_a=0,\ U_b=U_c=0$ | $Z_2\parallel Z_0$ |

以 $E$ 为故障口正序开路电压，$I_1=E/(Z_1+Z_\Delta)$。单相经 $Z_f$ 接地时在附加阻抗中另加 $3Z_f$。相间故障加入跨两相的总阻抗。两相各经 $z_f$ 汇接、公共点经 $z_g$ 接地时，$Z_\Delta=z_f+(Z_2+z_f)\parallel(Z_0+z_f+3z_g)$。地回路建模中，中性点阻抗按 $3Z_n$ 计。令 $\alpha=e^{j2\pi/3}$，回算

$$
\begin{aligned}
I_a&=I_0+I_1+I_2,\\
I_b&=I_0+\alpha^2I_1+\alpha I_2,\\
I_c&=I_0+\alpha I_1+\alpha^2I_2 .
\end{aligned}
$$

纵向故障用断口两端电压差，单相断开的完好两相压差为零；两相断开的两个断相电流为零。互易网络的串联开路端口阻抗为 $Z_{pp}+Z_{qq}-2Z_{pq}$。 [教材第 3 章第 2–4 节，印刷页 88–112 / PDF 页 96–120](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 4. 元件动态与积分

$$
\begin{aligned}
\dot\delta &= \omega_s\Delta\omega,\\
2H\,\Delta\dot\omega &= P_m-P_e-D\Delta\omega,\\
I_G&=(S_G/U)^*,\quad E'=U+jX'_dI_G,\quad
Y_L=S_L^*/|U_0|^2 .
\end{aligned}
$$

多机消元 $Y_{\mathrm{red}}=Y_{GG}-Y_{GN}Y_{NN}^{-1}Y_{NG}$，$P_{ei}=\Re[E_i(Y_{\mathrm{red}}E)_i^*]$。多机功率相互耦合，单机功率通常取决于多组相对转角。 [教材第 4 章第 1、4 节，印刷页 123–127、133–136 / PDF 页 131–135、141–144](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

记 $f_n=f(t_n,x_n)$、$h$ 为步长。欧拉预测 $\widetilde x=x_n+hf_n$，改进欧拉校正 $x_{n+1}=x_n+h[f_n+f(t_n+h,\widetilde x)]/2$。隐式梯形用 $x_{n+1}$ 替换预测变量，联立代数方程求解。RK4 以 $(t_n,x_n)$、$(t_n+h/2,x_n+hk_1/2)$、$(t_n+h/2,x_n+hk_2/2)$、$(t_n+h,x_n+hk_3)$ 依次求四级斜率：

$$
x_{n+1}=x_n+\frac{h}{6}(k_1+2k_2+2k_3+k_4).
$$

教材的 $K_i$ 是该级斜率，增量由步长和加权斜率相乘得到。事件切换时保持微分状态连续，按新网络重新求解代数量。 [教材第 5 章第 2、4 节，印刷页 139–142、148–153 / PDF 页 147–150、156–161](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 5. 小干扰判据

$$
A=f_x-f_y g_y^{-1}g_x,\qquad
\det(\lambda I-A)=0.
$$

若 $\lambda=\sigma\pm j\omega$，包络为 $e^{\sigma t}$，$f_d=|\omega|/(2\pi)$，$\zeta=-\sigma/\sqrt{\sigma^2+\omega^2}$。去除参考角结构零根后，相关实部全负表示局部渐近稳定，存在正实部表示不稳定。单机无穷大系统的同步功率系数为 $K_s=P_{\max}\cos\delta_0$。<span class="hl-warn">教材式 6-26 依赖恒阻抗、经典模型和所分析的非周期失稳条件</span>，矩阵第一列为惯性时间常数，其余为同步功率系数矩阵第 2 列至末列，沿过渡运行方式定位其行列式的变号。 [教材第 6 章第 1–2 节，印刷页 166–175 / PDF 页 174–183](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 6. 三类流程及四类手算核验

| 流程 | 写明输入、计算及输出 |
| --- | --- |
| 故障 | 对称：正序网络 → 故障阻抗列 → 故障电流 → 后态电压和支路电流。不对称：三序网络 → 横向或纵向边界与复合序网 → 端口序量 → 各序网络量和相量复原 |
| 暂态 | 潮流及平衡初值 → 切换网络并重算代数量 → 积分动态状态 → 切除后继续积分 → 相对功角和同步性判定 |
| 小干扰：一般过程 | 潮流和平衡点 → 线性化并消去代数量 → A 的相关特征值及阻尼 |
| 小干扰：恒阻抗简化 | 潮流 → 内电势与负荷等值 → 扩充并消元 → 同步系数 → 式 6-26 行列式及过渡运行方式 |

1. **网络与因子表。** 写参考节点、支路方向、分接头所在端及消元顺序。代回 $Ax=b$。
2. **潮流一步。** 写节点类型、净注入、平启动、残差、矩阵口径与状态更新。再算一次功率残差。
3. **故障序网。** 写三相边界、串并联关系及各序量，并用原相量边界检查。
4. **数值积分。** 写步长、起点、各级状态及斜率。下一步从已校正值起算。已知解析解时比较误差。

[期末复习课脉络及综合自测](./review-lecture-notes)
