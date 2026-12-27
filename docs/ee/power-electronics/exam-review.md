---
pageClass: course-material
---

# 电力电子技术 · 期末题型复习与样卷精讲

| 题型 | 先标什么 | 复核量 |
| --- | --- | --- |
| 作图 | 自然换相点加移相角 | 管压等于阳极减阴极电位 |
| 选管 | 一个完整周期的非零区 | 同有效值比较发热 |
| 有源逆变 | 电动势方向与换相电感 | 直流功率为负 |
| 斩波 | 储能与续流路径 | 电感伏秒和为零 |
| 调压 | 触发与熄灭点 | 平方积分计入零区 |

以下按原题号重述条件。角度图用度数，积分用弧度。电网按 50 Hz，忽略器件通态压降。用 $U_2$ 表示相电压有效值，图中的 u、v、w 相对应 a、b、c 相。展开各题可看解答。

## 一、波形图专题

[专题一 p.1–4](https://drive.google.com/file/d/1zNjBtjl1tGRB5YTm3seIT2SguzYsp0it/view)

### 1. 三相半波，大电感、10 Ω、相电压 220 V，移相 35°。画输出、二管电流和三管电压。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/half.png" alt="专题一 p.1 半波原图 图1" /><figcaption>专题一 p.1 半波原图 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

以 a 相正过零为零点，自然交点 30° 加 35° 得 65°。在 65°、185°、305° 依次切到 a、b、c，每段 120°，段尾负值照画。二管只在 185° 至 305° 通过 $I_d=1.17\times220\cos35^\circ/10=21.08$ A。三管依次取 $u_c-u_a,u_c-u_b,0$。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/half-ref.png" alt="专题一 p.2 半波参考 图1" /><figcaption>专题一 p.2 半波参考 图1</figcaption></figure>

</details>

### 2. 三相全控桥，大电感，移相 30°。画输出、1 管压、直流及 a 相电流，再画 1 管失脉的输出。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/bridge.png" alt="专题一 p.3 全控桥原图 图1" /><figcaption>专题一 p.3 全控桥原图 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

从 60° 起按 16、12、32、34、54、56 每隔 60° 换一管，依次取 $u_{ab},u_{ac},u_{bc},u_{ba},u_{ca},u_{cb}$。直流电流近似恒定。a 相在 60° 至 180° 为正平台，240° 至 360° 为负平台，余下为零。1 管压为 a 相减上组导通相，依次为零、$u_{ab}$、$u_{ac}$，各 120°。

1 管漏触发，5 管延长至 3 管接替。60° 至 120° 继续取 $u_{cb}$，120° 至 180° 同相续流为零，之后恢复。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/bridge-ref.png" alt="专题一 p.4 正常与失脉参考 图1" /><figcaption>专题一 p.4 正常与失脉参考 图1</figcaption></figure>

</details>

## 二、分析计算专题

[专题二 p.1–5](https://drive.google.com/file/d/1aEklvEnOSIxIiQFC-j9K-Y7J01-5J1ie/view)

### 1. p.1 额定通态平均电流 120 A，每周期只通过正弦 60° 至 180°，求允许平均值和峰值。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/current.png" alt="专题二 p.1 周期电流 图1" /><figcaption>专题二 p.1 周期电流 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

铭牌以半波正弦标定，平均为 $I_m/\pi$，有效值为 $I_m/2$，故热限 $120\pi/2=188.50$ A。实际每周期积分一次：

$$
a=\frac{I_{av}}{I_m}=\frac1{2\pi}\int_{\pi/3}^{\pi}\sin x\,dx=\frac3{4\pi},
\quad b^2=\frac{I^2}{I_m^2}=\frac{\pi/3+\sqrt3/8}{2\pi}.
$$

$K_f=b/a=1.87854$，所以 $I_{av}=188.49556/K_f=100.34$ A，$I_m=188.49556/b=420.31$ A。中间不提前舍入。

</details>

### 2. p.2 三相半波，1 Ω、无限大电感、相电压 100 V、移相 30°，求六项。

<details>
<summary>查看答案与解析</summary>

对 60° 至 180° 的相电压积分，乘 $3/(2\pi)$ 得 $U_d=3\sqrt6 U_2\cos30^\circ/(2\pi)=101.29$ V。电感平均压降为零，$I_d=U_d/R=101.29$ A。每管占三分之一周期，平均 33.76 A，有效值 $I_d/\sqrt3=58.48$ A。二次绕组串管也为 58.48 A，输出电流平直，有效值 101.29 A。用 1.17 近似则电压为 101.32 V。

</details>

### 3. p.3 两种逆变桥的共同方程

按[王鲁杨《电力电子技术》第 2 版 §2.4，式 (2-49)、(2-50) 与表 2-1（PDF p.84–85）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)，令 $m$ 为一周期换相次数（脉波数），$X_B=2\pi fL_B$ 为每个二次绕组的漏抗。连续电流下，常规换相压降为 $\Delta U_d=\frac{mX_B}{2\pi}I_d$。式 (2-50) 的通式为 $\cos\alpha-\cos(\alpha+\gamma)=\frac{X_B I_d}{\sqrt{2}U_2\sin(\pi/m)}$。三相桥取 $m=6$ 时，分母中的电压须换成线电压有效值 $\sqrt{3}U_2$。逆变时 $\alpha=\pi-\beta$，故 $\cos\alpha-\cos(\alpha+\gamma)=\cos(\beta-\gamma)-\cos\beta$。

- **单相全控桥**每周期换相两次（$m=2$）。同一二次绕组的电流由 $-I_d$ 翻转至 $+I_d$，变化量为 $2I_d$。压降式代入 $2I_d$，重叠期间对该绕组电压积分得

$$
\Delta U_d=\frac{2X_B}{2\pi}(2I_d)=\frac{2X_B}{\pi}I_d,\qquad
\cos(\beta-\gamma)-\cos\beta=\frac{2X_B I_d}{\sqrt{2}U_2}.
$$

- **三相全控桥**每周期换相六次（$m=6$）。换入、换出两相各变化 $I_d$，回路漏抗为 $2X_B$，换相电压为线电压。以 $U_2$ 表示二次相电压有效值，得

$$
\Delta U_d=\frac{6X_B}{2\pi}I_d=\frac{3X_B}{\pi}I_d,\qquad
\cos(\beta-\gamma)-\cos\beta=\frac{2X_B I_d}{\sqrt{6}U_2}.
$$

令 $E_M$ 带符号，记 $r_B=\Delta U_d/I_d$。由 $U_d=-U_{d0}\cos\beta-\Delta U_d=E_M+RI_d$ 得 $I_d=(-E_M-U_{d0}\cos\beta)/(R+r_B)$。令 $U_p$ 为相应换相电压峰值，则 $\gamma=\beta-\arccos(\cos\beta+2X_B I_d/U_p)$。

### 3a. 单相全桥，100 V、0.5 mH、−99 V、1 Ω、大电感、逆变角 60°，求平均电压、电流和重叠角。

<details>
<summary>查看答案与解析</summary>

$m=2$，$U_p=100\sqrt2$ V，$U_{d0}=2U_p/\pi=90.03$ V。$X_B=0.15708$ Ω，$I_d=(99-45.0158)/1.10=49.08$ A，压降 4.91 V。由负载方程得 −49.92 V，代回余弦式得 7.52°。

</details>

### 3b. 三相全桥，220 V 相压、1 mH、−400 V、1 Ω、大电感、逆变角 60°，另求压降和交流向直流的有功。

<details>
<summary>查看答案与解析</summary>

$m=6$，$U_p=220\sqrt6$ V，$U_{d0}=3U_p/\pi=514.60$ V。$X_B=0.31416$ Ω，$I_d=(400-257.29994)/1.30=109.77$ A，压降 $0.30I_d=32.93$ V，$U_d=-290.23$ V。重叠角 8.90°，$P_d=U_d I_d=-31858.42$ W，负号表示回馈。按 2.34 近似会得到 109.69 A、−290.31 V、32.91 V、8.90° 与 −31844.52 W。

</details>

### 4a. p.4 图示 40 kHz、电源 40 V、输出 26 V。识别拓扑、画连续波形、求通时并说明过程。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/buck.png" alt="专题二 p.4 降压电路 图1" /><figcaption>专题二 p.4 降压电路 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

Buck。导通时电源经开关供电，输出 40 V，电流按 $(40-E_M-Ri)/L$ 增长。关断后二极管续流，输出零，电流按 $-(E_M+Ri)/L$ 下降且谷值大于零。稳态 $U_o=40D$，故 $D=0.65$，周期 25.00 μs，导通 16.25 μs，关断 8.75 μs。

</details>

### 4b. p.4 下题，导通 500 μs、关断 350 μs、电源 40 V，求连续输出、器件和过程。

<details>
<summary>查看答案与解析</summary>

沿用上图串联 IGBT 全控开关和续流二极管。周期 850 μs，前 500 μs 接电源、电流上升，后 350 μs 续流、电流下降。矩形电压面积除周期得 $40\times500/850=23.53$ V。卷二原图可辨认 IGBT。

</details>

### 5a. p.5 电源峰值为 220√2 V，角频率 314，12 Ω、0.06 H，求范围及 80° 触发、导通 140° 的输出。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/rl.png" alt="专题二 p.5 阻感 图1" /><figcaption>专题二 p.5 阻感 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

感抗 $314\times0.06=18.84$ Ω，阻抗角 $\arctan(18.84/12)=57.51^\circ$，可调至 180°。每 180° 重复通断，80° 至 220° 及其平移区间跟随电源，其余为零。每周期起始 0° 至 40° 属于前一管。由平方积分

$$
U_o=220\sqrt{140/180+(\sin160^\circ-\sin440^\circ)/(2\pi)}=180.81\,\mathrm V.
$$

</details>

### 5b. p.5 电源 220 V、0.8 Ω、60°，画波形，求有功并推导电源功率因数。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/resistive.png" alt="专题二 p.5 电阻 图1" /><figcaption>专题二 p.5 电阻 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

每半周前 60° 输出零，后 120° 跟随正弦。令 $F=2/3+\sqrt3/(4\pi)=0.804499$，则 $U_o=220\sqrt F=197.33$ V，$I_o=U_o/0.8=246.66$ A。$P=220^2F/0.8=48672.18$ W，$\lambda=P/(220 I_o)=\sqrt F=0.8969$。电源电压未被截断，电流却有缺角。

</details>

## 三、样卷一

[样卷一 PDF p.1–2](https://drive.google.com/file/d/17rRGjfoO-XGL7wPtQooDRSiDdnUvJLv4/view)

[样卷一 Word 同题版（按大题编号检索）](https://drive.google.com/file/d/1zxIDEnciqf3Yc-InAQAVxiS-s6OUZYoh/view)

[样卷一精讲 p.1–26](https://drive.google.com/file/d/1jglDLJeUAUmzi9Hl0_8TEaaxH0HfVz-M/view)

### 一. 填空自测

按卷面 p.1 和精讲 p.1–15 排列。先遮住答案，依次补出下列物理量或术语。

<details>
<summary>展开 15 空与判据</summary>

| 空号 | 待填量 | 答案及依据 |
| --- | --- | --- |
| 1 | 导通阻抗 | 极小，近似短路 |
| 2 | 由通至断的损耗 | 关断损耗，电压与电流重叠 |
| 3 | IGBT 与 BJT 复合的部分 | 功率 MOSFET，提供绝缘栅 |
| 4 | 门极之外的工程触发 | 光触发，光生载流子启动再生 |
| 5 | 反压下门极加脉冲 | 仍阻断，阳极反偏 |
| 6 | 单相全控桥纯阻移相 | 0° 至 180°，每半周可完全截断 |
| 7 | 三相桥同相上下管间隔 | 180°，相隔三个 60° 节拍 |
| 8 | 六脉波直流电压谐波 | $6k$，每周重复六段 |
| 9 | 交流谐波次数升高时幅值 | 总体越小，矩形电流包络按次数倒数下降 |
| 10 | 三相半波最大正压系数 | $\sqrt6$，阻断时承受线电压峰值 |
| 11 | 逆变失败的器件原因 | 晶闸管故障，应关断的管子未关断 |
| 12 | 相控整流的换流来源 | 电网换流，依靠线间电压 |
| 13 | 电流型逆变直流储能 | 串联大电感，抑制电流变化 |
| 14 | SPWM 调制信号 | 正弦波，决定基波 |
| 15 | 零压开通或零流关断 | 软开关，缩小损耗重叠区 |

</details>

### 二. 简答（卷一 p.1、精讲 p.16–19）

### 1. 发电状态下选组，标电压、电流、控制角和电动势关系。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/motor.png" alt="卷一二.1 图1" /><figcaption>卷一二.1 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

电机上端为正，发电电流由上端流出，经 II 组向下，桥作有源逆变。沿 II 组直流输出参考取下正上负，$U_d<0$，实际端电压上正下负。$90^\circ<\alpha\le180^\circ-\beta_{min}$，$E_M=\lvert U_d\rvert+I_dR$。

</details>

### 2. 电阻调压功率因数是否恒为一？

<details>
<summary>查看答案与解析</summary>

由二.5b 知它等于输出与输入有效值之比。有缺角就小于一，全导通才等于一。

</details>

### 3. 可逆斩波第一至第二时刻的通路与状态？

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/reversible.png" alt="卷一二.3 图1" /><figcaption>卷一二.3 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

输出为正电源电压，电流从零向正增长，V1 向电机供能，电动运行。第二时刻关断后切到 VD1 续流。

</details>

### 4. 单极性全桥识别载波和参考波，第一、第二时刻之间输出多少？正电流走哪条路？

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/pwm.png" alt="卷一二.4 图1" /><figcaption>卷一二.4 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

三角波为载波，正弦波为调制波。该段三角波高于正弦，正半周左上管 V1 保持开通，右上管获得开通信号，桥两端同电位，输出零。正电流由 V1 经负载和 VD3 回正母线。

</details>

### 三.1 大电感三相全桥 30°，画输出、1 管压、直流及相电流和失脉输出（p.2）。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/paper-bridge.png" alt="卷一三.1 图1" /><figcaption>卷一三.1 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

对照专题一第 2 题和精讲 p.20–21。先画六段线电压，再由上桥臂电位作差。失脉时把原 16、12 两段改成 56、52，后一段短接负载。

</details>

### 四. 计算（卷一 p.2、精讲 p.22–26）

以下题号与专题二相互对应，原图按卷面另列。

### 1. 120 A 正弦缺角，求平均上限和峰值。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/paper-current.png" alt="卷一四.1 图1" /><figcaption>卷一四.1 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

按专题二.1，热限 188.50 A 除波形系数 1.87854 得 100.34 A，再乘 $4\pi/3$ 得 420.31 A。

</details>

### 2. 半波 100 V、1 Ω、大电感、30°，求六参量。

<details>
<summary>查看答案与解析</summary>

专题二.2 的积分平均值为 101.29 V。除电阻得 101.29 A，单管平均除三得 33.76 A，管与二次有效值各 58.48 A，直流有效值 101.29 A。

</details>

### 3. 单相桥 100 V、0.5 mH、−99 V、1 Ω、大电感、逆变角 60°，求电压、电流和重叠角。

<details>
<summary>查看答案与解析</summary>

专题二.3a，等效电阻 1.10 Ω，净驱动 53.98 V，得 49.08 A。减 99 得 −49.92 V，换相积分反求 7.52°。

</details>

### 4. 40 kHz、40 V 降至 26 V，辨型、画图、求通时和工作过程。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/paper-buck.png" alt="卷一四.4 图1" /><figcaption>卷一四.4 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

专题二.4a，Buck 以 0.65 占空比接通 16.25 μs，电流上升，余下 8.75 μs 通过 VD 下降。输出在 40 V 和零间切换。

</details>

### 5. 220 V、314 rad/s、12 Ω、60 mH，求范围并画 80° 起通 140° 的电压、求有效值。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/paper-rl.png" alt="卷一四.5 图1" /><figcaption>卷一四.5 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

专题二.5a，57.51° 至 180°。220° 熄灭、260° 再开，按两段对称正弦平方积分得 180.81 V。

</details>

## 四、样卷二

[样卷二 p.1–3](https://drive.google.com/file/d/1InCc8Vmle7fFJZynqvdPZI1WQi2aaDiq/view)

[样卷二教师精讲 p.1–36](https://drive.google.com/file/d/1YCYq5_c2Nbi-UkiT0PwPlHmi8dXQ-3KW/view)

按卷面题序列出考点。页码指精讲 PDF，**推导**表示该页无绿色选择或缺题。先自行作答，再展开核对。

### 一. 单选（原卷 p.1–2）

单选 1–15 各 1 分，16、17 各 2 分，后两题按两个空分别选。单选 5、12 的精讲顺序早于相邻题，复核时按题意匹配。

<div class="fig-grid-2">
<figure class="fig-compact"><img src="/images/power-electronics/exam-review/device.png" alt="卷二单选 2 与 15 器件及主接线 图1" /><figcaption>卷二单选 2 与 15 器件及主接线 图1</figcaption></figure>
<figure class="fig-compact"><img src="/images/power-electronics/exam-review/three.png" alt="卷二单选 2 与 15 器件及主接线 图2" /><figcaption>卷二单选 2 与 15 器件及主接线 图2</figcaption></figure>
</div>

### 单选 1. 隔离由主电路、控制、驱动还是检测完成？

<details>
<summary>查看答案与解析</summary>

精讲 p.1 C。驱动跨越控制与功率地。

</details>

### 单选 2. 图示 A、K、G 对应 GTO、IGBT、GTR 还是 SCR？

<details>
<summary>查看答案与解析</summary>

精讲 p.2 D。普通晶闸管门极在阴极侧。

</details>

### 单选 3. 柔直使用二极管、SCR、GTO 还是 IGBT？

<details>
<summary>查看答案与解析</summary>

精讲 p.3 D。电压源换流需主动关断。

</details>

### 单选 4. 重复峰值取小再规整得到哪种电压？

<details>
<summary>查看答案与解析</summary>

精讲 p.4 D。额定电压兼顾两向阻断。

</details>

### 单选 5. 交交调幅调频、调压变频、两种变频等范围、调功等于调压，哪项正确？

<details>
<summary>查看答案与解析</summary>

精讲 p.7 B。直接变频可同时调幅，调压保持电源频率。

</details>

### 单选 6. 单相全桥大电感，正反耐压各为多少？

<details>
<summary>查看答案与解析</summary>

精讲 p.5 D。均为二次峰值 $\sqrt2 U_2$，不分半。

</details>

### 单选 7. 单相全桥有反电势时平均电流？

<details>
<summary>查看答案与解析</summary>

精讲 p.6 B。平均电感电压为零，故 $(U_d-E)/R$。

</details>

### 单选 8. 三相桥自然换相在相过零、相交点还是提前或滞后 30°？

<details>
<summary>查看答案与解析</summary>

精讲 p.9 B。两相电压相等时换流电压换向。

</details>

### 单选 9. 共阴极间及同相上下管脉冲差？

<details>
<summary>查看答案与解析</summary>

精讲 p.10 D。分别隔两步和三步，即 120°、180°。

</details>

### 单选 10. 漏感如何影响均压，增大控制角时换相时间怎样变？

<details>
<summary>查看答案与解析</summary>

精讲 p.11 B。教师选降低、增大。注意整流区固定电流且重叠终点小于 90° 时，余弦差固定，增大起始角反会缩短重叠，原题未限定工况。

</details>

### 单选 11. 三相六阶梯线电压总有效值与基波值？

<details>
<summary>查看答案与解析</summary>

精讲 p.12 D。非零占三分之二，得 $\sqrt{2/3}U_d$，对六段作基波投影得 $\sqrt6 U_d/\pi$。

</details>

### 单选 12. 阻感单相调压从何角移到 180°？

<details>
<summary>查看答案与解析</summary>

精讲 p.8 D。从阻抗角开始，保证正负交替。

</details>

### 单选 13. 四.4 取二倍裕量，440、500、600、800 V 选哪档？

<details>
<summary>查看答案与解析</summary>

推导 D。$2\sqrt2\times220=622.25$ V，600 V 不足。

</details>

### 单选 14. Boost 输入 180 V、10 Ω、大电感大电容，周期 50 μs、通 20 μs，求输出电流。

<details>
<summary>查看答案与解析</summary>

精讲 p.13 B。占空比 0.40，输出 300 V，除 10 得 30.00 A。精讲绿色 30 A 与原卷一致。

</details>

### 单选 15. 三相桥交交需 6、12、24 还是 36 管？

<details>
<summary>查看答案与解析</summary>

推导 D。精讲 p.28 未标色，05-2 p.22 同图绿选 D，三相各两组六管。

</details>

### 单选 16. 全控桥二次电流、直流电压和电流各含哪些谐波？

<details>
<summary>查看答案与解析</summary>

精讲 p.14、15 B、A。交流侧 $6k\pm1$，直流侧 $6k$，教师拆为两页。

</details>

### 单选 17. 移相 45° 的电阻与大电感负载每管各通多久？

<details>
<summary>查看答案与解析</summary>

精讲 p.16、27 A、A。电阻在 60° 临界角前连续，每管跨两个 60° 段。大电感保持同样 120°，p.27 未标色，第二空按导通顺序推导。

</details>

### 多选（原卷 p.2）

### 多选 1. IGBT 的速度、驱动与电导调制优势分别来自哪里？

<details>
<summary>查看答案与解析</summary>

精讲 p.17 BC。MOS 栅驱动功率小且快，GTR 双极导电通流强。

</details>

### 多选 2. 正常触发选阳极正、阴极正、门极正流、门极负流中的哪些？

<details>
<summary>查看答案与解析</summary>

精讲 p.18 AC。正向偏置配合正门极电流，撤脉冲前须达到擎住电流。

</details>

### 多选 3. 直流斩波可用于电机、电池、电子电源、变频中的哪些？

<details>
<summary>查看答案与解析</summary>

精讲 p.19 推导 ABC。前三项使用可控直流，最后需另加逆变环节。该页全灰。

</details>

### 多选 4. 单相半波、单相桥、三相桥、三相半波哪些有直流磁化？

<details>
<summary>查看答案与解析</summary>

精讲 p.20 AD。半波绕组电流单向，桥式正负抵消。

</details>

### 多选 5. 通态、断态、开通、关断损耗哪些发热？

<details>
<summary>查看答案与解析</summary>

精讲 p.21 ABCD。稳态压降、漏电和两次过渡都耗能。

</details>

### 判断（原卷 p.2）

### 判断 1. 导通对应断态且近似开路？

<details>
<summary>查看答案与解析</summary>

精讲 p.22 B。导通阻抗小，断态才近似开路。

</details>

### 判断 2. 零压开通或零流关断是硬开关？

<details>
<summary>查看答案与解析</summary>

精讲 p.23 B。这是软开关，减少重叠。

</details>

### 判断 3. SPWM 基波频率由三角载波决定？

<details>
<summary>查看答案与解析</summary>

精讲 p.24 B。正弦参考决定基波。

</details>

### 判断 4. 单相方波与 PWM 的交流电流谐波相同？

<details>
<summary>查看答案与解析</summary>

精讲 p.25 B。前者有低次奇次，后者集中在载波边带。

</details>

### 判断 5. 交流斩控与直流斩波的共同点是逐脉冲等占空比吗？

<details>
<summary>查看答案与解析</summary>

精讲 p.31 推导 A。按恒定占空比工作点，两者可有相同通断比；变占空比调制另论。

</details>

### 判断 6. 直流电动势顺管方向足以保证有源逆变？

<details>
<summary>查看答案与解析</summary>

精讲 p.26 B。还须逆变角合适、幅值足够且换相可靠。

</details>

### 二. 分析简答（卷二 p.2、精讲 p.29–32）

### 1. 第三至第四时刻哪组工作？判定状态。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/groups.png" alt="卷二二.1 图1" /><figcaption>卷二二.1 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

电流为负，反组承担。输出电压也负，负负相乘为正，反组整流。

</details>

### 2. 为什么避免手碰 IGBT 驱动端？

<details>
<summary>查看答案与解析</summary>

绝缘栅输入阻抗高，静电荷在小栅电容上产生高电压，可能击穿栅氧层。

</details>

### 3. 列举逆变失败原因。

<details>
<summary>查看答案与解析</summary>

脉冲丢失、晶闸管故障、电网跌落或缺相、直流过流导致重叠增大，都会减小有效关断时间。若余量角小于恢复所需角度，原管重新导通。

</details>

### 三.1 三相半波大电感移相 60°，画输出、三管电压、二管电流，标反峰并推平均式（卷二 p.3）。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/paper-half.png" alt="卷二三.1 图1" /><figcaption>卷二三.1 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

a、b、c 从 90°、210°、330° 起轮流导通 120°，输出按对应相电压画。二管在 210° 至 330° 为 $I_d$，其余为零。三管压依次为 $u_c-u_a,u_c-u_b,0$。在 120°，$u_c-u_a=-\sqrt6U_2$，标出该反峰。

$$
U_d=\frac{3\sqrt2 U_2}{2\pi}\int_{\pi/2}^{7\pi/6}\sin x\,dx
=\frac{3\sqrt6}{4\pi}U_2=0.58477U_2.
$$

</details>

### 四. 分析与计算（卷二 p.3、精讲 p.33–36）

### 1. 120 A 管每周期从 60° 通至 180°，求最大平均与峰值。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/pulse.png" alt="卷二四.1 图1" /><figcaption>卷二四.1 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

按专题二.1 的积分，额定有效值 188.50 A 除以 0.448469 得峰值 420.31 A，再乘 $3/(4\pi)$ 得平均 100.34 A。

</details>

### 2. 三相桥 1 Ω、220 V、1 mH、−400 V、大电感、逆变角 60°，求电压、电流、重叠、压降及送往直流侧的功率。

<details>
<summary>查看答案与解析</summary>

依专题二.3b，257.30 V 与电动势幅值之差除 1.30 Ω 得 109.77 A。扣除 32.93 V 后端压 −290.23 V。换相余弦增量为 0.128，重叠 8.90°。用未舍入电压乘电流得 −31858.42 W。用 $E_M I_d+RI_d^2$ 可从电机侧复核同一功率。

</details>

### 3. 通 500 μs、断 350 μs、40 V，辨开关类型、画连续电压电流、求均压并说明过程。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/dc.png" alt="卷二四.3 图1" /><figcaption>卷二四.3 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

原图为降压斩波。串联 IGBT 可由栅极开通和关断，属全控器件。按专题二.4b，导通 40 V、续流零，电流在正值区先升后降，均压 23.53 V。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/boost.png" alt="卷二精讲 p.35 升压变式 图1" /><figcaption>卷二精讲 p.35 升压变式 图1</figcaption></figure>

::: warning 精讲 p.35 换题
该页为 Boost，40 kHz、40 V 升至 70 V。开通时电感储能，二极管截止，电容供负载；关断时电源和电感经二极管共同供电。伏秒平衡 $40D=(70-40)(1-D)$，得 $D=3/7$，$t_{on}=25D=10.71$ μs。开关节点先零后 70 V，电感电流连续起伏，电容端近似恒定。
:::

</details>

### 4. 220 V、0.8 Ω、60°，求功率、画电压并推功率因数。

<figure class="fig-compact"><img src="/images/power-electronics/exam-review/ac.png" alt="卷二四.4 图1" /><figcaption>卷二四.4 图1</figcaption></figure>

<details>
<summary>查看答案与解析</summary>

每半周首 60° 为零，其后跟随电源。按专题二.5b，平方积分系数 0.804499，乘 $220^2/0.8$ 得 48672.18 W，开方得功率因数 0.8969。精讲 p.36 列的是卷一四.5 阻感变式。

</details>
