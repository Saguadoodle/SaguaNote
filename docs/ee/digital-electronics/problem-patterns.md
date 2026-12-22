# 数字电子技术 · 重点题型拆解与标准解题步骤

根据课程第 1–9 章、作业题汇编和两份样卷整理。考频仅按两份样卷实际出现情况及作业覆盖注明。

## 全课程 20 类题型总览与审题速查表

### 模块一 · 数制、编码与逻辑代数（第 1–2 章）

| 编号与题型 | 所属章节 | 题干识别特征 | 审题首要盯紧点 | 考频 |
| --- | --- | --- | --- | --- |
| [01 数制转换与多进制数值比较](#t01-radix-conversion) | 1 | 不同进制、大小排序 | 基数、位权、小数点、前导零 | 2.5 卷一(2) |
| [02 码制辨析与波形写逻辑式](#t02-codes-waveform) | 1 | BCD、有权码、无权码、输入输出波形 | 区分自然二进制和逐位十进制编码；确认波形的位序与分段边界 | 3 卷一(1) |
| [03 对偶规则、反演规则与标准最小项展开](#t03-dual-minterm) | 2 | 对偶、反函数、最小项 | 横线覆盖范围、变量顺序、缺项 | 两卷客观题 |
| [04 逻辑函数代数法化简](#t04-algebraic-simplify) | 2 | 最简与或式、公式化简 | 长反号、括号层次、吸收项 | 两卷大题 |
| [05 卡诺图化简（一般、无关项与约束）](#t05-kmap) | 2 | 最小项、无关项、G=0 | 变量次序、约束优先、边界相邻 | 两卷大题 |
| [06 限定门电路实现（与非门及最少门数）](#t06-nand-realize) | 2–3 | 限定门型、最少门 | 是否给反变量、允许几输入、能否共用信号 | 3 卷大题 |

### 模块二 · 逻辑门与组合逻辑电路（第 3–4 章）

| 编号与题型 | 所属章节 | 题干识别特征 | 审题首要盯紧点 | 考频 |
| --- | --- | --- | --- | --- |
| [07 MOS 管导通状态与逻辑门电平接口](#t07-mos-ttl-level) | 3 | MOS 偏置、门限、负载 | 沟道类型、有效源极、阈值及电流方向 | 两卷概念 |
| [08 组合逻辑电路分析](#t08-comb-analysis) | 4 | 给门电路或波形求功能 | 输入输出位序、连线交点、低有效端 | 2.5 卷一(12) |
| [09 组合逻辑电路常规设计](#t09-comb-design) | 4 | 工程需求、素数、加减器 | 输入编码、输出有效性、约束及优化目标 | 作业重点 |
| [10 译码器（74HC138）实现逻辑函数](#t10-decoder-138) | 4 | 138、译码输出接门 | 使能极性、地址高低位、输出低有效 | 作业重点 |
| [11 数据选择器（4 选 1 / 8 选 1）](#t11-mux) | 4 | MUX、地址端、数据端、波形 | 使能、地址位序、同相或反相输出 | 两卷大题 |

### 模块三 · 锁存器、触发器与时序逻辑电路（第 5–6 章）

| 编号与题型 | 所属章节 | 题干识别特征 | 审题首要盯紧点 | 考频 |
| --- | --- | --- | --- | --- |
| [12 锁存器与边沿触发器输出波形](#t12-latch-ff-wave) | 5 | SR、D、JK、T、CP 波形 | 初态、异步端、有效电平或边沿 | 两卷客观题 |
| [13 同步时序逻辑电路分析](#t13-sync-seq-analysis) | 6 | 共同 CP、求状态与功能 | 初态、时钟边沿、激励函数、输出组合 | 作业重点 |
| [14 异步与混合时序逻辑电路分析](#t14-async-seq-analysis) | 6 | 分频时钟、不同 CP、反馈触发 | 后级哪一位的哪种跳变触发、传播顺序 | 两卷大题 |
| [15 同步时序逻辑电路设计](#t15-sync-seq-design) | 6 | 状态图、模 N、指定触发器 | 编码、未用态是否允许无关、器件类型 | 两卷大题 |
| [16 集成计数器（74LVC161）任意进制反馈](#t16-counter-161) | 6 | 161、反馈置数或清零 | 清零与置数同步性、使能、预置值 | 2.5 卷一(14) |
| [17 双向移位寄存器（74HC194）及环形/扭环计数器](#t17-shift-194) | 6 | 194、左/右移、循环或反相反馈 | 功能选择、题面位序、串行输入及初态 | 两卷均考 |

### 模块四 · 存储器、脉冲电路与数模转换（第 7–9 章）

| 编号与题型 | 所属章节 | 题干识别特征 | 审题首要盯紧点 | 考频 |
| --- | --- | --- | --- | --- |
| [18 半导体存储器容量、字位扩展与译码寻址](#t18-memory-address) | 7 | K×位、SRAM、译码范围 | 字数与位宽、片选低有效、高位地址是否反相 | 两卷均考 |
| [19 555 定时器脉冲电路分析与参数计算](#t19-555-timer) | 8 | 555、频率、占空比、单稳态、施密特 | 2、6、7 脚连接、充放电路径、5 脚参考电压 | 两卷大题 |
| [20 DAC 与 ADC 原理、电路构成与指标](#t20-dac-adc) | 9 | R-2R、位权、电压、量化 | 参考极性、位序、满刻度定义、采样量化编码 | 两卷客观题 |

## 模块一 · 数制、编码与逻辑代数（第 1–2 章） {#module-1}

<span id="pattern-1-number-codes"></span>

### 01 数制转换与多进制数值比较 {#t01-radix-conversion}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

基数、位权、小数点、前导零。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 按位权展开为统一十进制。
2. 按目标基数分组或除基取余。
3. 比较并回代。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 1.2.9 四个不同进制数排序** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 1.2.9 四个不同进制数排序原题](/images/digital-electronics/patterns/hw-1-2-9.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$(10\mathrm E)_{16}>(165)_8>(1101101)_2>(74)_{10}$。

</div>

<div class="sol-steps">

**分步推导**

将 $(74)_{10}$、$(1101101)_2$、$(165)_8$、$(10\mathrm E)_{16}$ 按数值从大到小排序。

1. 二进制展开为 $64+32+8+4+1=109$。
2. 八进制展开为 $64+6\times8+5=117$，十六进制展开为 $256+14=270$。
3. 因为 $270>117>109>74$，原数的次序是 $(10\mathrm E)_{16}>(165)_8>(1101101)_2>(74)_{10}$。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(2)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q02)

![2.5 学分 · 一(2)原题](/images/digital-electronics/exams/e25-q02.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

1B7A

</div>

<div class="sol-steps">

**分步推导**

`1B7A`（$(1101101111010)_2 = (0001\ 1011\ 0111\ 1010)_2 = \text{1B7A}_{\text{HEX}}$）

</div>

</div>
</div>

### 02 码制辨析与波形写逻辑式 {#t02-codes-waveform}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

区分自然二进制和逐位十进制编码；确认波形的位序与分段边界。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 标注权值或码制规则。
2. 逐组译码或逐段列真值表。
3. 提取输出为 1 的最小项并化简。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 1.4.2 同一位串的两种十进制解释** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 1.4.2 同一位串的两种十进制解释原题](/images/digital-electronics/patterns/hw-1-4-2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

自然二进制：151、2195、329、132.56640625；BCD：97、893、149、84.91。

</div>

<div class="sol-steps">

**分步推导**

将下表四个位串分别看作自然二进制和 8421 BCD，求十进制值。自然二进制先按四位分组为十六进制再展开。BCD 逐个四位组查数字，并保留小数点位置。

| 位串 | 自然二进制的展开与结果 | 8421 BCD |
| --- | --- | --- |
| `10010111` | $9\times16+7=151$ | 97 |
| `100010010011` | $8\times256+9\times16+3=2195$ | 893 |
| `000101001001` | $1\times256+4\times16+9=329$ | 149 |
| `10000100.10010001` | $8\times16+4+9/16+1/256=132.56640625$ | 84.91 |

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 1.6.4 从波形求真值表与表达式** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 1.6.4 从波形求真值表与表达式原题](/images/digital-electronics/patterns/hw-1-6-4.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$L=\overline A B\overline C+AC$。

</div>

<div class="sol-steps">

**分步推导**

根据题图的 $A,B,C,L$ 波形列真值表，并求 $L$ 的表达式。



按虚线分段，以 $A$ 为最高位记录输入和输出。

| $ABC$ | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $L$ | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |

输出为 $1$ 的三行给出 $L=\overline A B\overline C+A\overline B C+ABC$。后两项合并为 $AC(\overline B+B)=AC$，故 $L=\overline A B\overline C+AC$。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 一(1)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-q01)

![3 学分 · 一(1)原题](/images/digital-electronics/exams/e30-q01.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

5421BCD 或 2421BCD

</div>

<div class="sol-steps">

**分步推导**

`5421BCD`（或 `2421BCD`，均属有权码）

</div>

</div>
</div>

<span id="pattern-2-boolean-algebra"></span>

### 03 对偶规则、反演规则与标准最小项展开 {#t03-dual-minterm}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

横线覆盖范围、变量顺序、缺项。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 交换与或及 0、1 求对偶。
2. 反演另反相变量。
3. 缺失变量补乘互补和并按编号排序。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 2.1.4 从对偶式求原式与反演式** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 2.1.4 从对偶式求原式与反演式原题](/images/digital-electronics/patterns/hw-2-1-4.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$L=(\overline A+B)+\overline{(B+C)}\,\overline D$，$\overline L=A\overline B(C+D)$。

</div>

<div class="sol-steps">

**分步推导**

已知 $L^{\prime}=\overline A B\cdot(\overline{BC}+\overline D)$ 是 $L$ 的对偶式，求 $L$ 和 $\overline L$。对 $L^\prime$ 再取对偶得到 $L=(\overline A+B)+\overline{(B+C)}\,\overline D$。对原式取反得 $\overline L=A\overline B(B+C+D)=A\overline B(C+D)$。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 2.2.3 写出最小项表达式** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 2.2.3 写出最小项表达式原题](/images/digital-electronics/patterns/hw-2-2-3.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

四小题最小项编号依次为 (2,9,10,13,15)、(1,4,5,6,7)、(12,14)、(0,1,3,6,7)。

</div>

<div class="sol-steps">

**分步推导**

| 小题和原式 | 补项、化简或取补集 | 最小项表达式 |
| --- | --- | --- |
| (1) $A\overline CD+\overline BC\overline D+ABCD$ | 前两项分别缺 $B$ 和 $A$，展开得到编号 $9,13$ 和 $2,10$ | $\sum m(2,9,10,13,15)$ |
| (2) $\overline{\overline A(B+\overline C)}$ | 化为 $A+\overline BC$，分别覆盖编号 $4,5,6,7$ 与 $1,5$ | $\sum m(1,4,5,6,7)$ |
| (3) $\overline{\overline{AB}+ABD}(B+\overline CD)$ | 先得 $AB\overline D(B+\overline CD)=AB\overline D$，再补 $C$ | $\sum m(12,14)$ |
| (4) $\overline{(A\overline B+B\overline C)\overline{AB}}$ | 外层横线内的函数在 $2,4,5$ 为 $1$，取补集 | $\sum m(0,1,3,6,7)$ |

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(3)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q03)

![2.5 学分 · 一(3)原题](/images/digital-electronics/exams/e25-q03.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

B

</div>

<div class="sol-steps">

**分步推导**

`B`（与 $W\overline X Y\overline Z$ 仅差一个变量 $Y$ 的相邻项为 $W\overline X\,\overline Y\,\overline Z$）

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 一(2)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-q02)

![3 学分 · 一(2)原题](/images/digital-electronics/exams/e30-q02.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$u_1$

</div>

<div class="sol-steps">

**分步推导**

$u_1$（$F_2$ 最小项全含于 $F_1$ 时，并集最小项数最少为 $\max(u_1,u_2)=u_1$）

</div>

</div>
</div>

### 04 逻辑函数代数法化简 {#t04-algebraic-simplify}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

长反号、括号层次、吸收项。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 由内向外用德摩根律。
2. 按分配、吸收、互补逐行化简。
3. 以真值表检查。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 2.2.1 转换为与或式** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 2.2.1 转换为与或式原题](/images/digital-electronics/patterns/hw-2-2-1.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

(1) 奇校验最小项；(2) $AC+BC+D$；(3) $\overline B+\overline A\overline C+\overline A\overline D+\overline C\overline D$。

</div>

<div class="sol-steps">

**分步推导**

1. $\overline{A\oplus B}\oplus\overline{C\oplus D}$。同时反相异或的两个操作数不改变奇偶性。四变量的奇校验条件给出 $\sum m(1,2,4,7,8,11,13,14)$，即 $\overline A\,\overline B\,\overline C D+\overline A\,\overline B C\overline D+\overline A B\overline C\,\overline D+\overline A BCD+A\overline B\,\overline C\,\overline D+A\overline B CD+AB\overline CD+ABC\overline D$。
2. $\overline{\overline{A+B}+\overline{C+D}}+\overline{\overline{C+D}+\overline{A+D}}$。反演后为 $(A+B)(C+D)+(C+D)(A+D)$。提取 $(C+D)$ 得 $(C+D)(A+B+D)$，吸收后为 $AC+BC+D$。
3. $\overline{\overline{\overline{AC}\cdot\overline{BD}}\cdot\overline{\overline{BC}\cdot\overline{AB}}}$。内层化为 $AC+BD$ 与 $BC+AB$。外层用反演得到 $(\overline A+\overline C)(\overline B+\overline D)+\overline B+\overline A\,\overline C$，展开并吸收得 $\overline B+\overline A\,\overline C+\overline A\,\overline D+\overline C\,\overline D$。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 2.3.1 用代数法求最简与或式** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 2.3.1 用代数法求最简与或式原题](/images/digital-electronics/patterns/hw-2-3-1.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

(1) $\overline A B$；(2) 1；(3) $B\overline C+B\overline D+AB$；(4) $BC$。

</div>

<div class="sol-steps">

**分步推导**

1. $\overline{\overline{(\overline A+B)}+\overline{(A+B)}+\overline{(\overline A B)}\,\overline{(A\overline B)}}$。前两项相加为 $\overline B$，后两因子之积为 $AB+\overline A\,\overline B$。外层取反得 $\overline{(\overline B+A)}=\overline A B$。
2. $\overline B+ABC+\overline{AC}+\overline{AB}$。已有 $ABC+\overline{AC}=B+\overline{AC}$，与 $\overline B$ 相加为 $1$，故全式为 $1$。
3. $ABC\overline D+ABD+BC\overline D+ABCD+B\overline C$。第一项被 $BC\overline D$ 吸收，第四项被 $ABD$ 吸收。余式为 $B(C\overline D+AD+\overline C)=B(\overline C+\overline D+A)$。最简与或式为 $B\overline C+B\overline D+AB$。
4. $\overline{\overline{AC+\overline A BC}+\overline BC+AB\overline C}$。消去内层冗余得 $AC+\overline A BC=C(A+B)$。外层取反后为 $C(A+B)(B+\overline C)(\overline A+\overline B+C)$，用 $C(B+\overline C)=BC$ 得 $BC$。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 二** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e25-p2)

![2.5 学分 · 二原题](/images/digital-electronics/exams/e25-p2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$L=A\overline C+\overline ABD+\overline BCD$。

</div>

<div class="sol-steps">

**分步推导**

**代数法逐步推导**

$$
\begin{aligned}
L&=A\overline C+D(A\overline C+\overline A B+\overline B C)\\
&\quad\text{（德摩根律）}\\
&=A\overline C+DA\overline C+\overline ABD+\overline BCD\\
&\quad\text{（分配律）}\\
&=A\overline C+\overline ABD+\overline BCD\quad\text{（吸收律）}
\end{aligned}
$$

第 (2) 小题见[卡诺图化简](#t05-kmap)。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 二** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-p2)

![3 学分 · 二原题](/images/digital-electronics/exams/e30-p2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$L=A\overline C+\overline ABD+\overline BCD$。

</div>

<div class="sol-steps">

**分步推导**

**代数法**

$$
\begin{aligned}
L&=A\overline C+D(A\overline C+\overline AB+\overline BC)\\
&=A\overline C+DA\overline C+\overline ABD+\overline BCD\\
&=A\overline C+\overline ABD+\overline BCD
\end{aligned}
$$

依次使用德摩根律、分配律和吸收律。

第 (2) 小题见[卡诺图化简](#t05-kmap)。

</div>

</div>
</div>

<span id="pattern-3-kmap"></span>

### 05 卡诺图化简（一般、无关项与约束） {#t05-kmap}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

变量次序、约束优先、边界相邻。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 用格雷码排格，先确定有效域再填 1、0、×。
2. 最大圈覆盖全部必为 1。
3. 写每圈固定变量积项。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 2.4.3 用卡诺图化简指定小题** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 2.4.3 用卡诺图化简指定小题原题](/images/digital-electronics/patterns/hw-2-4-3.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

(2) $L=B\overline D+A\overline BD+\overline A\,\overline CD$；(4) $L=\overline A+C+D$。

</div>

<div class="sol-steps">

**分步推导**

- **(2)** 扫描版上方横线略有偏移，按以下原式的反变量及括号范围读取。利用幂等律、分配律和德摩根律展开。

  $$
  \begin{aligned}
  L&=A\overline BCD+D(\overline B\,\overline CD)\\
   &\quad+(A+C)B\overline D+\overline A\overline{(\overline B+C)}\\
   &=A\overline BCD+\overline B\,\overline CD+AB\overline D\\
   &\quad+BC\overline D+\overline AB\overline C\\
   &=\sum m(1,4,5,6,9,11,12,14)
  \end{aligned}
  $$

  按 $AB$ 行、$CD$ 列的格雷码顺序 $00,01,11,10$ 填图。圈 $(4,6,12,14)$（跨左右边）得 $B\overline D$，圈 $(9,11)$ 得 $A\overline BD$，圈 $(1,5)$ 得 $\overline A\,\overline CD$。三圈覆盖全部为 $1$ 的格，最简与或式为 $L=B\overline D+A\overline BD+\overline A\,\overline CD$。
- **(4)** 已知 $L=\sum m(0,4,6,13,14,15)+\sum d(1,2,3,5,7,9,10,11)$。仅编号 $8,12$ 是必为 $0$ 的格。将 $0$ 至 $7$ 圈为 $\overline A$，将 $2,3,6,7,10,11,14,15$ 圈为 $C$，将全部奇数编号圈为 $D$。故 $L=\overline A+C+D$。

![第 (4) 小题自绘卡诺图与圈法](/images/digital-electronics/patterns/sol-2-4-3-kmap.png)

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 二** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e25-p2)

![2.5 学分 · 二原题](/images/digital-electronics/exams/e25-p2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$F_2=\overline AD+\overline A\overline C+B\overline D$。

</div>

<div class="sol-steps">

**分步推导**

第 (1) 小题见[逻辑函数代数法化简](#t04-algebraic-simplify)。

由题意 $F_2=\sum m(0,1,3,4,5,7,12)$，约束给出 $\sum d(6,9,11,14)$。卡诺图按 $AB$ 行、$CD$ 列排列，先填必为 1 的格，再将约束式左边为 1 的编号填 ×，其余填 0。圈 $(1,3,5,7)$、$(0,1,4,5)$、$(4,6,12,14)$；最后一圈跨左右边。分别消去变化的两个变量，得三项相加。
![二(2) 卡诺图与三组圈](/images/digital-electronics/exams/e25-sol-kmap.png)

二(2) 卡诺图与三组圈。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 二** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-p2)

![3 学分 · 二原题](/images/digital-electronics/exams/e30-p2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$F=A+BC$。

</div>

<div class="sol-steps">

**分步推导**

第 (1) 小题见[逻辑函数代数法化简](#t04-algebraic-simplify)。

由题意 $F=\sum m(3,4,5,6)$，约束 $AB+AC=0$ 给出 $\sum d(5,6,7)$。卡诺图中约束优先，即 5、6 即使出现在最小项集合中也记 ×。圈 4、5、6、7 与 3、7。
![二(2) 卡诺图](/images/digital-electronics/exams/e30-sol-kmap.png)

二(2) 卡诺图。

</div>

</div>
</div>

### 06 限定门电路实现（与非门及最少门数） {#t06-nand-realize}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

是否给反变量、允许几输入、能否共用信号。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 先化成最简式。
2. 双重反相转换为 NAND-NAND。
3. 画各级并计入反相门。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 2.3.3 用非门和二输入与非门实现** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=1)

![作业 2.3.3 用非门和二输入与非门实现原题](/images/digital-electronics/patterns/hw-2-3-3.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

第一题三只 NAND；第二、三题先求反变量，再级联 NAND。

</div>

<div class="sol-steps">

**分步推导**

记 $N(X,Y)=\overline{XY}$。按表中的信号顺序逐级连线。

| 原式 | 第一层 | 第二层与输出 |
| --- | --- | --- |
| (1) $AB+AC$ | $U=N(A,B),\ V=N(A,C)$ | $L=N(U,V)$ |
| (2) $\overline{D(A+C)}$ | 反相 $A,C$ | $U=N(\overline A,\overline C)$，再接 $L=N(D,U)$ |
| (3) $\overline{(A+B)(C+D)}$ | 反相 $A,B,C,D$ | $U=N(\overline A,\overline B),\ V=N(\overline C,\overline D)$，再接 $L=N(U,V)$ |


![第 1 小题的逻辑门及输入接线](/images/digital-electronics/ch02/solution-2-3-3-1.png)

第 (1) 小题接线。相同信号名表示同一网络。


![第 2 小题的逻辑门及输入接线](/images/digital-electronics/ch02/solution-2-3-3-2.png)

第 (2) 小题接线。相同信号名表示同一网络。


![第 3 小题的逻辑门及输入接线](/images/digital-electronics/ch02/solution-2-3-3-3.png)

第 (3) 小题接线。相同信号名表示同一网络。





</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 三** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-p3)

![3 学分 · 三原题](/images/digital-electronics/exams/e30-p3.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$F=\overline A\overline B+AB$；仅有原变量时最少 5 只二输入与非门。

</div>

<div class="sol-steps">

**分步推导**

- 先化简：$F = \overline A\,\overline B + A B = A\odot B$（$C, D$ 消去，逐步推导见下方）。
- 仅提供原变量 $A, B$ 时，以四位真值表掩码完备搜索验证实现 $A\odot B$ 的最少与非门数为 **5 个**（给出标准 5 门方案：$G_1=\overline A$，$G_2=\overline B$，$G_3=\overline{AB}$，$G_4=\overline{\overline A\,\overline B}$，$F=\overline{G_3 G_4}$，同时给出 4 门异或 + 1 门反相的等效 5 门方案；并注明若题设允许直接提供 $\overline A, \overline B$ 反变量输入，则仅需 3 个与非门）。


$$
\begin{aligned}
F&=\overline A\,\overline B\,\overline C D
+\overline A\,\overline B C D+ABD\\
&\quad+\overline A\,\overline B\,\overline D+AB\overline D\\
&=\overline A\,\overline B+AB
\end{aligned}
$$

将前两项提取 $\overline A\overline B D$，再利用 $D+\overline D=C+\overline C=1$ 合并。双重反相后写为

$$
F=\overline{\overline{AB}\cdot\overline{\overline A\overline B}}.
$$

仅提供 A、B 时，可将四个输入组合上的逻辑值编码为四位真值表掩码。初始集合仅含 A、B，每增一门枚举已有信号的无序对（允许同信号），将逐位与非所得掩码加入集合；逐层去重。目标掩码 1001 首次出现在第 5 层，故四门以内不可实现。各 NAND 的两个输入与信号名如下。

| 门 | 输入 | 输出 |
| --- | --- | --- |
| 1 | $A,A$ | $\overline A$ |
| 2 | $B,B$ | $\overline B$ |
| 3 | $A,B$ | $\overline{AB}$ |
| 4 | $\overline A,\overline B$ | $\overline{\overline A\overline B}$ |
| 5 | 3、4 的输出 | $F$ |

亦可先以四只 NAND 得异或，再用第五只反相。
![五门实现同或](/images/digital-electronics/exams/e30-sol-nand5.png)

五门实现同或。

</div>

</div>
</div>

## 模块二 · 逻辑门与组合逻辑电路（第 3–4 章） {#module-7}

<span id="pattern-4-logic-gates"></span>

### 07 MOS 管导通状态与逻辑门电平接口 {#t07-mos-ttl-level}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

沟道类型、有效源极、阈值及电流方向。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 假设导通或截止。
2. 计算电阻压降并核对栅源控制电压。
3. 比较输出输入极限和负载。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 3.2.1 判断 MOS 的导通状态** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.2](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=2)

![作业 3.2.1 判断 MOS 的导通状态原题](/images/digital-electronics/patterns/hw-3-2-1.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

(a) 导通、(b) 截止、(c) 截止、(d) 导通。

</div>

<div class="sol-steps">

**分步推导**

题图中四只管的 $|V_T|=0.5\,\mathrm V$，$R_d=2\,\mathrm{k}\Omega$，导通时电流幅值 $I_D=0.5\,\mathrm{mA}$。分别根据各栅偏置判断工作状态。按前文「三种工作区域与导通判定」的三步法，先确定有效源极电位，再比较控制电压与阈值。本题的 $R_d$ 即参数表中的外接电阻 $R_D$。



导通时电阻压降是 $I_DR_d=1\,\mathrm V$，电阻下端为 $1.5\,\mathrm V$。截止时电阻压降近似为零。

| 小图 | 阈值核对 | 结论 |
| --- | --- | --- |
| (a) | nMOS 源极接地，$V_{GS}=2.5\,\mathrm V>0.5\,\mathrm V$ | 导通 |
| (b) | nMOS 的 $V_{GS}=0$ | 截止 |
| (c) | pMOS 高电位侧在截止假设下为 $2.5\,\mathrm V$，$V_{SG}=0$ | 截止 |
| (d) | pMOS 高电位侧导通时为 $1.5\,\mathrm V$，$V_{SG}=1.5\,\mathrm V>0.5\,\mathrm V$ | 导通 |

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 3.2.3 验证 3.3 V 供电的 74LVC 与非门输入为低** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.2](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=2)

![作业 3.2.3 验证 3.3 V 供电的 74LVC 与非门输入为低原题](/images/digital-electronics/patterns/hw-3-2-3.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

前三种输入均满足 $V_I\le0.8\,\mathrm V$；下拉时漏电流幅值须不超过 80 μA。

</div>

<div class="sol-steps">

**分步推导**

判断输入接地、接低于 $0.8\,\mathrm V$ 的电源、接同类门的低电平输出 $0.2\,\mathrm V$、经 $10\,\mathrm{k}\Omega$ 接地时，为何均属于逻辑 $0$。题页表 3.3.2 给出 $V_{IL(\max)}=0.8\,\mathrm V$。

1. 前三种输入分别为 $0$、小于 $0.8\,\mathrm V$、$0.2\,\mathrm V$，均落在低电平输入范围内。
2. 第四种输入由电阻下拉。忽略瞬态且无其他源驱动时，设流出输入端的漏电流为 $|I_I|$，则 $V_I=|I_I|\times10\,\mathrm{k}\Omega$。只要 $|I_I|<80\,\mathrm{\mu A}$ 即满足题设门限。按具体器件的最大输入漏电流验证该条件。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(11)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q11)

![2.5 学分 · 一(11)原题](/images/digital-electronics/exams/e25-q11.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

`D`（OC 门，集电极开路门，外接上拉电阻可实现线与）

</div>

<div class="sol-steps">

**分步推导**

`D`（OC 门，集电极开路门，外接上拉电阻可实现线与）

</div>

</div>
</div>

<span id="pattern-5-comb-analysis"></span>

### 08 组合逻辑电路分析 {#t08-comb-analysis}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

输入输出位序、连线交点、低有效端。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 逐级写表达式或逐段读取波形。
2. 列真值表。
3. 与已知功能及边界输入核对。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.1.1 从输入与输出波形识别组合功能** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.1.1 从输入与输出波形识别组合功能原题](/images/digital-electronics/patterns/hw-4-1-1.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

两个二位无符号二进制数乘法器。

</div>

<div class="sol-steps">

**分步推导**

已知四位输入高位到低位为 $ABCD$，四位输出高位到低位为 $WXYZ$。按原题的波形分析电路功能。



逐段读入。每四段 $AB$ 固定，$CD$ 依次为 0、1、2、3。将 $WXYZ$ 按二进制转为十进制得到下表。

| $AB$ 的值 | $CD=0$ | $CD=1$ | $CD=2$ | $CD=3$ |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 2 | 3 |
| 2 | 0 | 2 | 4 | 6 |
| 3 | 0 | 3 | 6 | 9 |

表中每个输出等于行标与列标的乘积，故为两个二位无符号二进制数的乘法器。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.1.5 判定两输出门电路的功能** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.1.5 判定两输出门电路的功能原题](/images/digital-electronics/patterns/hw-4-1-5.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

全减器。

</div>

<div class="sol-steps">

**分步推导**

分析题图的输出 $X,Y$。令 $P=B\oplus C$，沿连线得 $X=A\oplus P$、$U=\overline{\overline A P}$、$V=\overline{BC}$，最后 $Y=\overline{UV}=\overline A(B\oplus C)+BC=\overline AB+\overline AC+BC$。将 $A$ 视为被减数，$B$ 为减数、$C$ 为低位借位，则 $X$ 为差值位、$Y$ 为借位输出，电路是全减器。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(12)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q12)

![2.5 学分 · 一(12)原题](/images/digital-electronics/exams/e25-q12.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

(1) D（或非运算）；(2) A（与运算）。

</div>

<div class="sol-steps">

**分步推导**

图示为两只同或门（输入 $A,S_1$ 与 $B,S_1$）接与非门再与 $S_0$ 异或：$L = \overline{(A\odot S_1)(B\odot S_1)}\oplus S_0$。`(1)` $S_1S_0=01 \Rightarrow L=\overline{A+B}$，选 `D`（或非运算）；`(2)` $S_1S_0=11 \Rightarrow L=AB$，选 `A`（与运算）

</div>

</div>
</div>

<span id="pattern-6-comb-msi-design"></span>

### 09 组合逻辑电路常规设计 {#t09-comb-design}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

输入编码、输出有效性、约束及优化目标。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 定义输入输出。
2. 列真值表及最小项。
3. 化简并画门电路。
4. 代入特殊状态。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.2.1 四位素数检测** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.2.1 四位素数检测原题](/images/digital-electronics/patterns/hw-4-2-1.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$F=\sum m(2,3,5,7,11,13)$；最简式见下。

</div>

<div class="sol-steps">

**分步推导**

将 $ABCD$ 解释为 0 至 15 的无符号二进制数。为素数时 $F=1$，其余时 $F=0$。求最小项表达式和最简与或式。

1. 检查 0 至 15，素数为 2、3、5、7、11、13，因此 $F=\sum m(2,3,5,7,11,13)$。
2. 卡诺图圈 $(2,3),(3,11),(5,13),(3,7)$。$2,11,13$ 分别只能与 $3,3,5$ 配对，余下的 $7$ 还需一组。
3. 得 $F=\overline A\,\overline BC+\overline BCD+B\overline CD+\overline A CD$。最后一项也可用 $(5,7)$ 给出的 $\overline A BD$。

![自绘解析图](/images/digital-electronics/patterns/sol-4-2-1-kmap.png)

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.2.10 雷达站发电机启停** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.2.10 雷达站发电机启停原题](/images/digital-electronics/patterns/hw-4-2-10.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$X=(A\oplus B)\overline C+ABC$，$Y=C+AB$。

</div>

<div class="sol-steps">

**分步推导**

三台雷达开关分别为 $A,B,C$，前两台各用 1 单位功率，$C$ 用 2 单位。发电机 $X,Y$ 的额定容量分别是 1、3 单位。求满足供电需求且节约电能的启停逻辑，门型不限。以投入的额定容量最小作为调度判据，需求 $P=A+B+2C$ 此处为普通算术和。

| 需求 $P$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| 启用 | 无 | $X$ | $Y$ | $Y$ | $X,Y$ |

$X$ 在 $P=1$ 或 4 时启动，对应编号 $2,4,7$。$Y$ 在 $P\ge2$ 时启动，对应 $C=1$ 或 $A=B=1$。取 $X=(A\oplus B)\overline C+ABC$、$Y=C+AB$，用异或、与、或和反相器按式连接。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.4.35 设计半减器和全减器** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.4.35 设计半减器和全减器原题](/images/digital-electronics/patterns/hw-4-4-35.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

半减器 $D=A\oplus B$，$B_o=\overline AB$；全减器 $D=A\oplus B\oplus B_i$，$B_o=\overline AB+\overline AB_i+BB_i$。

</div>

<div class="sol-steps">

**分步推导**

仿半加器和全加器设计二进制半减器、全减器，门型任选。用 $A$ 减 $B$，差位 $D$ 由奇偶关系决定，借位仅在 $A=0,B=1$ 时发生，故半减器为 $D=A\oplus B$、$B_o=\overline AB$。

全减器再减去低位借位 $B_i$。第一级半减器的差为 $P=A\oplus B$，第二级从 $P$ 减 $B_i$，故 $D=P\oplus B_i$。两级借位相或给出 $B_o=\overline AB+\overline P B_i=\overline AB+\overline AB_i+BB_i$。核对 $A=0,B=B_i=1$ 时运算为 $-2$，差位为 0、借位为 1。

</div>

</div>
</div>

### 10 译码器（74HC138）实现逻辑函数 {#t10-decoder-138}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

使能极性、地址高低位、输出低有效。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 将最小项转为编号。
2. 接地址及使能。
3. 选对应低有效输出接 NAND 验证。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.4.8 用 74HC138 实现函数** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.4.8 用 74HC138 实现函数原题](/images/digital-electronics/patterns/hw-4-4-8.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

低有效输出 $\overline Y_0,\overline Y_4,\overline Y_6,\overline Y_7$ 接四输入 NAND。

</div>

<div class="sol-steps">

**分步推导**

实现 $F=\overline A\,\overline B\,\overline C+A\overline B\,\overline C+AB\overline C+ABC$。先识别编号 $0,4,6,7$，再将 $ABC$ 接 $A_2A_1A_0$，固定两低有效使能为低、高有效使能为高。将低有效输出 $\overline Y_0,\overline Y_4,\overline Y_6,\overline Y_7$ 接至一只四输入与非门，得到这些编号上为 $1$ 的 $F$。

![自绘解析图](/images/digital-electronics/patterns/sol-4-4-8-138.png)

</div>

</div>
</div>

### 11 数据选择器（4 选 1 / 8 选 1） {#t11-mux}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

使能、地址位序、同相或反相输出。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 按地址枚举。
2. 读或求数据端的 0、1、变量或反变量。
3. 展开函数并逐段代入波形。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 4.4.20 用 4 选 1 实现两个函数** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=3)

![作业 4.4.20 用 4 选 1 实现两个函数原题](/images/digital-electronics/patterns/hw-4-4-20.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

地址 AB；数据端分别为 1,0,0,1 与 $C,\overline C,0,1$。

</div>

<div class="sol-steps">

**分步推导**

1. $L(A,B)=\overline A\,\overline B+AB$。取 $S_1S_0=AB$，同相输出的数据端 $D_0,D_1,D_2,D_3$ 分别接 $1,0,0,1$。
2. $L(A,B,C)=\sum m(1,2,6,7)$。仍选 $AB$ 作地址，依次比较 $C=0,1$ 时的两个输出，得到 $(0,1),(1,0),(0,0),(1,1)$。故四个数据端接 $C,\overline C,0,1$。
3. 两个实现均须使能器件。若器件另有反相输出，按同相端取值。

![自绘解析图](/images/digital-electronics/patterns/sol-4-4-20-mux.png)

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 三** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e25-p3)

![2.5 学分 · 三原题](/images/digital-electronics/exams/e25-p3.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$F=A\oplus C$，逐段输出 1,0,1,0,0,1,0,1,1。

</div>

<div class="sol-steps">

**分步推导**

- $\overline E=0$ 使能，$S_1=A, S_0=B$，$D_0=D_1=C$，$D_2=D_3=\overline C$，故 $F = \overline A C + A\overline C = A\oplus C$；给定波形下 $F$ 按跳变分段电平序列为 `1,0,1,0,0,1,0,1,1`


由选择器的四项展开式，

$$
F=\overline A\overline BC+\overline ABC
+A\overline B\overline C+AB\overline C.
$$

合并 $B+\overline B=1$，得异或。按九段输入值逐段代入。

| 区段 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| C | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| F | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |

![逐段对齐的输入和输出波形](/images/digital-electronics/exams/e25-sol-mux-wave.png)

逐段对齐的输入和输出波形。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 四** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e30-p4)

![3 学分 · 四原题](/images/digital-electronics/exams/e30-p4.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$F=A\oplus C$，逐段输出 1,0,1,0,0,1,0,1,1。

</div>

<div class="sol-steps">

**分步推导**

- $F = A\oplus C$，波形分段电平 `1,0,1,0,0,1,0,1,1`。


由选择器的四项展开式，

$$
F=\overline A\overline BC+\overline ABC
+A\overline B\overline C+AB\overline C.
$$

合并 $B+\overline B=1$，得异或。按九段输入值逐段代入。

| 区段 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| C | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| F | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 |

![逐段对齐的输入和输出波形](/images/digital-electronics/exams/e25-sol-mux-wave.png)

逐段对齐的输入和输出波形。

</div>

</div>
</div>

## 模块三 · 锁存器、触发器与时序逻辑电路（第 5–6 章） {#module-12}

<span id="pattern-7-flipflops"></span>

### 12 锁存器与边沿触发器输出波形 {#t12-latch-ff-wave}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

初态、异步端、有效电平或边沿。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 标有效窗口和边沿。
2. 逐次代入特性方程。
3. 非有效时保持，SR 禁止态标不定。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 5.2.6 门控 SR 锁存器的波形** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.4](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=4)

![作业 5.2.6 门控 SR 锁存器的波形原题](/images/digital-electronics/patterns/hw-5-2-6.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

五个窗口依次置位、置位、复位、先置后复、禁止；末态不定。

</div>

<div class="sol-steps">

**分步推导**

教材图 5.2.7(a) 的初态为 $Q=1$。由题给 $E,S,R$ 波形画出 $Q,\overline Q$。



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



</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 5.4.2 比较 D 锁存器和两种边沿触发器** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.4](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=4)

![作业 5.4.2 比较 D 锁存器和两种边沿触发器原题](/images/digital-electronics/patterns/hw-5-4-2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

Q0 低电平透明，Q1 上升沿采样，Q2 下降沿采样。

</div>

<div class="sol-steps">

**分步推导**

三种器件共享 $D,CP$，输出 $Q_0,Q_1,Q_2$ 的初态均为 0。参照题图画输出波形。公共 $D$ 连线在 $Q_0$ 和 $Q_1$ 的竖线上无接点。



- $Q_0$ 在 $CP=0$ 时逐次跟随 $D$，$CP=1$ 时分别保持第一窗口的 1 和第二窗口的 0。
- $Q_1$ 在第 1、第 2 个上升沿读到 $D=1,0$，依次变为 1、0。
- $Q_2$ 在两个下降沿读到的 $D$ 也依次是 1、0，翻转时间比对应的 $Q_1$ 晚一个高电平窗口。第二下降沿之后 $D$ 变高，仅 $Q_0$ 随之变高。

![题 5.4.2 的 D 锁存器和两种边沿触发器输出波形](/images/digital-electronics/ch05/solution-5-4-2.png)



</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 5.5.8 JK 和 T 触发器的反馈波形** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.4](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=4)

![作业 5.5.8 JK 和 T 触发器的反馈波形原题](/images/digital-electronics/patterns/hw-5-5-8.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

(a) 置 1；(b) 保持 0；(c) 翻转；(d) 置 1。

</div>

<div class="sol-steps">

**分步推导**

四个触发器初态均为 0，按题图给出的 $\overline{CP}$ 电平采用下降沿触发，画各 $Q$ 端波形。



| 图 | 接线与代入 | 初始及每次下降沿后的输出 |
| --- | --- | --- |
| (a) | $J=1,K=\overline Q$，所以 $Q^+=\overline Q+Q=1$ | 0,1,1,1,1,1 |
| (b) | $J=Q,K=1$，所以 $Q^+=Q\overline Q=0$ | 0,0,0,0,0,0 |
| (c) | $J=\overline Q,K=Q$，所以 $Q^+=\overline Q$ | 0,1,0,1,0,1 |
| (d) | $T=\overline Q$，所以 $Q^+=\overline Q\oplus Q=1$ | 0,1,1,1,1,1 |

![题 5.5.8 的四个触发器输出波形](/images/digital-electronics/ch05/solution-5-5-8.png)



</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(5)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q05)

![2.5 学分 · 一(5)原题](/images/digital-electronics/exams/e25-q05.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

D

</div>

<div class="sol-steps">

**分步推导**

`D`（异步置 1/置 0 优先级最高，$D$ 与 $CP$ 可任意或维持原接法）

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 一(10)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-q10)

![3 学分 · 一(10)原题](/images/digital-electronics/exams/e30-q10.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

A、A、C、C

</div>

<div class="sol-steps">

**分步推导**

`A`（1 态）、`A`（1 态）、`C`（不定）、`C`（不定）。两个低有效端同时为 0 时，两个与非门各有一个低输入，故两输出均为 1。同步撤销后，反馈竞争使最终互补状态无法确定。

</div>

</div>
</div>

<span id="pattern-8-seq-analysis"></span>

### 13 同步时序逻辑电路分析 {#t13-sync-seq-analysis}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

初态、时钟边沿、激励函数、输出组合。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 写激励及状态方程。
2. 同时用沿前状态计算次态。
3. 列全状态图并画输出波形。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 6.2.5 同步电路状态图与波形** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.5](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=5)

![作业 6.2.5 同步电路状态图与波形原题](/images/digital-electronics/patterns/hw-6-2-5.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

00 → 10 → 01 → 00；11 → 00。

</div>

<div class="sol-steps">

**分步推导**

初态 $Q_1Q_0=00$，根据题图画状态图，并画 $\overline{CP}$ 作用下的 $Q_1,Q_0,Z$。



由连线 $J_0=Q_1,J_1=\overline Q_0,K_0=K_1=1$，得到 $Q_0^+=Q_1\overline Q_0$、$Q_1^+=\overline Q_0\,\overline Q_1$。输出为 $Z=Q_0\cdot\overline{CP}$。以图中 $\overline{CP}$ 的下降沿更新状态，完整状态图为 `00 → 10 → 01 → 00`，另有 `11 → 00`。在 `01` 时，$Z$ 仅在时钟电平为高的区间为 1，其余状态始终为 0。

![题 6.2.5 的完整状态转换图](/images/digital-electronics/ch06/state-6-2-5.png)

![题 6.2.5 的时钟、状态位及 Z 的输出波形](/images/digital-electronics/ch06/solution-6-2-5.png)




</div>

</div>
</div>

### 14 异步与混合时序逻辑电路分析 {#t14-async-seq-analysis}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

后级哪一位的哪种跳变触发、传播顺序。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 逐级列时钟事件。
2. 先算外部时钟级，再判后级事件。
3. 列完整状态表，检查自启动及毛刺。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 6.4.2 异步电路状态方程、状态图与时序图** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.5](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=5)

![作业 6.4.2 异步电路状态方程、状态图与时序图原题](/images/digital-electronics/patterns/hw-6-4-2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

模 5，000 → 101 → 100 → 001 → 010 → 000，可自启动。

</div>

<div class="sol-steps">

**分步推导**

对题图写出各时钟、激励、次态与输出方程，列状态表、画状态图与时序图。时钟采用题图 6.4.1(b)。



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




</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 四** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e25-p4)

![2.5 学分 · 四原题](/images/digital-electronics/exams/e25-p4.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

异步六进制加法计数器，具有自启动能力。

</div>

<div class="sol-steps">

**分步推导**

- 全部为下降沿触发，$CP_1=CP$，$CP_2=CP_3=Q_1$（$Q_1\downarrow$ 触发 FF2、FF3）；激励方程 $J_1=K_1=1$，$J_2=\overline{Q_3}, K_2=1$，$J_3=Q_2, K_3=1$。
- 状态转换表（含 $Q_3Q_2Q_1$ 现态、$cp_2=cp_3$、次态）：有效循环 `000 → 001 → 010 → 011 → 100 → 101 → 000`，无效状态 `110 → 111 → 000`。结论：**异步六进制加法计数器（模 6），具有自启动能力**



| 现态 | 后级有效触发 | 次态 |
| --- | --- | --- |
| 000 | 0 | 001 |
| 001 | 1 | 010 |
| 010 | 0 | 011 |
| 011 | 1 | 100 |
| 100 | 0 | 101 |
| 101 | 1 | 000 |
| 110 | 0 | 111 |
| 111 | 1 | 000 |

![完整状态图](/images/digital-electronics/exams/e25-sol-async-state.png)

完整状态图。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 五** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e30-p5)

![3 学分 · 五原题](/images/digital-electronics/exams/e30-p5.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

混合时钟异步六进制计数器，可自启动。

</div>

<div class="sol-steps">

**分步推导**

- 均为下降沿触发 JK 触发器（悬空端 $K_0,K_1,J_2,K_2$ 按 TTL 默认接高电平 `1`）：$CP_0=CP_1=CP$（FF0、FF1 同步），$CP_2=Q_1$（$Q_1\downarrow$ 触发 FF2）；激励方程 $J_0=\overline{Q_1}, K_0=1$，$J_1=Q_0, K_1=1$，$J_2=K_2=1$。
- 状态方程：$Q_0^{n+1}=\overline{Q_1^n}\,\overline{Q_0^n}$，$Q_1^{n+1}=Q_0^n\overline{Q_1^n}$，$Q_2^{n+1}=\overline{Q_2^n}\cdot cp_2 + Q_2^n\cdot\overline{cp_2}$（$cp_2=1$ 当且仅当 $Q_1:1\to 0$）。
- 初态 `000`（按 $Q_2Q_1Q_0$）循环：`000 → 001 → 010 → 100 → 101 → 110 → 000`，无效状态 `011 → 100`、`111 → 000`（可自启动）。结论：**模 6（六进制）异步计数器**。



| 现态 | 后级有效触发 | 次态 |
| --- | --- | --- |
| 000 | 0 | 001 |
| 001 | 0 | 010 |
| 010 | 1 | 100 |
| 011 | 1 | 100 |
| 100 | 0 | 101 |
| 101 | 0 | 110 |
| 110 | 1 | 000 |
| 111 | 1 | 000 |

![完整状态图与时序图](/images/digital-electronics/exams/e30-sol-mod6-state-wave.png)

完整状态图与时序图。

</div>

</div>
</div>

<span id="pattern-9-seq-design"></span>

### 15 同步时序逻辑电路设计 {#t15-sync-seq-design}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

编码、未用态是否允许无关、器件类型。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 列现态次态。
2. 按激励表填写各位输入。
3. 分别卡诺图化简。
4. 画共同 CP 并检验主环。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 6.3.2 由状态图求 D 触发器最简激励** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.5](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=5)

![作业 6.3.2 由状态图求 D 触发器最简激励原题](/images/digital-electronics/patterns/hw-6-3-2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$D_2=\overline Q_0, D_1=\overline Q_2, D_0=\overline Q_1$。

</div>

<div class="sol-steps">

**分步推导**

用三只 D 触发器实现图示循环，求最简激励，题设允许未用状态作为无关项。



按 `011 → 010 → 110 → 100 → 101 → 001 → 011` 写出次态，每个 $D_i$ 等于相应次态位。编号 0、7 未用。$D_2$ 的 1 在 $2,4,6$，合并 $0$ 得 $\overline Q_0$。$D_1$ 的 1 在 $1,2,3$，合并 $0$ 得 $\overline Q_2$。$D_0$ 的 1 在 $1,4,5$，合并 $0$ 得 $\overline Q_1$。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 六** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e25-p6)

![2.5 学分 · 六原题](/images/digital-electronics/exams/e25-p6.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

同步六进制计数器，三只 JK 触发器。

</div>

<div class="sol-steps">

**分步推导**

- 3 个触发器 $Q_2Q_1Q_0$，有效循环 `000 → 001 → 010 → 011 → 100 → 101 → 000`，`110, 111` 为无关项；列状态转换真值表与 JK 激励表、画 $J_2,K_2,J_1,K_1,J_0,K_0$ 卡诺图得最简激励方程：$J_0=1,\ K_0=1$；$J_1=\overline{Q_2}Q_0,\ K_1=Q_0$；$J_2=Q_1Q_0,\ K_2=Q_0$。

依据 JK 激励表，将 $0\to0,0\to1,1\to0,1\to1$ 依次写成 0×、1×、×1、×0。未使用状态全记为 ×。

| 现态 | 次态 | J2 K2 | J1 K1 | J0 K0 |
| --- | --- | --- | --- | --- |
| 000 | 001 | 0× | 0× | 1× |
| 001 | 010 | 0× | 1× | ×1 |
| 010 | 011 | 0× | ×0 | 1× |
| 011 | 100 | 1× | ×1 | ×1 |
| 100 | 101 | ×0 | 0× | 1× |
| 101 | 000 | ×1 | 0× | ×1 |
| 110 | ××× | ×× | ×× | ×× |
| 111 | ××× | ×× | ×× | ×× |



六幅三变量卡诺图按 $Q_2$ 行和 $Q_1Q_0=00,01,11,10$ 列排列，各行以下列四格次序填写。

| 激励 | $Q_2=0$ | $Q_2=1$ |
| --- | --- | --- |
| $J_2$ | 0 0 1 0 | × × × × |
| $K_2$ | × × × × | 0 1 × × |
| $J_1$ | 0 1 × × | 0 0 × × |
| $K_1$ | × × 1 0 | × × × × |
| $J_0$ | 1 × × 1 | 1 × × × |
| $K_0$ | × 1 1 × | × 1 × × |

圈法：$J_0,K_0$ 整图；$J_1$ 圈 1、3，$K_1$ 圈全部奇数格；$J_2$ 圈 3、7，$K_2$ 圈全部奇数格。

由圈内固定变量得上述激励方程。三个触发器共用 CP，按同名信号接线。

![同步计数器门电路接线](/images/digital-electronics/exams/e25-sol-mod6-circuit.png)

同步计数器门电路接线。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 九** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.3](./exam-papers#e30-p9)

![3 学分 · 九原题](/images/digital-electronics/exams/e30-p9.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

同步五进制计数器，三只 JK 触发器和一只二输入与门。

</div>

<div class="sol-steps">

**分步推导**

- 3 个触发器 $Q_2Q_1Q_0$，有效循环 `000 → 001 → 010 → 011 → 100 → 000`，未用状态 `101, 110, 111` 为无关项；列状态转换与激励表、画卡诺图得最简激励方程：$J_2=Q_1Q_0,\ K_2=1$；$J_1=Q_0,\ K_1=Q_0$；$J_0=\overline{Q_2},\ K_0=1$（仅需 1 只二输入与门；附标准逻辑电路图）。

依据 JK 激励表，将 $0\to0,0\to1,1\to0,1\to1$ 依次写成 0×、1×、×1、×0。未使用状态全记为 ×。

| 现态 | 次态 | J2 K2 | J1 K1 | J0 K0 |
| --- | --- | --- | --- | --- |
| 000 | 001 | 0× | 0× | 1× |
| 001 | 010 | 0× | 1× | ×1 |
| 010 | 011 | 0× | ×0 | 1× |
| 011 | 100 | 1× | ×1 | ×1 |
| 100 | 000 | ×1 | 0× | 0× |
| 101 | ××× | ×× | ×× | ×× |
| 110 | ××× | ×× | ×× | ×× |
| 111 | ××× | ×× | ×× | ×× |



六幅三变量卡诺图按 $Q_2$ 行和 $Q_1Q_0=00,01,11,10$ 列排列，各行以下列四格次序填写。

| 激励 | $Q_2=0$ | $Q_2=1$ |
| --- | --- | --- |
| $J_2$ | 0 0 1 0 | × × × × |
| $K_2$ | × × × × | 1 × × × |
| $J_1$ | 0 1 × × | 0 × × × |
| $K_1$ | × × 1 0 | × × × × |
| $J_0$ | 1 × × 1 | 0 × × × |
| $K_0$ | × 1 1 × | × × × × |

圈法：$J_0$ 圈 0、1、2、3；$K_0,K_2$ 整图；$J_1,K_1$ 圈全部奇数格；$J_2$ 圈 3、7。

由圈内固定变量得上述激励方程。三个触发器共用 CP，按同名信号接线。

![同步计数器门电路接线](/images/digital-electronics/exams/e30-sol-mod5-circuit.png)

同步计数器门电路接线。

</div>

</div>
</div>

<span id="pattern-10-msi-sequential"></span>

### 16 集成计数器（74LVC161）任意进制反馈 {#t16-counter-161}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

清零与置数同步性、使能、预置值。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 按功能表列优先级。
2. 找首次反馈触发状态。
3. 确定下一沿状态并计主环长度。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 6.5.14 分析同步置数反馈计数器** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)

![作业 6.5.14 分析同步置数反馈计数器原题](/images/digital-electronics/patterns/hw-6-5-14.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

同步反馈置数，模 11。

</div>

<div class="sol-steps">

**分步推导**

根据题图求状态转换图和计数模数。图中 $\overline{CR}$ 固定高，$CEP,CET$ 接高，$D_0,D_1,D_2,D_3$ 接零。$Q_3,Q_1$ 经与非门送到 $\overline{PE}$。



当 $Q_3Q_1=1$ 时，下一个上升沿置入 0，其余状态按二进制加一。从 0 起第一个置数触发状态为 `1010`（十进制 10）。状态图为 `0 → 1 → ⋯ → 10 → 0`，另有 `11 → 0、12 → 13 → 14 → 0、15 → 0`。稳定循环覆盖 0 到 10，故为模 11。

![题 6.5.14 的十六种状态及其转换](/images/digital-electronics/ch06/state-6-5-14.png)



</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(14)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q14)

![2.5 学分 · 一(14)原题](/images/digital-electronics/exams/e25-q14.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

反馈置数，模 5；0100、0101。

</div>

<div class="sol-steps">

**分步推导**

74LVC161（$\overline{CR}=1$，$CET=CEP=1$，$\overline{PE}=\overline{Q_3}$，$D_3D_2D_1D_0=010Q_0$）：`(1) 反馈置数法`（或同步置数法）。主循环为 `0100 → 0101 → 0110 → 0111 → 1000 → 0100`（模 5，且 `1000` 时 $Q_0=0$ 同步置入 `0100`），故初态 `0100` 经 5 个 CP 后为 `(2) 0100`，初态 `0101` 经 5 个 CP 后为 `(3) 0101`

</div>

</div>
</div>

### 17 双向移位寄存器（74HC194）及环形/扭环计数器 {#t17-shift-194}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

功能选择、题面位序、串行输入及初态。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 确认移位模式。
2. 写逐位次态。
3. 逐拍列状态直到重复。
4. 数有效周期。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 六** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e30-p6)

![3 学分 · 六原题](/images/digital-electronics/exams/e30-p6.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

四进制环形计数器，主环 0011 → 0110 → 1100 → 1001 → 0011。

</div>

<div class="sol-steps">

**分步推导**

- $\overline{CR}=1$，$S_1S_0=01$（右移模式：$Q_0^+Q_1^+Q_2^+Q_3^+ = D_{SR}Q_0Q_1Q_2$），$D_{SR}=Q_3$。
- 特别强调题面要求按 **$Q_3Q_2Q_1Q_0$** 书写（与功能表 $Q_0Q_1Q_2Q_3$ 顺序相反！）：$Q_3^+=Q_2, Q_2^+=Q_1, Q_1^+=Q_0, Q_0^+=Q_3$。
- 由初态 `0011` 起状态转换表：`0011 → 0110 → 1100 → 1001 → 0011`。结论：**四进制（模 4）环形计数器**。

| 现态 | 次态 |
| --- | --- |
| 0011 | 0110 |
| 0110 | 1100 |
| 1100 | 1001 |
| 1001 | 0011 |

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 一(7)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-q07)

![3 学分 · 一(7)原题](/images/digital-electronics/exams/e30-q07.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$N$；$2N$

</div>

<div class="sol-steps">

**分步推导**

$N$；$2N$

普通环形计数器每移一位恢复原初态需 $N$ 拍；扭环计数器反馈反相，需两轮共 $2N$ 拍。

</div>

</div>
</div>

## 模块四 · 存储器、脉冲电路与数模转换（第 7–9 章） {#module-18}

<span id="pattern-11-memory"></span>

### 18 半导体存储器容量、字位扩展与译码寻址 {#t18-memory-address}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

字数与位宽、片选低有效、高位地址是否反相。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 算地址及数据线、字位扩展倍数。
2. 固定片外地址，片内从全零到全一。
3. 核对地址跨度。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 7.1.1 由存储组织求存储单元数、最少地址线和数据线数** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)

![作业 7.1.1 由存储组织求存储单元数、最少地址线和数据线数原题](/images/digital-electronics/patterns/hw-7-1-1.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

地址线分别 16、18、20、17 根；数据线 1、4、1、8 根。

</div>

<div class="sol-steps">

**分步推导**

设组织为 $2^m\times k$，存储位数为 $2^m k$，需 $m$ 根地址线、$k$ 根数据线。逐项计算：

| 组织 | 字数 | 一位存储单元总数 | 地址线 | 数据线 |
| --- | ---: | ---: | ---: | ---: |
| 64K×1 | 65536 | 65536 | 16 | 1 |
| 256K×4 | 262144 | 1048576 | 18 | 4 |
| 1M×1 | 1048576 | 1048576 | 20 | 1 |
| 128K×8 | 131072 | 1048576 | 17 | 8 |

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 7.2.4 16K×1 芯片组成 32K×8 系统** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)

![作业 7.2.4 16K×1 芯片组成 32K×8 系统原题](/images/digital-electronics/patterns/hw-7-2-4.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

15 根地址线、8 根数据线，共 16 片。

</div>

<div class="sol-steps">

**分步推导**

系统字数 $32\text{K}=2^{15}$，故 15 根地址线；字长 8，故 8 根数据线。每组 8 片，即 16K×8。两组由 $A_{14}$ 选通，片内 $A_{13}\ldots A_0$ 及读写控制共接。芯片总计 $2\times8=16$ 片。容量复核 $16\times16\text{K}=256\text{K}$ bit。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 7.2.5 用 8K×8 SRAM 设计 16K×16 系统** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)

![作业 7.2.5 用 8K×8 SRAM 设计 16K×16 系统原题](/images/digital-electronics/patterns/hw-7-2-5.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

4 片 SRAM，两组地址 0000H–1FFFH、2000H–3FFFH。

</div>

<div class="sol-steps">

**分步推导**

题设芯片具有低有效片选、输出使能、读写控制。每组两片拼成 8K×16，需两组共四片；$A_0\ldots A_{12}$ 以及 $\overline{OE}$、$\overline{WE}$ 全部共接。用 $A_{13}$ 与反相后的 $A_{13}$ 作为两组片选。

| 芯片 | 片选电平 | 数据接线 |
| --- | --- | --- |
| U0 | $A_{13}$ | $D_0\ldots D_7$ |
| U1 | $A_{13}$ | $D_8\ldots D_{15}$ |
| U2 | $\overline{A_{13}}$ | $D_0\ldots D_7$ |
| U3 | $\overline{A_{13}}$ | $D_8\ldots D_{15}$ |

逻辑连接示意（各片低位地址和读写控制均共接）：

```text
A13 ────────┬─ CE(U0) ─ D[7:0]
            └─ CE(U1) ─ D[15:8]
A13 ─ NOT ──┬─ CE(U2) ─ D[7:0]
            └─ CE(U3) ─ D[15:8]
A[12:0], OE, WE ── U0 U1 U2 U3
```

组 0 在 $0000H$ 至 $1FFFH$，组 1 在 $2000H$ 至 $3FFFH$。两组不会同时驱动相同的总线位，且任一地址均可读写 16 位数据。

![自绘解析图](/images/digital-electronics/patterns/sol-7-2-5-sram.png)

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(13)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q13)

![2.5 学分 · 一(13)原题](/images/digital-electronics/exams/e25-q13.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

200H–2FFH；A400H–A7FFH。

</div>

<div class="sol-steps">

**分步推导**

图(a) SRAM2112-2（与 2112-1 共接 2 线-4 线译码器 $\overline Y_2$，$A_9A_8=10$，片内 $A_7\sim A_0$）：`(1) 200H` ~ `(2) 2FFH`；图(b) SRAM2114-1（74LS138 使能端 **$A_{15}$ 经反相器接 $\overline S_3$**，故 $A_{15}=1$，$A_{14}=0$，$A_{13}=1$；$\overline Y_1$ 对应 $A_{12}A_{11}A_{10}=001$；片内 $A_9\sim A_0$）：`1010 0100 0000 0000` ~ `1010 0111 1111 1111`，即 `(3) A400H` ~ `(4) A7FFH`

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 七** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e30-p7)

![3 学分 · 七原题](/images/digital-electronics/exams/e30-p7.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

3K×8 位（3072 B）；2400H–27FFH。

</div>

<div class="sol-steps">

**分步推导**

- `(1)` 每两片位扩展为 $1\text{K}\times 8$ 位，共三组（接 $\overline Y_1,\overline Y_4,\overline Y_6$）字扩展，总容量 $3\text{K}\times 8$ 位（$3072\text{ B}$）。
- `(2)` SRAM2114-1、2 接 $\overline Y_1$：74LS138 使能 $A_{15}=0, A_{14}=0, A_{13}=1$（注意此处 $A_{15}$ 无反相器！），地址输入 $A_{12}A_{11}A_{10}=001$，片内 $A_9\sim A_0$ 从全 0 到全 1：`0010 0100 0000 0000` ~ `0010 0111 1111 1111`，即 **`2400H ~ 27FFH`**。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**SRAM2112 与 SRAM6116 寻址范围** <span class="badge-slide">课件／教材例题</span>

</div>

<div class="pattern-ex-stem">

**原题** · 第 7 章存储器修订课件 PDF p.20

![SRAM2112 与 SRAM6116 寻址范围原题](/images/digital-electronics/patterns/slide-ch07-sram.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

2112：200H–2FFH；6116：4800H–4FFFH。

</div>

<div class="sol-steps">

**分步推导**

1. 图(a) 选低有效 $\overline Y_2$，高两位 $A_9A_8=10$，低八位从全 0 到全 1，故范围 200H–2FFH。
2. 图(b) $A_{15}=0,A_{14}=1$ 使能，选 $\overline Y_1$ 意味 $A_{13}A_{12}A_{11}=001$；低十一位遍历，地址首尾 4800H、4FFFH。

</div>

</div>
</div>

<span id="pattern-12-pulse-adc"></span>

### 19 555 定时器脉冲电路分析与参数计算 {#t19-555-timer}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

2、6、7 脚连接、充放电路径、5 脚参考电压。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. 辨认多谐/单稳态/施密特。
2. 按阈值写电容指数过程。
3. 求高低时间、频率、占空比或回差。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**作业 9.4.6 双 555 电子门铃（教材 p.401，作业汇编 PDF p.6）** <span class="badge-hw">作业题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)

![作业 9.4.6 双 555 电子门铃（教材 p.401，作业汇编 PDF p.6）原题](/images/digital-electronics/patterns/hw-9-4-6.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$R_1\approx910\,\text{k}\Omega$，$R_2\approx665\,\Omega$；改变 R1 或 C1 调整时长。

</div>

<div class="sol-steps">

**分步推导**

已知电源 5 V，$C_1=10\,\mu\text F$、$C_2=0.22\,\mu\text F$、$R_3=2.4\,\text{k}\Omega$。要求按键 S 后使扬声器以 1.2 kHz 响 10 s，并求 $R_1,R_2$ 与改变响铃时间的方法。

1. 左侧 555 为单稳态，S 按下令 2 脚变低，输出高电平；右侧 555 为多谐振荡器，其 4 脚由左侧输出控制，使能期间产生音频，经 $C_3$ 耦合到扬声器。定时结束时左侧输出低，使右侧复位停止振荡。
2. 按钮为短触发，理想单稳态时间 $10=R_1C_1\ln3$，所以

   $$
   R_1=\frac{10}{10\times10^{-6}\ln3}\approx910\,\text{k}\Omega.
   $$

3. 右侧标准振荡式 $1200=1/[(R_2+2R_3)C_2\ln2]$，于是

   $$
   \begin{aligned}
   R_2&=\frac{1}{1200\times0.22\times10^{-6}\ln2}\\
   &\quad -2\times2400\\
   &\approx665\,\Omega.
   \end{aligned}
   $$

   若用课件近似系数 1.43，则约 $617\,\Omega$；电阻取值应与所用计算精度一致。

4. 改变 $R_1$ 或 $C_1$ 即改变响铃持续时间，$R_2,R_3,C_2$ 控制音调。实际电解电容漏电、误差及 555 输入电流会影响 10 s 定时，以上为理想课程计算。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 五** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.2](./exam-papers#e25-p5)

![2.5 学分 · 五原题](/images/digital-electronics/exams/e25-p5.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

二极管导向可调占空比多谐振荡器；默认频率 1.075 kHz，外接 4 V 时约 888 Hz。

</div>

<div class="sol-steps">

**分步推导**

- `(1)` 占空比可调的多谐振荡器；两只二极管起导向（单向导通）作用，将电容充电支路（经 $R_1$）与放电支路（经 $R_2$）分离，从而独立调节高、低电平时间与占空比。
- `(2)` 5 脚悬空（经电容接地）默认阈值 $V_{CC}/3, 2V_{CC}/3$：$t_{PH}=R_1 C\ln 2 \approx 0.3355\,\text{ms}$，$t_{PL}=R_2 C\ln 2 \approx 0.5947\,\text{ms}$，$T=t_{PH}+t_{PL}\approx 0.9302\,\text{ms}$，$f=1/T\approx 1.075\,\text{kHz}$（亦注明课件近似常数 $0.7$ 得 $T\approx 0.9394\,\text{ms},\ f\approx 1.065\,\text{kHz}$ 供对照）。
- `(3)` 5 脚接 $V_R=4\,\text{V}$ 时阈值变为 $V_{TH}=4\,\text{V}, V_{TL}=2\,\text{V}$：$t_{PH}=R_1 C\ln\frac{5-2}{5-4}=R_1 C\ln 3 \approx 0.5317\,\text{ms}$，$t_{PL}=R_2 C\ln\frac{4}{2}=R_2 C\ln 2 \approx 0.5947\,\text{ms}$，$T\approx 1.1264\,\text{ms}$，$f\approx 888\,\text{Hz}$（$0.888\,\text{kHz}$）。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 八** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.3](./exam-papers#e30-p8)

![3 学分 · 八原题](/images/digital-electronics/exams/e30-p8.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

$R_B=2\,\text{k}\Omega$，$C\approx28.85\,\text{nF}$。

</div>

<div class="sol-steps">

**分步推导**

- 已知 $R_A=1\,\text{k}\Omega, f=10\,\text{kHz}, q=0.6$。
- $q = \frac{R_A+R_B}{R_A+2R_B}=0.6 \Rightarrow R_B = 2R_A = 2\,\text{k}\Omega$。
- $T = \frac{1}{f} = (R_A+2R_B)C\ln 2 \Rightarrow C = \frac{1}{10^4 \times 5\times 10^3 \times \ln 2} \approx 28.85\,\text{nF} \approx 0.0289\,\mu\text{F}$（同时注明按课件近似式 $0.7$ 得 $C\approx 28.57\,\text{nF}\approx 0.0286\,\mu\text{F}$）。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(9)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q09)

![2.5 学分 · 一(9)原题](/images/digital-electronics/exams/e25-q09.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

施密特触发器

</div>

<div class="sol-steps">

**分步推导**

`施密特触发器`。将 2、6 脚并接为输入，利用两个比较阈值构成回差，可将慢变波形整形为矩形波。

</div>

</div>
</div>

### 20 DAC 与 ADC 原理、电路构成与指标 {#t20-dac-adc}

<div class="pattern-focus-box">

**审题必看 · 重点关注题干信息**

参考极性、位序、满刻度定义、采样量化编码。

</div>

<div class="pattern-steps-box">

**标准解题步骤**

1. DAC 先求码值与位权再求输出及阶差。
2. ADC 按采样保持、量化、编码判断。
3. 注明量程与误差口径。

</div>

#### 典型例题

<div class="pattern-ex">
<div class="pattern-ex-head">

**2.5 学分 · 一(10)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e25-q10)

![2.5 学分 · 一(10)原题](/images/digital-electronics/exams/e25-q10.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

量化

</div>

<div class="sol-steps">

**分步推导**

`量化`。采样与保持给出离散时刻的模拟电压，量化把幅值归入有限等级，编码再将等级转为数字码。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**3 学分 · 一(9)** <span class="badge-exam">样卷真题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [样卷原页 PDF p.1](./exam-papers#e30-q09)

![3 学分 · 一(9)原题](/images/digital-electronics/exams/e30-q09.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

电阻解码网络

</div>

<div class="sol-steps">

**分步推导**

`电阻解码网络`（或权电阻网络 / 倒 T 型电阻网络）

各位开关控制对应权重，电阻网络将各位数字量转换为加权电流或电压，再由求和电路输出模拟量。

</div>

</div>
</div>

<div class="pattern-ex">
<div class="pattern-ex-head">

**教材 10.1.2 四位倒 T 形 DAC** <span class="badge-slide">课件／教材例题</span>

</div>

<div class="pattern-ex-stem">

**原题** · [康华光第 7 版印刷页 438，PDF p.455](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view#page=455)，[图 10.1.2，印刷页 404，PDF p.423](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view#page=423)

![教材 10.1.2 四位倒 T 形 DAC原题](/images/digital-electronics/patterns/tb-10-1-2.png)

</div>

<div class="pattern-ex-sol">

**标准解答**

<div class="sol-conclusion">

**结论速览**

四组输出为 −0.3125、−1.875、−3.125、−4.6875 V；反求代码 0100；$V_{LSB}=0.3125$ V。

</div>

<div class="sol-steps">

**分步推导**

已知图 10.1.2 的四位倒 T 形 R-2R DAC，$V_{REF}=5\text{ V}$、$R_f=R=10\,\text{k}\Omega$。求四组代码的输出电压、给定输出 $-1.25\text{ V}$ 时的输入代码，以及 $V_{LSB}$、$V_{FSR}$ 和分辨率。

1. 代入 $v_o=-5N/16\text{ V}$，逐一换算输入码：

   | 输入码 | 十进制 N | 输出电压（V） |
   | --- | ---: | ---: |
   | 0001 | 1 | -0.3125 |
   | 0110 | 6 | -1.875 |
   | 1010 | 10 | -3.125 |
   | 1111 | 15 | -4.6875 |

2. 由 $-1.25=-5N/16$ 反求 $N=4$，输入码 0100。
3. 最低有效位阶差幅值 $V_{LSB}=5/16=0.3125\text{ V}$。从零码至最大码的满刻度输出跨度 $V_{FSR}=15V_{LSB}=4.6875\text{ V}$，归一化分辨率 $V_{LSB}/V_{FSR}=1/15\approx6.67\%$。以理想参考电压跨度为分母时阶差占 $1/16$，需区分分母口径。

</div>

</div>
</div>
