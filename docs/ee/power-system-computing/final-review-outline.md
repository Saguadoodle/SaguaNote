---
pageClass: course-material
---

# 《电力系统工程计算方法》期末复习总纲

链接：[课程概览](./) · [期末速查表](./exam-cheatsheet) · [复习课脉络与综合自测](./review-lecture-notes)

## 总览：核心考点画像与题型预判

- **考试安排与题型**：第 17 周**闭卷考试**（<mark>可带计算器</mark>）；<span class="hl-warn">没有选择题、没有填空题，全部为简答题 + 计算题</span>，共 **7–8 道大题**（A 卷约 8 道、B 卷约 7 道，其中 B 卷计算比重偏高）。
- **公式与算量**：极复杂的展开公式（如潮流展开式）<mark>试卷会给出</mark>，简洁核心公式需熟记；计算题均为<span class="hl-term">小算例</span>（如潮流迭代 1 步、微分方程算 1–2 步），重点考算法流程意识，**应答尽答、看清题目要求步数**。
- **三大必出主线（老师 41:40 点明）**：**潮流计算**、**故障分析（尤其简单不对称故障）**、<strong>稳定分析（暂态/小干扰）</strong>必考！

| 章节 | 老师精确划定范围与书页 | 预计题型 | 必拿分 / 高频易错与排除点 |
|---|---|---|---|
| **第 1 章 电网模型** | 导纳节点方程；**p.7** 导纳阵 4 条；**p.12** 阻抗物理意义；**p.20–24** 高斯消去与三角分解 | 简答、综合计算（融入潮流） | 给电路图必会手算 <mark>$\boldsymbol Y$ 阵</mark>；<span class="hl-warn">1.4.3 因子表不考，跳过！</span> |
| **第 2 章 潮流计算** | **p.38** 节点类型；**p.39** 式 (2-10)/(2-12)；**p.45/52** 直角与极坐标牛拉法；**p.55–57** P–Q 分解简化 | **必考简答 + 小算例计算** | <mark>$P_i=P_{Gi}-P_{Li}$ 为净注入</mark>；看例 2-1 练手算 **1 步**；熟记 P–Q 分解近似步骤；<span class="hl-warn">2.6 负荷静特性不考！</span> |
| **第 3 章 故障计算** | **p.90** 对称流程图与例 3-1；**p.107–110** 简单不对称边界与复合序网；**p.111** 图 3-30 流程 | **必考简答 + 画图 + 计算** | <mark>单相接地、两相短路、两相接地</mark>边界条件与复合序网必会画；**p.111 文字步骤**既答简答又指导计算 |
| **第 4 章 元件模型** | **p.123** 转子运动方程；**p.126–127** 收缩导纳阵与 **p.127 功率特性两句话** | 简答 | 精准背下 **p.127 中间两句话**；<span class="hl-warn">4.2 励磁系统不考！</span> |
| **第 5 章 暂态稳定** | **p.140** 式 (5-1) 微代数方程；**p.141–142** 一般过程；**p.148–153** 改进欧拉 / RK4 公式与算例 | **必考简答 + 数值积分计算** | <span class="hl-warn">跳过 5.3 节！</span><mark>不背推导，死记改进欧拉与 RK4 更新公式</mark>，套例 5-1/5-2 手算 1–2 步 |
| **第 6 章 小干扰稳定** | **p.167** 李雅普诺夫线性化/判稳与一般过程；**p.172 中下部** 恒阻抗 8 步计算步骤 | **简答 / 流程题** | 区分<span class="hl-term">一般过程（p.167，6 步）</span>与<span class="hl-term">恒阻抗实用步骤（p.172，8 步）</span>及行列式 $\rho>0$ |

> **已明确排除不考清单（严格不超范围）**：① **1.4.3 因子表**（19:12 明言不用考虑）；② **2.6 负荷静特性**（26:58 明言不予考虑）；③ **4.2 励磁调节系统**（34:19 暂不看）；④ **5.3 节**（36:00 大纲不要求）。

---

## 第一章：电网模型（教材 p.1–24）

链接：[章节精要](./ch01-network-models)

> **一眼抓框架**：本章常与潮流综合出题——核心抓住 4 件事：① 给电路图写出<mark>导纳形式节点方程</mark>并手算 **$\boldsymbol Y$ 阵（p.7 四条）**；② **$\boldsymbol Z$ 阵物理意义（p.12）**；③ **高斯消去与三角分解（p.20–24）**；④ <span class="hl-warn">不看 1.4.3 因子表</span>。

### 1.1 核心考点精要

- **节点方程（导纳形式与阻抗形式）**：
  - 导纳形式：<mark>$\boldsymbol I = \boldsymbol Y \boldsymbol U$</mark>（注入节点为正），最适合潮流计算（$\boldsymbol Y$ 高度稀疏、极易形成与修改）；
  - 阻抗形式：<mark>$\boldsymbol U = \boldsymbol Z \boldsymbol I$</mark>（$\boldsymbol Z = \boldsymbol Y^{-1}$ 为满阵），稳态潮流不便，但在<span class="hl-term">故障计算与稳定分析</span>中应用广泛。
- **节点导纳矩阵 $\boldsymbol Y$ 形成四条法则（p.7 底部，老师点名“够用”！）**：
  1. 阶数等于电网的**独立节点数 $n$**（不含参考/零电位点）；
  2. 为<span class="hl-term">对称稀疏矩阵</span>（$Y_{ij}=Y_{ji}$），每行非对角非零元个数 = 该节点所连不接地支路数；
  3. **自导纳 $Y_{ii}$**：等于<mark>与节点 $i$ 相连的所有支路导纳之和</mark>（含对地支路）：$Y_{ii} = y_{i0} + \sum_{j \in i} y_{ij}$；
  4. **互导纳 $Y_{ij}\ (i\ne j)$**：等于<mark>节点 $i、j$ 之间支路导纳的负值</mark>：$Y_{ij} = -y_{ij}$（无直接支路则为 $0$）。
- **节点阻抗矩阵 $\boldsymbol Z$ 的物理意义（p.12）**：
  - 当仅在节点 $j$ 注入单位电流（$I_j=1$）、其余节点全部开路（$I_k=0,\ k\ne j$）时，各节点电压即等于 $\boldsymbol Z$ 第 $j$ 列元素；
  - **自阻抗 $Z_{ii}$**：节点 $i$ 对参考点的<mark>开路驱动点（入端）等值阻抗</mark>；**互阻抗 $Z_{ij}$**：节点 $j$ 注入单位电流时在开路节点 $i$ 产生的电压（互易网络有 $Z_{ij}=Z_{ji}$）。
- **线性方程组求解（p.20–24）**：
  - **高斯消去法**：对增广矩阵按行依次**规格化（主元化 1）+ 消元**化为上三角阵，再自下而上**回代**求 $x_n \to x_1$；
  - **三角分解法（$A = LR$ 或 $A = LDU$）**：先将系数矩阵分解为下三角 $L$ 与上三角 $R$（对称阵有 $A=LDL^{\mathsf T}$），再依次前代解 $LF=B$、回代解 $RX=F$，右端项变化时无需重复分解矩阵。<span class="hl-warn">1.4.3 因子表不要求！</span>

### 1.2 教材重点截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c1_p07_ybus.png" alt="教材 p.7 导纳矩阵四条归纳">
<figcaption>图 1-1：教材 p.7 — 图 1-2 与节点导纳矩阵形成四条法则（老师 18:04 原话点名）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c1_p12_zbus.png" alt="教材 p.12 阻抗矩阵物理意义">
<figcaption>图 1-2：教材 p.12 — 节点阻抗矩阵元素的物理意义（老师 18:30 点名）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c1_p20_gauss.png" alt="教材 p.20 高斯消去法">
<figcaption>图 1-3：教材 p.20 — 高斯消去法消元步骤</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c1_p22_lu.png" alt="教材 p.22 三角分解法">
<figcaption>

图 1-4：教材 p.22 — 三角分解法 $A=LR$ 基本原理

</figcaption>
</figure>
</div>

---

## 第二章：电力系统潮流计算（教材 p.38–58）

链接：[章节精要](./ch02-power-flow)

> **一眼抓框架**：<strong>必考大章！</strong>抓住 4 块——① **三类节点划分（p.38）**；② **潮流方程与净注入 $P_i=P_{Gi}-P_{Li}$（p.39）**；③ **直角/极坐标牛拉法方程、对比及手算 1 步流程（p.45–54）**；④ **P–Q 分解法简化近似步骤（p.55–57）**。

### 2.1 核心考点精要

- **一、节点类型划分（p.38，为什么划分：每节点 4 个量 $P,Q,V,\theta$，但仅 2 个方程，必须给定 2 量求 2 量）**：

| 节点类型 | 给定已知量 | 待求未知量 | 极坐标迭代方程数 | 直角坐标迭代方程数 | 典型对象 |
|---|---|---|---|---|---|
| **PQ 节点**（$m$ 个） | $P_i,\ Q_i$ | $V_i,\ \theta_i$（或 $e_i,f_i$） | **2 个**（$P,Q$） | **2 个**（$P,Q$） | 变电站负荷、定功率电厂（最多） |
| **PV 节点**（$n-1-m$ 个） | $P_i,\ V_i$ | $Q_i,\ \theta_i$（或 $e_i,f_i$） | **1 个**（仅 $P$） | **2 个**（$P$ 与 $V^2=e^2+f^2$） | 有无功备用发电厂、调压站 |
| **平衡节点**（1 个） | $V_n,\ \theta_n=0^\circ$ | $P_n,\ Q_n$ | **0 个**（收敛后回算） | **0 个**（收敛后回算） | 主调频电厂（平衡全网网损、定相角基准） |

> 极坐标总方程数为 <mark>$n - 1 + m$</mark>，直角坐标总方程数为 <mark>$2(n-1)$</mark>，故**极坐标少 $n-1-m$ 个方程（等于 PV 节点数）**！

- **二、潮流方程与净注入功率（p.39，式 2-10 & 2-12）**：
  - 复杂展开式试卷通常会给，但必须牢记：<mark>$P_i = P_{Gi} - P_{Li},\ Q_i = Q_{Gi} - Q_{Li}$</mark> 是**节点净注入功率**（流入网络为正，负荷取负）！
  - 直角坐标（式 2-10）：$P_i = e_i\sum(G_{ij}e_j-B_{ij}f_j) + f_i\sum(G_{ij}f_j+B_{ij}e_j)$，$Q_i = f_i\sum(G_{ij}e_j-B_{ij}f_j) - e_i\sum(G_{ij}f_j+B_{ij}e_j)$；
  - 极坐标（式 2-12）：$P_i = V_i\sum V_j(G_{ij}\cos\theta_{ij}+B_{ij}\sin\theta_{ij})$，$Q_i = V_i\sum V_j(G_{ij}\sin\theta_{ij}-B_{ij}\cos\theta_{ij})$（$\theta_{ij}=\theta_i-\theta_j$）。
- **三、牛顿–拉夫逊法求解流程（考手算 1 步必备模板！）**：
  1. 形成节点导纳阵 $\boldsymbol Y = \boldsymbol G + j\boldsymbol B$，赋各节点电压初值（通常平启动 $V^{(0)}=1\angle 0^\circ$，即 $e^{(0)}=1,\ f^{(0)}=0$）；
  2. **计算功率不平衡量（残差）**：$\Delta P_i^{(0)} = P_{is} - P_i^{(0)}$，$\Delta Q_i^{(0)} = Q_{is} - Q_i^{(0)}$（直角坐标 PV 节点另算 $\Delta V_i^{2(0)} = V_{is}^2 - (e_i^{(0)2}+f_i^{(0)2})$）；
  3. 检查收敛条件 $\max|\Delta W| < \varepsilon$；未收敛则**形成雅可比矩阵 $\boldsymbol J^{(0)}$**（极坐标修正方程 $\begin{bmatrix}\Delta\boldsymbol P\\\Delta\boldsymbol Q\end{bmatrix}=-\begin{bmatrix}\boldsymbol H & \boldsymbol N\\\boldsymbol K & \boldsymbol L\end{bmatrix}\begin{bmatrix}\Delta\boldsymbol\theta\\\boldsymbol V_D^{-1}\Delta\boldsymbol V\end{bmatrix}$）；
  4. **求解线性修正方程**得修正量（$\Delta e, \Delta f$ 或 $\Delta\theta, \Delta V$），**更新电压状态**（$x^{(1)}=x^{(0)}+\Delta x^{(0)}$）；<span class="hl-warn">看清题干要求只算 1 步就到此为止！</span>
- **四、P–Q 分解法简化近似全过程（p.55–57，极高频简答题！）**：
  1. **有功–无功解耦**：高压电网 $X \gg R$，有功主要受相角影响、无功主要受电压幅值影响，故令雅可比矩阵中耦合子块 <mark>$\boldsymbol N = 0,\ \boldsymbol K = 0$</mark>，拆成独立的两组方程 $\Delta\boldsymbol P = -\boldsymbol H\Delta\boldsymbol\theta$ 与 $\Delta\boldsymbol Q = -\boldsymbol L\boldsymbol V_D^{-1}\Delta\boldsymbol V$；
  2. **雅可比矩阵常数化（三大近似）**：
     - ① 线路两端相角差很小（$<10^\circ\sim 20^\circ$）：<mark>$\cos\theta_{ij}\approx 1,\ G_{ij}\sin\theta_{ij}\ll B_{ij}$</mark>；
     - ② 节点无功对地等效导纳远小于自导纳虚部：<mark>$Q_i/V_i^2 \ll B_{ii}$（即 $Q_i \ll V_i^2 B_{ii}$）</mark>；由此得 $H_{ij}\approx V_i V_j B_{ij},\ L_{ij}\approx V_i V_j B_{ij}$，两边左乘 $\boldsymbol V_D^{-1}$ 并令右端电压标幺值 $\approx 1$；
     - ③ **进一步提升效率**：形成 $\boldsymbol B'$（$n-1$ 阶）时<span class="hl-term">略去对有功影响小的对地支路（充电电容、非标准变比）</span>，非对角 $B'_{ij}=-X_{ij}/(R_{ij}^2+X_{ij}^2)$；形成 $\boldsymbol B''$（$m$ 阶）时<span class="hl-term">略去线路电阻 $R$</span>（保留对地无功支路），非对角 $B''_{ij}=-1/X_{ij}$。
  3. **最终修正方程**：<mark>$\Delta\boldsymbol P/\boldsymbol V = \boldsymbol B'\Delta\boldsymbol\theta$、$\Delta\boldsymbol Q/\boldsymbol V = \boldsymbol B''\Delta\boldsymbol V$</mark>（系数阵为常数对称阵，迭代中仅需三角分解一次，内存省、速度快！）。

### 2.2 教材重点截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p38_bus_types.png" alt="教材 p.38 节点类型划分">
<figcaption>图 2-1：教材 p.38 — PQ、PV、平衡三类节点划分</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p39_pf_eq.png" alt="教材 p.39 潮流方程">
<figcaption>图 2-2：教材 p.39 — 直角式 (2-10) 与极坐标式 (2-12) 潮流方程</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p45_nr_rect.png" alt="教材 p.45 直角坐标牛拉法">
<figcaption>图 2-3：教材 p.45 — 直角坐标牛拉法方程 (2-50)~(2-53)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p48_nr_flow.png" alt="教材 p.48 牛拉法流程图与例2-1">
<figcaption>图 2-4：教材 p.48 — 图 2-5 牛顿法流程图与例 2-1 题干</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p49_ex21.png" alt="教材 p.49 例2-1 第一步">
<figcaption>图 2-5：教材 p.49 — 例 2-1 节点导纳阵与第一步不平衡量计算</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p52_nr_polar.png" alt="教材 p.52 极坐标牛拉法">
<figcaption>图 2-6：教材 p.52 — 极坐标牛拉法修正方程 (2-67)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p53_nr_polar_j.png" alt="教材 p.53 极坐标雅可比">
<figcaption>图 2-7：教材 p.53 — 极坐标雅可比矩阵元素公式 (2-69)~(2-70)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p55_pq_approx1.png" alt="教材 p.55 P-Q分解第一步">
<figcaption>图 2-8：教材 p.55 — P–Q 分解法解耦近似式 (2-71)~(2-72)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p56_pq_approx2.png" alt="教材 p.56 P-Q分解常数化">
<figcaption>图 2-9：教材 p.56 — P–Q 分解法常数化推导 (2-73)~(2-80)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c2_p57_pq_bmat.png" alt="教材 p.57 B'与B''">
<figcaption>

图 2-10：教材 p.57 — $\boldsymbol B'、\boldsymbol B''$ 改进措施与式 (2-83)~(2-86)

</figcaption>
</figure>
</div>

---

## 第三章：电力系统故障计算（教材 p.87–112）

链接：[章节精要](./ch03-fault-analysis)

> **一眼抓框架**：<strong>必考大章！</strong>老师明确表示“考故障则<mark>简单不对称故障必考</mark>”——牢牢掌握：① **对称短路流程（p.90 图 3-6）与公式**；② **单相接地 / 两相短路 / 两相接地边界条件与复合序网画法（p.107–110）**；③ **不对称短路计算文字流程（p.111 图 3-30）**。

### 3.1 核心考点精要

- **一、故障分类与分析目的**：按位置分<span class="hl-term">横向故障（短路/接地）</span>与<span class="hl-term">纵向故障（断线）</span>；按对称性分**对称短路（三相）**与**不对称故障**。求解 **$t=0$ 故障瞬间**电流与电压分布，用于设备选型与保护整定。
- **二、对称短路计算（p.89–91，图 3-6 + 例 3-1）**：
  - 核心公式（故障点 $f$ 经阻抗 $z_f$ 短路，故障前正序电压 $\dot V_f^{(0)}$）：

    $$
    \dot I_f = \frac{\dot V_f^{(0)}}{Z_{ff} + z_f},\qquad \dot V_i = \dot V_i^{(0)} - Z_{if}\,\dot I_f,\qquad \dot I_{pq} = \frac{k\dot V_p - \dot V_q}{z_{pq}}
    $$

  - **计算流程（图 3-6，可考简答或小计算）**：① 输入原始数据 → ② 形成节点导纳阵并进行三角分解 → ③ 选择故障点 $f$ → ④ 求阻抗矩阵第 $f$ 列元素（$Z_{ff}$ 及各 $Z_{if}$）→ ⑤ 算故障点短路电流 $\dot I_f$ → ⑥ 算全网各节点电压 $\dot V_i$ → ⑦ 算指定支路电流 $\dot I_{pq}$ → ⑧ 输出结果。
- **三、简单不对称故障边界条件与复合序网（p.107–110，核心必考！）**：
  正序为有源网 $\dot V_{F(1)} = \dot V_F^{(0)} - Z_{FF(1)}\dot I_{F(1)}$，负/零序为无源网 $\dot V_{F(2)} = -Z_{FF(2)}\dot I_{F(2)}$、$\dot V_{F(0)} = -Z_{FF(0)}\dot I_{F(0)}$；统一正序电流 <mark>$\dot I_{F(1)} = \dfrac{\dot V_F^{(0)}}{Z_{FF(1)} + Z_\Delta}$</mark>：

| 横向故障类型 | 三相边界条件（故障口） | 对称分量关系（复合序网连接） | 附加阻抗 $Z_\Delta$（金属性 $z_f=z_g=0$） |
|---|---|---|---|
| **a 相单相接地** | $\dot I_b=\dot I_c=0,\ \dot V_a - z_f\dot I_a=0$ | $\dot I_{F(1)}=\dot I_{F(2)}=\dot I_{F(0)}$；**正、负、零序网串联**（加 $3z_f$） | <mark>$Z_{FF(2)} + Z_{FF(0)} + 3z_f$</mark>（金属性 $Z_2+Z_0$） |
| **b、c 两相短路** | $\dot I_a=0,\ \dot I_b+\dot I_c=0,\ \dot V_b-\dot V_c=z_f\dot I_b$ | $\dot I_{F(0)}=0,\ \dot I_{F(2)}=-\dot I_{F(1)}$；**正、负序网并联**（零序断开） | <mark>$Z_{FF(2)} + 2z_f$（或 $+z_f$）</mark>（金属性 $Z_2$） |
| **b、c 两相接地** | $\dot I_a=0,\ \dot V_b=\dot V_c=0$（金属性） | $\dot V_{F(1)}=\dot V_{F(2)}=\dot V_{F(0)},\ \sum\dot I_{F(q)}=0$；**正、负、零序网并联** | <mark>$Z_{FF(2)} \parallel Z_{FF(0)}$</mark>（经阻抗见表 3-2） |

> 序量回算相量（$\alpha = e^{j120^\circ}$）：$\dot I_a = \dot I_0+\dot I_1+\dot I_2$，$\dot I_b = \dot I_0+\alpha^2\dot I_1+\alpha\dot I_2$，$\dot I_c = \dot I_0+\alpha\dot I_1+\alpha^2\dot I_2$。

- **四、简单不对称故障计算文字流程（p.111 图 3-30，老师 31:20 重点点名！）**：
  1. **输入数据**（元件正/负/零序参数、故障类型与故障点位置）；
  2. **潮流计算**（获取故障前各节点正常电压 $\dot V_i^{(0)}$；简化计算可取标幺值 $1\angle 0^\circ$）；
  3. **形成正、负、零序网络导纳（或阻抗）矩阵**（注意发电机仅正序有电势源，变压器接法决定零序通路）；
  4. **求故障口各序自阻抗 $Z_{FF(q)}$ 与互阻抗 $Z_{iF(q)}$**（横向取 $Z_{FF(q)}=Z_{ff(q)}$，纵向断口取 $Z_{FF(q)}=Z_{ff(q)}+Z_{f'f'(q)}-2Z_{ff'(q)}$）；
  5. **判别故障类型并算故障口各序电流与电压**（由表 3-2 求 $Z_\Delta, K_2, K_0$，进而求 $\dot I_{F(1)}, \dot I_{F(2)}, \dot I_{F(0)}$ 及 $\dot V_{F(q)}$）；
  6. **计算全网任意节点各序电压与支路各序电流**，最后通过对称分量合成**还原各相电流与相电压**并输出结果。

### 3.2 教材重点截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p89_sym_eq.png" alt="教材 p.89 对称短路公式">
<figcaption>图 3-1：教材 p.89 — 对称短路计算基本公式 (3-6)~(3-10)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p90_sym_flow.png" alt="教材 p.90 图3-6与例3-1">
<figcaption>图 3-2：教材 p.90 — 图 3-6 对称短路框图与例 3-1 电路（老师 27:49 点名）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p91_ex31.png" alt="教材 p.91 例3-1解答">
<figcaption>图 3-3：教材 p.91 — 例 3-1 短路电流与全网电压支路电流回算</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p107_asym_1g.png" alt="教材 p.107 单相接地边界">
<figcaption>图 3-4：教材 p.107 — 单相接地短路边界条件与式 (3-48)~(3-49)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p108_seq_nets.png" alt="教材 p.108 复合序网图">
<figcaption>图 3-5：教材 p.108 — 图 3-24 单相接地 & 图 3-25 两相短路接地复合序网</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p109_2ph.png" alt="教材 p.109 两相短路与断线">
<figcaption>图 3-6：教材 p.109 — 两相短路（图 3-26）及纵向断线边界条件</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p110_tab32.png" alt="教材 p.110 表3-2">
<figcaption>

图 3-7：教材 p.110 — 表 3-2 各种不对称故障 $Z_\Delta, K_2, K_0$ 速查表

</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c3_p111_asym_flow.png" alt="教材 p.111 图3-30不对称流程">
<figcaption>图 3-8：教材 p.111 — 图 3-30 简单不对称短路计算框图（老师 31:20 重点点名）</figcaption>
</figure>
</div>

---

## 第四章：发电机和负荷的数学模型（教材 p.123–127）

链接：[章节精要](./ch04-generator-load-models)

> **一眼抓框架**：本章重点极凝练——只背两处：**p.123 同步机转子运动方程** + **p.127 中间两句话（复杂电力系统功率特性特点）**；<span class="hl-warn">4.2 励磁调节系统不考！</span>

### 4.1 核心考点精要

- **一、同步发电机转子运动方程（p.123，式 4-1~4-3）**：

  $$
  \frac{T_J}{\omega_N}\frac{\mathrm d^2 \delta}{\mathrm d t^2} = \Delta M_* \approx P_{T*} - P_{E*} = \Delta P_*
  $$

  写成一阶状态方程（标幺值形式，式 4-3）：

  $$
  \begin{cases} \dfrac{\mathrm d \delta}{\mathrm d t} = (\omega_* - 1)\omega_N \\[5pt] \dfrac{\mathrm d \omega_*}{\mathrm d t} = \dfrac{1}{T_J}(P_{T*} - P_{E*}) \end{cases}
  $$

  其中 $\delta$ 为转子 $q$ 轴与同步旋转参考轴夹角（rad），$\omega_N$ 为同步角速度（$2\pi f_N$），$T_J$ 为发电机惯性时间常数（s），$P_T、P_E$ 分别为机械输入功率与电磁输出功率标幺值。
- **二、复杂电力系统功率特性特点（p.126–127，老师 34:05 精确点出这两句话！）**：
  - 将负荷按恒阻抗并入导纳阵、消去所有非电源中间节点后，得到仅保留 $n$ 个发电机电动势节点的收缩导纳阵 $\boldsymbol Y_G = \boldsymbol Y_{GG} - \boldsymbol Y_{GN}\boldsymbol Y_{NN}^{-1}\boldsymbol Y_{NG}$，第 $i$ 台机电磁功率 $P_{Ei} = \dfrac{E_{Gi}^2}{|Z_{ii}|}\sin\alpha_{ii} + \sum_{j=1,j\ne i}^{n}\dfrac{E_{Gi}E_{Gj}}{|Z_{ij}|}\sin(\delta_{ij}-\alpha_{ij})$。
  - **必须精准记住的两大特点（p.127 原文）**：
    1. <mark>任一发电机输出的电磁功率，都与所有发电机的电动势及电动势间的相对角有关，因而任何一台发电机运行状态的变化，都要影响其余所有发电机的运行状态。</mark>
    2. <mark>任一台发电机的功角特性，是它与其余所有发电机的转子间相对角（共 $n-1$ 个）的函数，是多变量函数，因而不能在 $P\text{-}\delta$ 平面上画出功角特性。同时，功率极限的概念也不明确，一般也不能确定其功率极限。</mark>
- *(概念补充：负荷静态模型包含恒阻抗 $Z$、恒电流 $I$、恒功率 $P$ 即 ZIP 模型，动态模型主要为感应电动机负荷。)*

### 4.2 教材重点截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c4_p123_swing.png" alt="教材 p.123 转子运动方程">
<figcaption>图 4-1：教材 p.123 — 同步发电机转子运动方程 (4-1)~(4-3)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c4_p127_power_char.png" alt="教材 p.127 复杂系统功率特性两句话">
<figcaption>图 4-2：教材 p.127 — 复杂电力系统功率特性两大特点（老师 34:05 精确点名）</figcaption>
</figure>
</div>

---

## 第五章：电力系统暂态稳定计算（教材 p.140–153）

链接：[章节精要](./ch05-transient-stability)

> **一眼抓框架**：<strong>必考大章！</strong>跳过 5.3 节，直抓三处：① **微代数方程数学模型组成（p.140 式 5-1）**；② **暂态稳定计算一般过程（p.141–142 图 5-4）**；③ **改进欧拉法与四阶龙格–库塔法迭代更新公式（p.150–152），不背推导，直接套公式手算 1–2 步！**

### 5.1 核心考点精要

- **一、暂态稳定数学模型组成（p.140，式 5-1）**：

  $$
  \begin{cases} \dfrac{\mathrm d \boldsymbol x}{\mathrm d t} = \boldsymbol f(\boldsymbol x, \boldsymbol y) & \text{（微分方程：动态元件，状态变量 }\boldsymbol x\text{ 不可突变）} \\[5pt] \boldsymbol g(\boldsymbol x, \boldsymbol y) = \boldsymbol 0 & \text{（代数方程：电网与稳态约束，代数变量 }\boldsymbol y\text{ 在故障切换瞬间可突变）} \end{cases}
  $$

  - **微分方程包括**：同步机转子运动方程、电动势变化方程、原动机调速器、励磁与 PSS、感应电动机、直流与 FACTS 动态方程；
  - **代数方程包括**：电力网络方程（$\boldsymbol I=\boldsymbol Y\boldsymbol U$）、同步机定子电压方程、直流线路电压方程。
- **二、暂态稳定计算的一般过程（p.141–142，图 5-4）**：
  1. **初值计算**：故障前潮流计算，求正常运行稳态量 $\boldsymbol y_{(0)}$ 及动态元件状态初值 $\boldsymbol x_{(0)}$；
  2. **建立方程**：形成微分方程 $\boldsymbol f$ 与代数方程 $\boldsymbol g$，置 $t=0$；
  3. **故障/操作判断与网络切换**：检查 $t$ 时刻是否发生故障或开关操作——若有则修改方程（如故障投入/切除），**保持状态变量 $\boldsymbol x$ 连续不变**，重解网络代数方程得切换瞬间新 $\boldsymbol y$；
  4. **步进积分求解**：采用数值积分（交替或联立求解微代数方程）推进一个步长 $\Delta t$，得 $\boldsymbol x_{(t+\Delta t)}, \boldsymbol y_{(t+\Delta t)}$；
  5. **稳定判别与循环**：检查各机相对功角（如是否 $>180^\circ$）判断系统是否失稳；若未失稳且 $t < t_{\max}$，置 $t = t+\Delta t$ 返回第 3 步继续计算直至达到 $t_{\max}$。
- **三、微分方程数值解法迭代更新公式（p.150–153，核心必背计算公式！）**：
  针对初值问题 $\dfrac{\mathrm d x}{\mathrm d t} = f(x, t)$，步长 $h = \Delta t = t_{k+1} - t_k$：
  1. **改进欧拉法（预测–校正法，式 5-35~5-36，精度 $O(h^3)$）**：

     $$
     \text{① 欧拉预测：}\tilde{x}_{k+1} = x_k + h\,f(x_k, t_k),\qquad \text{② 梯形校正：}x_{k+1} = x_k + \frac{h}{2}\Big[f(x_k, t_k) + f(\tilde{x}_{k+1}, t_{k+1})\Big]
     $$

  2. **四阶龙格–库塔法（RK4，式 5-37~5-38，精度高、每步算 4 次斜率）**：

     $$
     \begin{aligned} K_1 &= f(x_k,\ t_k), & K_2 &= f\!\left(x_k + \frac{h}{2}K_1,\ t_k + \frac{h}{2}\right), \\ K_3 &= f\!\left(x_k + \frac{h}{2}K_2,\ t_k + \frac{h}{2}\right), & K_4 &= f(x_k + hK_3,\ t_k + h), \end{aligned}
     $$

     $$
     x_{k+1} = x_k + \frac{h}{6}(K_1 + 2K_2 + 2K_3 + K_4)
     $$

  3. **隐式梯形积分法（式 5-40，数值稳定性极好，适合刚性方程）**：

     $$
     x_{k+1} = x_k + \frac{h}{2}\Big[f(x_k, t_k) + f(x_{k+1}, t_{k+1})\Big]\quad\text{（右端含未知 }x_{k+1}\text{，联立代数求解）}
     $$

> **手算两步演练（教材例 5-1 & 例 5-2：$\dot x = t^2 + t - x,\ x(0)=0,\ h=0.1$，Python 精确验算）**：
> - **改进欧拉**：第 1 步（$t=0\to 0.1$）：<span style="display:block;overflow-x:auto;padding:0.4em 0">$k_1=f(0,0)=0\implies \tilde x_1=0\implies k_2=f(0.1,0)=0.11\implies x_1=0+0.05(0+0.11)=\mathbf{0.0055}$</span>；第 2 步（$0.1\to 0.2$）：<span style="display:block;overflow-x:auto;padding:0.4em 0">$k_1=0.1045\implies \tilde x_2=0.01595\implies k_2=0.22405\implies x_2=\mathbf{0.021928}$</span>。
> - **RK4**：第 1 步（$0\to 0.1$）：<span style="display:block;overflow-x:auto;padding:0.4em 0">$K_1=0,\ K_2=f(0.05,0)=0.0525,\ K_3=f(0.05,0.002625)=0.049875,\ K_4=f(0.1,0.0049875)=0.105013\implies x_1=\frac{0.1}{6}(0+2\times 0.0525+2\times 0.049875+0.105013)=\mathbf{0.005163}$</span>。

### 5.2 教材重点截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c5_p140_dae.png" alt="教材 p.140 暂态稳定数学模型">
<figcaption>图 5-1：教材 p.140 — 图 5-2 与式 (5-1) 暂态稳定微代数方程组成</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c5_p142_ts_flow.png" alt="教材 p.142 图5-4暂态稳定框图">
<figcaption>图 5-2：教材 p.142 — 图 5-4 电力系统暂态稳定计算原理框图</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c5_p150_euler.png" alt="教材 p.150 改进欧拉公式与例5-1">
<figcaption>图 5-3：教材 p.150 — 改进欧拉法更新公式 (5-35)~(5-36) 与例 5-1</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c5_p151_rk4.png" alt="教材 p.151 RK4公式与表5-3">
<figcaption>图 5-4：教材 p.151 — 表 5-3 与四阶龙格–库塔法更新公式 (5-37)~(5-38)</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c5_p152_rk4_ex.png" alt="教材 p.152 例5-2与隐式梯形法">
<figcaption>图 5-5：教材 p.152 — 例 5-2（表 5-4）与隐式梯形积分式 (5-40)</figcaption>
</figure>
</div>

---

## 第六章：电力系统小干扰稳定分析（教材 p.166–172）

链接：[章节精要](./ch06-small-signal-stability)

> **一眼抓框架**：刚学过、范围极干净——牢记**两套流程 + 一条判据**：① **李雅普诺夫线性化与判稳定理 + 6 步一般过程（p.167）**；② **负荷按恒定阻抗计算时的 8 步实用计算步骤与行列式判据 $\rho>0$（p.172 中下部）**。

### 6.1 核心考点精要

- **一、李雅普诺夫线性化与稳定性判据（p.166–167）**：
  - 将 $\dot{\boldsymbol x} = \boldsymbol h(\boldsymbol x)$ 在稳定平衡点 $\boldsymbol x_0$ 泰勒展开并略去高阶项，得线性化小扰动状态方程：<mark>$p\,\Delta\boldsymbol x = \boldsymbol A\,\Delta\boldsymbol x$</mark>（$\boldsymbol A = \left.\frac{\partial\boldsymbol h}{\partial\boldsymbol x}\right|_{\boldsymbol x_0}$），特征方程 <mark>$\det(\boldsymbol A - \lambda \boldsymbol I) = 0$</mark>。
  - **判稳定理（李雅普诺夫第一法）**：
    - 矩阵 $\boldsymbol A$ 所有特征值**实部均为负** → 平衡点<mark>渐近稳定</mark>（与高阶项无关）；
    - 矩阵 $\boldsymbol A$ **至少有一个正实部特征值** → 平衡点<mark>不稳定</mark>（与高阶项无关）；
    - 无正实部特征值但有**实部为零的特征值**（零根或纯虚根）→ 临界情况，稳定性取决于高阶项。
- **二、小干扰稳定分析的一般过程（p.167，6 步）**：
  1. 列出各元件微分方程和网络方程；
  2. 对给定运行情况进行潮流计算，求稳态平衡点各变量稳态值；
  3. 对微分方程和网络方程在稳态值附近线性化；
  4. 消去代数变量，求得线性化小扰动状态方程及状态矩阵 $\boldsymbol A$；
  5. 由状态矩阵 $\boldsymbol A$ 求全部特征值；
  6. 确定或判断特征值实部符号，判定系统在给定运行条件下是否稳定。
- **三、负荷按恒定阻抗计算时的小干扰稳定实用步骤（p.172 中下部，8 步，老师 39:45 精确点名！）**：
  1. 进行正常运行情况下的**潮流计算**；
  2. 根据潮流结果求出各发电机的**内电动势 $E_{Gi}$ 及转子角度 $\delta_i$**；
  3. 求出各负荷的**恒定等值阻抗**；
  4. 在各发电机节点后追加内电动势节点，组装扩充节点导纳矩阵（式 4-19）；
  5. **消去网络中的全部非电源节点**，求得只剩发电机内电动势节点的等值收缩导纳阵 $\boldsymbol Y_G$；
  6. 按式 (6-12) 计算各**同步功率系数 $K_{ij}$**；
  7. 组成式 (6-26) 行列式 $\rho = \begin{vmatrix} T_{J1} & K_{12} & \cdots & K_{1n_G} \\ \vdots & \vdots & \ddots & \vdots \\ T_{Jn_G} & K_{n_G 2} & \cdots & K_{n_G n_G} \end{vmatrix}$，计算其值并<mark>根据 $\rho > 0$ 的正负判断系统非周期静态稳定性</mark>；
  8. 若求静态稳定极限，则保持各发电机内电动势不变，进行过渡运行情况潮流计算，重复步骤 (6)(7) 直至 $\rho$ 由正变为负。

### 6.2 教材重点截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c6_p167_lyap.png" alt="教材 p.167 李雅普诺夫判据与一般过程">
<figcaption>图 6-1：教材 p.167 — 李雅普诺夫判稳定理与小干扰稳定 6 步一般过程</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/power-system-computing/final-review/book/c6_p172_steps.png" alt="教材 p.172 恒定阻抗小干扰8步步骤">
<figcaption>图 6-2：教材 p.172 — 式 (6-26) 与负荷按恒定阻抗计算 8 步流程（老师 39:45 精确点名）</figcaption>
</figure>
</div>

---

## 附：2026-12-04 期末复习串讲完整课程纪要（00:00–45:01）

- **课程信息**：电力系统工程计算方法｜苏向敬｜2026-12-04 08:20–09:05（第 12 周周五第 1 节，1 教 201），以下按全段原声精听完整记录（已修正平台自动字幕全部误识）。

1. **考试安排与卷面重大变化（00:23–05:45）**：因合考人数多协调不出教室，考试推迟至**第 17 周（闭卷，可带计算器）**，相隔 5 周务必及时回顾。教师看过试卷后预警：今年**无填空、无选择，全部为简答与计算题，共 7–8 道**（A 卷约 8 道、B 卷约 7 道，B 卷计算比重偏高）。极复杂公式（如潮流长展开式）试卷会给，简洁基础公式自记；要求计算与简答**应答尽答、能写多少写多少**。
2. **全书六章逻辑总串（05:45–15:35）**：按“由简到繁、时间尺度由大到小”串联全书——第 1 章电网模型（$Y/Z$ 阵，全书统一基础）→ 第 2 章潮流（稳态断面，为故障与稳定提供初态）→ 第 3 章故障（横向接地/纵向断线、对称/不对称、$t=0$ 瞬间，用于设备选型与保护整定）→ 第 4 章发电机与负荷模型（决定 $t>0$ 振荡发散的动态特性，ZIP 与电动机负荷）→ 第 5 章暂态稳定（大扰动后同步能力，微代数方程+改进欧拉/RK4）→ 第 6 章小干扰稳定（小扰动，李雅普诺夫线性化与判稳定理+恒阻抗行列式 $\rho$）。
3. **第 1 章 电网模型（15:35–20:03）**：重点写导纳形式节点方程（给网络能写方程）、手算导纳矩阵（**p.7 底部四行字够用**）；看 **p.12 阻抗矩阵物理意义**；**p.20 起看高斯消去与三角分解，1.4.3 因子表不要求、不用考虑**；本章常与潮流结合出题。
4. **第 2 章 潮流计算（20:03–27:05）**：看 **p.38 节点类型划分**（PQ/PV/平衡）；留意 **p.39 式 (2-10)/(2-12)**（强调 $P_i = P_{Gi}-P_{Li}$ 为节点净注入）；核心掌握 **p.45 直角坐标牛拉法**与 **p.52 极坐标牛拉法**的方程形式与求解流程（对比极坐标方程数少），仿照 **例 2-1** 练小算例迭代 1 步（看清步数、用足时间检查）；重点看 **p.55 P–Q 分解法**如何一步步简化近似解耦成常数阵 $\boldsymbol B'、\boldsymbol B''$；**2.6 负荷静特性暂不考虑**。
5. **第 3 章 故障计算（27:05–32:55）**：对称故障重点看 **p.90 流程图（图 3-6）**与 **例 3-1**（可答简答或考小算例计算）；**p.105 简单不对称故障为必考重点**——重点掌握 **p.107 起**常见接地/短路类型的**边界条件与复合序网画法**，以及 **p.111 不对称计算流程（图 3-30，记住文字步骤即可，既答简答又转化为计算步骤）**；同时宽慰学生 7–8 道题中仍以简答为主、仅个别小算例计算题。
6. **第 4 章 发电机与负荷模型（32:55–34:40）**：重点看 **p.123 同步机转子运动方程**，以及 p.126 推导后的 **p.127 中间两句话（复杂电力系统功率特性特点）**；**励磁系统暂不看**。
7. **第 5 章 暂态稳定（34:40–38:30）**：重点看 **p.140 式 (5-1) 微分—代数方程组成**与 **p.141–142 计算一般过程**；跳过 5.3（大纲不要求），直入 **5.4 数值解法（p.148 起）**，重点背熟**改进欧拉法、龙格–库塔法（及隐式积分）迭代更新公式**（无需看推导），仿教材例题练手算 1–2 步即可轻松拿分。
8. **第 6 章 小干扰稳定（38:30–40:15）**：6.1 节掌握**李雅普诺夫线性化、判稳定理与一般过程（p.167）**；6.2 节重点掌握 **p.172 中下部：负荷按恒定阻抗计算时的小干扰稳定计算步骤**。
9. **押题思路与平时分提醒（40:15–45:01）**：本次串讲覆盖 A/B 卷及往年常考点，7–8 道大题中**潮流、故障、稳定三大主线必出**。平时分（30%）中 15 分为**潮流 + 故障两份电子版实验报告**（传云盘即可、当天封口下载，务必核实拿满），另 15 分为**考勤点名**（有客观合理理由可后续课下线下消一次，每次限消 1 次）。

<details>
<summary>展开完整版课程时间轴与逐段详细纪要</summary>

## 《电力系统工程计算方法》期末复习串讲完整课程纪要

- **课程名称**：电力系统工程计算方法
- **授课教师**：苏向敬（上海电力大学）
- **授课时间**：2026-12-04 08:20–09:05（第 12 周周五第 1 节，1 教 201）
- **参考教材**：邱晓燕《电力系统分析的计算机算法（第二版）》（印刷页 1–190，PDF 页 = 印刷页 + 8）
- **核对依据**：45 分钟全段课堂原声人工精听（已纠正平台自动字幕全部误识别，如“协调不出那么多教室”“小干扰稳定”“复合序网”“负荷静特性”“励磁”“李雅普诺夫线性化和判稳定理”“恒定阻抗”等）

---

## 一、时间轴总览（00:00–45:01）

| 录播时间 | 阶段主题 | 核心内容与精确教材页码 |
|---|---|---|
| **00:23–05:45** | 考试安排、题型变化与备考提醒 | 推迟至第 17 周闭卷考（可带计算器）；**无选择填空，全为简答+计算题，共 7–8 道**（A 卷约 8 道、B 卷约 7 道，B 卷计算比重偏高）；极复杂公式会给、简洁公式自记；要求应答尽答。 |
| **05:45–15:35** | 全书六章知识框架总串 | 从基础建模（第 1 章）→ 稳态初态（第 2 章潮流）→ $t=0$ 瞬间故障（第 3 章）→ 动态元件（第 4 章发电机与负荷）→ 大扰动暂态稳定（第 5 章）→ 小扰动小干扰稳定（第 6 章），呈现“由简入繁、时间尺度由大到小”的递进逻辑。 |
| **15:35–20:03** | **第 1 章 电网模型** | 节点方程（导纳形式）必会写；**p.7 底部四行字（导纳矩阵形成法则）**；**p.12 阻抗矩阵物理意义**；**p.20 起高斯消去与三角分解**；**明确排除 1.4.3 因子表（不要求）**。 |
| **20:03–27:05** | **第 2 章 潮流计算** | **p.38 节点类型划分**；**p.39 式 (2-10)、(2-12) 潮流方程**（强调 $P_i=P_{Gi}-P_{Li}$）；**p.42/45 直角坐标牛拉法**（看例 2-1，考小算例算 1 步）；**p.52 极坐标牛拉法**（比较方程数减少）；**p.55 P–Q 分解法简化近似步骤**；**明确排除 2.6 负荷静特性**。 |
| **27:05–32:55** | **第 3 章 故障计算** | **p.87/90 对称故障流程图（图 3-6）与例 3-1**；**p.105 简单不对称故障（必考）**；**p.107 起接地/短路边界条件与复合序网画法**；**p.111 不对称短路计算流程（图 3-30，文字描述+转化为计算步骤）**；提醒计算题仅占少数、小算例为主。 |
| **32:55–34:40** | **第 4 章 发电机与负荷模型** | **p.123 同步机转子运动方程**；**p.126–127 电动势节点导纳阵推导与 p.127 中间两句话（复杂系统功率特性特点）**；**明确排除励磁系统**。 |
| **34:40–38:30** | **第 5 章 暂态稳定** | **p.140 式 (5-1) 微分—代数方程组成**；**p.141–142 暂态稳定计算一般过程**；跳过 5.3（大纲不要求）；**p.148 起第 5.4 节改进欧拉法、龙格–库塔法（隐式积分）迭代更新公式，仿例题手算 1–2 步**（无需背推导）。 |
| **38:30–40:15** | **第 6 章 小干扰稳定** | 6.1 李雅普诺夫线性化与判稳定理 + 小干扰稳定一般过程（p.167）；**p.172 中下部：负荷按恒定阻抗计算时的小干扰稳定完整计算步骤**。 |
| **40:15–42:15** | 串讲总结与押题逻辑 | 本次串讲覆盖 A/B 两套卷及往年常考点，一张卷放不下全部内容；7–8 道大题很好抓主线——**潮流、故障、稳定必出**。 |
| **42:15–45:01** | 平时分（30%）与考勤说明 | 期末 70% + 平时 30%（含 15 分两份电子版实验报告：潮流 + 故障，云盘提交当天封口；另 15 分考勤点名，有客观理由可线下来消，每次限消 1 次）。 |

---

## 二、逐段详细纪要（按原声时间轴完整还原）

### 1. 考试安排与卷面重大变化（00:23–05:45）
- **考试时间**：原拟 13–14 周考，因本课多班合考人数多、一时协调不出足够教室，最终定于**第 17 周（正常考试周）**。距离第 12 周相隔 5 周，提醒考前务必重新复习，切忌松懈遗忘。
- **卷面题型与题量**：
  - 教师昨日看过试卷，今年出题**一改往年纯背诵风格，提高了计算题比重**；
  - **没有填空题、没有选择题，全部为简答题与计算题**；
  - 总题量 **7–8 道**（A 卷约 8 道、B 卷约 7 道，题型一致，其中 B 卷计算题比重偏高一些）。
- **闭卷与公式政策**：**闭卷考试**（可带计算器）；涉及非常复杂的长公式（如潮流一大堆展开式）**试卷会给出**，但简洁明了的基础公式须自己记忆。
- **作答策略**：计算题反而是最容易拿分的题型（简单理论套入小算例），要求**应答尽答、能写多少写多少**。

### 2. 全书六章知识体系总串（05:45–15:35）
- 全书共六章，形成一条严密递增的工程分析主线（**复杂度递增、时间尺度递减**）：
  1. **第 1 章 电网模型**：导纳矩阵 $\boldsymbol Y$、阻抗矩阵 $\boldsymbol Z$ 是全书统一的基础模型，后续潮流、故障、稳定均建立于此。
  2. **第 2 章 潮流计算**：稳态时间断面分析（已知部分节点量与网络拓扑求全网电压幅值与相角），既解决稳态分布，又为后续故障与稳定分析提供**初始运行状态**。
  3. **第 3 章 故障分析**：分为**横向故障（接地/短路）**与**纵向故障（断线）**，按对称性分为**三相对称短路**与**三相不对称故障（涉及复合序网）**；求解的是 **$t=0$ 故障瞬间**的状态分布，用于设备选型与继电保护整定。
  4. **第 4 章 发电机与负荷模型**：大扰动后系统在 $t>0$ 时间内是否振荡发散，本质取决于动态元件——发电机的机电/电磁暂态与负荷模型（恒阻抗/恒电流/恒功率 ZIP 及电动机负荷），而电网本身是简洁线性网络。
  5. **第 5 章 暂态稳定**：大扰动后发电机能否保持同步运行；由微分方程与代数方程联立构成，通过改进欧拉、龙格–库塔等数值积分求解。
  6. **第 6 章 小干扰稳定**：小扰动稳定性，核心为**李雅普诺夫线性化**与**判稳定理**，教材结合电力系统实际给出恒阻抗等效替代，最终导出判稳行列式 $\rho$ 的表达式。

### 3. 逐章精确划重点（15:35–40:15）
- **第 1 章 电网模型（15:35–20:03）**
  - **1.1 电网的节点方程**：重点关注**用导纳形式表示的节点方程**（给一个网络，必须能写出其节点方程）；了解阻抗形式（稳态/潮流不便、稳定分析常用）及关联矩阵。
  - **1.2 节点导纳矩阵**：最基础，**给一个电路图必须能算出其 $\boldsymbol Y$ 阵**；教师原话点名——**“书第 7 页最下面那一段话（四行字）就已经够用了。”**
  - **1.3 节点阻抗矩阵（p.12）**：重点看**节点阻抗矩阵元素的物理意义**。
  - **1.4 电网方程求解（p.20 起）**：前两小节**高斯消去法、三角分解法**重点看；**第三小节“因子表”当时不是要求内容，不用考虑！**
  - 命题提示：本章单独出大题可能不大，更易与潮流等章节综合考查（例如算潮流前先求 $\boldsymbol Y$ 阵）。
- **第 2 章 潮流计算（20:03–27:05）**
  - **节点类型划分（p.38）**：因方程数与变量数不等，必须划分 **PQ、PV、平衡节点**，掌握各自给定与待求量。
  - **潮流方程表达式（p.39，式 2-10 与式 2-12）**：直角坐标（2-10）与极坐标（2-12）重点留意（长公式试卷通常会给，但须懂规律）；**务必理解 $P_i$ 的物理含义：$P_i$ 是节点净注入功率，等于 $P_{Gi}-P_{Li}$**。
  - **牛顿–拉夫逊法（p.42 起，最核心）**：了解高斯–塞德尔法，核心掌握<strong>直角坐标牛拉法（p.45 起）</strong>与<strong>极坐标牛拉法（p.52 起）</strong>的方程形式与求解过程，并对比二者差异（极坐标变量少、方程数少很多）。
  - **计算题提示**：考试不会出教材例 2-1 那么长的两三页手算，而是给一个**小算例让你迭代 1 步**（带计算器，看清题干要求步数，不要死算到收敛浪费时间，做完用足时间检查）；建议把例 2-1 的第 1 步流程看透并能类比。
  - **P–Q 分解法（p.55 起）**：重点掌握在极坐标牛拉法基础上经历了**哪些简化近似**，如何一步步解耦并转化为常数矩阵 $\boldsymbol B'、\boldsymbol B''$。
  - **排除**：**2.6 负荷静特性暂时不予考虑。**
- **第 3 章 故障计算（27:05–32:55）**
  - **对称短路计算（p.87 起）**：重点看 **p.90 流程图（图 3-6）**（先算故障点电流电压，再推算全网任意节点电压与支路电流）及 **例 3-1**；流程图既可用于答简答题，也可能配合小算例考计算。
  - **简单不对称故障（p.105 起，若考故障则必考！）**：
    - 区分横向（接地/短路）与纵向（断线）；
    - **p.107 起**：重点掌握前面较简洁的接地/短路类型（如**单相接地、两相短路、两相短路接地**）的**边界条件推导与复合序网画法**；
    - **p.111 简单不对称短路计算流程（图 3-30）**：重点掌握**文字描述步骤**（不要求背诵框内全部复杂公式）；早期常考简答题写流程，现在趋势是把流程图转化为小算例计算步骤，先记熟流程即可同时应对简答与计算。
  - 宽心提醒（32:20）：总题量就 7–8 道，大部分仍是简答题、仅个别几道小算例计算题，上述可计算之处不会全出，旨在有备无患。
- **第 4 章 发电机和负荷的数学模型（32:55–34:40）**
  - **p.123**：重点看**同步发电机转子运动方程**；
  - **p.126–127**：理解电动势节点间导纳阵 $\boldsymbol Y_G$ 推导后，重点看 **p.127 中间两句话（复杂电力系统功率特性特点）**；
  - **排除**：**励磁调节系统暂不看**；负荷模型仅作概念了解。
- **第 5 章 暂态稳定计算（34:40–38:30）**
  - **p.140（式 5-1）**：重点看**暂态稳定数学模型组成（微分方程 + 代数方程）**；
  - **p.141–142**：关注**暂态稳定计算的一般过程**；
  - **跳过 5.3 节**（大纲不要求），直入 **5.4 节数值解法（p.148 起）**：
    - 重点掌握**改进欧拉法、龙格–库塔法（及隐式梯形积分）的迭代更新公式**；
    - **不要抠中间推导过程**，理解后直奔公式并仿照教材例题练手，考场给一个微分方程套公式手算 1–2 步即可轻松拿分。
- **第 6 章 小干扰稳定分析（38:30–40:15）**
  - **6.1 节（p.167）**：掌握**李雅普诺夫线性化**与**判稳定理**（一般性理论，针对状态矩阵 $\boldsymbol A$），以及**小干扰稳定分析的一般过程**；
  - **6.2 节（p.172 中下部）**：重点掌握**当负荷按恒定阻抗计算时，电力系统小干扰稳定判定的完整计算步骤**。

### 4. 复习方法、押题思路与平时分提醒（40:15–45:01）
- 本次串讲覆盖了 A/B 两套卷及往年常考关键点，一张 7–8 道题的试卷装不下全部内容，但**潮流、故障、稳定三大主线必出**；复习时要做到“条理清晰、重点突出”。
- **平时分（占总评 30%）提醒**：
  1. **实验报告（15 分）**：两份（潮流 + 故障）电子版上传至课程云盘，无需纸质版，当天封口下载，务必确认提交无误；
  2. **考勤点名（15 分）**：缺勤有客观合理理由可在后续课下主动线下补消（睡过头等不予通过），且**每次到课限消 1 次**，不允许一学期只来一次就全消。

</details>
