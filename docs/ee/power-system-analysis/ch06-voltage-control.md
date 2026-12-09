# 第 6 章 电力系统无功功率平衡与电压调整

在正常工况下，电压质量包括电压偏移、电压波动和闪变、谐波及三相不平衡。本章的计算着重于稳态电压偏移。第 6 章课件 p.3–4 给出调压的内容和重点，p.5–8 讲述无功负荷、损耗和同步机能力。中枢点、分接头选择和补偿计算按韦钢教材 §6.2–6.3 补全，分接头结构可和第 2 章讲义对照。

[06-1_第6章_电力系统无功功率平衡与电压调整 PDF p.2–4](https://drive.google.com/file/d/1GkmDJdO9pUAe3aBoRdONpoc-WVAEngBh/view) · [韦钢《电力系统分析基础》第 2 版 §6.1–6.3](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 无功负荷、损耗与无功电源

异步电动机吸收建立气隙磁场所需的励磁无功，并在漏抗中消耗无功。电压降低时，在维持机械负载的过程中电流和转差率可能增大，漏抗无功损耗上升。用 $U^2/X_m$ 估算未显著饱和时的励磁无功，用 $3I^2X_\sigma$ 估算漏抗消耗，两项随电压的变化规律不同。

<figure>

![不同负载系数下异步电动机的无功随电压变化](/images/power-system-analysis/ch06/motor-reactive-demand.png)

<figcaption>图 6-1　异步电动机的无功电压特性。来源 06-1《电力系统无功功率平衡与电压调整》，PDF p.5。</figcaption>
</figure>

采用三相功率和线电压时，串联电抗吸收 $3I^2X$，并联电纳 $B>0$ 发出 $U^2B$。对线路 $\Pi$ 型等值，净无功吸收约为
$$
Q_{\rm line}=3I^2X-\frac{B}{2}(U_1^2+U_2^2).
$$
高压长线路轻载时充电可能占优，重载时系列电抗的损耗可能占优。变压器的无功消耗为漏抗损耗与励磁无功之和，写成 $3I^2X_T+U^2B_T$，其中 $B_T$ 为感性励磁电纳幅值。

| 无功设备 | 影响 | 校核约束 |
| --- | --- | --- |
| 同步发电机 | 调励磁可发出或吸收无功，也能配合母线电压设定 | 原动机出力、定子电流、励磁电流及进相运行限制 |
| 同步调相机 | 近似不供有功，过励发无功，欠励吸收无功 | 机组容量、损耗及调节范围 |
| 并联电容、电抗 | 电容按 $+U^2B_C$ 发无功，电抗按 $-U^2B_L$ 吸收无功 | 一般分组投切，实际无功随电压平方变化 |
| SVC | 通过晶闸管与电容或电抗支路调整等效电纳，在调节区内控制电压 | $Q_{\rm SVC}=U^2B_{\rm eq}$，电纳触限后可供无功随电压而变 |

同步发电机在给定端电压下有 $P^2+Q^2\le S_{\rm 限}^2$，由定子电流限值得到。若在隐极机模型中忽略电阻，$\dot E=\dot U+jX_s\dot I$。用三相标幺量，并令 $\dot U=U$、$\dot I=(P-jQ)/U$，可得 $|\dot E|^2=(U+X_s Q/U)^2+(X_sP/U)^2$。因此转子励磁限值也给出一条能力边界，发电机实际允许区由各约束取交集。

<figure>

![同步发电机受励磁、定子电流和原动机出力约束的 P-Q 能力曲线](/images/power-system-analysis/ch06/generator-capability.png)

<figcaption>图 6-2　同步发电机 P–Q 能力边界。来源 06-1《电力系统无功功率平衡与电压调整》，PDF p.8。</figcaption>
</figure>

[06-1_第6章_电力系统无功功率平衡与电压调整 PDF p.5–8](https://drive.google.com/file/d/1GkmDJdO9pUAe3aBoRdONpoc-WVAEngBh/view) · [韦钢《电力系统分析基础》第 2 版 §6.2，图 6-5、图 6-8](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 无功平衡与电压中枢点

无功源、线路充电和补偿所提供的无功，须覆盖负荷和网络无功损耗并有调节余量。将无功供需均写成电压的函数，交点给出相应平衡电压。总量平衡时，远端母线仍可能因无功传输导致的压降而越限。在高压网 $X\gg R$、相角较小时，$\Delta U\simeq(PR+QX)/U$，故减少远距离无功传输通常有助于抬高低电压节点。低压或高电阻线路还应考虑有功及电阻项。

在区域性电厂高压母线或枢纽变电站二次母线选取代表性中枢点。若负荷节点 $i$ 允许 $U_{i,\min}\le U_i\le U_{i,\max}$，按同一电压级近似 $U_i=U_c-\Delta U_{ci}$，则中枢点在该工况下须落在各区间
$$
[U_{i,\min}+\Delta U_{ci},\ U_{i,\max}+\Delta U_{ci}]
$$
的交集内。无交集时要改变局部调压或补偿配置。教材列出的典型设计工况如下，具体作业用题目上下限。

| 调压方式 | 高峰负荷 | 低谷负荷 | 适用考虑 |
| --- | --- | --- | --- |
| 逆调压 | 约 $1.05U_N$ | 约 $U_N$ | 高峰线路压降大，需要抬高中枢点电压 |
| 顺调压 | 约 $1.025U_N$ | 约 $1.075U_N$ | 供电线路较短，负荷变化较小 |
| 恒调压（教材称常调压） | 取基本恒定的设定电压 | 同一设定值 | 教材举例在 $1.02U_N$ 至 $1.05U_N$ 之间选设定值 |

[06-1_第6章_电力系统无功功率平衡与电压调整 PDF p.2–4](https://drive.google.com/file/d/1GkmDJdO9pUAe3aBoRdONpoc-WVAEngBh/view) · [韦钢《电力系统分析基础》第 2 版 §6.2–6.3，图 6-9、图 6-10](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 改变变压器分接头

分接头改变绕组有效匝数，改变电压比。设分接头在高压侧，$k=U_{H,\rm tap}/U_{LN}$。降压工况下串联阻抗归算到高压侧，忽略横分量且用高压侧电压近似计算压降：
$$
\Delta U_T\simeq\frac{PR_T+QX_T}{U_H},\quad
U_L\simeq\frac{U_H-\Delta U_T}{k},\quad
U_{H,\rm tap}^{\rm req}\simeq (U_H-\Delta U_T)\frac{U_{LN}}{U_{L,\rm target}} .
$$
其中 $U_{LN}$ 为低压绕组额定线电压。高压侧运行电压和送出功率固定时，降低高压侧分接头额定值会提高二次电压。对同样以高压侧折算的升压工况，功率由低压向高压传输，有 $kU_L\simeq U_H+\Delta U_T$，压降符号须按传输方向写。

<figure>

![升压与降压变压器高压绕组的主分接头及正负档位](/images/power-system-analysis/ch06/tap-positions.png)

<figcaption>图 6-3　高压侧抽头和铭牌变比。来源 02-1《电力系统等值电路》讲义 1，PDF p.36（幻灯片编号 37）。</figcaption>
</figure>

1. 统一参数电压侧，按大、小负荷工况分别算 $\Delta U_T$ 与所需连续分接电压。若线路与变压器合并计算，应计入相应的线路压降与功率损耗。
2. 对固定分接头，可用两个连续分接电压的平均值作候选，再选最近的实际档位。也可将每个工况的允许低压区间直接反算为允许档位区间，取交集内的离散档。
3. 用候选档回代两工况。若无档可同时满足，考虑有载分接开关分工况调节，或结合发电机电压调整与无功补偿。有载调压的开关可在带负荷时换挡，普通无励磁分接开关须停电操作。

[02-1_第2章_电力系统等值电路_讲义1 PDF p.26–28、p.35–37](https://drive.google.com/file/d/1CXlUbFf9uYVKbRhK9DzWqBmYTWVzUtE0/view) · [06-1_第6章_电力系统无功功率平衡与电压调整 PDF p.3–4](https://drive.google.com/file/d/1GkmDJdO9pUAe3aBoRdONpoc-WVAEngBh/view) · [韦钢《电力系统分析基础》第 2 版 §6.3，式 (6-13) 至 (6-17)](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 并联无功补偿与串联电容调压

略去并联导纳并假设送端条件近似固定，在线路末端给负荷并联注入 $Q_C$ 后，输送无功变为 $Q-Q_C$。用相同电压近似原工况和目标工况的分母，一阶电压提升 $\Delta U_{\rm gain}\simeq XQ_C/U$，故 $Q_C\simeq U\Delta U_{\rm gain}/X$。补偿装置与电压目标若跨变压器，应统一折算电压及阻抗。分组电容器应以实际档位和运行电压复核，轻载时还须检查过电压或无功反送。

<figure>

![并联在负荷侧的无功补偿装置及其统一折算等值](/images/power-system-analysis/ch06/shunt-compensation.png)

<figcaption>图 6-4　负荷侧并联无功补偿的等值。来源 韦钢《电力系统分析基础》第 2 版 §6.3，PDF p.184（书内 p.176），原图 6-16。</figcaption>
</figure>

在线路串入容抗幅值 $X_C$，等效电抗由 $X$ 变为 $X-X_C$，故 $Q$ 近似不变时 $\Delta U_{\rm gain}\simeq QX_C/U$，三相串联电容输出的无功幅值为 $3I^2X_C$。

| 比较 | 并联注入无功 | 串联补偿 |
| --- | --- | --- |
| 直接改变的量 | $Q$，减小上游无功电流与损耗 | $X$，改变支路压降和潮流分布 |
| 负荷变化时 | 电容固定投入时，补偿量随母线电压平方变化 | 串联电容对线路的作用随电流变化 |
| 选型复核 | 分组、无功限值、轻载电压 | 补偿度、过电压、保护和谐振风险 |

频率调整与电压调整在高压网正常工况下可分别分析。重载、高 $R/X$ 或调节资源触限时，相互影响须以完整潮流与运行约束复核。

[06-1_第6章_电力系统无功功率平衡与电压调整 PDF p.3–4](https://drive.google.com/file/d/1GkmDJdO9pUAe3aBoRdONpoc-WVAEngBh/view) · [韦钢《电力系统分析基础》第 2 版 §6.3–6.4，图 6-16、图 6-18](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 本章作业与解析

### 教材例 6-1：降压变压器的固定档位

变压器变比为 $(110\pm2\times2.5\%)/6.3\,\mathrm{kV}$，高压侧等值阻抗 $2.44+j40\,\Omega$。大负荷 $28+j14\,\mathrm{MVA}$ 时高压侧运行电压 110 kV，小负荷 $10+j6\,\mathrm{MVA}$ 时为 113 kV。要求低压母线处于 6.0–6.6 kV，选取共同档位。按教材忽略变压器功率损耗，仅计纵向压降。

<figure>

![降压变压器分接头例题的系统图与高压侧等值](/images/power-system-analysis/ch06/tap-example.png)

<figcaption>图 6-5　教材例 6-1 接线和等值电路。来源 韦钢《电力系统分析基础》第 2 版 §6.3，PDF p.180（书内 p.172），原图 6-13。</figcaption>
</figure>

1. 大负荷压降 $(28\times2.44+14\times40)/110=5.712\,\mathrm{kV}$，小负荷压降 $(10\times2.44+6\times40)/113=2.340\,\mathrm{kV}$。
2. 以大负荷目标 6.0 kV、小负荷目标 6.6 kV 求连续分接电压，分别为 109.50 kV 和 105.63 kV，平均约 107.56 kV。最近的可用档位是 $110(1-0.025)=107.25\,\mathrm{kV}$。
3. 按 $U_L=(U_H-\Delta U_T)6.3/107.25$ 回代，两工况依次约为 $6.126$ 和 $6.500\,\mathrm{kV}$，均在规定区间内。

[韦钢《电力系统分析基础》第 2 版 §6.3，例 6-1，PDF p.180–181](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

### 课件 p.7 思考题：一条高压线路何时既不净发也不净吸无功

在课件的 $\Pi$ 型模型中，给定两端线电压幅值 $U_1,U_2$、总对地电纳 $B$ 与串联电抗 $X>0$。以流过串联电抗的相电流有效值为 $I$，求净无功损耗为零时的电流。

1. 线路净无功消耗为 $3I^2X-B(U_1^2+U_2^2)/2$。
2. 令其为零，临界电流 $I_{\rm crit}=\sqrt{B(U_1^2+U_2^2)/(6X)}$。同一电压条件下，更轻载时充电功率占优，更重载时串联电抗吸收占优。
3. 若 $U_1\simeq U_2=U$，临界 $I_{\rm crit}\simeq U\sqrt{B/(3X)}$。这是给定参数下的估算，实际工况随负荷同时改变电压和电流。

[06-1_第6章_电力系统无功功率平衡与电压调整 PDF p.7](https://drive.google.com/file/d/1GkmDJdO9pUAe3aBoRdONpoc-WVAEngBh/view)
