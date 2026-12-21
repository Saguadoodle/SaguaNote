# 第 6 章 时序逻辑电路

> 对照参考：[第 6 章时序逻辑电路基础版 PDF p.1–114](https://drive.google.com/file/d/1u5GCF474CYK6JokJN-7tUiUBfvg0byhi/view)，章节目录、逻辑方程、计数与移位方法同既有课件，可按相同页序对照。基础版 p.6、12、34、64、90、104、112 随堂题复核要点：异步电路无需统一时钟，3 状态至少需 2 位编码，分析按方程、状态表与状态图、波形推进；等价状态编码改变实现复杂度，正确实现的外部功能保持。按 p.90 的左移方向、串行补 0，1011 依次变为 0110、1100、1000、0000；计数模是有效状态数，N 位环形与扭环计数器正常循环分别有 N 与 2N 个有效状态。

时序电路由存储元件与组合网络构成。用 $\mathbf Q$ 表示现态、$\mathbf X$ 表示外输入、$\mathbf D$ 表示各存储元件的激励，写成 $\mathbf D=G(\mathbf Q,\mathbf X)$、$\mathbf Q^+=H(\mathbf D,\mathbf Q)$。将激励和触发器方程合并后，得到次态函数 $\mathbf Q^+=F(\mathbf Q,\mathbf X)$。

## Mealy 与 Moore 模型

| 模型 | 输出方程 | 状态图写法 |
| --- | --- | --- |
| Mealy | $\mathbf Y=Y(\mathbf Q,\mathbf X)$，外输入可在状态不变时改变输出 | 将输入/输出标在转换边上 |
| Moore | $\mathbf Y=Y(\mathbf Q)$，理想输出随状态改变 | 将输出标在状态节点上 |

例如接收串行位 $X$ 并检出相邻两个 1，Mealy 模型以一位状态 $Q$ 记录上一输入，得 $Q^+=X$、$Y=QX$。Moore 模型可用三个状态记录尾部连续 1 的个数为 0、1 或至少 2，仅第三状态输出为 1。收到 0 都回到第一状态，收到 1 逐级转移并在第三状态保持。

[第 6 章课件 p.3–12、p.21–22](https://drive.google.com/file/d/1UMegxJ05OyWr6BWP3aw363yGWgD9qStu/view) · [《电子技术基础（数字部分）》第 7 版 §6.1–6.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 同步电路分析与设计

同步电路的存储单元由同一时钟触发。分析时，先从连线写激励与输出方程，随后代入各触发器特性方程，按现态和外输入列状态表，最后核对状态图和时序波形。设计时先定义状态及输出，在条件允许时合并等价状态，编码后用激励表推导各触发器输入。对未用状态代入已实现方程，检验能否在有限拍进入有效循环。

同步数据路径的简单延迟预算为 $T_{\mathrm{clk}}\ge t_{CQ,\max}+t_{\mathrm{logic},\max}+t_{su}$，这里假设时钟同时到达，实际还需计及偏斜、抖动以及保持时间。

### 例：三级 JK 六进制同步加法计数器

状态用 $Q_2Q_1Q_0$ 编码，从 0 循环至 5。最少位数为 $\lceil\log_2 6\rceil=3$。将目标次态分解到各位，按第 5 章激励表填写。$\times$ 表示在该状态不作约束。

| 现态 | 次态 | $J_2K_2$ | $J_1K_1$ | $J_0K_0$ |
| --- | --- | --- | --- | --- |
| 000 | 001 | $0\times$ | $0\times$ | $1\times$ |
| 001 | 010 | $0\times$ | $1\times$ | $\times1$ |
| 010 | 011 | $0\times$ | $\times0$ | $1\times$ |
| 011 | 100 | $1\times$ | $\times1$ | $\times1$ |
| 100 | 101 | $\times0$ | $0\times$ | $1\times$ |
| 101 | 000 | $\times1$ | $0\times$ | $\times1$ |
| 110、111 | 未指定 | $\times\times$ | $\times\times$ | $\times\times$ |

最低位每拍翻转，故 $J_0=K_0=1$。$J_1$ 的 1 在编号 1，可与无关项 3 合并为 $\overline Q_2Q_0$。$J_2$ 的 1 在编号 3，可与无关项 7 合并为 $Q_1Q_0$。$K_1$ 与 $K_2$ 都可取 $Q_0$。三只触发器共享 $CP$，各激励端接该逻辑。其中 $J_1$ 接 $\overline Q_2,Q_0$ 的与门，$J_2$ 接 $Q_1,Q_0$ 的与门，两个 $K$ 端直接共接 $Q_0$。代回方程可得 `110 → 111 → 000`，两个未用状态均能自行回到有效循环。

[第 6 章课件 p.13–20、p.35–63](https://drive.google.com/file/d/1UMegxJ05OyWr6BWP3aw363yGWgD9qStu/view) · [《电子技术基础（数字部分）》第 7 版 §6.2–6.3](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view) · [《组合逻辑电路练习》PDF p.9](https://drive.google.com/file/d/1SjCpZq1geH3Q9_iFQcGSUiz7cUpx85H6/view)

## 异步电路与脉动计数

异步电路的触发器可能由不同的边沿触发。例如在下降沿 JK 触发器组成的二进制加法计数器中，前一级 $Q$ 接下一级 $CP$，各级令 $J=K=1$。最低位从 1 变 0 时触发高一级，形成二进制进位。若改用相反时钟沿，需要结合 $Q$ 和 $\overline Q$ 的接线重新判断计数方向。分析先列各级的本地时钟，外部边沿动作后再追踪所有被引发的内部有效沿，并在更新前取样激励。稳定状态之间可能经过暂态码，不能在脉动尚未稳定时译码。

<figure>

![四级脉动计数器的时钟与各级分频波形](/images/digital-electronics/ch06/ripple-waveforms.png)

<figcaption>图 6-1　异步二进制计数与各级分频。来源 第 6 章课件 PDF p.95。</figcaption>
</figure>

$n$ 位二进制循环的模为 $2^n$，若从 $Q_0$ 起最低，$Q_i$ 频率为 $f_{CP}/2^{i+1}$。最坏情况下异步传播时间约为沿路径各级延迟之和。同步计数各级同时响应公共时钟，组合激励须在下一次采样前稳定。

[第 6 章课件 p.65–75、p.91–100](https://drive.google.com/file/d/1UMegxJ05OyWr6BWP3aw363yGWgD9qStu/view) · [《电子技术基础（数字部分）》第 7 版 §6.4、§6.5.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 74LVC161 与任意模数

74LVC161 是四位同步二进制加法计数器。优先级为异步清零、同步置数、使能计数与保持。$\overline{CR}=0$ 时立即清零。$\overline{CR}=1$ 且 $\overline{PE}=0$ 时，在下一个上升沿载入 $D_3D_2D_1D_0$。其他情况下，$CEP=CET=1$ 才计数。终端进位可写为 $TC=CET\,Q_3Q_2Q_1Q_0$，可用于级联。

<figure>

![74LVC161 内部计数网络及触发器连接](/images/digital-electronics/ch06/counter-161.png)

![74LVC161 的清零、预置、计数和保持功能表](/images/digital-electronics/ch06/counter-161-table.png)

<figcaption>图 6-2　74LVC161 电路与功能表。来源 第 6 章课件 PDF p.101–102。</figcaption>
</figure>

| 基于 0 至 $M-1$ 的循环 | 反馈条件 | 模 10 示例 |
| --- | --- | --- |
| 异步清零，$2\le M<16$ | 译码 $M$，拉低 $\overline{CR}$，状态 $M$ 仅瞬时出现 | 到 `1010` 后立即回零 |
| 同步置数，$2\le M\le16$ | 译码 $M-1$，拉低 $\overline{PE}$，令并行输入为零 | 在 `1001` 保持一整拍，下一个上升沿回零 |

也可从预置值 $16-M$ 加到 15，在 15 时预置回起点。模数等于完整循环内稳定状态的个数。异步清零反馈须关注译码毛刺、反馈脉宽和上电初值。

[第 6 章课件 p.101–109](https://drive.google.com/file/d/1UMegxJ05OyWr6BWP3aw363yGWgD9qStu/view) · [《电子技术基础（数字部分）》第 7 版 §6.5.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 74HC194、环形与扭环计数

74HC194 是四位双向移位寄存器，$\overline{CR}=0$ 可异步清零。其他操作在 $CP$ 上升沿执行。按课件所列顺序写 $Q_0Q_1Q_2Q_3$，以 $\mathrm{DSR}$ 和 $\mathrm{DSL}$ 表示两个串行数据输入。

| $S_1S_0$ | 操作 | $Q_0^+Q_1^+Q_2^+Q_3^+$ |
| --- | --- | --- |
| 00 | 保持 | $Q_0Q_1Q_2Q_3$ |
| 01 | 右移 | $\mathrm{DSR},Q_0,Q_1,Q_2$ |
| 10 | 左移 | $Q_1,Q_2,Q_3,\mathrm{DSL}$ |
| 11 | 并行置数 | $D_0D_1D_2D_3$ |

<figure>

![74HC194 内部移位通道及数据选择网络](/images/digital-electronics/ch06/register-194.png)

![74HCT194 的清零与四种操作功能表](/images/digital-electronics/ch06/register-194-table.png)

<figcaption>图 6-3　194 系列双向移位寄存器。来源 第 6 章课件 PDF p.87–88。</figcaption>
</figure>

末级 $Q_3$ 反馈到右移串入，按 $Q_0Q_1Q_2Q_3$ 从 `1000` 循环得到 `0100、0010、0001、1000`，为 $n=4$ 的环形计数。若改为 $\overline Q_3$ 反馈，从 `0000` 开始得到 `1000、1100、1110、1111、0111、0011、0001、0000`，为模 $2n$ 的扭环计数。这两个模数均指指定初态所在的循环，其他初态可能形成独立循环，需初始化或使用自校正反馈。

[第 6 章课件 p.76–89、p.110–112](https://drive.google.com/file/d/1UMegxJ05OyWr6BWP3aw363yGWgD9qStu/view) · [《电子技术基础（数字部分）》第 7 版 §6.5.1–6.5.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 本章作业与解析

题号与图来自[《数字电子技术_作业题汇编》PDF p.5–6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view)。除非另有说明，状态按最高位在左读，波形忽略门延迟，异步题另外说明暂态。

### 6.2.5 同步电路状态图与波形

初态 $Q_1Q_0=00$，根据题图画状态图，并画 $\overline{CP}$ 作用下的 $Q_1,Q_0,Z$。

<figure>

![两只下降沿 JK 触发器共享时钟并相互反馈](/images/digital-electronics/ch06/hw-6-2-5-circuit.png)

![题图的六个时钟脉冲](/images/digital-electronics/ch06/hw-6-2-5-clock.png)

<figcaption>图 6-4　题 6.2.5 电路和时钟。来源 《数字电子技术_作业题汇编》PDF p.5。</figcaption>
</figure>

由连线 $J_0=Q_1,J_1=\overline Q_0,K_0=K_1=1$，得到 $Q_0^+=Q_1\overline Q_0$、$Q_1^+=\overline Q_0\,\overline Q_1$。输出为 $Z=Q_0\cdot\overline{CP}$。以图中 $\overline{CP}$ 的下降沿更新状态，完整状态图为 `00 → 10 → 01 → 00`，另有 `11 → 00`。在 `01` 时，$Z$ 仅在时钟电平为高的区间为 1，其余状态始终为 0。

![题 6.2.5 的完整状态转换图](/images/digital-electronics/ch06/state-6-2-5.png)

![题 6.2.5 的时钟、状态位及 Z 的输出波形](/images/digital-electronics/ch06/solution-6-2-5.png)

### 6.3.2 由状态图求 D 触发器最简激励

用三只 D 触发器实现图示循环，求最简激励，题设允许未用状态作为无关项。

<figure>

![由 011、010、110、100、101、001 组成的状态环](/images/digital-electronics/ch06/hw-6-3-2.png)

<figcaption>图 6-5　题 6.3.2 的状态图。来源 《数字电子技术_作业题汇编》PDF p.5。</figcaption>
</figure>

按 `011 → 010 → 110 → 100 → 101 → 001 → 011` 写出次态，每个 $D_i$ 等于相应次态位。编号 0、7 未用。$D_2$ 的 1 在 $2,4,6$，合并 $0$ 得 $\overline Q_0$。$D_1$ 的 1 在 $1,2,3$，合并 $0$ 得 $\overline Q_2$。$D_0$ 的 1 在 $1,4,5$，合并 $0$ 得 $\overline Q_1$。

### 6.4.2 异步电路状态方程、状态图与时序图

对题图写出各时钟、激励、次态与输出方程，列状态表、画状态图与时序图。时钟采用题图 6.4.1(b)。

<figure>

![FF0 和 FF1 共用外部时钟，FF2 由 Q0 驱动](/images/digital-electronics/ch06/hw-6-4-2-circuit.png)

![题图 6.4.1(b) 的六个时钟脉冲](/images/digital-electronics/ch06/hw-6-4-2-clock.png)

<figcaption>图 6-6　题 6.4.2 电路及所用时钟。来源 《数字电子技术_作业题汇编》PDF p.5，时钟亦见教材纸面 p.325 图题 6.4.1(b)。</figcaption>
</figure>

1. $CP_0=CP_1=CP,\ CP_2=Q_0$，三只触发器均上升沿有效。$J_0=\overline Q_1,\ J_1=Q_0\overline Q_2,\ J_2=1$，各 $K_i=1$。
2. 在外部上升沿先算 $Q_0^+=\overline Q_1\,\overline Q_0$ 和 $Q_1^+=Q_0\overline Q_2\,\overline Q_1$。只有 $Q_0=0,Q_0^+=1$ 时 FF2 翻转。用布尔触发条件写作 $Q_2^+=Q_2\oplus(\overline Q_0Q_0^+)$，输出 $Z=Q_2Q_0$。
3. 将八种现态逐一代入。表中的 $Z$ 是现态稳定时的值。

| 现态 | 次态 | $Z$ |
| --- | --- | ---: |
| 000 | 101 | 0 |
| 001 | 010 | 0 |
| 010 | 000 | 0 |
| 011 | 000 | 0 |
| 100 | 001 | 0 |
| 101 | 100 | 1 |
| 110 | 100 | 0 |
| 111 | 100 | 1 |

主环为 `000 → 101 → 100 → 001 → 010 → 000`，入口为 `011 → 000、110 → 100、111 → 100`。题面未给初态，时序图取 `000`，六个上升沿后为 `101、100、001、010、000、101`。$Q_0$ 的上升引发 $Q_2$ 稍后变化，故从 `100` 到 `001` 时，中途可能短暂出现 `101`，$Z$ 会产生正毛刺。下图将该内部延迟放大以便辨识。

![题 6.4.2 的完整状态转换图](/images/digital-electronics/ch06/state-6-4-2.png)

![题 6.4.2 的波形，展示由 Q0 上升沿触发 Q2 的传播过程](/images/digital-electronics/ch06/solution-6-4-2.png)

### 6.5.14 分析同步置数反馈计数器

根据题图求状态转换图和计数模数。图中 $\overline{CR}$ 固定高，$CEP,CET$ 接高，$D_0,D_1,D_2,D_3$ 接零。$Q_3,Q_1$ 经与非门送到 $\overline{PE}$。

<figure>

![74×161 由 Q3 和 Q1 的与非输出控制并行置数](/images/digital-electronics/ch06/hw-6-5-14.png)

<figcaption>图 6-7　题 6.5.14 电路。来源 《数字电子技术_作业题汇编》PDF p.6。</figcaption>
</figure>

当 $Q_3Q_1=1$ 时，下一个上升沿置入 0，其余状态按二进制加一。从 0 起第一个置数触发状态为 `1010`（十进制 10）。状态图为 `0 → 1 → ⋯ → 10 → 0`，另有 `11 → 0、12 → 13 → 14 → 0、15 → 0`。稳定循环覆盖 0 到 10，故为模 11。

![题 6.5.14 的十六种状态及其转换](/images/digital-electronics/ch06/state-6-5-14.png)
