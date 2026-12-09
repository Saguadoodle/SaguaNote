# 第 8 章 新能源并网特性与不确定性优化运行

> **参考资料**：[《09_新能源不确定性运行》PDF p.2–85](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)  
> **学习定位**：掌握大规模新能源并网的随机性/波动性/间歇性特征与五类系统运行冲击（反调峰、弱惯量调频、潮流多变、电压越限与平衡难题）、凸优化基本定义、不确定性优化核心范式（确定性备用法、两阶段随机优化与随机电力市场出清、单/两阶段鲁棒优化与时空预算约束、机会约束与 SAA、基于风险的 VaR/CVaR 模型、上下界极端场景优化）及其横向对比，熟练完成三场景随机调度算例与两节点不确定阻塞算例定量推导

随着高比例风电与光伏替代传统同步发电机组，电网运行面临的不确定性显著放大。仅依靠单一预测值与固定经验备用的确定性模型，在新能源出力偏离预测时既可能面临高额实时再调度与切负荷成本，也可能在重调度后引发输电线路过载。本章从新能源并网的物理冲击出发，系统构建面向高比例新能源电力系统的**不确定性优化运行方法体系**，并讨论提升系统灵活性的四大工程路径。

## 1. 新能源并网特性与五类系统运行冲击

### 1.1 随机性、波动性与间歇性的精确区分

| 特性维度 | 严谨物理定义 | 风电与光伏典型表现 |
| :--- | :--- | :--- |
| **<span class="hl-term">随机性</span>** | 实际出力值与预测值之间的不可确知偏差 | 源于风速与地表辐照度受天气系统、地形和微气象影响的预报误差 |
| **<span class="hl-term">波动性</span>** | 连续时间轴上（秒、分、小时、日、季）发电出力的动态变化 | 风速秒/分钟级阵风骤变；光伏云团遮挡引起瞬时跌落以及日出日落周期变化 |
| **<span class="hl-term">间歇性</span>** | 发电出力时有时无、非连续不间断的供给特征 | 风速低于切入风速或高于切出风速停机；光伏夜间出力恒为零及阴雨天大幅降出力 |

### 1.2 大规模新能源并网对规划运行的五方面冲击

1. **调峰与备用成本激增**：风电显著的反调峰特性使等效负荷峰谷差拉大（图 8-1，京津唐电网实测日负荷低谷位于凌晨 04:00 左右，而张家口风电总加出力恰在凌晨 02:26 达峰值 $386.60\,\mathrm{MW}$、晚间负荷较高时段跌至 $0.53\,\mathrm{MW}$），迫使系统增配旋转备用、抬高运行成本。

<figure>

![2009 年 5 月 28 日京津唐电网实测负荷曲线与张家口地区风电出力总加曲线上下对照图，展示凌晨反调峰特征](/images/renewable-planning/ch08/wind-anti-peaking-real.png)

<figcaption>图 8-1　京津唐电网负荷与张家口风电出力实测反调峰对照曲线。来源 《09_新能源不确定性运行》，PDF p.13。</figcaption>
</figure>

2. **弱惯量与调频困难**：传统同步发电机转子储存旋转动能 $E = \frac{1}{2}J\omega^2$（$J$ 为转动惯量，$\omega$ 为同步角速度），在功率缺额瞬间可自动释放动能阻尼频率骤降。而风电经电力电子变流器并网后其机械惯量与电网频率解耦，光伏更是静止元件无物理惯量，大规模替代火电会显著**降低系统等效惯量并压缩调频资源**。
3. **潮流分布多变**：集中式大型风光基地（如甘肃酒泉/新疆送出通道）经高压输电远送，出力随机波动导致主网潮流方向与断面负载率剧烈变化；分布式电源就近接入配电网则通常减少上级输电网受电并降低网损，但可能引发配网双向潮流。
4. **电力电量平衡高度依赖预测**：可控火电与预测性较强的常规负荷之间嵌入了不可控风电场，必须优先提升功率预测精度以支撑平衡决策。
5. **弱电网末端电压大幅波动**：我国风电基地多位于主网末端、短路比低，风电出力快速增长会导致送出母线电压剧烈跌落与波动（图 8-2，白城电网同发风场 $220\,\mathrm{kV}$ 东母线电压在 7:55 短时跌落至约 $213\text{–}215\,\mathrm{kV}$）。

<figure>

![白城电网同发风场等六条 220 kV 母线在 7:40 至 8:25 期间因风电出力快增引起的电压幅值波动实测曲线](/images/renewable-planning/ch08/wind-voltage-fluctuation.png)

<figcaption>图 8-2　风电出力快速增长引起的白城电网 220 kV 区域母线电压波动实测曲线。来源 《09_新能源不确定性运行》，PDF p.18。</figcaption>
</figure>

[《09_新能源不确定性运行》PDF p.4–18](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)

## 2. 新型电力系统确定性优化与凸优化基础

有功功率运行调度以最小化 $\bigl(C_{\mathrm{fuel}} + C_{\mathrm{operation}} + C_{\mathrm{ancillary}} + C_{\mathrm{loadcut}}\bigr)$ 为目标，电源规划在此基础上加入建设投资成本 $C_{\mathrm{invest}}$，一般最优化问题写作：

$$
\min \; f_0(\mathbf{x}) \qquad
\text{subject to} \quad f_i(\mathbf{x}) \le 0 \;(i=1,\dots,m), \quad g_j(\mathbf{x}) = 0 \;(j=1,\dots,p).
$$

在工程求解中，<span class="hl-term">凸优化（Convex Optimization）</span> 具有「任一局部最优解必为全局最优解」的优良性质，要求等式约束为线性仿射方程 $\mathbf{A}\mathbf{x} = \mathbf{b}$，且目标函数 $f_0$ 与所有不等式约束 $f_i$ 均为凸函数：
- **凸集**：集合 $\mathcal{C}$ 内任意两点 $\mathbf{x}_1, \mathbf{x}_2 \in \mathcal{C}$ 的连线段均包含于 $\mathcal{C}$ 内，即 $\theta \mathbf{x}_1 + (1-\theta)\mathbf{x}_2 \in \mathcal{C}\;(\forall \theta \in [0, 1])$（图 8-3 中 (a) 为凸集，凹缺圆 (b) 与缺失边界三角形 (c) 为非凸集）；
- **凸函数**：定义域为凸集且对任意 $\mathbf{x}, \mathbf{y}$ 与 $\theta \in [0, 1]$ 满足 $f(\theta\mathbf{x} + (1-\theta)\mathbf{y}) \le \theta f(\mathbf{x}) + (1-\theta)f(\mathbf{y})$。

<figure>

![凸集与非凸集几何定义对比：(a) 凸多边形为凸集，(b) 缺口圆与 (c) 局部开边界三角形为非凸集](/images/renewable-planning/ch08/convex-set-geometry.png)

<figcaption>图 8-3　凸集（a）与非凸集（b、c）的几何直观辨析。来源 《09_新能源不确定性运行》，PDF p.24。</figcaption>
</figure>

[《09_新能源不确定性运行》PDF p.20–25](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)

## 3. 不确定性优化运行六大核心范式

### 3.1 确定性备用方法（工业现行基线）

工业界现行调度大多采用确定性模型，通过预留固定的上调备用 $R^{\mathrm{up}}$ 与下调备用 $R^{\mathrm{dn}}$ 缓冲预测偏差（图 8-4）：

$$
\sum_{g \in \mathcal{G}} r_{g,t}^{\mathrm{up}} \ge R^{\mathrm{up}}, \qquad
\sum_{g \in \mathcal{G}} r_{g,t}^{\mathrm{dn}} \ge R^{\mathrm{dn}},
$$

其中各机组可提供的上/下备用同时受限于出力上下限（$P^{\max} - p$、$p - P^{\min}$）与爬坡速率。其**优势**是计算快、工程成熟；**劣势**是备用量依赖外部经验设定、未在目标函数中计入偏差发生后的实际再调度成本，且<span class="hl-warn">实时重调度后可能引发未预见的输电线路过载</span>。

<figure>

![发电机组出力 p、上调备用 r_up 与下调备用 r_dn 受限于出力上下限与爬坡速率的示意图](/images/renewable-planning/ch08/deterministic-reserve-band.png)

<figcaption>图 8-4　确定性调度中机组上调备用与下调备用容量结构示意。来源 《09_新能源不确定性运行》，PDF p.29。</figcaption>
</figure>

### 3.2 两阶段随机优化（Stochastic Optimization）与随机电力市场出清

<span class="hl-term">随机优化</span> 将风电、光伏出力建模为随机变量，通过生成一组带概率权重 $p_\omega$ 的代表性离散场景 $\omega \in \Omega$，联合优化第一阶段（日前「此时此地」不可逆决策）与第二阶段（日内/实时「观望追索」再调度决策），使**日前成本与全场景期望实时再调度成本之和最小**。

#### 案例深度解析：两阶段市场结算——确定性出清 vs 随机出清（[《09_新能源不确定性运行》PDF p.33–67](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）

- **测试系统设定**：非弹性负荷 $120\,\mathrm{MW}$（切负荷惩罚 $80\,\mathrm{USD/MWh}$）；慢速机组 $G_1$（容量 $100\,\mathrm{MW}$，成本 $10\,\mathrm{USD/MWh}$，**日内无调节灵活性**）；快速灵活机组 $G_2$（容量 $30\,\mathrm{MW}$，成本 $20\,\mathrm{USD/MWh}$，**日内可上下灵活调节**）；风电 WP（容量 $70\,\mathrm{MW}$，边际成本 $0$，日内实际风电为 $30\,\mathrm{MW}$）。
- **确定性市场结算对预测偏差的高度敏感性**（p.35–45）：

| 日前风电单一预测值（MW） | 日前调度（<i>G</i><sub>1</sub> / <i>G</i><sub>2</sub> / WP）与成本 | 日内实际偏差调节（实际 WP = 30 MW）与成本 | 日前 + 日内总成本（USD） | 物理现象 |
| :---: | :---: | :---: | :---: | :--- |
| $30$（精确预测） | $90 / 0 / 30$（$900\,\mathrm{USD}$） | 无偏差（$0\,\mathrm{USD}$） | **$900$** | 理想基准 |
| $60$（高估） | $60 / 0 / 60$（$600\,\mathrm{USD}$） | $\mathrm{WP}:-30,\; G_2:+30$（$+600\,\mathrm{USD}$） | $1200$ | 需调用高价灵活机组 $G_2$ |
| $70$（严重高估） | $50 / 0 / 70$（$500\,\mathrm{USD}$） | $\mathrm{WP}:-40,\; G_2:+30,$ **切负荷 $10\,\mathrm{MW}$**（$+1400\,\mathrm{USD}$） | **$1900$** | 灵活容量耗尽引发昂贵切负荷 |
| $10$（保守低估） | $100 / 10 / 10$（$1200\,\mathrm{USD}$） | $\mathrm{WP}:+20,\; G_2:-10,$ **弃风 $10\,\mathrm{MW}$**（$-200\,\mathrm{USD}$） | $1000$ | 引发弃风但避免高价缺电 |
| 均值 $42.5$ | $77.5 / 0 / 42.5$（$775\,\mathrm{USD}$） | $\mathrm{WP}:-12.5,\; G_2:+12.5$（$+250\,\mathrm{USD}$） | $1025$ | 仍高于精确预测基准 |

- **随机市场两阶段线性规划模型**（图 8-5，四场景等概率 $0.25$，[《09_新能源不确定性运行》PDF p.53–67](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）：

$$
\min \; \bigl(10\,p^{\mathrm{G1,DA}} + 20\,p^{\mathrm{G2,DA}}\bigr) + \sum_{\omega=1}^{4} 0.25\,\bigl(20\,p_{\omega}^{\mathrm{G2,RT}} + 80\,p_{\omega}^{\mathrm{shed}}\bigr)
$$

$$
\text{subject to} \quad
\begin{cases}
0 \le p^{\mathrm{G1,DA}} \le 100, \quad 0 \le p^{\mathrm{G2,DA}} \le 30, \quad 0 \le p^{\mathrm{WP,DA}} \le 70, \\
p^{\mathrm{G1,DA}} + p^{\mathrm{G2,DA}} + p^{\mathrm{WP,DA}} = 120 \qquad :\lambda^{\mathrm{DA}}, \\
0 \le p^{\mathrm{G2,DA}} + p_{\omega}^{\mathrm{G2,RT}} \le 30, \quad -30 \le p_{\omega}^{\mathrm{G2,RT}} \le 30, \\
0 \le p_{\omega}^{\mathrm{spill}} \le W_\omega, \quad 0 \le p_{\omega}^{\mathrm{shed}} \le 120, \\
p_{\omega}^{\mathrm{G2,RT}} + \bigl(W_\omega - p^{\mathrm{WP,DA}} - p_{\omega}^{\mathrm{spill}}\bigr) + p_{\omega}^{\mathrm{shed}} = 0 \qquad :\lambda_{\omega}^{\mathrm{RT}},
\end{cases}
$$

其中 $\lambda^{\mathrm{DA}}$ 与 $\lambda_{\omega}^{\mathrm{RT}}$ 分别为日前与场景 $\omega$ 实时市场出清电价。课件 p.65–67 给出的随机出清解为日前安排 $p^{\mathrm{G1,DA}} = 80\,\mathrm{MW}$、$p^{\mathrm{G2,DA}} = 30\,\mathrm{MW}$、$p^{\mathrm{WP,DA}} = 10\,\mathrm{MW}$（日前成本 $1400\,\mathrm{USD}$），通过预先把昂贵但灵活的 $G_2$ 置于满载位置以在日内低风/高风场景中提供充裕的向下调节空间并杜绝高额切负荷，各场景实时调节成本依次为 $-400, -600, -600, -600\,\mathrm{USD}$，<mark>期望总系统成本降至 $1400 - 0.25\times(400+600+600+600) = 850\,\mathrm{USD}$</mark>。

<figure>

![随机电力市场两阶段结算框架图：日前基于 4 个等概率风电场景联合优化，日内按实际风电实现情况结算](/images/renewable-planning/ch08/stochastic-market-scenarios.png)

<figcaption>图 8-5　随机两阶段电力市场日前场景优化与日内实际结算框架。来源 《09_新能源不确定性运行》，PDF p.53。</figcaption>
</figure>

::: info 算例参数口径核对注记（《09》p.53 与 p.65–67）
核查课件原表可见，p.65–67 的结果表（$\omega_4$ 列风电偏差 $+30\,\mathrm{MW}$、实时成本 $-600\,\mathrm{USD}$、总成本 $800\,\mathrm{USD}$、期望成本 $850\,\mathrm{USD}$）对应场景 $\omega_4$ 实际风电为 $40\,\mathrm{MW}$ 且 $G_2$ 下调 $-30\,\mathrm{MW}$ 的经典文献设定（该列表格中 $G_2$ 印刷 `-10` 系笔误，实际按 $-30 \times 20 = -600\,\mathrm{USD}$ 计入期望成本）。若严格按 p.53 标注的 $\omega_4 = 10\,\mathrm{MW}$ 重新求解该线性规划，最优日前决策为 $p^{\mathrm{G1,DA}} = 90\,\mathrm{MW}, p^{\mathrm{G2,DA}} = 20\,\mathrm{MW}, p^{\mathrm{WP,DA}} = 10\,\mathrm{MW}$，对应期望总成本为 $1000\,\mathrm{USD}$。两种口径的核心经济机理完全一致：**随机优化通过日前主动预留灵活机组的调节空间，以适度提高日前安排成本来规避实时极端切负荷惩罚**。
:::

### 3.3 鲁棒优化（Robust Optimization, RO）

<span class="hl-term">鲁棒优化</span> 无需预先获知精确概率分布或枚举大量场景，而是用有界**不确定性集合 $\Xi$**（上下界包络，图 8-6）刻画新能源波动范围，要求**对集合 $\forall \tilde{\mathbf{p}}^w \in \Xi$ 内的所有可能实现均严格满足运行约束**，并使最恶劣情况下的系统成本最小化。

<figure>

![鲁棒优化不确定性集合上下界包络与基准轨迹示意图](/images/renewable-planning/ch08/robust-uncertainty-band.png)

<figcaption>图 8-6　鲁棒优化（RO）利用上下界不确定集合刻画可再生能源波动范围。来源 《09_新能源不确定性运行》，PDF p.70。</figcaption>
</figure>

1. **两类标准数学形式**（[《09_新能源不确定性运行》PDF p.71](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）：
   - **单阶段 RO（min–max）**：$\min_{\mathbf{x}} \max_{\mathbf{u} \in \Xi} C(\mathbf{x}, \mathbf{u})$，计算相对简便但过于保守且未反映实时追索能力；
   - **两阶段自适应 RO（min–max–min）**：
     $$
     \min_{\mathbf{x}}\; \Bigl[C_1(\mathbf{x}) + \max_{\mathbf{u} \in \Xi} \min_{\mathbf{y} \in \Omega(\mathbf{x}, \mathbf{u})} C_2(\mathbf{y})\Bigr],
     $$
     第一阶段确定机组启停或基准计划 $\mathbf{x}$，自然界在不确定集 $\Xi$ 中选取最坏实现 $\mathbf{u}$，第二阶段再由实时调节变量 $\mathbf{y}$ 进行最优补救，工程实用性与扩展性显著更强。
2. **抑制过度保守的 <span class="hl-term">不确定性预算约束（Budget of Uncertainty）</span>**：若允许所有风电场在所有时段同时取到最恶劣极值，解将极其保守。<mark>工程中引入时间预算约束与空间预算约束</mark>，分别限制单一风场连续多时段触及极值的次数以及多场站同时极端偏离的个数，借助时空互补特性在安全性与经济性间灵活调节保守度。

<div class="hl-key">

**不确定性优化范式工程选型准则**：具备可靠概率分布且关注期望经济性时优先选用**两阶段随机优化（SO）**；缺乏精确概率分布且强调极端场景安全底线时选用带时空预算的**两阶段自适应鲁棒优化（RO）**；需显式量化并权衡小概率尾部损失与运行成本时选用**机会约束（CCO）**或**CVaR 风险调度**。

</div>

### 3.4 机会约束优化、基于风险的模型与上下界优化

1. **<span class="hl-term">机会约束优化（Chance-Constrained Optimization, CCO）</span>**（p.73–74）：将 RO 要求约束以 $100\%$ 概率成立的严苛条件放松为以不低于置信水平 $1 - \alpha$ 成立（允许小概率 $\alpha$ 越限以排除极端低概率高代价尾部事件）。工程中常采用<strong>样本平均近似（SAA）</strong>转化为含 0–1 指示变量 $z_k$ 的混合整数规划：
   $$
   \frac{1}{N}\sum_{k=1}^{N} z_k \ge 1 - \alpha \qquad \bigl(z_k = 1 \text{ 表示场景 } k \text{ 满足全部约束，否则 } z_k = 0\bigr).
   $$
2. **<span class="hl-term">基于风险的优化（Risk-Based Optimization）</span>**（图 8-7，p.75–76）：将「风险 $=$ 应急损失成本 $\times$ 发生概率」（涵盖切负荷风险与弃风风险）直接量化计入目标函数或风险约束。进一步可引入金融风控中的 **风险价值（VaR）**（给定置信水平 $\beta$ 下的最大预期损失阈值）与 **条件风险价值（CVaR）**（损失超过 VaR 阈值时的尾部条件期望，具有良好凸性，可经分段线性化高效求解），动态权衡常规调度成本与尾部极端风险。

<figure>

![基于风险的模型中上预留量外负荷损失风险与下预留量外弃风损失风险分布示意图](/images/renewable-planning/ch08/risk-based-loss-band.png)

<figcaption>图 8-7　基于风险的调度优化对上/下预留量之外的失负荷风险与弃风风险进行定量刻画。来源 《09_新能源不确定性运行》，PDF p.75。</figcaption>
</figure>

3. **基于上下界的优化**（p.77–78）：针对多场景随机优化计算量过大的瓶颈，仅保留「基准场景 + 上/下极端边界场景」施加可行性约束。计算效率显著高于大规模多样本模型，但目标函数仅计基准场景、忽略中间分布信息，且当不确定源维数升高时组合极点数呈指数增长、结果偏保守。

### 3.5 不确定性优化方法横向对比总表

| 优化范式 | 不确定性表征方式 | 目标函数特征 | 核心优势 | 主要局限与工程难点 |
| :--- | :--- | :--- | :--- | :--- |
| **确定性备用法** | 单一点预测 + 固定经验备用 $R^{\mathrm{up}}, R^{\mathrm{dn}}$ | 基准运行成本最小 | 模型简单、计算极快、调度广泛沿用 | 未计及实时再调度成本，重调度可能引发线路过载 |
| **两阶段随机优化（SO）** | 概率分布 + $N$ 个离散代表场景 | 日前成本 + 期望实时再调度成本最小 | 数学直观、充分反映期望经济性 | 场景过少失真，场景过多引发维数灾、难以应对多源多时段系统 |
| **鲁棒优化（RO）** | 有界不确定集合 $\Xi$（配时空预算） | 最恶劣实现下的总成本最小（min–max–min） | 无需精确 PDF、极端场景安全保障强、求解效率高于海量采样 | 决策依赖不确定集边界，可能过度保守、对平均工况经济性偏弱 |
| **机会约束优化（CCO）** | 概率密度函数（PDF）或 SAA 样本 | 常规成本最小 + 约束满足概率 $\ge 1-\alpha$ | 允许小概率越限，有效剔除极端尾部额外代价 | 需要准确 PDF；SAA 引入大量 0–1 整数变量增加求解耗时 |
| **基于风险模型（VaR/CVaR）** | 概率密度函数 + 应急损失风险函数 | 基本调度成本 + 期望/尾部风险惩罚最小 | 透明定量权衡成本与风险，CVaR 凸性良好便于线性化 | 需要准确 PDF，合理标定风险惩罚函数具有挑战 |
| **上下界优化** | 基准轨迹 + 上/下极端边界 | 仅优化基准场景成本 | 较海量场景计算快，保障极端边界可行 | 目标未显式计入不确定成本；多源极端组合易膨胀且偏保守 |

[《09_新能源不确定性运行》PDF p.27–78](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)

## 4. 增强新型电力系统灵活性的四大工程路径

随着同步机组占比下降，为保障高比例波动电源接入下的供需平衡与鲁棒运行，课程归纳了四类核心灵活性增强来源（[《09_新能源不确定性运行》PDF p.79–81](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）：

1. **灵活性来源 1——多形态储能与电—热—气—氢综合能源耦合**（图 8-8）：除电化学电池储能与抽水蓄能外，借助热泵与储热（电—热耦合）、电解水制氢/电转气 P2G 与燃料电池 CHP（电—氢—气耦合）及电动汽车有序充放电，实现跨介质、跨时段的广义能量平移；
2. **灵活性来源 2——需求侧响应（Demand Response, DR）**：通过**基于激励机制**（如优惠券/可中断合同补偿）与**基于价格机制**（分时电价、实时电价）将刚性负荷转化为价格弹性负荷；
3. **灵活性来源 3——柔性电力传输与网架重构**：应用最优输电网络拓扑切换（Transmission Switching）与柔性交流输电系统（FACTS）动态调节支路潮流分配，缓解局部阻塞并降低弃风；
4. **灵活性来源 4——间歇性新能源主动提供辅助服务**：通过适度预留减载备用，使风电场主动参与电网一次/二次调频、旋转备用与灵活爬坡产品（Flexible Ramp Product）供给。

<figure>

![电-热-气-氢多能流耦合与电池、储热、储氢综合储能灵活性架构图](/images/renewable-planning/ch08/flexibility-multi-energy.png)

<figcaption>图 8-8　依托电池、储热与氢储能的电—热—气多能互补灵活性增强架构。来源 《09_新能源不确定性运行》，PDF p.79。</figcaption>
</figure>

::: info 课程小组专题研究方向概览（《09》p.82）
课程综合实践围绕新型电力系统前沿规划与运行设立八大专题研究方向：分布式电源/新能源规划、新型电力系统储能规划、考虑供能风险的电力系统规划、新型电力系统配电网规划、电力系统/综合能源系统低碳规划、充电桩/站规划、电氢热综合能源系统规划及市场环境下新型电力系统规划，要求结合近三年 EI/SCI 期刊文献完整梳理研究背景、创新点、数学模型、求解算法与工程结论。
:::

## 5. 本章作业与解析

### 例 8-1（[《09_新能源不确定性运行》PDF p.68](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）：三场景随机电力调度优化算例与两道课堂练习

**题目**：某区域电网需制定火电机组日前基准出力计划 $(x_1, x_2)$ 并在实时阶段按负荷与风电偏差再调度 $(\Delta x_{1,s}, \Delta x_{2,s})$，目标最小化期望运行成本。已知：
- 机组 $G_1$：出力范围 $10\text{–}80\,\mathrm{MW}$，边际成本 $12\,\mathrm{USD/MWh}$；
- 机组 $G_2$：出力范围 $0\text{–}60\,\mathrm{MW}$，边际成本 $18\,\mathrm{USD/MWh}$；
- 风电 $\mathrm{WP}$：边际成本近似 $0$；日前点预测：负荷 $140\,\mathrm{MW}$、风电 $40\,\mathrm{MW}$；
- 三个实时场景设置如下表：

| 场景 <i>s</i> | 负荷 <i>D</i><sub>s</sub>（MW） | 风电 <i>W</i><sub>s</sub>（MW） | 概率 <i>p</i><sub>s</sub> | 所需火电 <i>D</i><sub>s</sub> − <i>W</i><sub>s</sub>（MW） |
| :--- | :---: | :---: | :---: | :---: |
| S1（低负荷、高风） | $120$ | $50$ | $0.30$ | $70$ |
| S2（基准场景） | $140$ | $40$ | $0.40$ | $100$ |
| S3（高负荷、低风） | $160$ | $20$ | $0.30$ | $140$ |

**解**：
1. **数学模型**：
   $$
   \min \; E[C] = \sum_{s \in \{\mathrm{S1,S2,S3}\}} p_s\bigl(12\,G_{1,s} + 18\,G_{2,s}\bigr)
   $$
   满足各场景功率平衡 $G_{1,s} + G_{2,s} + W_s = D_s$、出力限值 $10 \le G_{1,s} \le 80$、$0 \le G_{2,s} \le 60$ 及两阶段关联 $G_{i,s} = x_i + \Delta x_{i,s}$。
2. **各场景最优调度与期望成本计算**（遵循优先调用低成本 $G_1$、高成本 $G_2$ 补足缺口的经济排序；日前基准计划取 $x_1 = 70\,\mathrm{MW}, x_2 = 30\,\mathrm{MW}$）：
   - **S1（需火电 $70\,\mathrm{MW}$）**：$G_{1,\mathrm{S1}} = 70\,\mathrm{MW}$，$G_{2,\mathrm{S1}} = 0\,\mathrm{MW}$（$\Delta G_2 = -30$），成本 $C_{\mathrm{S1}} = 12 \times 70 = 840\,\mathrm{USD/h}$；
   - **S2（需火电 $100\,\mathrm{MW}$）**：按课件基准取 $G_{1,\mathrm{S2}} = 70\,\mathrm{MW}$，$G_{2,\mathrm{S2}} = 30\,\mathrm{MW}$（无调整），成本 $C_{\mathrm{S2}} = 12 \times 70 + 18 \times 30 = 1380\,\mathrm{USD/h}$；（注：若实时阶段不设调整惩罚且 $G_1$ 满发至 $80\,\mathrm{MW}$、$G_2 = 20\,\mathrm{MW}$，则 $C_{\mathrm{S2}}$ 可进一步降至 $1320\,\mathrm{USD/h}$；此处严格保留课件 $x_1 = 70, x_2 = 30$ 基准调度口径。）
   - **S3（需火电 $140\,\mathrm{MW}$）**：$G_{1,\mathrm{S3}} = 80\,\mathrm{MW}$，$G_{2,\mathrm{S3}} = 60\,\mathrm{MW}$（$\Delta G_1 = +10, \Delta G_2 = +30$），成本 $C_{\mathrm{S3}} = 12 \times 80 + 18 \times 60 = 2040\,\mathrm{USD/h}$；
   - **基准期望运行成本**：
     $$
     E[C] = 0.30 \times 840 + 0.40 \times 1380 + 0.30 \times 2040 = 252 + 552 + 612 = 1416\,\mathrm{USD/h}.
     $$
3. **课堂练习 1：若 S3 概率提高到 $0.50$，新的期望成本是多少？**
   - 因三场景概率之和必须等于 $1$，S1 与 S2 总概率由 $0.70$ 降至 $0.50$，视缩减方式给出对应结果：
     - **口径 A（按原 S1:S2 $= 3:4$ 等比例缩放：$p_{\mathrm{S1}} = 3/14 \approx 0.2143,\; p_{\mathrm{S2}} = 4/14 \approx 0.2857,\; p_{\mathrm{S3}} = 0.50$）**：
       $$
       E[C] = \frac{3}{14}\times 840 + \frac{4}{14}\times 1380 + 0.50 \times 2040 = 180 + 394.29 + 1020 = 1594.29\,\mathrm{USD/h};
       $$
     - **口径 B（S1 保持 $0.30$，S2 降至 $0.20$）**：$E[C] = 0.30 \times 840 + 0.20 \times 1380 + 0.50 \times 2040 = 1548\,\mathrm{USD/h}$；
     - **口径 C（S1 与 S2 各减 $0.10$ 得 $0.20, 0.30, 0.50$）**：$E[C] = 0.20 \times 840 + 0.30 \times 1380 + 0.50 \times 2040 = 1602\,\mathrm{USD/h}$。
     无论哪种合理概率重整口径，高负荷低风场景概率上升均导致期望运行成本显著增加。
4. **课堂练习 2：若增加 $20\,\mathrm{MW} / 40\,\mathrm{MWh}$ 储能，是否可能进一步降低期望成本？**
   - **可以**。该储能满功率可持续充放电 $2\,\mathrm{h}$：在低净负荷场景（如 S1，边际成本仅 $12\,\mathrm{USD/MWh}$，甚至风电富余时边际成本为 $0$）利用 $G_1$ 低成本裕度（尚余 $10\,\mathrm{MW}$）或富余风电充电，再在高净负荷场景（S2、S3，边际成本 $18\,\mathrm{USD/MWh}$）放电顶替昂贵的 $G_2$ 出力（每替代 $1\,\mathrm{MWh}$ 可净赚价差约 $6\,\mathrm{USD}$、扣除充放电损耗后仍具正收益），从而有效压低系统期望总运行成本并缓解 S3 满载边界风险。

---

### 例 8-2（[《09_新能源不确定性运行》PDF p.69](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）：两节点不确定出力阻塞管理学生作业解析

**题目**：两节点电力系统，节点 A 负荷 $L_1 = 50\,\mathrm{MW}$、常规机组 $G_1$（最大 $300\,\mathrm{MW}$）与随机新能源 $W^s$（三场景：$W^1=0$ 概率 $0.25$、$W^2=50\,\mathrm{MW}$ 概率 $0.50$、$W^3=100\,\mathrm{MW}$ 概率 $0.25$，边际成本 $0$）；节点 B 负荷 $L_2 = 200\,\mathrm{MW}$、常规机组 $G_2$（最大 $300\,\mathrm{MW}$）；A–B 线路单向容量上限 $0 \le F^s \le 100\,\mathrm{MW}$。

**数学模型**：
$$
\min \; E[C] = \sum_{s=1}^{3} p_s\bigl(c_1 P_{G1}^s + c_2 P_{G2}^s\bigr)
\qquad \text{subject to} \quad
\begin{cases}
P_{G1}^s + W^s - F^s = 50 & :\lambda_A^s, \\
P_{G2}^s + F^s = 200 & :\lambda_B^s, \\
0 \le P_{G1}^s \le 300, \quad 0 \le P_{G2}^s \le 300, \quad 0 \le F^s \le 100.
\end{cases}
$$

**分口径完整求解与分析**：
1. **严格按《09》p.69 印制报价（$c_1 = 300,\; c_2 = 300\,\mathrm{RMB/MWh}$）**：由于两台常规机组报价相同，任何不触发弃风的可行潮流 $F^s \in [0, 100]$ 均给出相同的最优成本与无阻塞价差：
   - 场景 1（$W^1=0$）：常规总出力 $250\,\mathrm{MW}$，$C^1 = 75{,}000\,\mathrm{RMB/h}$；
   - 场景 2（$W^2=50$）：常规总出力 $200\,\mathrm{MW}$，$C^2 = 60{,}000\,\mathrm{RMB/h}$；
   - 场景 3（$W^3=100$）：节点 A 净盈余 $50\,\mathrm{MW} \le 100\,\mathrm{MW}$ 可全部外送 B，常规总出力 $150\,\mathrm{MW}$，$C^3 = 45{,}000\,\mathrm{RMB/h}$；
   - 期望总成本 $E[C] = 0.25\times 75000 + 0.50\times 60000 + 0.25\times 45000 = 60{,}000\,\mathrm{RMB/h}$，且各场景 $\lambda_A^s = \lambda_B^s = 300\,\mathrm{RMB/MWh}$（不发生经济阻塞，扩容至 $150\,\mathrm{MW}$ 亦不降成本）。
2. **结合《08》p.21 同拓扑差异报价口径（$c_1 = 300,\; c_2 = 500\,\mathrm{RMB/MWh}$）**：因 $G_1$ 显著便宜，所有场景下模型均竭力令线路满载送电 **$F^s = 100\,\mathrm{MW}$（全部发生输电阻塞）**：
   - 场景 1（$W^1=0$）：$P_{G1}^1 = 150\,\mathrm{MW}, P_{G2}^1 = 100\,\mathrm{MW}, F^1 = 100\,\mathrm{MW}$，$C^1 = 95{,}000\,\mathrm{RMB/h}$；
   - 场景 2（$W^2=50$）：$P_{G1}^2 = 100\,\mathrm{MW}, P_{G2}^2 = 100\,\mathrm{MW}, F^2 = 100\,\mathrm{MW}$，$C^2 = 80{,}000\,\mathrm{RMB/h}$；
   - 场景 3（$W^3=100$）：$P_{G1}^3 = 50\,\mathrm{MW}, P_{G2}^3 = 100\,\mathrm{MW}, F^3 = 100\,\mathrm{MW}$，$C^3 = 65{,}000\,\mathrm{RMB/h}$；
   - 期望总成本 $E[C] = 80{,}000\,\mathrm{RMB/h}$；三场景下因 $G_1$ 仍未降为零（$P_{G1}^s > 0$），节点电价恒为 $\lambda_A^s = 300\,\mathrm{RMB/MWh}$、$\lambda_B^s = 500\,\mathrm{RMB/MWh}$，阻塞电价差 $\lambda_B^s - \lambda_A^s = 200\,\mathrm{RMB/MWh}$。若线路限额从 $100\,\mathrm{MW}$ 提至 $150\,\mathrm{MW}$，每场景均可多送 $50\,\mathrm{MW}$ 低价电能替代 $G_2$，使期望运行成本直接下降 $50 \times (500 - 300) = 10{,}000\,\mathrm{RMB/h}$ 至 $70{,}000\,\mathrm{RMB/h}$。（若新能源进一步增至 $W > 150\,\mathrm{MW}$，节点 A 将出现 $P_{G1}=0$ 且被迫弃电，此时 $\lambda_A$ 跌至 $0$，阻塞价差进一步拉大至 $500\,\mathrm{RMB/MWh}$。）
3. **拓展思考（连续不确定 $W \sim U[0, 100]$ 的 RO 与 CCO 转化）**：
   - **鲁棒优化（RO）**：构造盒式不确定集 $\Xi = \{W \mid 0 \le W \le 100\}$，决策变量按最恶劣低风边界 $W = 0$（检验供电与上备用充裕度）及高风边界 $W = 100$（检验送出断面不弃电/不过载）构造两阶段 min–max–min 模型；
   - **机会约束优化（CCO）**：设定置信水平 $1 - \alpha$（如 $95\%$），利用均匀分布累积分布函数 $F_W(w) = w/100$ 将概率约束 $\Pr(P_{G1} + W - F \ge 50) \ge 1 - \alpha$ 解析等价转化为确定性线性不等式 $P_{G1} - F \ge 50 - 100\alpha$（例如 $\alpha = 0.05$ 时对应保证 $W \ge 5\,\mathrm{MW}$ 以上情形全部满足，避免为极小概率完全无风情形付出过度备用成本）。
