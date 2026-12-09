# 第 5 章 锁存器和触发器

锁存器和触发器可保存一位状态。两个反相环节首尾相连构成正反馈，$Q=1$、$\overline Q=0$ 和 $Q=0$、$\overline Q=1$ 可以各自维持。控制输入决定何时将电路从一个稳定状态切换到另一状态。以下用 $Q$ 表示旧状态，用 $Q^+$ 表示动作后的状态。

## 基本 SR 锁存器

SR 即置位（Set）与复位（Reset）。交叉耦合的两个或非门满足 $Q=\overline{R+\overline Q}$、$\overline Q=\overline{S+Q}$，故任一有效复位会把 $Q$ 拉低。与非结构输入为低有效，需要按引脚有效电平解释。

| 功能 | 或非门 $SR$ | 与非门低有效输入 $\overline S\,\overline R$ | $Q^+$ |
| --- | --- | --- | --- |
| 保持 | 00 | 11 | $Q$ |
| 置位 | 10 | 01 | 1 |
| 复位 | 01 | 10 | 0 |
| 禁止 | 11，两输出均为 0 | 00，两输出均为 1 | 同时撤销时，最终状态由内部先后决定 |

由保持、置位、复位三行得到高有效方程 $Q^+=S+\overline RQ$，约束 $SR=0$。低有效方程写为 $Q^+=(1-s)+rQ$，其中 $s,r$ 是低有效引脚的实际逻辑电平，约束 $s+r=1$（布尔或）。禁止输入使两个输出失去互补性，同时释放时存在恢复先后差异和亚稳态风险。

<figure>

![或非锁存器的置位、复位与保持波形](/images/digital-electronics/ch05/rs-waveforms.png)

<figcaption>图 5-1　基本 SR 锁存器的工作波形。来源 第 5 章课件 PDF p.15。</figcaption>
</figure>

[第 5 章课件 p.5–24](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.1–5.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 门控锁存器、主从结构与边沿触发

门控 SR 用使能 $E$ 对置位及复位输入作门控。对于高有效结构，两个反馈门看到的是 $ES$ 和 $ER$。当 $E=0$ 时保持，当 $E=1$ 时执行 SR 功能。令 $S=D,R=\overline D$ 可构成 D 锁存器，两个请求不会同时有效。高有效 D 锁存器在 $E=1$ 时透明（输出跟随输入），在 $E=0$ 时保持，因此 $Q^+=ED+\overline EQ$。

<figure>

![D 锁存器的传输门实现及对应输入输出波形](/images/digital-electronics/ch05/d-latch.png)

<figcaption>图 5-2　D 锁存器的电路和工作波形。来源 第 5 章课件 PDF p.28。</figcaption>
</figure>

下图的主从 D 触发器在 $CP=0$ 时主锁存器透明、从锁存器保持。$CP$ 上升时，主锁存器关断，从锁存器打开并输出主级末值。此结构实现上升沿触发。将两级的有效时钟相位互换可得到下降沿触发。三角形表示边沿触发，三角形前小圆表示下降沿。只有小圆而无三角形的门控符号表示低电平使能。

<figure>

![主锁存器和从锁存器分相工作的传输门结构](/images/digital-electronics/ch05/master-slave.png)

<figcaption>图 5-3　主从 D 触发器。来源 第 5 章课件 PDF p.35。</figcaption>
</figure>

建立时间 $t_{su}$ 和保持时间 $t_h$ 规定采样沿前后数据须稳定的区间。满足这些条件后，输出仍需经过时钟到输出延迟 $t_{CQ}$ 才稳定。异步置位和清零优先于时钟和数据。以低有效 $\overline{\mathrm{PRE}},\overline{\mathrm{CLR}}$ 为例，分别单独拉低可置位或清零，通常保持两端为高；同时有效的行为按具体器件功能表判断。释放异步控制还要满足恢复和移除时间。

[第 5 章课件 p.25–52](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.3–5.4](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 特性方程、状态转换与激励表

边沿触发的特性方程只在有效沿应用。JK 按当前状态分两种：$Q=0$ 时 $Q^+=J$，$Q=1$ 时 $Q^+=\overline K$，展开即 $Q^+=J\overline Q+\overline KQ$。若将 $J=K=T$，得 $Q^+=T\oplus Q$。T 接高时每个时钟沿翻转，输出频率是同类时钟沿频率的一半。

| 类型 | 特性方程 | 保持 | 置 0 | 置 1 | 翻转 |
| --- | --- | --- | --- | --- | --- |
| 高有效 SR | $S+\overline RQ$，$SR=0$ | $SR=00$ | 01 | 10 | 取决于现态 |
| D | $D$ | 令 $D=Q$ | $D=0$ | $D=1$ | 令 $D=\overline Q$ |
| JK | $J\overline Q+\overline KQ$ | $JK=00$ | 01 | 10 | 11 |
| T | $T\oplus Q$ | $T=0$ | 取决于现态 | 取决于现态 | $T=1$ |

状态转换图有两个节点 $0$ 和 $1$。每一行代表一条箭头，表内给出产生该箭头的控制输入。$\times$ 表示可任意取值，SR 的禁止组合不在表中。

| 转换箭头 | $SR$ | $D$ | $JK$ | $T$ |
| --- | --- | --- | --- | --- |
| $0\to0$ | $0\times$ | 0 | $0\times$ | 0 |
| $0\to1$ | 10 | 1 | $1\times$ | 1 |
| $1\to0$ | 01 | 0 | $\times1$ | 1 |
| $1\to1$ | $\times0$ | 1 | $\times0$ | 0 |

例如用 D 器件模拟 JK 功能，因为 $Q^+=D$，在 D 端接组合函数 $J\overline Q+\overline KQ$ 即可。若 $JK$ 依次为 `10、00、11、01`，初值 0，则四个有效沿后的 $Q$ 为 `1、1、0、0`。

[第 5 章课件 p.53–64](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.5](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 本章作业与解析

题号、波形与电路来自[《数字电子技术_作业题汇编》PDF p.4](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view)。

### 5.2.6 门控 SR 锁存器的波形

教材图 5.2.7(a) 的初态为 $Q=1$。由题给 $E,S,R$ 波形画出 $Q,\overline Q$。

<figure>

![门控 SR 锁存器的五个使能脉冲及 S、R 输入](/images/digital-electronics/ch05/hw-5-2-6-input.png)

![与门控制的交叉耦合或非门](/images/digital-electronics/ch05/hw-5-2-6-circuit.png)

<figcaption>图 5-4　题 5.2.6 输入与电路。来源 《数字电子技术_作业题汇编》PDF p.4，电路亦见教材纸面 p.225 图 5.2.7(a)。</figcaption>
</figure>

先把反馈门的两个输入写成 $ES,ER$。使能为低时保持，使能为高时还须在 $S,R$ 跳变的位置切分区间。

| 时段 | 有效操作 | $Q,\overline Q$ |
| --- | --- | --- |
| 初始及前两个高电平窗口 | 初始置位，两个窗口均令 $SR=10$ | 1,0 |
| 第三个窗口 | $SR=01$，复位 | 0,1 |
| 第四个窗口前半段 | $SR=10$，置位 | 1,0 |
| 第四个窗口后半段 | $SR=01$，复位 | 0,1 |
| 第五个窗口 | $SR=11$，两输出被同时拉低 | 0,0 |
| 第五个窗口结束 | 两个置位/复位请求同时撤销 | 最终互补状态不定 |

![题 5.2.6 的输出波形，末段标为不定](/images/digital-electronics/ch05/solution-5-2-6.png)

### 5.4.2 比较 D 锁存器和两种边沿触发器

三种器件共享 $D,CP$，输出 $Q_0,Q_1,Q_2$ 的初态均为 0。参照题图画输出波形。公共 $D$ 连线在 $Q_0$ 和 $Q_1$ 的竖线上无接点。

<figure>

![共用 D 和 CP 的低电平锁存器及两种 D 触发器，附输入波形](/images/digital-electronics/ch05/hw-5-4-2.png)

<figcaption>图 5-5　题 5.4.2 电路与输入。来源 《数字电子技术_作业题汇编》PDF p.4。</figcaption>
</figure>

- $Q_0$ 在 $CP=0$ 时逐次跟随 $D$，$CP=1$ 时分别保持第一窗口的 1 和第二窗口的 0。
- $Q_1$ 在第 1、第 2 个上升沿读到 $D=1,0$，依次变为 1、0。
- $Q_2$ 在两个下降沿读到的 $D$ 也依次是 1、0，翻转时间比对应的 $Q_1$ 晚一个高电平窗口。第二下降沿之后 $D$ 变高，仅 $Q_0$ 随之变高。

![题 5.4.2 的 D 锁存器和两种边沿触发器输出波形](/images/digital-electronics/ch05/solution-5-4-2.png)

### 5.5.8 JK 和 T 触发器的反馈波形

四个触发器初态均为 0，按题图给出的 $\overline{CP}$ 电平采用下降沿触发，画各 $Q$ 端波形。

<figure>

![四种 JK 或 T 的反馈接法与五个外部时钟脉冲](/images/digital-electronics/ch05/hw-5-5-8.png)

<figcaption>图 5-6　题 5.5.8 电路与输入。来源 《数字电子技术_作业题汇编》PDF p.4。</figcaption>
</figure>

| 图 | 接线与代入 | 初始及每次下降沿后的输出 |
| --- | --- | --- |
| (a) | $J=1,K=\overline Q$，所以 $Q^+=\overline Q+Q=1$ | 0,1,1,1,1,1 |
| (b) | $J=Q,K=1$，所以 $Q^+=Q\overline Q=0$ | 0,0,0,0,0,0 |
| (c) | $J=\overline Q,K=Q$，所以 $Q^+=\overline Q$ | 0,1,0,1,0,1 |
| (d) | $T=\overline Q$，所以 $Q^+=\overline Q\oplus Q=1$ | 0,1,1,1,1,1 |

![题 5.5.8 的四个触发器输出波形](/images/digital-electronics/ch05/solution-5-5-8.png)
