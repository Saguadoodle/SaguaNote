# 第 4 章 组合逻辑电路

组合逻辑电路的稳态输出由当前输入决定，可用一组布尔函数表示。分析从既有连线推到功能，设计从所需功能推到连线。

## 分析、设计与竞争冒险

| 任务 | 步骤 | 校验 |
| --- | --- | --- |
| 分析 | 标注中间节点 → 按门写表达式 → 化简 → 列真值表 | 对每一个有效输入组合核对输出 |
| 设计 | 定义有效电平与输入输出 → 列真值表 → 化简 → 选器件与连线 | 核对器件的输出极性、扇出及传播延迟 |

竞争指同一输入变化沿不同路径到达汇合点的时间不同。若因此出现与目标真值表不同的短脉冲，就发生冒险。以单输入跳变为例，$A+\overline A$ 逻辑值恒为 $1$，若两支路都短暂为 $0$，产生负毛刺（静态 1 冒险）。$A\overline A$ 恒为 $0$，若两支路都短暂为 $1$，产生正毛刺（静态 0 冒险）。

例如 $F=AC+B\overline C$，当 $A=B=1$、$C$ 翻转时，旧积项可能先关断，新积项后导通。把共识项 $AB$ 加入得 $F_{\mathrm{safe}}=AC+B\overline C+AB$，此时 $AB$ 保持为 $1$。对应到卡诺图，相关相邻的 $1$ 应至少被同一组覆盖。对指定采样系统，还可在信号稳定之后选通。RC 滤波可衰减窄脉冲，选用时须核对延迟和电平。

[第 4 章课件 p.3–31](https://drive.google.com/file/d/179j47nyCgqOfi-kWg9OLD_nDnQpOMzRs/view) · [《电子技术基础（数字部分）》第 7 版 §4.1–4.3](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 编码器、译码器与数据分配

编码器将一组选通输入转换为编号。以高有效 4 线-2 线编码器为例，在输入独热（恰有一路为 1）时，$Y_1=I_2+I_3$，$Y_0=I_1+I_3$。若允许多路同时有效，就先做优先屏蔽。例如最高优先的是 $I_3$，则把 $I_2$ 的有效条件写成 $\overline{I_3}I_2$。级联优先编码器应区分使能、有效输入指示与级联输出，低有效输入和输出按器件表判读。

译码器将输入编号转换成选中的一路输出。74LS138 与 74HC138 均为 3 线-8 线、输出低有效。若按课件命名，需 $E_3=1$、$\overline{E_2}=\overline{E_1}=0$ 才使能，地址 $A_2A_1A_0=i$ 时仅 $\overline Y_i=0$。禁用时所有输出为高。取若干选中线经与非门，即可实现对应最小项的或。若将数据送到其中一个使能端，地址便可指定数据分配到哪一路，输出的正负极性由所选使能和输出结构共同决定。

<figure>

![三线到八线译码器的三路使能、地址与低有效输出](/images/digital-electronics/ch04/decoder-138.png)

<figcaption>图 4-1　74HC138 逻辑符号，与 74LS138 的功能对应。来源 第 4 章课件 PDF p.50。</figcaption>
</figure>

[第 4 章课件 p.32–69](https://drive.google.com/file/d/179j47nyCgqOfi-kWg9OLD_nDnQpOMzRs/view) · [《电子技术基础（数字部分）》第 7 版 §4.4.1–4.4.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 数据选择器、比较器与加法器

数据选择器由地址确定一路数据送到输出。使能有效时，4 选 1 的输出是：

$$
Y=\overline S_1\,\overline S_0D_0+\overline S_1S_0D_1
 +S_1\overline S_0D_2+S_1S_0D_3
$$

<figure>

![4 选 1 数据选择器的逻辑符号及选择表](/images/digital-electronics/ch04/mux-four.png)

<figcaption>图 4-2　4 选 1 数据选择器。来源 第 4 章课件 PDF p.73。</figcaption>
</figure>

8 选 1 同理，只需把地址最小项扩为三变量，写成 $Y=\sum_{i=0}^7m_i(S_2,S_1,S_0)D_i$。当地址线数少于变量数时，固定每个地址值，把剩余变量造成的输出规律填入 $D_i$。例如用 $A,B$ 选通得到 $F=\sum m(1,3,4,7)$，逐行看 $C=0,1$，得到 $D_0=C,D_1=C,D_2=\overline C,D_3=C$。若地址与 $C$ 按 `000→001→011→010→110→111` 变化，输出依次为 `0→1→1→0→0→1`。画波形时在所有输入的跳变处分段，并考虑使能状态。

一位比较器输出为 $G=A\overline B$、$E=\overline{A\oplus B}$、$L=\overline A B$。多位情况下，只有高位相等才继续看低位。以两位为例，$G=G_1+E_1G_0$、$L=L_1+E_1L_0$、$E=E_1E_0$。

半加器给出和 $P=A\oplus B$ 和进位 $G=AB$。全加器的第二级半加器把 $P$ 与输入进位 $C_i$ 相加，因此：

$$
S=A\oplus B\oplus C_i,\qquad
C_{i+1}=AB+(A\oplus B)C_i=AB+AC_i+BC_i
$$

最后一式表示三个输入至少两个为 $1$。多位串行进位将本级 $C_{i+1}$ 接下一级 $C_i$，其延迟逐级累加。把 $C_{i+1}=G_i+P_iC_i$ 逐层展开可产生超前进位，例如 $C_2=G_1+P_1G_0+P_1P_0C_0$。用加法器做补码减法时，$A-B=A+\overline B+1$，运算按字长取模。

[第 4 章课件 p.70–98](https://drive.google.com/file/d/179j47nyCgqOfi-kWg9OLD_nDnQpOMzRs/view) · [《电子技术基础（数字部分）》第 7 版 §4.4.3–4.4.5](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 组合逻辑电路练习

### 两个门电路的输出

求原题 (a) 的 $Y_1,Y_2$ 和 (b) 的 $F$ 的最简与或式。

<figure>

![两套含与非、或非及异或门的组合电路](/images/digital-electronics/ch04/drill-p4.png)

<figcaption>图 4-3　组合电路分析题。来源 《组合逻辑电路练习》PDF p.4。</figcaption>
</figure>

- (a) 令 $U=\overline{AB}$，得 $Y_1=\overline{AU+BU}=\overline{A+B}+AB=\overline A\,\overline B+AB$，$Y_2=\overline U=AB$。输出分别是同或及与。
- (b) 两个异或输入为 $\overline{A+AB}=\overline A$ 与 $AB+C$。$A=0$ 时输出为 $\overline C$，$A=1$ 时输出为 $B+C$。按 $A$ 展开得 $F=\overline A\,\overline C+AB+AC$。

[《组合逻辑电路练习》PDF p.4](https://drive.google.com/file/d/1SjCpZq1geH3Q9_iFQcGSUiz7cUpx85H6/view)

### 用 74LS151 检测无效的 8421 BCD 码

四位输入 $ABCD$ 在 0 至 9 时输出 $0$，在 10 至 15 时输出 $1$。取 $S_2S_1S_0=ABC$，剩余位 $D$ 是最低位。每个地址覆盖相邻的两个数，地址 0 至 4 对应 0 至 9，地址 5 至 7 对应 10 至 15。故 $D_0$ 至 $D_4$ 接低，$D_5$ 至 $D_7$ 接高，低有效使能端接低，从同相端取 $F$。

<figure>

![练习给出的 74LS151 地址、使能与数据端符号](/images/digital-electronics/ch04/drill-p7.png)

<figcaption>图 4-4　74LS151 数据选择器。来源 《组合逻辑电路练习》PDF p.7。</figcaption>
</figure>

[《组合逻辑电路练习》PDF p.7](https://drive.google.com/file/d/1SjCpZq1geH3Q9_iFQcGSUiz7cUpx85H6/view)

## 本章作业与解析

题号、条件和电路来自[《数字电子技术_作业题汇编》PDF p.3](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view)。

### 4.1.1 从输入与输出波形识别组合功能

已知四位输入高位到低位为 $ABCD$，四位输出高位到低位为 $WXYZ$。按原题的波形分析电路功能。

<figure>

![题图的四条输入波形和四条输出波形](/images/digital-electronics/ch04/hw-4-1-1.png)

<figcaption>图 4-5　题 4.1.1 波形。来源 《数字电子技术_作业题汇编》PDF p.3。</figcaption>
</figure>

逐段读入。每四段 $AB$ 固定，$CD$ 依次为 0、1、2、3。将 $WXYZ$ 按二进制转为十进制得到下表。

| $AB$ 的值 | $CD=0$ | $CD=1$ | $CD=2$ | $CD=3$ |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 2 | 3 |
| 2 | 0 | 2 | 4 | 6 |
| 3 | 0 | 3 | 6 | 9 |

表中每个输出等于行标与列标的乘积，故为两个二位无符号二进制数的乘法器。

### 4.1.5 判定两输出门电路的功能

分析题图的输出 $X,Y$。令 $P=B\oplus C$，沿连线得 $X=A\oplus P$、$U=\overline{\overline A P}$、$V=\overline{BC}$，最后 $Y=\overline{UV}=\overline A(B\oplus C)+BC=\overline AB+\overline AC+BC$。将 $A$ 视为被减数，$B$ 为减数、$C$ 为低位借位，则 $X$ 为差值位、$Y$ 为借位输出，电路是全减器。

<figure>

![由两级异或及与非门构成的两输出电路](/images/digital-electronics/ch04/hw-4-1-5.png)

<figcaption>图 4-6　题 4.1.5 电路。来源 《数字电子技术_作业题汇编》PDF p.3。</figcaption>
</figure>

### 4.2.1 四位素数检测

将 $ABCD$ 解释为 0 至 15 的无符号二进制数。为素数时 $F=1$，其余时 $F=0$。求最小项表达式和最简与或式。

1. 检查 0 至 15，素数为 2、3、5、7、11、13，因此 $F=\sum m(2,3,5,7,11,13)$。
2. 卡诺图圈 $(2,3),(3,11),(5,13),(3,7)$。$2,11,13$ 分别只能与 $3,3,5$ 配对，余下的 $7$ 还需一组。
3. 得 $F=\overline A\,\overline BC+\overline BCD+B\overline CD+\overline A CD$。最后一项也可用 $(5,7)$ 给出的 $\overline A BD$。

### 4.2.10 雷达站发电机启停

三台雷达开关分别为 $A,B,C$，前两台各用 1 单位功率，$C$ 用 2 单位。发电机 $X,Y$ 的额定容量分别是 1、3 单位。求满足供电需求且节约电能的启停逻辑，门型不限。以投入的额定容量最小作为调度判据，需求 $P=A+B+2C$ 此处为普通算术和。

| 需求 $P$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| 启用 | 无 | $X$ | $Y$ | $Y$ | $X,Y$ |

$X$ 在 $P=1$ 或 4 时启动，对应编号 $2,4,7$。$Y$ 在 $P\ge2$ 时启动，对应 $C=1$ 或 $A=B=1$。取 $X=(A\oplus B)\overline C+ABC$、$Y=C+AB$，用异或、与、或和反相器按式连接。

### 4.4.8 用 74HC138 实现函数

实现 $F=\overline A\,\overline B\,\overline C+A\overline B\,\overline C+AB\overline C+ABC$。先识别编号 $0,4,6,7$，再将 $ABC$ 接 $A_2A_1A_0$，固定两低有效使能为低、高有效使能为高。将低有效输出 $\overline Y_0,\overline Y_4,\overline Y_6,\overline Y_7$ 接至一只四输入与非门，得到这些编号上为 $1$ 的 $F$。

### 4.4.20 用 4 选 1 实现两个函数

1. $L(A,B)=\overline A\,\overline B+AB$。取 $S_1S_0=AB$，同相输出的数据端 $D_0,D_1,D_2,D_3$ 分别接 $1,0,0,1$。
2. $L(A,B,C)=\sum m(1,2,6,7)$。仍选 $AB$ 作地址，依次比较 $C=0,1$ 时的两个输出，得到 $(0,1),(1,0),(0,0),(1,1)$。故四个数据端接 $C,\overline C,0,1$。
3. 两个实现均须使能器件。若器件另有反相输出，按同相端取值。

### 4.4.35 设计半减器和全减器

仿半加器和全加器设计二进制半减器、全减器，门型任选。用 $A$ 减 $B$，差位 $D$ 由奇偶关系决定，借位仅在 $A=0,B=1$ 时发生，故半减器为 $D=A\oplus B$、$B_o=\overline AB$。

全减器再减去低位借位 $B_i$。第一级半减器的差为 $P=A\oplus B$，第二级从 $P$ 减 $B_i$，故 $D=P\oplus B_i$。两级借位相或给出 $B_o=\overline AB+\overline P B_i=\overline AB+\overline AB_i+BB_i$。核对 $A=0,B=B_i=1$ 时运算为 $-2$，差位为 0、借位为 1。
