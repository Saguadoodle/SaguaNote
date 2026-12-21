# 第 8 章 555 定时器与脉冲电路

> 本站第 8 章对应教材与课件第 9 章《脉冲波形的变换与产生》。依据 [脉冲与 555 课件 PDF p.1–55](https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view)、[康华光第 7 版 §9.1–9.4](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)、[作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)。下文课件页码采用 PDF 页序。

## 脉冲电路的共同计算基础

一阶 RC 电路在恒定激励下，电容电压从 $v_0$ 向终值 $v_\infty$ 变化。由 $C\,\mathrm dv/\mathrm dt=(v_\infty-v)/R$ 分离变量并积分，得到

$$
\begin{aligned}
v(t)&=v_\infty+(v_0-v_\infty)e^{-t/(RC)},\\
t&=RC\ln\frac{v_\infty-v_0}{v_\infty-v(t)}.
\end{aligned}
$$

确定每一段的初值、终值、翻转阈值以及等效充放电电阻即可计算脉冲宽度与周期。

| 电路 | 稳定状态 | 外部触发 | 典型用途 |
| --- | --- | --- | --- |
| 单稳态触发器 | 1 个稳态与 1 个暂稳态 | 需要 | 定时、延时、定宽 |
| 施密特触发器 | 阈值间保持原态 | 电平越过阈值 | 整形、抗干扰 |
| 多谐振荡器 | 无稳态，两个暂稳态交替 | 自激 | 时钟、矩形脉冲 |

## 单稳态触发器

<figure>

![CMOS 或非门与与非门微分型单稳态](/images/digital-electronics/ch08/cmos-mono.png)

<figcaption>图 8-1　CMOS 或非门与与非门微分型单稳态。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=7">脉冲与 555 课件 PDF p.7</a>。</figcaption>
</figure>

### CMOS 微分型

以或非门构成的正脉冲触发单稳态为例，稳态时 $v_o=0$、$v_{o1}=V_{DD}$，定时电容电压为零。输入上升沿经 $C_dR_d$ 微分产生正尖脉冲，使第一门翻转，第二门输入下降并由正反馈令 $v_o$ 保持高电平。输入尖脉冲消失后，定时电容经 $R$ 充电，第二门输入恢复至阈值 $V_{TH}$ 时正反馈反向翻转，电路自动回到稳态。

<figure>

![微分型单稳态各节点波形](/images/digital-electronics/ch08/mono-wave.png)

<figcaption>图 8-2　微分型单稳态各节点波形。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=11">脉冲与 555 课件 PDF p.11</a>。</figcaption>
</figure>

在理想 CMOS 阈值 $V_{TH}\approx V_{DD}/2$ 时，取 $v_C(0)=0$、$v_C(\infty)=V_{DD}$、$v_C(t_W)=V_{TH}$：

$$
t_W=RC\ln\frac{V_{DD}}{V_{DD}-V_{TH}}
\approx RC\ln2\approx0.7RC.
$$

课件取恢复时间 $t_{re}\approx3RC$，无重复触发情况下 $f_{\max}<1/(t_W+t_{re})$。暂稳态结束瞬间节点可能超过电源电压，可用钳位二极管保护输入并加速电容放电。TTL 门输入存在电流限制，课件 p.12 的特定 TTL 与非门电路要求 $R<0.7\,\text{k}\Omega$。

积分型单稳态可将门输出经 RC 低通反馈，电容电压逐渐逼近阈值时结束暂稳态。其时间仍由初值、终值与阈值决定。例如电容从 0 经 $R$ 充向 $V_{DD}$，达到 $V_{DD}/2$ 时翻转，理想暂稳态也是 $RC\ln2$。具体触发极性取决于反馈和门型。

<figure>

![可重复与不可重复触发波形](/images/digital-electronics/ch08/retrigger.png)

<figcaption>图 8-3　可重复与不可重复触发波形。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=13">脉冲与 555 课件 PDF p.13</a>。</figcaption>
</figure>

不可重复触发器在暂稳态内忽略新有效触发；可重复触发器在新触发时重新定时，输出高电平可以连续延长。74121 为不可重复触发集成单稳态，外接电阻、电容（也可用内部电阻），典型脉宽 $0.7RC$。当 $B$ 为高且 $A_1,A_2$ 中另一路为高时，可由 A 端下降沿触发；当任一 A 端为低时，可由 B 上升沿触发。将输出作为与门的使能形成定时门控，级联第二个单稳态由第一级输出结束沿触发，可产生相对输入延迟 $t_{W1}$ 的脉冲。

[课件 p.4–18](https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=4)。

## 施密特触发器

<figure>

![同相及反相施密特传输特性](/images/digital-electronics/ch08/schmitt-transfer.png)

<figcaption>图 8-4　同相及反相施密特传输特性。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=20">脉冲与 555 课件 PDF p.20</a>。</figcaption>
</figure>

<span class="hl-term">正向阈值</span> $V_{T+}$ 是输入上升时的翻转电压，负向阈值 $V_{T-}$ 是输入下降时的翻转电压。两者之差为回差：

$$
\Delta V_T=V_{T+}-V_{T-}>0.
$$

阈值间输出由此前状态决定。同相器上升过 $V_{T+}$ 输出高，下降过 $V_{T-}$ 输出低；反相器的输出极性相反。

<figure>

![两级反相器施密特电路和波形](/images/digital-electronics/ch08/schmitt-gates.png)

<figcaption>图 8-5　两级反相器施密特电路和波形。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=24">脉冲与 555 课件 PDF p.24</a>。</figcaption>
</figure>

两级反相器组成同相施密特电路，忽略门输入电流，$R_1$ 从输入连到第一门，$R_2$ 从最终输出反馈：

$$
v_{I1}=\frac{R_2v_i+R_1v_o}{R_1+R_2}.
$$

令 $v_{I1}=V_{TH}\approx V_{DD}/2$。上升时原输出为 0，下降时原输出为 $V_{DD}$，分别代入得

$$
\begin{aligned}
V_{T+}&=(1+R_1/R_2)V_{TH},\\
V_{T-}&=(1-R_1/R_2)V_{TH},\\
\Delta V_T&\approx(R_1/R_2)V_{DD}.
\end{aligned}
$$

取 $R_1<R_2$ 保证阈值位于电源范围。常用集成器件如 74HCS14、74HC132、40106B，具体阈值应查功能参数。

<figure>

![施密特波形整形与抗干扰](/images/digital-electronics/ch08/schmitt-noise.png)

<figcaption>图 8-6　施密特波形整形与抗干扰。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=27">脉冲与 555 课件 PDF p.27</a>。</figcaption>
</figure>

对缓变波形，正反馈使输出边沿迅速翻转。只要干扰未使输入再越过相反阈值，输出便保持。幅度鉴别利用阈值筛选足够大的脉冲；周期输入整形时输出周期通常跟随输入周期，占空比由交越时刻决定。

[课件 p.19–28](https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=19)。

## 多谐振荡器

开关器件、RC 延时反馈构成自激回路。两反相器电路中 $R_1\gg R$，输出翻转令电容节点突变，随后电容通过 $R$ 充放电，第二次经过门阈值又使输出反向翻转。课件 p.34 给出

$$
\begin{aligned}
T_1&=RC\ln\frac{2V_{DD}-V_{TH}}{V_{DD}-V_{TH}},\\
T_2&=RC\ln\frac{V_{DD}+V_{TH}}{V_{TH}}.
\end{aligned}
$$

$V_{TH}=V_{DD}/2$ 时，两段均为 $RC\ln3$，故 $T=RC\ln9\approx2.2RC$。门阈值的离散性使频率稳定性较差。

<figure>

![施密特 RC 振荡器及波形](/images/digital-electronics/ch08/schmitt-oscillator.png)

<figcaption>图 8-7　施密特 RC 振荡器及波形。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=35">脉冲与 555 课件 PDF p.35</a>。</figcaption>
</figure>

反相施密特门的输出经 $R$ 充放电，电容接输入与地。理想高低电平为 $V_{DD},0$ 时，充电从 $V_{T-}$ 到 $V_{T+}$，放电反向，得

$$
T=RC\ln\frac{V_{DD}-V_{T-}}{V_{DD}-V_{T+}}
+RC\ln\frac{V_{T+}}{V_{T-}}.
$$

石英晶体可利用高 Q 值的谐振特性改善定频振荡的频率稳定性（课件 p.29 列为选学）。

[课件 p.29–36](https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=29)。

## 555 定时器

<figure>

![555 内部比较器、锁存器及放电支路](/images/digital-electronics/ch08/timer-structure.png)

<figcaption>图 8-8　555 内部比较器、锁存器及放电支路。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=38">脉冲与 555 课件 PDF p.38</a>。</figcaption>
</figure>

555 由三级等值分压电阻、两个比较器、SR 锁存器、放电晶体管与输出缓冲级构成。双极型与 CMOS 型具有相似的外部功能。

| 管脚 | 功能 |
| --- | --- |
| 1、8 | GND、$V_{CC}$ |
| 2 | 触发输入 TRIG |
| 3 | 输出 OUT |
| 4 | 低有效复位 RESET |
| 5 | 控制电压 CONT |
| 6 | 阈值输入 THRESH |
| 7 | 放电端 DISCH |

5 脚未外加参考电压（常接 0.01 μF 去耦电容）时，上下比较阈值分别为 $V_H=2V_{CC}/3$、$V_L=V_{CC}/3$。5 脚由低阻参考源驱动至 $V_R$ 时，$V_H=V_R,V_L=V_R/2$。

<figure>

![555 功能表](/images/digital-electronics/ch08/timer-table.png)

<figcaption>图 8-9　555 功能表。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=40">脉冲与 555 课件 PDF p.40</a>。</figcaption>
</figure>

| 复位 | 6 脚 | 2 脚 | 输出 | 放电管 |
| --- | --- | --- | --- | --- |
| 0 | 任意 | 任意 | 0 | 导通 |
| 1 | 低于 $V_H$ | 低于 $V_L$ | 1 | 截止 |
| 1 | 高于 $V_H$ | 高于 $V_L$ | 0 | 导通 |
| 1 | 低于 $V_H$ | 高于 $V_L$ | 保持 | 保持 |

<span class="hl-warn">复位端具有最高优先级</span>。输入同时满足两个比较器的触发条件时需依据具体型号功能表；课件 p.40 给出的四种工作组合足以分析下述标准接线。

[课件 p.37–41](https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=37)。

### 555 组成施密特触发器

<figure>

![555 施密特接线与波形变换](/images/digital-electronics/ch08/timer-schmitt.png)

<figcaption>图 8-10　555 施密特接线与波形变换。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=43">脉冲与 555 课件 PDF p.43</a>。</figcaption>
</figure>

2、6 脚并为输入，4 脚接高电平。输入升至 $V_H$ 时输出低，降至 $V_L$ 时输出高，中间保持。于是

$$
\Delta V_T=\frac{V_{CC}}3\quad\text{或}\quad\frac{V_R}{2}.
$$

外加参考电压改变输入交越时刻，可改变输出脉冲占空比；具体增减趋势由输入波形与直流偏置决定。在课件 p.45–46 的连接中，撤掉外部输入，将输出经 $R$ 反馈至 2、6 脚共同的电容，便形成施密特自激振荡器，理想标准阈值下 $T=2RC\ln2$。

### 555 组成单稳态触发器

<figure>

![555 单稳态接线及充电波形](/images/digital-electronics/ch08/timer-mono.png)

<figcaption>图 8-11　555 单稳态接线及充电波形。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=48">脉冲与 555 课件 PDF p.48</a>。</figcaption>
</figure>

6、7 脚并接定时电容，上端经 $R$ 接 $V_{CC}$，2 脚引入短负触发脉冲。初始输出低且放电管导通，电容近似为 0。2 脚低于下阈值时，输出高、放电管截止，电容开始充电；触发结束后电容到上阈值才复位，输出低并迅速放电。

<div class="hl-key hl-formula">

$$
\begin{aligned}
t_W&=RC\ln\frac{V_{CC}}{V_{CC}-V_H}\\
&=RC\ln3\approx1.1RC.
\end{aligned}
$$

</div>

外接 $V_R$ 时令 $V_H=V_R$，且 $0<V_R<V_{CC}$，提高 $V_R$ 延长脉宽，可用于脉宽调制。须保证触发脉冲已结束以及电容恢复，定时式忽略放电管饱和压降及传播延迟。

<figure>

![555 可重复触发单稳态电路](/images/digital-electronics/ch08/timer-retrigger.png)

<figcaption>图 8-12　555 可重复触发单稳态电路。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=51">脉冲与 555 课件 PDF p.51</a>。</figcaption>
</figure>

课件 p.51 的可重复触发电路在新负脉冲到来时使外部晶体管将定时电容放电，触发结束后重新从近零开始充电，因而延长暂稳态。相比之下，p.48–49 的普通接法不能在暂稳态中重新开始充电。

### 555 组成多谐振荡器

<figure>

![555 多谐振荡器与充放电波形](/images/digital-electronics/ch08/timer-astable.png)

<figcaption>图 8-13　555 多谐振荡器与充放电波形。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=53">脉冲与 555 课件 PDF p.53</a>。</figcaption>
</figure>

2、6 脚接电容，7 脚接两电阻接点。第一暂稳态输出高，放电管截止，电容经 $R_1+R_2$ 从 $V_L$ 充至 $V_H$；第二暂稳态输出低，放电管导通，电容经 $R_2$ 放至 $V_L$。代入 RC 时间公式：

$$
\begin{aligned}
t_{pH}&=(R_1+R_2)C\ln2,\\
t_{pL}&=R_2C\ln2,\\
T&=(R_1+2R_2)C\ln2,\\
f&\approx\frac{1.43}{(R_1+2R_2)C},\qquad
q=\frac{R_1+R_2}{R_1+2R_2}.
\end{aligned}
$$

其中 $q$ 为输出高电平占空比，标准接法 $R_1,R_2>0$ 时必大于 50%。

<figure>

![二极管隔离的占空比可调振荡电路](/images/digital-electronics/ch08/timer-duty.png)

<figcaption>图 8-14　二极管隔离的占空比可调振荡电路。来源 <a href="https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=54">脉冲与 555 课件 PDF p.54</a>。</figcaption>
</figure>

通过 $D_1,D_2$ 隔离充放电路径，充电经 $R_A$，放电经 $R_B$，滑动电阻改变两者分配。忽略二极管压降时

$$
\begin{aligned}
t_{pH}&=R_AC\ln2,\\
t_{pL}&=R_BC\ln2,\\
q&=\frac{R_A}{R_A+R_B}.
\end{aligned}
$$

采用 5 脚外接参考源时，将充电时间的对数项改为 $\ln[(V_{CC}-V_R/2)/(V_{CC}-V_R)]$，放电至下阈值的对数项仍为 $\ln2$（理想放电终值为 0）。

[课件 p.42–54](https://drive.google.com/file/d/1A9dk-RBI5AHvO1PG3sj4xMJNFo5XFtpT/view#page=42)。

## 雨课堂自测

<details><summary>p.18：单稳态的哪个状态只能短时存在？</summary>

暂稳态（B），其持续时间由定时电路决定。

</details>

<details><summary>p.36：多谐振荡器的稳态数</summary>

0。两个暂稳态不断交替。

</details>

<details><summary>p.41：复位为高，6 脚大于上阈值、2 脚大于下阈值</summary>

输出 0（B），放电管导通。

</details>

<details><summary>p.44：VCC = 12 V，5 脚外接 10 V 的施密特回差</summary>

$V_{T+}=10\text{ V}$、$V_{T-}=5\text{ V}$，回差为 $5\text{ V}$（C）。

</details>

## 本章作业与解析

<details><summary>9.4.6　双 555 电子门铃（教材 p.401，作业汇编 PDF p.6）</summary>

<figure>

![双 555 电子门铃图题 9.4.6](/images/digital-electronics/ch08/doorbell.png)

<figcaption>图 8-15　双 555 电子门铃图题 9.4.6。来源 <a href="https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6">作业题汇编 PDF p.6</a>。</figcaption>
</figure>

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

</details>
