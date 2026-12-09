# 第 5 章 单母线电源扩建规划（Single-Bus GEP）

> **参考资料**：[《06_单母线电源扩建规划》PDF p.1–60](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)  
> **学习定位**：掌握单母线电源扩建规划（GEP）的模型假设与静态/动态规划区别、筛选曲线法与机组利用小时数经济分界点推导、负荷持续曲线（LDC）与 `CASE1` 手算验算、可靠性三大核心指标（FOR、LOLP、ENS/EENS）完整手算演算、多年动态电源扩建整数规划数学模型与 WASP-IV 求解框架，以及高比例风光储系统引入 ELCC 与时序生产模拟的必要性

<span class="hl-term">电源扩建规划（Generation Expansion Planning, GEP）</span> 在已知未来负荷增长预测的条件下，联合优化决策未来需要新建的发电机组**类型（What）、装机容量与台数（How much）、投产年份（When）及选址位置（Where）**，在满足容量充裕度、供电可靠性、燃料供应与环境排放等约束的前提下，使全规划期折现总成本最小。本章先忽略网络拓扑与地理差异，聚焦「单母线」系统等值模型，系统建立从经济筛选、概率可靠性计算到多年动态整数优化的完整方法体系。

## 1. 单母线模型假设、静态/动态规划与容量备用

### 1.1 单母线等值模型的本质

<span class="hl-term">单母线电源扩建模型</span> 并非指实际电网中只有一条物理母线，而是一种**将全系统所有电源与负荷等值汇集于同一节点、暂不区分地理位置、忽略输电线路热稳定限额与潮流分布的系统级规划等值模型**。其优势在于剥离复杂网络约束，集中求解最优电源结构、装机规模与逐年投产时序；所得总新增容量将作为第 6 章多母线选址与源网协调规划的输入边界。

### 1.2 静态规划与动态规划

| 对比维度 | 静态规划（Static GEP） | 动态规划（Dynamic GEP） |
| :--- | :--- | :--- |
| **研究对象** | 仅针对未来某一个目标水平年（如 2030 年）确定新增装机 | 逐年覆盖整个规划期（如 2027–2031 年）的建设路径 |
| **跨年耦合** | 不显式考虑前期建设路径对后续年份的延续影响 | 前期已投产机组持续存在于后续年份并产生运行费用，存在明确状态转移 |
| **优化原则** | 单年总费用最小 | 全规划期折现总费用最小；<mark>多年动态最优解不能由各年静态最优方案简单拼接得到</mark> |

### 1.3 装机容量演化与规划备用率约束

设第 $t$ 年末系统总装机容量为 $K_t$，由上年在运容量 $K_{t-1}$、当年新投产容量 $K_{\mathrm{new},t}$ 及当年退役容量 $K_{\mathrm{ret},t}$ 递推决定：

$$
K_t = K_{t-1} + K_{\mathrm{new},t} - K_{\mathrm{ret},t}.
$$

为应对负荷波动与设备停运，可计入发电总容量 $P_{G,t}$ 必须满足规划备用率 $r_t$ 约束：

$$
P_{G,t} \ge (1 + r_t)\,P_{L,t}.
$$

例如最大负荷 $P_{L,t} = 1000\,\mathrm{MW}$、已有装机 $500\,\mathrm{MW}$、规划备用率 $r_t = 20\%$，则系统至少需具备 $1.20 \times 1000 = 1200\,\mathrm{MW}$ 容量，新增容量不少于 $1200 - 500 = 700\,\mathrm{MW}$。这 $700\,\mathrm{MW}$ 可由 5 台 $150\,\mathrm{MW}$ A 机组（$750\,\mathrm{MW}$）、3 台 $250\,\mathrm{MW}$ B 机组（$750\,\mathrm{MW}$）、7 台 $100\,\mathrm{MW}$ C 机组（$700\,\mathrm{MW}$）或混合组合满足，因此必须联合比较经济性与可靠性。

[《06_单母线电源扩建规划》PDF p.2–12](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)

## 2. 筛选曲线法（Screening Curve）与负荷持续曲线（LDC）

### 2.1 容量成本与电量成本分解

规划目标不仅比较初始建设投资，而应比较包含资本费用与运行费用的总成本 $\min C_{\mathrm{total}} = C_{\mathrm{capital}} + C_{\mathrm{operation}}$。将单台机组的年度总费用拆解为与发电量无关的**年固定费用**和随年发电量 $E$ 线性增长的**年变动费用**：

$$
C_{\text{年总}} = C_{\mathrm{fixed}} + C_{\mathrm{variable}} = \bigl(C_{\text{年化投资}} + C_{\text{固定运维}}\bigr) + \bigl(c_{\mathrm{fuel}} + c_{\text{变动运维}}\bigr) E.
$$

以课程标准候选电源参数表（[《06_单母线电源扩建规划》PDF p.13–14](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)，初始在运机组 D 为 $2 \times 250\,\mathrm{MW}$，燃料费 $14.355\,\mathrm{R/MWh}$）为例：

| 候选机组 | 单机容量 / MW | 单位投资 / (R/kW) | 寿命 / 年 | 零贴现年化投资 / [R/(kW·年)] | 燃料费 / (R/MWh) | 固定运维 / [R/(kW·月)] | 变动运维 / (R/MWh) | 计划检修 / (天/年) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A：燃油** | $150$ | $300$ | $20$ | $15.000$ | $20.409$ | $1.0$ | $1.0$ | $10$ |
| **B：燃煤** | $250$ | $350$ | $30$ | $11.667$ | $14.000$ | $3.0$ | $3.0$ | $30$ |
| **C：燃气** | $100$ | $250$ | $25$ | $10.000$ | $25.953$ | $2.5$ | $2.5$ | $50$ |

### 2.2 筛选曲线与 B/C 机组经济分界点推导

在零贴现率且暂不计运维与停运的简化口径下，以每 $\mathrm{kW}$ 装机的年利用小时数 $h$（范围 $0\text{–}8760\,\mathrm{h}$）为横轴，将燃料费换算为 $\mathrm{R/kWh}$（除以 $1000$），三类电源的单位容量年总费用函数（即 <span class="hl-term">筛选曲线</span>，图 5-1）为：

$$
\begin{aligned}
C_A(h) &= 15.000 + 0.020409\,h, \\
C_B(h) &= 11.667 + 0.014000\,h, \\
C_C(h) &= 10.000 + 0.025953\,h \qquad \bigl[\text{单位：R/(kW}\cdot\text{年)}\bigr].
\end{aligned}
$$

<figure>

![A 燃油、B 燃煤与 C 燃气三类电源年总费用随年利用小时数 h 变化的筛选曲线](/images/renewable-planning/ch05/screening-curves-abc.png)

<figcaption>图 5-1　三类候选电源年总费用筛选曲线（零贴现率、不含运维与停运简化口径）。来源 《06_单母线电源扩建规划》，PDF p.18。</figcaption>
</figure>

- **求解 B（燃煤）与 C（燃气）的经济分界利用小时数 $h^*$**：令 $C_B(h^*) = C_C(h^*)$：
  $$
  11.667 + 0.014000\,h^* = 10.000 + 0.025953\,h^*
  \implies 0.011953\,h^* = 1.667
  \implies h^* \approx 139.4\,\mathrm{h/\text{年}}.
  $$
  物理规律清晰明确：<mark>当利用小时数极低（$h < 139.4\,\mathrm{h}$）时，造价低的 C 机组具经济优势（适合尖峰备用）；当利用小时数较高（$h > 139.4\,\mathrm{h}$）时，燃料便宜的 B 机组总成本显著更低（适合基荷与腰荷）</mark>。该分界点由算例简化参数决定，不可直接套作通用工程阈值。

### 2.3 负荷持续曲线（LDC）与 `CASE1` 规划结果辨析

将全年 $8760\,\mathrm{h}$ 负荷按由大到小重新排序即得 <span class="hl-term">负荷持续曲线（Load Duration Curve, LDC）</span>（图 5-2），横轴为负荷持续小时数，纵轴为负荷功率，**曲线下方积分面积等于全年总用电量**。LDC 直观划分出**基荷区**（高持续时间，宜配高投资、低变动成本的燃煤/核电机组）、**腰荷区**与**峰荷区**（低持续时间，宜配低初始投资、启停灵活的燃气/抽蓄电源）。

<figure>

![年负荷持续曲线 LDC 示意图，按 2000 小时与 6000 小时划分峰荷区、腰荷区与基荷区](/images/renewable-planning/ch05/load-duration-curve.png)

<figcaption>图 5-2　全年 8760 小时负荷持续曲线（LDC）与峰/腰/基荷分区。来源 《06_单母线电源扩建规划》，PDF p.20。</figcaption>
</figure>

对比课程 `CASE1` 不同成本口径下的最优扩建方案（[《06_单母线电源扩建规划》PDF p.22–26](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)）：

| 算例编号 | 允许候选集合 | 计入费用范围 | 最优新增台数（A / B / C） | 年总费用（千 R/年） | 经济机理释义 |
| :--- | :---: | :--- | :---: | :---: | :--- |
| `CASE1_A1` | A | 仅投资 | 5A（$750\,\mathrm{MW}$） | $11{,}250$ | $5 \times 150{,}000 \times 15 = 11{,}250\text{ 千 R/年}$ |
| `CASE1_AB1` | A, B | 仅投资 | 3B（$750\,\mathrm{MW}$） | $8{,}750$ | $3 \times 250{,}000 \times 11.667 = 8{,}750\text{ 千 R/年}$ |
| `CASE1_ABC1` | A, B, C | 仅投资 | **7C（$700\,\mathrm{MW}$）** | $7{,}000$ | 每台 C 年化投资 $100{,}000\times 250 / 25 = 1000\text{ 千 R/年}$，7 台恰补足 $700\,\mathrm{MW}$ |
| `CASE1_ABC2` | A, B, C | 投资 + 燃料 | **2B + 2C（$700\,\mathrm{MW}$）** | $132{,}028$ | 加入燃料费后，2 台 B（$500\,\mathrm{MW}$）承担大电量基荷，2 台 C（$200\,\mathrm{MW}$）经济补足容量备用 |
| `CASE1_ABC3` | A, B, C | 投资 + 燃料 + 固定运维 | **2B + 2C（$700\,\mathrm{MW}$）** | $156{,}028$ | 纳入固定运维后总费用上升（高固定运维可能抵消低燃料优势），<span class="hl-warn">不同成本口径的费用数字不可直接横向比大小</span> |

[《06_单母线电源扩建规划》PDF p.13–26](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)

## 3. 发电系统可靠性三大指标：FOR、LOLP 与 ENS / EENS

相同总装机容量（如 $1200\,\mathrm{MW}$）的可靠性并非等价：由 $2 \times 600\,\mathrm{MW}$ 大机组构成的方案，任意单台故障即剩 $600\,\mathrm{MW}$ 而无法满足 $1000\,\mathrm{MW}$ 负荷；而 $6 \times 200\,\mathrm{MW}$ 小机组方案单台故障后仍余 $1000\,\mathrm{MW}$。因此必须引入概率可靠性指标：

1. **<span class="hl-term">强迫停运率（Forced Outage Rate, FOR）</span>**：单台机组因随机故障处于不可用状态的概率（相应可用概率为 $1 - \mathrm{FOR}$）。<span class="hl-warn">严禁简单地将 $P_{\text{装机}}(1 - \mathrm{FOR})$ 等同为完全可靠容量</span>。
2. **<span class="hl-term">失负荷概率（Loss of Load Probability, LOLP）</span>**：系统随机可用发电总容量 $P_{\mathrm{available}}$ 低于系统负荷 $P_L$ 的概率：
   $$
   \mathrm{LOLP} = \Pr(P_{\mathrm{available}} < P_L).
   $$
   LOLP 是无量纲概率指标，应用时须明确统计口径与时段，不应与期望失负荷小时数（LOLE）混淆。
3. **<span class="hl-term">缺供电量（ENS）与期望未供电量（EENS）</span>**：在给定状态下的缺供电量为 $\mathrm{ENS} = \max(0, P_L - P_{\mathrm{available}})\cdot\Delta t$；对全系统所有容量停运状态 $s$ 与时段 $t$ 取概率 $p_s$ 加权求和，即得期望未供电量：
   $$
   \mathrm{EENS} = \sum_{t}\sum_{s} p_s \max(0, P_{L,t} - P_{G,s,t})\,\Delta t.
   $$
   引入单位失负荷损失价值（VOLL，如 $5000\text{ 元/MWh}$），可将可靠性量化为经济损失 $C_{\mathrm{ENS}}$ 纳入目标函数——例如 1 小时内缺口 $100\,\mathrm{MW}$ 对应 $\mathrm{ENS} = 100\,\mathrm{MWh}$，经济损失达 $100 \times 5000 = 500{,}000\text{ 元}$。

### 3.1 LOLP 完整手算演算：2 × 600 MW 机组（FOR = 5%）（[《06_单母线电源扩建规划》PDF p.30–33](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)）

设系统负荷恒为 $1000\,\mathrm{MW}$，由 2 台独立的 $600\,\mathrm{MW}$ 机组供电（总装机 $1200\,\mathrm{MW}$，满足 $20\%$ 规划备用率），每台 $\mathrm{FOR} = 5\%$（可用概率 $0.95$）。列出全停运容量概率表（COPT）：

| 机组组合状态 | 可用容量（MW） | 状态概率计算 | 状态概率（%） | 相对 1000 MW 负荷是否失负荷 |
| :--- | :---: | :---: | :---: | :---: |
| 两台均可用 | $1200$ | $0.95 \times 0.95$ | $90.25\%$ | 满足供电 |
| 仅第 1 台停运 | $600$ | $0.05 \times 0.95$ | $4.75\%$ | **失负荷（缺口 $400\,\mathrm{MW}$）** |
| 仅第 2 台停运 | $600$ | $0.95 \times 0.05$ | $4.75\%$ | **失负荷（缺口 $400\,\mathrm{MW}$）** |
| 两台同时停运 | $0$ | $0.05 \times 0.05$ | $0.25\%$ | **失负荷（缺口 $1000\,\mathrm{MW}$）** |

汇总全部失负荷状态概率得：

$$
\mathrm{LOLP} = 4.75\% + 4.75\% + 0.25\% = 1 - 0.95^2 = 9.75\%.
$$

> **核心结论**：<mark>满足 $20\%$ 确定性备用率绝不能保证满足可靠性约束</mark>（如 $\mathrm{LOLP} \le 1\%$）；当单机容量相对于系统规模过大时，单台故障即触发失负荷，LOLP 可高达 $9.75\%$（对应《06》p.33 单选题正确项为 C）。

[《06_单母线电源扩建规划》PDF p.27–35](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)

## 4. 多年动态单母线 GEP 数学模型与 WASP-IV 求解框架

### 4.1 决策变量与多年动态整数规划模型

区分第 $t$ 年**新建台数 $X_{it}$** 与第 $t$ 年末**累计在运台数 $N_{it}$** 是动态电源扩建建模的关键（避免对存量机组重复计算建设投资，同时保证存量机组每年均计入运行费）：

$$
N_{it} = N_{i,t-1} + X_{it} - r_{it} \qquad (X_{it} \in \mathbb{Z}_{\ge 0}),
$$

其中 $r_{it}$ 为第 $t$ 年退役的第 $i$ 类机组台数。

1. **目标函数（全规划期四类折现总费用最小）**：
   $$
   \min \; C_{\mathrm{NPV}} = \sum_{t=1}^{T} \frac{C_{\mathrm{inv},t} + C_{\mathrm{fuel},t} + C_{\mathrm{O\&M},t} + C_{\mathrm{ENS},t}}{(1 + r)^{t-1}},
   $$
   其中各分项分别为：
   - **建设投资成本**：$C_{\mathrm{inv}} = \sum_{t=1}^{T}\sum_{i=1}^{N_g} c_{\mathrm{inv},it} P_{G,i} X_{it}$（例如建 2 台 $300\,\mathrm{MW}$ 机组、造价 $4000\text{ 元/kW}$，总建设投资 $2 \times 300 \times 1000 \times 4000 = 24\text{ 亿元}$）；
   - **燃料费用**：按各机组年发电量 $E_{it}$ 与单位电量燃料费计算（如 $300\,\mathrm{MW}$ 煤电年利用 $5000\,\mathrm{h}$ 得 $E = 150\text{ 万 MWh}$，按 $200\text{ 元/MWh}$ 计年燃料费 $3\text{ 亿元}$）；
   - **运行维护费用**：拆分为随在运容量变化的固定运维与随电量变化的变动运维 $C_{\mathrm{O\&M}} = c_F P_G + c_V E$；
   - **缺供电量损失成本**：$C_{\mathrm{ENS}} = \sum_{t} c_{\mathrm{ENS},t}\mathrm{ENS}_t$，使模型能在「追加可靠性投资」与「承担停电经济损失」之间自动权衡（如《06》p.41 方案 B 建运成本虽高 8 亿元，但缺电损失降低 13 亿元，总成本反降 5 亿元）。

2. **核心约束条件**：
   - **装机备用容量约束**：$P_{G,t}^{\mathrm{existing}} + \sum_{i} P_{G,i} N_{it} \ge (1 + r_t) P_{L,t}$；
   - **强制可靠性上限约束**：$\mathrm{LOLP}_t \le \mathrm{LOLP}_{\max}$（如 $\mathrm{LOLP}_t \le 1\%$）；
   - **燃料供应上限约束**：$F_{\mathrm{existing},jt} + \sum_{i} f_{ij} E_{it} \le F_{jt}^{\max}$；
   - **污染物与碳排放约束（及碳价扩展）**：
     $$
     \begin{aligned}
     \mathrm{Pollu}_{\mathrm{existing},jt} + \sum_{i} e_{ij} E_{it} &\le \mathrm{Pollu}_{jt}^{\max}, \\[4pt]
     \sum_{i,t} e_i E_{it} \le \mathrm{CO}_{2,\max}, \qquad
     C_{\mathrm{carbon}} &= \sum_{i,t} p_{\mathrm{CO}_2} e_i E_{it}.
     \end{aligned}
     $$

### 4.2 WASP-IV 模块架构与 5 年递进算例（`CASE2`）

国际原子能机构开发的经典电源规划软件 **WASP-IV** 由七大模块串行/迭代协同求解（图 5-3）：`LOADSY`（负荷预测与 LDC）$\rightarrow$ `FIXSYS`（现有电源）$\rightarrow$ `VARSYS`（候选电源）$\rightarrow$ `CONGEN`（生成各年候选扩建组合）$\rightarrow$ `MERSIM`（**概率生产模拟与可靠性计算**，将容量配置映射为期望燃料费、LOLP 与 EENS）$\rightarrow$ `DYNPRO`（**动态规划寻优**，在例如 $3^5 = 243$ 条跨年路径中找折现总费用最低轨迹）$\rightarrow$ `REPROBAT`（输出扩建报告）。

<figure>

![WASP-IV 电源扩建规划七大模块顺序流程：LOADSY、FIXSYS、VARSYS、CONGEN、MERSIM、DYNPRO 与 REPROBAT](/images/renewable-planning/ch05/wasp-iv-workflow.png)

<figcaption>图 5-3　WASP-IV 电源扩建规划七模块求解流程。来源 《06_单母线电源扩建规划》，PDF p.44。</figcaption>
</figure>

在课程 5 年递进算例 `CASE2`（规划期 5 年，初始负荷 $500\,\mathrm{MW}$、年增 $100\,\mathrm{MW}$，贴现率 $10\%$，备用率 $20\%$，$\mathrm{LOLP} \le 1\%$，ENS 损失 $5\,\mathrm{R/kWh}$，机组 FOR 分别为 A: $15\%$、B: $5\%$、C: $10\%$、已有 D: $9\%$）中，从 `CASE2_A1` 依次递进至 `CASE2_ABC5`（逐步增加候选电源类型 $\to$ 引入 LDC $\to$ 计入 FOR $\to$ 施加 LOLP 上限 $\to$ 计入 ENS 货币损失），清晰揭示了每增加一项物理或经济边界都会动态改变最优扩建组合与投产节奏。

[《06_单母线电源扩建规划》PDF p.36–50](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)

## 5. 面向高比例风光储的新能源容量扩展规划升级

当系统规划纳入大规模风电、光伏与电池储能时，传统单母线 GEP 必须在以下四个方面完成结构性升级（[《06_单母线电源扩建规划》PDF p.51–55](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)）：

1. **风电与光伏时变可用出力约束**：受风速、辐照度限制，出力上界随时间变化（$a_{\mathrm{wind},t}, a_{\mathrm{PV},t} \in [0, 1]$ 为单位装机最大可发比例）：
   $$
   0 \le P_{\mathrm{wind},t} \le K_{\mathrm{wind}}\,a_{\mathrm{wind},t}, \qquad
   0 \le P_{\mathrm{PV},t} \le K_{\mathrm{PV}}\,a_{\mathrm{PV},t}.
   $$
2. **可靠容量与 <span class="hl-term">有效载荷承载能力（ELCC）</span>**：不能将风光铭牌容量全额计入传统备用不等式，须改写为容量可信度加权充裕度约束：
   $$
   P_{\mathrm{firm}} + P_{\mathrm{wind}}^{\mathrm{credit}} + P_{\mathrm{PV}}^{\mathrm{credit}} + P_{\mathrm{storage}}^{\mathrm{credit}} \ge P_{\text{adequacy requirement}}.
   $$
3. **全年逐时功率平衡与储能跨时段 SOC 状态方程**：
   $$
   \begin{aligned}
   \sum_{i} P_{i,t} + P_{\mathrm{wind},t} + P_{\mathrm{PV},t} + P_{\mathrm{dis},t} - P_{\mathrm{ch},t} &= P_{L,t}, \\[4pt]
   E_{t+1} = E_t + \eta_{\mathrm{ch}} P_{\mathrm{ch},t}\Delta t &- \frac{P_{\mathrm{dis},t}\Delta t}{\eta_{\mathrm{dis}}}.
   \end{aligned}
   $$
4. **为何风光储系统不宜仅依赖传统 LDC**（图 5-4）：传统 LDC 按负荷大小重排，**彻底丢失了时间先后顺序**；而风光储规划必须精确掌握「何时风大光弱、傍晚爬坡有多陡、储能何时充电何时放电、连续数日低风无光期持续多久」，因此<mark>高比例风光储电源扩建规划必须采用典型日或全年 8760 小时时序生产模拟，并辅以 MILP、随机优化或分解算法求解</mark>。

<figure>

![传统 LDC 与新能源时序生产模拟对比框图，强调 LDC 丢失时间顺序而风光储必须保留充放电与连续低风时序](/images/renewable-planning/ch05/ldc-vs-chronological.png)

<figcaption>图 5-4　传统 LDC 方法与高比例风光储时序生产模拟方法的核心差异。来源 《06_单母线电源扩建规划》，PDF p.54。</figcaption>
</figure>

::: tip 单母线规划模型演进脉络
单母线电源扩建遵循「静态筛选曲线初选配比 $\to$ 纳入 FOR/LOLP/EENS 概率可靠性校核 $\to$ 动态多阶段规划（WASP-IV） $\to$ 高比例风光储 ELCC 与 8760 小时时序生产模拟」的演进逻辑；随着新能源渗透率上升，时间顺序耦合约束与灵活性校验逐步成为与容量充裕度同等关键的决策边界。
:::

## 6. 本章作业与解析

### 例 5-1（[《06_单母线电源扩建规划》PDF p.58–59](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view)）：第 5 章课堂四项综合练习完整解答

1. **【备用容量计算】** 系统最大负荷 $1500\,\mathrm{MW}$、已有装机 $900\,\mathrm{MW}$、规划备用率 $15\%$，至少需新增多少装机容量？
   - **解**：必需总容量为 $P_{\text{必需}} = 1500 \times (1 + 15\%) = 1725\,\mathrm{MW}$，故至少需新增：
     $$
     P_{\mathrm{new}} \ge 1725 - 900 = 825\,\mathrm{MW}.
     $$
2. **【燃煤与燃气 $100\,\mathrm{MW}$ 机组经济性比较思路】** 比较两台 $100\,\mathrm{MW}$ 燃煤（采用表 1 B 参数：投资 $350\,\mathrm{R/kW}$、寿命 30 年、燃料 $14\,\mathrm{R/MWh}$）与燃气（C 参数：投资 $250\,\mathrm{R/kW}$、寿命 25 年、燃料 $25.953\,\mathrm{R/MWh}$）机组的年化固定投资与年燃料费用。
   - **解**：统一化为 $100\,\mathrm{MW} = 100{,}000\,\mathrm{kW}$ 口径（零贴现率）：
     - **燃煤机组（$100\,\mathrm{MW}$）**：年化投资 $= 100{,}000 \times \frac{350}{30} = 1{,}166.7\text{ 千 R/年}$；年利用 $h$ 小时对应年燃料费 $= 100\,h \times 14 = 1.4\,h\text{ 千 R/年}$；总年费 $C_{\text{煤}}(h) = 1166.7 + 1.4\,h\text{ 千 R/年}$；
     - **燃气机组（$100\,\mathrm{MW}$）**：年化投资 $= 100{,}000 \times \frac{250}{25} = 1{,}000.0\text{ 千 R/年}$；年燃料费 $= 100\,h \times 25.953 = 2.5953\,h\text{ 千 R/年}$；总年费 $C_{\text{气}}(h) = 1000.0 + 2.5953\,h\text{ 千 R/年}$；
     - 若年利用小时数 $h = 5000\,\mathrm{h}$（基荷），燃煤为 $8{,}166.7\text{ 千 R/年}$，燃气高达 $13{,}976.5\text{ 千 R/年}$，燃煤占绝对优势；若仅作尖峰调峰（$h = 100\,\mathrm{h} < 139.4\,\mathrm{h}$），燃气（$1{,}259.5\text{ 千 R/年}$）反而低于燃煤（$1{,}306.7\text{ 千 R/年}$）。
3. **【独立机组停运概率】** 2 台相互独立的机组强迫停运率 $\mathrm{FOR}$ 均为 $10\%$，计算至少 1 台停运的概率。
   - **解**：单台正常可用概率为 $1 - 0.10 = 0.90$，两台同时可用的概率为 $0.90^2 = 0.81$，故至少 1 台停运的概率为：
     $$
     P(\text{至少 1 台停运}) = 1 - (1 - \mathrm{FOR})^2 = 1 - 0.90^2 = 1 - 0.81 = 19\%.
     $$
4. **【光伏容量可信度分析】** 新增 $500\,\mathrm{MW}$ 光伏装机，为什么对系统容量充裕性的有效贡献通常远小于 $500\,\mathrm{MW}$？
   - **解**：系统容量充裕性由全年净负荷尖峰及高风险失负荷时段决定。光伏发电受太阳辐照昼夜周期、阴雨云遮与季节高度角制约，在无光晚高峰或阴雨高温负荷高峰时刻实际可发功率极低甚至为零；此外随着光伏渗透率提高，晚高峰尖峰后移导致新增光伏的边际有效载荷承载能力（ELCC）进一步递减，因此其可靠容量贡献显著低于 $500\,\mathrm{MW}$ 铭牌容量。
