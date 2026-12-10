# 第 1 章 电力网络的数学模型及求解方法

> 第 1 章从节点电流平衡出发，建立潮流、故障及稳定计算共同使用的网络方程。复习课 00:00–03:30 着重讨论导纳矩阵、阻抗矩阵与因子表。[教材第 1–5 节，印刷页 1–35 / PDF 页 9–43](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 1. 节点方程与导纳矩阵

取参考节点 $0$，令 $U_0=0$。独立注入电流 $I_i$ 以流入节点为正，元件端口电流以从节点流入元件为正。对节点 $i$ 应用基尔霍夫电流定律，普通串联支路的端口电流为 $y_{ij}(U_i-U_j)$，节点对地支路电流为 $y_{i0}U_i$。收集各电压的系数：

$$
I_i=\sum_{j\ne i}y_{ij}(U_i-U_j)+y_{i0}U_i,
\qquad \boldsymbol I=Y\boldsymbol U.
$$

<span class="hl-term">自导纳</span> $Y_{ii}$ 汇集所有关联支路的本端系数及对地导纳。普通支路的互导纳为 $-y_{ij}$，有平行支路时把各条贡献相加。从支路到节点的另一种表达采用删去参考行后的关联矩阵 $A$，统一取支路始端为 $+1$，终端为 $-1$。无分接头时 $u_b=A^\mathsf T U$，$i_b=Y_bu_b$，$I=A i_b$，由此得到 $Y=AY_b A^\mathsf T$。并联到参考点的元件也可作为支路列。 [教材第 1–2 节，式 1-22，印刷页 1–8 / PDF 页 9–16](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

::: tip 普通支路修改

写 $b=e_i-e_j$。新增一条导纳为 $y$ 的支路使 $Y$ 增加 $ybb^\mathsf T$，切除则减去原贡献。并联接地支路只改相应对角元。新增节点时先扩展矩阵，再写入其支路系数。

:::

<figure>

![新增节点、追加支路与切除支路](/images/power-system-computing/ch01/branch-changes.png)

<figcaption>图 1-4　新增节点、追加支路与切除支路。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 8 / PDF 页 16</a>。</figcaption>
</figure>

### 非标准变比与归算侧

设理想变压器的分接头在 $i$ 端，实数变比 $t:1$，串联阻抗 $z$ 在归算后的 $j$ 侧，$y=1/z$。串联电流为 $y(U_i/t-U_j)$，折回 $i$ 端后除以 $t$。因而支路导纳印模及其 $\pi$ 型参数为

$$
\begin{bmatrix}I_{ij}\\I_{ji}\end{bmatrix}
=y\begin{bmatrix}t^{-2}&-t^{-1}\\-t^{-1}&1\end{bmatrix}
\begin{bmatrix}U_i\\U_j\end{bmatrix},
$$

$$
y_s=y/t,\qquad y_{i0}=y(t^{-2}-t^{-1}),\qquad
y_{j0}=y(1-t^{-1}).
$$

图 1-3 的标注是从 $p$ 向 $q$ 看为 $1:k$，且阻抗在 $p$ 侧。对应上式应置 $i=q,\ j=p,\ t=k$，故 $q$ 端自导纳为 $y/k^2$，$p$ 端为 $y$。若把阻抗改归算到另一侧，需按变比平方同时转换。支路退出或分接头变化时，先撤去旧印模，再加上新印模。 [教材第 2 节，式 1-27 至 1-31，印刷页 8–10 / PDF 页 16–18](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![变压器非标准变比支路及其等值电路](/images/power-system-computing/ch01/transformer-tap.png)

<figcaption>图 1-3　变压器非标准变比支路及其等值电路。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 8 / PDF 页 16</a>。</figcaption>
</figure>

> 验算时令 $U_i=tU_j$。在无额外并联元件时，串联支路两端电流均为零。

## 2. 节点阻抗矩阵与支路追加

对 $Y$ 可逆的网络，$Z=Y^{-1}$。保持其余注入为零，在节点 $k$ 注入单位电流，节点响应构成 $Z$ 的第 $k$ 列。故障只需要一列时可直接求解

$$
Yz_k=e_k,\qquad z_k=(Z_{1k},\ldots,Z_{nk})^\mathsf T .
$$

由节点 $i$ 经阻抗 $z$ 引出新节点 $k$ 时，旧块保留，$Z_{pk}=Z_{pi}$，$Z_{kk}=Z_{ii}+z$。直接接参考点时新增对角元为 $z$，新增互阻抗为零。在两已有节点之间追加链支，令 $b=e_i-e_j$，端口压差原为 $b^\mathsf T U$。新支路电流 $i_b$ 在旧网络产生注入 $-bi_b$，由 $zi_b=b^\mathsf T(U-Zbi_b)$ 消去 $i_b$ 得

$$
Z_{\mathrm{new}}=Z-\frac{Zb\, b^\mathsf T Z}{z+b^\mathsf T Zb}.
$$

分母为支路阻抗加原网络的端口驱动点阻抗，必须非零。去除支路可代入负阻抗，若网络被切成无参考通路的子网，须重定参考或单独处理孤岛。 [教材第 3 节，印刷页 12–20 / PDF 页 20–28](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![支路追加法构建节点阻抗矩阵的各阶段](/images/power-system-computing/ch01/zbus-addition.png)

<figcaption>图 1-8　支路追加法构建节点阻抗矩阵的各阶段。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 13 / PDF 页 21</a>。</figcaption>
</figure>

### 两节点手算

取 $y_{10}=4,\ y_{20}=1,\ y_{12}=2$，均为标幺导纳。由节点 1 方程 $I_1=6U_1-2U_2$，节点 2 方程 $I_2=-2U_1+3U_2$，可得

$$
Y=\begin{bmatrix}6&-2\\-2&3\end{bmatrix},\qquad
Z=\frac{1}{14}\begin{bmatrix}3&2\\2&6\end{bmatrix}.
$$

单位注入 $I=(1,0)^\mathsf T$ 时，第二式给出 $U_2=2U_1/3$，代回第一式得 $(U_1,U_2)=(3/14,2/14)$。切除联络支路，两个对角元各减 $2$，两个互导纳各加 $2$，得到 $Y_{\rm new}=\operatorname{diag}(4,1)$ 和 $Z_{\rm new}=\operatorname{diag}(1/4,1)$。两节点对地通路仍在，互阻抗为零。

## 3. 消去、三角分解与因子表

对 $Ax=b$，选择第 $k$ 个主元 $d_k$，将以下各行减去主元行的适当倍数。三角分解把消元运算存起来。按教材的<span class="hl-term">因子表</span>口径，记当前剩余子矩阵中的第 $k$ 列为 $\ell_{ik}=a_{ik}^{(k)}$，将主元行规格化，保存 $u_{kj}=a_{kj}^{(k)}/d_k$，其中 $d_k=a_{kk}^{(k)}$。剩余元素更新为 $a_{ij}^{(k+1)}=a_{ij}^{(k)}-\ell_{ik}u_{kj}$。表内对角保存 $d_k^{-1}$，下三角保存 $\ell_{ik}$，上三角保存 $u_{kj}$。应用于右端时：

$$
c_k=d_k^{-1}\left(b_k-\sum_{i<k}\ell_{ki}c_i\right),
\qquad
x_k=c_k-\sum_{j>k}u_{kj}x_j.
$$

前代按编号递增，回代按编号递减。<span class="hl-warn">主元为零或过小时应按求解器规则交换主元</span>，并将相同行变换施于右端。对于固定的系数矩阵，<mark>多个右端量共享同一次分解</mark>。 [教材第 4 节，印刷页 20–27 / PDF 页 28–35](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

### 二阶因子表手算

设 $A=\begin{bmatrix}4&2\\2&3\end{bmatrix}$，$b=(10,8)^\mathsf T$。先得 $d_1^{-1}=1/4$、$u_{12}=2/4$、$\ell_{21}=2$。剩余主元 $d_2=3-2(1/2)=2$，对角第二项保存 $1/2$。前代得 $c_1=10/4=2.5$、$c_2=(8-2\times2.5)/2=1.5$。回代得 $x_2=1.5$、$x_1=2.5-0.5\times1.5=1.75$。复核 $4(1.75)+2(1.5)=10$、$2(1.75)+3(1.5)=8$。

## 4. 稀疏性与优化编号

非零元可按行或列压缩保存，结构包括非零值、对应列或行索引和指针。消去某节点等价于在其仍保留的邻点间引入等值连接，原来为零的矩阵位置可能成为<span class="hl-term">填充元</span>。

| 方法 | 度数更新 | 计算含义 |
| --- | --- | --- |
| 静态 | 一次按原始连接度排序 | 排序代价低，后续结构变化不参与排序 |
| 半动态 | 更新剩余节点度数，只跟踪已移除的连接 | 反映删点，忽略新填充 |
| 动态 | 同时更新删除连接与新填充 | 每轮按当前剩余图选择节点，排序代价较高 |

<figure>

![三种节点编号对应的消元填充结构](/images/power-system-computing/ch01/fill-in.png)

<figcaption>图 1-13　三种节点编号对应的消元填充结构。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 5 节，印刷页 33 / PDF 页 41</a>。</figcaption>
</figure>

## 本章作业与解析

<figure>

![例 1-1 与例 1-2 的五节点等值网络](/images/power-system-computing/ch01/example-network.png)

<figcaption>图 1-5　例 1-1 与例 1-2 的五节点等值网络。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 9 / PDF 页 17</a>。</figcaption>
</figure>

- **例 1-1 与例 1-2。** 依图将每条线路的两端充电电纳写入对角元。在例 1-1 中，节点 4 的电流通道仅为 4–3 变压器支路，故 $Y_{44}=1/(k_{43}^2z_{43})$，$Y_{43}=-1/(k_{43}z_{43})$。例 1-2 把 $k_{43}$ 从 $0.95$ 改为 $0.97$，将同一公式的新旧值相减。归算于节点 3 侧的 $z_{43}=0.031+j0.248$ 保持不变，$Y_{33}$ 保持原值。代入得到 $\Delta Y_{44}\approx-0.02244+j0.17954$、$\Delta Y_{43}\approx0.01077-j0.08617$。其余节点只受自身关联元件影响。 [教材第 2 节，例 1-1、例 1-2，印刷页 9–10 / PDF 页 17–18](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
- **习题 1-1、1-2。** 从图 1-14 逐支路累加四个端口系数，变比分接头归算到相应端。修改同一变压器时以新旧印模之差代入。新接或切除普通支路可分别用 $+ybb^\mathsf T$ 和 $-ybb^\mathsf T$。用修改后各对角元的接线关系复核。 [教材第 5 节后习题，印刷页 34 / PDF 页 42](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
- **习题 1-3、1-7。** 前者从对地树支开始扩阶，连接两个已有节点时使用链支更新。后者以图 1-17 画出各轮剩余图，记录被消去节点的邻点，只有原先未直接连接的邻点对才贡献结构填充。 [教材第 5 节后习题，印刷页 34–35 / PDF 页 42–43](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
