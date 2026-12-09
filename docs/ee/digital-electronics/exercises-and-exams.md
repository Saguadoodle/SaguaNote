# 数字电子技术 · 样卷解析与实验接线

## 代数法化简

两份样卷第二题第 (1) 小题均要求用代数法化简：

$$
L=\overline{\overline A+C}
  +D\overline{(\overline A+C)(A+\overline B)(B+\overline C)}
$$

由德摩根定律，第二项内的长反号可展开为 $A\overline C+\overline AB+\overline BC$。代回后，首项 $A\overline C$ 吸收了 $DA\overline C$，得到 $L=A\overline C+\overline ABD+\overline BCD$。

[2.5 学分样卷 PDF p.2，二(1)](https://drive.google.com/file/d/1MxDEuctd6aNg9xHUL2rmQsOGsYAoAk2E/view) · [3 学分样卷 PDF p.1，二(1)](https://drive.google.com/file/d/1HeZQ51veV8xolgcVkhXxEnkcHutlXW1O/view)

## 含约束项的卡诺图化简

3 学分样卷二(2)给出 $F=\sum m(3,4,5,6)$，约束 $AB+AC=0$。按 $ABC$ 编号，使约束左边取 1 的编号是 $5,6,7$，均标为无关项。有效域内要求 $F=1$ 的编号为 $3,4$。

| $A\backslash BC$ | 00 | 01 | 11 | 10 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | × | × | × |

圈 $A=1$ 的一整行得 $A$，圈 $BC=11$ 的一整列得 $BC$。故在约束允许的输入上，$F=A+BC$。

[3 学分样卷 PDF p.1，二(2)](https://drive.google.com/file/d/1HeZQ51veV8xolgcVkhXxEnkcHutlXW1O/view)

## 4 选 1 数据选择器的输出

2.5 学分样卷第三题和 3 学分样卷第四题给出等效接线与波形，要求求 $F$ 和画输出波形。

<figure>

![2.5 学分样卷的数据选择器、功能表和三个输入波形](/images/digital-electronics/exams/mux-25.png)

<figcaption>图 卷-1　4 选 1 数据选择器题图。来源 2.5 学分样卷 PDF p.2，第三题。</figcaption>
</figure>

<figure>

![3 学分样卷的相同选择器接线、功能表和输入波形](/images/digital-electronics/exams/mux-30.png)

<figcaption>图 卷-2　4 选 1 数据选择器题图。来源 3 学分样卷 PDF p.2，第四题。</figcaption>
</figure>

1. $\overline E=0$，选择器使能。$S_1=A,S_0=B$，数据端为 $D_0=D_1=C,D_2=D_3=\overline C$。
2. 按选择方程合并含 $B,\overline B$ 的分支，得到 $F=\overline AC+A\overline C=A\oplus C$。
3. 按输入波形的跳变分段，理想输出的九段电平依次为 `1,0,1,0,0,1,0,1,1`。$B$ 的变化不会由稳态逻辑函数传到输出。

![按输入变化分段求出的异或输出 F](/images/digital-electronics/exams/mux-solution.png)

[2.5 学分样卷 PDF p.2，第三题](https://drive.google.com/file/d/1MxDEuctd6aNg9xHUL2rmQsOGsYAoAk2E/view) · [3 学分样卷 PDF p.2，第四题](https://drive.google.com/file/d/1HeZQ51veV8xolgcVkhXxEnkcHutlXW1O/view)

## SRAM2114 与 74LS138 寻址

3 学分样卷第七题用六片 $1\mathrm K\times4$ 的 SRAM2114 和一只 74LS138 组成存储系统，求总容量及第 1、2 片的地址区间。

<figure>

![六片存储器按两片一组并由 Y1、Y4、Y6 片选](/images/digital-electronics/exams/sram-30.png)

<figcaption>图 卷-3　SRAM2114 和译码器的片选接线。来源 3 学分样卷 PDF p.2，第七题。</figcaption>
</figure>

1. 两片一组分别承担高、低四位。每组 $1\mathrm K\times8$ 位，三组分别接 $\overline Y_1,\overline Y_4,\overline Y_6$，总容量为 $3\mathrm K\times8$ 位，即 3072 字节。
2. 第 1、2 片的片选由 $\overline Y_1$ 决定。根据使能接法，需 $A_{15}A_{14}A_{13}=001$，地址端需 $A_{12}A_{11}A_{10}=001$。高六位固定为 `001001`，低十位从全零至全一。
3. 起止地址分别为 `0010 0100 0000 0000` 和 `0010 0111 1111 1111`，即 `2400H–27FFH`，覆盖 1024 个字节地址。

[3 学分样卷 PDF p.2，第七题](https://drive.google.com/file/d/1HeZQ51veV8xolgcVkhXxEnkcHutlXW1O/view)

## 555 多谐振荡器

### 标准电路的电阻与电容设计

3 学分样卷第八题已知 $R_A=1\,\mathrm{k}\Omega$，指定频率 $f=10\,\mathrm{kHz}$、占空比 $q=0.6$，求 $R_B,C$。

<figure>

![利用 RA、RB 对电容充放电的 555 振荡电路](/images/digital-electronics/exams/timer-30.png)

<figcaption>图 卷-4　标准 555 多谐振荡器。来源 3 学分样卷 PDF p.3，第八题。</figcaption>
</figure>

1. 标准阈值为 $V_{CC}/3,2V_{CC}/3$。充电经 $R_A+R_B$，放电经 $R_B$，故高电平比例 $q=(R_A+R_B)/(R_A+2R_B)$。
2. 代入 $0.6$ 得 $0.4R_A=0.2R_B$，所以 $R_B=2\,\mathrm{k}\Omega$。
3. 周期 $T=(R_A+2R_B)C\ln 2=1/f$，代入得 $C\approx28.9\,\mathrm{nF}$。

[3 学分样卷 PDF p.3，第八题](https://drive.google.com/file/d/1HeZQ51veV8xolgcVkhXxEnkcHutlXW1O/view)

### 带二极管的振荡电路及外接参考电压

2.5 学分样卷第五题给出 $V_{CC}=5\,\mathrm V$、$R_1=22\,\mathrm{k}\Omega$、$R_2=39\,\mathrm{k}\Omega$、$C=0.022\,\mathrm{\mu F}$。判断电路类型、二极管作用，并计算默认参考和 5 脚外接 $V_R=4\,\mathrm V$ 两种频率。

<figure>

![带两只导向二极管、R1 和 R2 的 555 多谐振荡器](/images/digital-electronics/exams/timer-25.png)

<figcaption>图 卷-5　二极管分隔充放电通路。来源 2.5 学分样卷 PDF p.2，第五题。</figcaption>
</figure>

两支导向二极管将充电（经 $R_1$）与放电（经 $R_2$）分开，用两只电阻调节多谐振荡器的高、低电平时间。以下按理想二极管和理想放电开关计算。

| 5 脚条件 | 阈值 | 高、低电平时间 | 频率 |
| --- | --- | --- | --- |
| 默认 | $V_{CC}/3,\ 2V_{CC}/3$ | $t_H=R_1C\ln 2\approx0.3355\,\mathrm{ms}$，$t_L=R_2C\ln 2\approx0.5947\,\mathrm{ms}$ | $1/(t_H+t_L)\approx1.075\,\mathrm{kHz}$ |
| 外接 $4\,\mathrm V$ | $2\,\mathrm V,\ 4\,\mathrm V$ | $t_H=R_1C\ln(3/1)\approx0.5317\,\mathrm{ms}$，$t_L=R_2C\ln(4/2)\approx0.5947\,\mathrm{ms}$ | $1/(t_H+t_L)\approx888\,\mathrm{Hz}$ |

充电对数内的比值为 $(V_{CC}-V_{\mathrm{low}})/(V_{CC}-V_{\mathrm{high}})$，放电比值为 $V_{\mathrm{high}}/V_{\mathrm{low}}$。外部参考同比改变了两个阈值，放电比值保持为 2。

[2.5 学分样卷 PDF p.2，第五题](https://drive.google.com/file/d/1MxDEuctd6aNg9xHUL2rmQsOGsYAoAk2E/view)

## 实验接线记录

74LS20 是双四输入与非门。对于 DIP-14 封装，从顶面看，将缺口置于上方，引脚 1 位于左上方，逆时针编号。

| 功能 | 引脚 |
| --- | --- |
| 第一门输入、输出 | 1、2、4、5 输入，6 输出 |
| 第二门输入、输出 | 9、10、12、13 输入，8 输出 |
| 供电 | 14 接 $+5\,\mathrm V$，7 接地 |
| 空脚 | 3、11 |

使用部分输入时，多余的与非门输入保持高电平，或并到可承担额外负载的已用输入。接线后检查门输出是否仅在所用输入全高时翻为低电平。
