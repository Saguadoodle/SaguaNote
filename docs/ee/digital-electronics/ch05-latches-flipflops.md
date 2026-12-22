# 第 5 章 锁存器和触发器

$Q^n$ 为现态，$Q^{n+1}$ 为次态。
锁存器对电平敏感，触发器在有效时钟沿更新状态（非有效沿保持）。

## 1. RS 锁存器

### 电路图

![或非门高有效、与非门低有效 RS 锁存器及逻辑符号](/images/digital-electronics/ch05/circuit-rs-latch.png)

置位端 S 与复位端 R 控制交叉耦合门的正反馈。输入端的小圆表示低有效。

<figure>

![或非锁存器的置位、复位与保持波形](/images/digital-electronics/ch05/rs-waveforms.png)

<figcaption>图 5-1　基本 RS 锁存器的工作波形。来源 第 5 章课件 PDF p.15。</figcaption>
</figure>

### 特性表

| 或非门 $SR$ | 与非门 $\overline S\,\overline R$ | $Q^n=0$ 时 $Q^{n+1}$ | $Q^n=1$ 时 $Q^{n+1}$ | 功能 |
| --- | --- | --- | --- | --- |
| 00 | 11 | 0 | 1 | 保持 |
| 01 | 10 | 0 | 0 | 复位 |
| 10 | 01 | 1 | 1 | 置位 |
| 11 | 00 | 禁止 | 禁止 | 两输出同值 |

禁止组合下，或非门两输出均为 0，与非门两输出均为 1；同时撤销输入后次态不定。

### 状态方程

或非门（高有效）

$$
Q^{n+1}=S+\overline{R}\,Q^n,\qquad SR=0
$$

与非门（低有效）

$$
Q^{n+1}=\overline{\overline{S}}+\overline{R}\,Q^n,\qquad \overline{S}+\overline{R}=1
$$

门控 RS 锁存器以 $E$ 为高有效使能，$Q^{n+1}=ES+\overline{ER}\,Q^n$，约束 $E\cdot SR=0$。

### 状态转换图

![或非门 RS 锁存器的合法状态转换图](/images/digital-electronics/ch05/state-sr-nor.png)

![与非门 RS 锁存器的合法状态转换图](/images/digital-electronics/ch05/state-sr-nand.png)

参考：[第 5 章课件 PDF p.5–24](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.1–5.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 2. D 锁存器

### 电路图

![与非门门控 D 锁存器和逻辑符号](/images/digital-electronics/ch05/circuit-d-latch.png)

令 RS 的置位与复位请求分别为 $ED$ 和 $E\overline D$，两者不会同时有效。同名端为同一电气网络。

<figure>

![D 锁存器的传输门实现及对应输入输出波形](/images/digital-electronics/ch05/d-latch.png)

<figcaption>图 5-2　D 锁存器的电路和工作波形。来源 第 5 章课件 PDF p.28。</figcaption>
</figure>

### 特性表

| $E$ | $D$ | $Q^n=0$ 时 $Q^{n+1}$ | $Q^n=1$ 时 $Q^{n+1}$ | 功能 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 保持 |
| 0 | 1 | 0 | 1 | 保持 |
| 1 | 0 | 0 | 0 | 复位 |
| 1 | 1 | 1 | 1 | 置位 |

### 状态方程

$$
Q^{n+1}=ED+\overline E\,Q^n
$$

$E=1$ 时透明，输出跟随 $D$；$E=0$ 时保持。

### 状态转换图

![D 锁存器两状态转换图](/images/digital-electronics/ch05/state-d-latch.png)

参考：[第 5 章课件 PDF p.25–33](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.3](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 3. RS 触发器

### 电路图

![两级门控 RS 主从触发器及下降沿逻辑符号](/images/digital-electronics/ch05/circuit-rs-ff.png)

主级在 $CP=1$ 时接收输入，从级在 $CP=0$ 时接收主级状态。同名端相连，$M,\overline M$ 为主级输出。下降沿更新外部输出；主从结构可能在主级透明期间捕获输入脉冲，使用下表时应保持有效输入稳定。

### 特性表

在有效时钟沿且满足输入约束时：

| $S$ | $R$ | $Q^n=0$ 时 $Q^{n+1}$ | $Q^n=1$ 时 $Q^{n+1}$ | 功能 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 保持 |
| 0 | 1 | 0 | 0 | 复位 |
| 1 | 0 | 1 | 1 | 置位 |
| 1 | 1 | 禁止 | 禁止 | 非法 |

### 状态方程

$$
Q^{n+1}=S+\overline R\,Q^n,\qquad SR=0
$$

### 状态转换图

![RS 触发器有效沿的状态转换图](/images/digital-electronics/ch05/state-sr-ff.png)

参考：[第 5 章课件 PDF p.35–37、59](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.3–5.4](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 4. D 触发器

### 电路图

![六与非门维持阻塞型正边沿 D 触发器及逻辑符号](/images/digital-electronics/ch05/circuit-d-ff.png)

同名内部端 $A,B,C,F$ 相连。$CP=0$ 时 $B=C=1$，输出保持；上升沿时 $D=1$ 使 $B=0$（置位），$D=0$ 使 $C=0$（复位），反馈在高电平期间维持该状态。

<figure>

![主锁存器和从锁存器分相工作的传输门结构](/images/digital-electronics/ch05/master-slave.png)

<figcaption>图 5-3　主从 D 触发器。来源 第 5 章课件 PDF p.35。</figcaption>
</figure>

### 特性表

| $D$ | $Q^n=0$ 时 $Q^{n+1}$ | $Q^n=1$ 时 $Q^{n+1}$ | 功能 |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 复位 |
| 1 | 1 | 1 | 置位 |

### 状态方程

$$
Q^{n+1}=D
$$

有效沿前的建立时间 $t_{su}$ 与沿后的保持时间 $t_h$ 内，数据须稳定；输出经过时钟到输出延迟 $t_{CQ}$ 后稳定。异步置位、清零优先于时钟及数据，通常低有效引脚分别单独拉低可置位、清零，同时有效时按具体器件功能表判断。

### 状态转换图

![D 触发器有效沿的状态转换图](/images/digital-electronics/ch05/state-d-ff.png)

参考：[第 5 章课件 PDF p.34–52、54](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.4](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 5. JK 触发器

### 电路图

![边沿 D 触发器与组合反馈实现 JK 触发器及逻辑符号](/images/digital-electronics/ch05/circuit-jk-ff.png)

两个与门及或门构成 $D=J\overline{Q^n}+\overline KQ^n$，同名输出反馈至组合逻辑。

### 特性表

| $J$ | $K$ | $Q^n=0$ 时 $Q^{n+1}$ | $Q^n=1$ 时 $Q^{n+1}$ | 功能 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 保持 |
| 0 | 1 | 0 | 0 | 复位 |
| 1 | 0 | 1 | 1 | 置位 |
| 1 | 1 | 1 | 0 | 翻转 |

### 状态方程

$$
Q^{n+1}=J\overline{Q^n}+\overline K\,Q^n
$$

有效沿采样，$JK=11$ 合法。

### 状态转换图

![JK 触发器有效沿的状态转换图](/images/digital-electronics/ch05/state-jk-ff.png)

参考：[第 5 章课件 PDF p.55–56、61](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.5](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 6. T 触发器

### 电路图

![JK 输入短接及 D 触发器异或反馈实现 T 触发器和逻辑符号](/images/digital-electronics/ch05/circuit-t-ff.png)

令 $J=K=T$，或在 D 触发器输入端接异或反馈 $D=T\oplus Q^n$。

### 特性表

| $T$ | $Q^n=0$ 时 $Q^{n+1}$ | $Q^n=1$ 时 $Q^{n+1}$ | 功能 |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 保持 |
| 1 | 1 | 0 | 翻转 |

### 状态方程

$$
Q^{n+1}=T\overline{Q^n}+\overline T\,Q^n=T\oplus Q^n
$$

$T=1$ 即 $T'$ 触发器，$Q^{n+1}=\overline{Q^n}$，每个有效沿翻转一次，实现二分频。

### 状态转换图

![T 触发器有效沿的状态转换图](/images/digital-electronics/ch05/state-t-ff.png)

参考：[第 5 章课件 PDF p.57–58、62–63](https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view) · [《电子技术基础（数字部分）》第 7 版 §5.5](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 六大器件速查与激励总表

| 器件 | 状态方程 $Q^{n+1}$ | 约束或条件 |
| --- | --- | --- |
| RS 锁存器（或非） | $S+\overline R\,Q^n$ | $SR=0$ |
| RS 锁存器（与非） | $\overline{\overline S}+\overline R\,Q^n$ | $\overline S+\overline R=1$ |
| D 锁存器 | $ED+\overline E\,Q^n$ | 高电平透明 |
| RS 触发器 | $S+\overline R\,Q^n$ | $SR=0$，有效沿 |
| D 触发器 | $D$ | 有效沿 |
| JK 触发器 | $J\overline{Q^n}+\overline K\,Q^n$ | 有效沿 |
| T 触发器 | $T\oplus Q^n$ | 有效沿 |

激励表由现态和次态反求输入。$\times$ 表示任意值。高有效 RS 锁存器与 RS 触发器共用 $SR$ 列，低有效 RS 锁存器用 $\overline S\,\overline R$ 列，D 锁存器用 $ED$ 列，其余三种触发器分别用 $D$、$JK$、$T$ 列。

| $Q^n\to Q^{n+1}$ | $SR$ | $\overline S\,\overline R$ | $ED$ | $D$ | $JK$ | $T$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0\to0$ | $0\times$ | $1\times$ | $0\times,10$ | 0 | $0\times$ | 0 |
| $0\to1$ | 10 | 01 | 11 | 1 | $1\times$ | 1 |
| $1\to0$ | 01 | 10 | 10 | 0 | $\times1$ | 1 |
| $1\to1$ | $\times0$ | $\times1$ | $0\times,11$ | 1 | $\times0$ | 0 |

器件转换时令原器件的状态方程等于目标次态即可，例如 D 转 JK 令 $D=J\overline{Q^n}+\overline KQ^n$。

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
| (a) | $J=1,K=\overline{Q^n}$，所以 $Q^{n+1}=\overline{Q^n}+Q^n=1$ | 0,1,1,1,1,1 |
| (b) | $J=Q^n,K=1$，所以 $Q^{n+1}=Q^n\overline{Q^n}=0$ | 0,0,0,0,0,0 |
| (c) | $J=\overline{Q^n},K=Q^n$，所以 $Q^{n+1}=\overline{Q^n}$ | 0,1,0,1,0,1 |
| (d) | $T=\overline{Q^n}$，所以 $Q^{n+1}=\overline{Q^n}\oplus Q^n=1$ | 0,1,1,1,1,1 |

![题 5.5.8 的四个触发器输出波形](/images/digital-electronics/ch05/solution-5-5-8.png)
