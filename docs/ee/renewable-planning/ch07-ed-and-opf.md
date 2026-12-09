# 第 7 章 经济调度与最优潮流

> **参考资料**：[《08_经济调度与最优潮流》PDF p.1–27](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view) · [《09_新能源不确定性运行》PDF p.1](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)  
> **学习定位**：掌握发电机组耗量特性与耗量微增率（边际成本）定义、无网损经典经济调度的拉格朗日乘子法证明与等微增率准则、机组出力上下限越限后的固定边界重算流程、计及网损的协调方程与惩罚因子、最优潮流（OPF）与安全约束最优潮流（SCOPF）建模、输电阻塞对购电成本及节点边际电价（LMP）的作用机理，以及电力市场分段竞价与节能环保低碳多目标调度拓展

在既定开机机组组合的前提下，运行调度部门必须在满足电网安全与电能质量约束的条件下，合理分配各在线机组的实时有功出力，以实现总燃料消耗量或总运行成本最小。这一核心运行优化问题称为 <span class="hl-term">经济调度（Economic Dispatch, ED）</span>；当进一步将交流潮流方程、节点电压幅值与支路传输容量约束显式纳入模型后，便升级为 <span class="hl-term">最优潮流（Optimal Power Flow, OPF）</span>，构成了现代能量管理系统（EMS）与现货电力市场出清的数学基石。

## 1. 发电机组耗量特性与耗量微增率

### 1.1 耗量特性曲线与微增率（边际成本）

<span class="hl-term">耗量特性</span> 描述发电设备单位时间内能源输入与有功功率输出之间的函数关系：火电厂表示为标准煤耗量 $F$（$\mathrm{t/h}$）或燃料费用 $C$（元/h 或 USD/h）关于有功出力 $P$（$\mathrm{MW}$）的函数，水电厂表示为耗水率（$\mathrm{m^3/h}$）关于出力的函数。工程中常采用凸二次函数拟合火电机组耗量特性：

$$
F_i(P_i) = a_i P_i^2 + b_i P_i + c_i \qquad (a_i > 0).
$$

对耗量特性关于有功出力求一阶导数，即得 <span class="hl-term">耗量微增率（Incremental Cost / Marginal Cost）</span> $\lambda_i$（图 7-1）：

$$
\lambda_i = \frac{\mathrm{d}F_i}{\mathrm{d}P_i} = 2 a_i P_i + b_i \qquad \bigl(\text{单位：t/MWh 或 元/MWh、USD/MWh}\bigr).
$$

在经济学意义上，$\lambda_i$ 表示该机组在当前出力水平 $P_i$ 下**额外增发 $1\,\mathrm{MW}$ 有功功率（持续 $1\,\mathrm{h}$ 即 $1\,\mathrm{MWh}$）所引起的总燃料或成本增量**，在几何上等于耗量曲线切线的斜率 $\tan\theta$；与之相对，比耗量 $\mu_i = F_i / P_i$ 表示单位出力的平均消耗（原点割线斜率）。

<figure>

![发电机组耗量特性曲线 F(P) 与耗量微增率曲线 λ(P)=dF/dP 对照示意图](/images/renewable-planning/ch07/cost-and-incremental-curve.png)

<figcaption>图 7-1　发电机组耗量特性曲线与耗量微增率（边际成本）的几何与经济对应关系。来源 《08_经济调度与最优潮流》，PDF p.4。</figcaption>
</figure>

- **基础算例核对**（[《08_经济调度与最优潮流》PDF p.5](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view)）：已知某火电机组耗量特性为 $F(P) = 3300 + 45P + 0.02P^2$，当 $P = 400\,\mathrm{MW}$ 时：
  - 每小时燃料消耗量：$F(400) = 3300 + 45 \times 400 + 0.02 \times 400^2 = 3300 + 18000 + 3200 = 24500\,\mathrm{t/h}$；
  - 此时耗量微增率：$\lambda(400) = 45 + 0.04 \times 400 = 61\,\mathrm{t/MWh}$。

## 2. 经典经济调度与等微增率准则

### 2.1 无网损经济调度数学模型与拉格朗日证明

设系统有 $N_G$ 台在线运行机组共同承担总有功负荷 $D$（忽略网损），经典经济调度模型表述为：

$$
\min \; \sum_{i=1}^{N_G} F_i(P_i) \qquad
\text{subject to} \quad
\sum_{i=1}^{N_G} P_i = D, \qquad
P_{i,\min} \le P_i \le P_{i,\max} \quad (i = 1, \dots, N_G).
$$

暂不计入不等式出力上下限约束，引入拉格朗日乘子 $\lambda$ 构造增广拉格朗日函数：

$$
L(P_1, \dots, P_{N_G}, \lambda) = \sum_{i=1}^{N_G} F_i(P_i) + \lambda\left(D - \sum_{i=1}^{N_G} P_i\right).
$$

令 $L$ 对各决策变量 $P_i$ 及乘子 $\lambda$ 的偏导数均为零，得到一阶最优性条件：

$$
\frac{\partial L}{\partial P_i} = \frac{\mathrm{d}F_i}{\mathrm{d}P_i} - \lambda = 0 \quad (i = 1, \dots, N_G), \qquad
\frac{\partial L}{\partial \lambda} = D - \sum_{i=1}^{N_G} P_i = 0.
$$

<div class="hl-key">

**等微增率准则（Equal Incremental Cost Criterion）**：在忽略网损且各机组均未触及出力上下限约束的条件下，<mark>当且仅当全系统所有参与调节机组的耗量微增率均相等且等于系统边际成本 $\lambda$ 时，总燃料消耗量（总发电成本）最小</mark>：

$$
\frac{\mathrm{d}F_1}{\mathrm{d}P_1} = \frac{\mathrm{d}F_2}{\mathrm{d}P_2} = \cdots = \frac{\mathrm{d}F_{N_G}}{\mathrm{d}P_{N_G}} = \lambda.
$$

其中拉格朗日乘子 $\lambda = \frac{\partial F_{\text{总}}}{\partial D}$ 具有明确的经济学含义，即**系统边际成本（影子价格）**——全网总负荷每增加 $1\,\mathrm{MW}$ 引起的系统最小总成本增量。

</div>

图 7-2 给出两台机组的几何直观：若当前分配点 $A$ 处 $\lambda_1 > \lambda_2$，则将 $\Delta P$ 由高微增率机组 1 转移至低微增率机组 2（移至 $A'$ 点），机组 1 节省的耗量必然大于机组 2 增加的耗量，直至两曲线切线平行（$\lambda_1 = \lambda_2$）时总耗量达到全局极小值。

<figure>

![两机组耗量曲线倒置拼接的等微增率几何图解，标出切线平行点 A' 与转移功率 ΔP](/images/renewable-planning/ch07/equal-incremental-diagram.png)

<figcaption>图 7-2　等微增率准则的两机组耗量特性几何图解。来源 《08_经济调度与最优潮流》，PDF p.7。</figcaption>
</figure>

### 2.2 机组出力上下限越限处理流程（KKT 条件应用）

当无约束求解结果出现某台机组 $P_k < P_{k,\min}$ 或 $P_k > P_{k,\max}$ 时，须严格依据 KKT 互补松弛条件分步修正：
1. 将越限机组固定在其被触及的边界值（下越限固定 $P_k = P_{k,\min}$，此时其微增率满足 $\lambda_k > \lambda$；上越限固定 $P_k = P_{k,\max}$，此时 $\lambda_k < \lambda$）；
2. 从系统总负荷 $D$ 中扣除已固定机组的出力，得到剩余负荷 $D' = D - P_k$；
3. 对其余未越限的自由调节机组重新应用等微增率准则求解，并再次检验所有机组是否全部满足上下限约束，必要时重复迭代直至收敛。

- **标准越限修正算例**（[《08_经济调度与最优潮流》PDF p.9–12](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view)）：总负荷 $D = 800\,\mathrm{MW}$，三台机组出力范围分别为 $100 \le P_1 \le 500$、$100 \le P_2 \le 500$、$60 \le P_3 \le 300\,\mathrm{MW}$：
  - **工况 A（无越限，p.9–10）**：$F_1 = 3300+45P_1+0.02P_1^2$，$F_2 = 1800+44P_2+0.025P_2^2$，$F_3 = 500+45P_3+0.05P_3^2$。联立 $45+0.04P_1 = 44+0.05P_2 = 45+0.1P_3 = \lambda$ 与 $P_1+P_2+P_3=800$，解得 $\lambda = 59.18\,\mathrm{t/MWh}$，$P_1 = 354.54\,\mathrm{MW}$，$P_2 = 303.64\,\mathrm{MW}$，$P_3 = 141.82\,\mathrm{MW}$，全部位于出力限值内。
  - **工况 B（下越限修正，p.11–12）**：若机组 3 二次系数变为 $0.15$（$F_3 = 500+45P_3+0.15P_3^2$，微增率 $45+0.3P_3$），初次无约束解得 $\lambda = 61.14\,\mathrm{t/MWh}$，$P_1 = 403.45\,\mathrm{MW}$，$P_2 = 342.76\,\mathrm{MW}$，而<span class="hl-warn">$P_3 = 53.79\,\mathrm{MW} < 60\,\mathrm{MW}$ 违反下限约束</span>。固定 $P_3 = 60\,\mathrm{MW}$（其微增率 $45+0.3\times 60 = 63 > 61$），对机组 1、2 重新求解 $P_1 + P_2 = 800 - 60 = 740\,\mathrm{MW}$，联立 $45+0.04P_1 = 44+0.05P_2 = \lambda$，得最终最优解：
    $$
    \lambda = 61\,\mathrm{t/MWh}, \qquad P_1 = 400\,\mathrm{MW}, \qquad P_2 = 340\,\mathrm{MW}, \qquad P_3 = 60\,\mathrm{MW}.
    $$

### 2.3 理论拓展：计及网损的协调方程与惩罚因子

::: info 课程延伸：由无网损等微增率到计及网损的协调方程
课件《08》p.15 特别提出思考：「基于等微增率准则的经典经济调度忽略了哪些因素？」首当其冲的便是**输电网络有功损耗 $P_L(P_1, \dots, P_{N_G})$** 与支路/电压安全约束。按《电力系统分析》（夏道止，列于《00》p.4 参考书目）标准推导，当功率平衡约束改写为 $\sum_{i=1}^{N_G} P_i - P_D - P_L = 0$ 时，构造拉格朗日函数 $L = \sum F_i(P_i) + \lambda\bigl(P_D + P_L - \sum P_i\bigr)$ 并令 $\frac{\partial L}{\partial P_i} = 0$，即得计及网损的**协调方程（Coordination Equations）**：

$$
\frac{\mathrm{d}F_i}{\mathrm{d}P_i} \cdot \underbrace{\frac{1}{1 - \dfrac{\partial P_L}{\partial P_i}}}_{\text{网损惩罚因子 } L_i} = \lambda \qquad (i = 1, \dots, N_G),
$$

其中 $\sigma_i = \frac{\partial P_L}{\partial P_i}$ 称为第 $i$ 台机组的 <span class="hl-term">网损微增率</span>，$L_i = \frac{1}{1 - \sigma_i}$ 称为 <span class="hl-term">惩罚因子（Penalty Factor）</span>。若某远方电源增发功率引起显著线路损耗（$\sigma_i > 0$，则 $L_i > 1$），其有效送达负荷中心的边际成本被放大为 $L_i \frac{\mathrm{d}F_i}{\mathrm{d}P_i}$，调度模型会自动减少其出力而增加靠近负荷中心的电源出力。
:::

[《08_经济调度与最优潮流》PDF p.2–15](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view)

## 3. 最优潮流（OPF）、输电阻塞与节点边际电价（LMP）

### 3.1 OPF 数学模型及其与经典 ED 的本质区别

<span class="hl-term">最优潮流（OPF）</span> 在给定网络结构参数与负荷分布的条件下，通过优选控制变量（机组有功/无功出力、电压设定值、变压器分接头等），在严格满足全网潮流方程及所有运行安全约束的前提下使目标函数（发电成本最小、网损最小等）达到最优：

$$
\min \; \sum_{i=1}^{N_G} F_i(P_{Gi})
\qquad \text{subject to} \quad
\begin{cases}
\text{全网交流（或直流）潮流方程}, \\
V_{i,\min} \le V_i \le V_{i,\max} & \text{（节点电压幅值约束）}, \\
P_{Gi,\min} \le P_{Gi} \le P_{Gi,\max}, \quad Q_{Gi,\min} \le Q_{Gi} \le Q_{Gi,\max} & \text{（机组有功/无功出力约束）}, \\
|I_{ij}| \le I_{ij,\max} \;\text{或}\; |S_{ij}| \le S_{ij,\max} & \text{（线路热稳定电流/功率约束）}.
\end{cases}
$$

相比经典经济调度，OPF 实现了两项关键跨越：① 以精确潮流方程替代忽略网损的单节点功率平衡，可同步处理网损与无功电压；② 显式纳入支路热稳定限额、节点电压限值，并可进一步融入 $N-1$ 预想事故静态安全约束形成 <span class="hl-term">安全约束最优潮流（SCOPF）</span>——要求任一预想故障发生后系统仍处于安全运行域内，通常体现为**以适度上升的运行成本换取更高的静态安全裕度**。

### 3.2 输电容量约束、阻塞价格与节点边际电价（LMP）

<span class="hl-term">节点边际电价（Locational Marginal Price, LMP）</span> 定义为：在满足输电网络设备约束与电源发电特性的条件下，在指定节点额外增加单位有功负荷需求（$1\,\mathrm{MWh}$）所引起的系统最小总成本增量（在数学上等于该节点有功功率平衡方程的对偶变量 / 拉格朗日乘子）。

以课程经典两节点阻塞算例（图 7-3，[《08_经济调度与最优潮流》PDF p.18–21](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view)）定量剖析阻塞对购电成本与电价分化的影响：
- **系统参数**：节点 A 有机组 $G_1$（最大 $300\,\mathrm{MW}$，报价 $300\,\mathrm{RMB/MWh}$）与负荷 $L_1 = 50\,\mathrm{MW}$；节点 B 有机组 $G_2$（最大 $300\,\mathrm{MW}$，报价 $500\,\mathrm{RMB/MWh}$）与负荷 $L_2 = 200\,\mathrm{MW}$；A–B 联络线传输容量极限 $100\,\mathrm{MW}$。
- **情形（1）不考虑线路容量极限**：全部 $250\,\mathrm{MW}$ 负荷均由低价机组 $G_1$ 供应（$P_{G1}=250\,\mathrm{MW}, P_{G2}=0$，A 向 B 送电 $200\,\mathrm{MW}$），总购电成本 $250 \times 300 = 75{,}000\,\mathrm{RMB/h}$，**A、B 两地边际电价均为 $300\,\mathrm{RMB/MWh}$**（无阻塞价差）。
- **情形（2）考虑线路容量极限 $100\,\mathrm{MW}$**：A 至 B 最多送电 $100\,\mathrm{MW}$，故 $G_1$ 仅能发 $50 + 100 = 150\,\mathrm{MW}$，B 地剩余 $200 - 100 = 100\,\mathrm{MW}$ 必须由高价本地机组 $G_2$ 承担。总购电成本跃升至 $150 \times 300 + 100 \times 500 = 95{,}000\,\mathrm{RMB/h}$（额外增加 $20{,}000\,\mathrm{RMB/h}$ 阻塞成本）；此时节点 A 增荷 $1\,\mathrm{MW}$ 可由 $G_1$ 增发满足（$\mathrm{LMP}_A = 300\,\mathrm{RMB/MWh}$），而节点 B 增荷 $1\,\mathrm{MW}$ 因联络线已满载只能由 $G_2$ 增发满足（$\mathrm{LMP}_B = 500\,\mathrm{RMB/MWh}$）。<mark>两节点电价之差 $\mathrm{LMP}_B - \mathrm{LMP}_A = 200\,\mathrm{RMB/MWh}$ 即为由输电容量限制引起的阻塞价格</mark>。

<figure>

![两节点电力系统输电阻塞与节点边际电价示意图，A 地 300 RMB/MWh、B 地 500 RMB/MWh、阻塞差价 200 RMB/MWh](/images/renewable-planning/ch07/two-bus-lmp-congestion.png)

<figcaption>图 7-3　两节点输电阻塞引起节点边际电价（LMP）空间分化示意图。来源 《08_经济调度与最优潮流》，PDF p.21。</figcaption>
</figure>

在实际大型互联电力市场（如美国 MISO 与 PJM 实时市场，图 7-4）中，由于风电大发引起送出断面阻塞，同一时刻送端高风电区域甚至会出现**零电价或负 LMP**，而受端负荷中心维持较高正电价，空间价格梯度精确传递了网架扩建与储能选址的经济信号。

<figure>

![美国 MISO 与 PJM 平衡区域实时节点电价 LMP 空间热力分布图（2011 年 9 月 8 日 7:20 CST）](/images/renewable-planning/ch07/miso-pjm-lmp-map.png)

<figcaption>图 7-4　美国 MISO 与 PJM 实际电力市场实时节点电价（LMP）空间分布示例。来源 《08_经济调度与最优潮流》，PDF p.22。</figcaption>
</figure>

## 4. 电力市场竞价出清与多目标绿色调度拓展

1. **电力市场环境下的分段竞价出清**（图 7-5）：市场环境下机组不再直接上报真实物理煤耗函数，而是提交**单调递增的分段阶梯报价曲线**（标明最小/最大投标电量与各段报价）。调度机构以**最小化总购电成本**为目标按报价由低到高依次调用（经济排序），满足总负荷需求的最后一段边际中标机组报价即为市场统一出清电价（同时受机组上下爬坡速率制约）。

<figure>

![电力市场单调递增报价曲线与 10 分段阶梯竞价出清示意图，标出清算价 55 与爬坡约束区间](/images/renewable-planning/ch07/market-bidding-clearing.png)

<figcaption>图 7-5　电力市场机组报价曲线与分段阶梯边际出清示意。来源 《08_经济调度与最优潮流》，PDF p.25。</figcaption>
</figure>

2. **节能、环保、低碳多目标调度**：现代运行调度从单一经济目标扩展为兼顾**经济调度（成本最小）、节能调度（一次能耗最少）、环保调度（$\mathrm{SO_2/NO_x}$ 等污染物排放最小）与低碳调度（$\mathrm{CO_2}$ 排放最小）**的多目标优化问题。由于成本与减排目标往往存在冲突（Trade-off），工程中常通过**加权求和法**将多目标转化为单目标，或引入碳排放交易价格将其内部化为发电成本。
3. **含间歇性新能源的调度演进**：风电、光伏具有显著的波动性、间歇性与随机性，传统确定性经济调度与 OPF 难以充分刻画预测偏差风险，由此引出第 8 章的随机优化、鲁棒优化与机会约束不确定性运行建模。

[《08_经济调度与最优潮流》PDF p.16–27](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view)

## 5. 本章作业与解析

### 例 7-1（[《09_新能源不确定性运行》PDF p.1](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view)）：三机组 300 MW 课堂经济调度算例与两道拓展练习

**题目**：某系统有 3 台火电机组，忽略网损，参数如下表，总负荷 $P_D = 300\,\mathrm{MW}$：

| 机组 | 出力范围（MW） | 燃料成本函数（USD/h） | 耗量微增率 d<i>C</i><sub>i</sub>/d<i>P</i><sub>i</sub>（USD/MWh） | 出力关于 λ 的反函数 |
| :---: | :---: | :--- | :--- | :--- |
| $G_1$ | $50\text{–}200$ | $C_1(P_1) = 10P_1 + 0.05P_1^2$ | $10 + 0.10P_1 = \lambda$ | $P_1 = 10(\lambda - 10)$ |
| $G_2$ | $30\text{–}150$ | $C_2(P_2) = 12P_2 + 0.04P_2^2$ | $12 + 0.08P_2 = \lambda$ | $P_2 = 12.5(\lambda - 12)$ |
| $G_3$ | $20\text{–}100$ | $C_3(P_3) = 15P_3 + 0.03P_3^2$ | $15 + 0.06P_3 = \lambda$ | $P_3 = \frac{50}{3}(\lambda - 15) \approx 16.67(\lambda - 15)$ |

求：（1）基准负荷 $300\,\mathrm{MW}$ 下的最优出力与最小总成本；（2）**课堂练习 1**：若总负荷增至 $330\,\mathrm{MW}$，最优出力如何变化？（3）**课堂练习 2**：在 $300\,\mathrm{MW}$ 负荷下，若 $G_3$ 最大出力降至 $80\,\mathrm{MW}$，是否仍满足等微增率准则？求新的最优分配。

**解**：
1. **基准情形（$P_D = 300\,\mathrm{MW}$）**：将三台机组反函数代入功率平衡约束 $P_1 + P_2 + P_3 = 300$：
   $$
   10(\lambda - 10) + 12.5(\lambda - 12) + \frac{50}{3}(\lambda - 15) = 300
   \implies \frac{235}{6}\lambda = 800
   \implies \lambda = \frac{4800}{235} \approx 20.43\,\mathrm{USD/MWh}.
   $$
   代回得 $P_1 = 104.26\,\mathrm{MW}$，$P_2 = 105.32\,\mathrm{MW}$，$P_3 = 90.43\,\mathrm{MW}$，均在出力限值内，最小总成本 $C_{\min} \approx 4895.21\,\mathrm{USD/h}$（课件采用 $16.67$ 两位小数近似，记作 $4895.15\,\mathrm{USD/h}$）。

2. **课堂练习 1（负荷增至 $P_D = 330\,\mathrm{MW}$）**：
   - 先做无约束试算：$\frac{235}{6}\lambda = 330 + 500 = 830 \implies \lambda = 21.1915\,\mathrm{USD/MWh}$，得 $P_3 = \frac{50}{3}(21.1915 - 15) = 103.19\,\mathrm{MW} > 100\,\mathrm{MW}$，**<span class="hl-warn">$G_3$ 触及上限越限</span>**；
   - 固定 $P_3 = 100\,\mathrm{MW}$，对 $G_1, G_2$ 分配剩余负荷 $330 - 100 = 230\,\mathrm{MW}$：
     $$
     10(\lambda - 10) + 12.5(\lambda - 12) = 230 \implies 22.5\lambda = 480 \implies \lambda = \frac{64}{3} \approx 21.33\,\mathrm{USD/MWh},
     $$
     解得 $P_1 = 113.33\,\mathrm{MW}$，$P_2 = 116.67\,\mathrm{MW}$，$P_3 = 100.00\,\mathrm{MW}$（均在允许范围内），最小总成本 $C_{\min} = 5520.00\,\mathrm{USD/h}$。

3. **课堂练习 2（$P_D = 300\,\mathrm{MW}$ 且 $P_{3,\max} = 80\,\mathrm{MW}$）**：
   - 因基准解 $P_3 = 90.43\,\mathrm{MW} > 80\,\mathrm{MW}$，**全网三台机组不再同时满足严格等微增率准则**（仅未越限的 $G_1, G_2$ 间仍保持等微增率，越限的 $G_3$ 满足 KKT 条件 $\lambda_3 < \lambda$）；
   - 固定 $P_3 = 80\,\mathrm{MW}$（此时 $\lambda_3 = 15 + 0.06 \times 80 = 19.80\,\mathrm{USD/MWh}$），由 $G_1, G_2$ 平衡剩余负荷 $300 - 80 = 220\,\mathrm{MW}$：
     $$
     22.5\lambda = 220 + 250 = 470 \implies \lambda = \frac{940}{45} \approx 20.89\,\mathrm{USD/MWh},
     $$
     解得 $P_1 = 108.89\,\mathrm{MW}$，$P_2 = 111.11\,\mathrm{MW}$，$P_3 = 80.00\,\mathrm{MW}$（验算 $\lambda_3 = 19.80 < 20.89$ 满足 KKT 最优性），最小总成本增至 $C_{\min} = 4900.89\,\mathrm{USD/h}$（较无越限时增加 $5.68\,\mathrm{USD/h}$）。

---

### 例 7-2（[《08_经济调度与最优潮流》PDF p.13–14](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view)）：两道经济调度课后计算题完整解答

1. **【900 MW 三火电机组调度，p.13】** 系统总负荷 $900\,\mathrm{MW}$，三台机组煤耗特性为 $F_i(P_i) = a_i P_i^2 + b_i P_i + c_i$：
   - 机组 1：$[120, 500]\,\mathrm{MW}$，$F_1 = 0.030 P_1^2 + 40 P_1 + 2500 \implies \lambda_1 = 40 + 0.06 P_1$；
   - 机组 2：$[100, 400]\,\mathrm{MW}$，$F_2 = 0.020 P_2^2 + 42 P_2 + 1800 \implies \lambda_2 = 42 + 0.04 P_2$；
   - 机组 3：$[80, 350]\,\mathrm{MW}$，$F_3 = 0.040 P_3^2 + 38 P_3 + 1200 \implies \lambda_3 = 38 + 0.08 P_3$。
   - **解**：由等微增率准则得 $P_1 = \frac{\lambda - 40}{0.06}$，$P_2 = \frac{\lambda - 42}{0.04}$，$P_3 = \frac{\lambda - 38}{0.08}$，代入 $P_1 + P_2 + P_3 = 900$：
     $$
     \begin{aligned}
     \left(\frac{1}{0.06} + \frac{1}{0.04} + \frac{1}{0.08}\right)\lambda &= 900 + \frac{40}{0.06} + \frac{42}{0.04} + \frac{38}{0.08} \\[4pt]
     \implies 54.1667\,\lambda &= 3091.6667 \implies \lambda \approx 57.0769\,\mathrm{t/MWh}.
     \end{aligned}
     $$
     代回求得各机组最优出力：
     $$
     P_1 = 284.62\,\mathrm{MW} \in [120, 500], \qquad
     P_2 = 376.92\,\mathrm{MW} \in [100, 400], \qquad
     P_3 = 238.46\,\mathrm{MW} \in [80, 350].
     $$
     三台机组均严格满足上下限约束，且 $284.62 + 376.92 + 238.46 = 900.00\,\mathrm{MW}$。代入原式得系统最小总煤耗：
     $$
     F_{\min} = 16314.81 + 20472.78 + 12535.49 = 49323.08\,\mathrm{t/h}.
     $$

2. **【300 MW 两火电机组调度，p.14】** 系统负荷 $P_D = 300\,\mathrm{MW}$，两台机组费用函数（元/h）为 $C_1 = 500 + 8P_1 + 0.01P_1^2$、$C_2 = 400 + 10P_2 + 0.008P_2^2$，出力范围均为 $[50, 200]\,\mathrm{MW}$，忽略网损求最优出力。
   - **解**：由等微增率准则 $8 + 0.02 P_1 = 10 + 0.016 P_2 = \lambda$，得 $P_1 = 50(\lambda - 8)$，$P_2 = 62.5(\lambda - 10)$。代入 $P_1 + P_2 = 300$：
     $$
     112.5\lambda - 1025 = 300 \implies \lambda = \frac{1325}{112.5} \approx 11.7778\,\text{元/MWh}.
     $$
     代回得 $P_1 = 188.89\,\mathrm{MW} \in [50, 200]$，$P_2 = 111.11\,\mathrm{MW} \in [50, 200]$，均在限值内，即为最优经济调度解。
