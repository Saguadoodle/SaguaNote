---
pageClass: course-material
---

# 第 5 章 交流–交流（AC–AC）变换

[05-1 调压与调功 p.1–36](https://drive.google.com/file/d/1Y1P5vmTXKvA2DIBQqgJl0J7Dmdg7k9qB/view)

[05-2 变频电路 p.1–24](https://drive.google.com/file/d/1cyzFdc8gFmRPArtJNjT1XsU1Ofu9zoWJ/view)

[精简讲义第 5 章 p.1–47（§5.2–5.4）](https://drive.google.com/file/d/1-tzTf41Yqu8swf6Yljhl7_FiI-G3V55_/view)

## 1. 从负载要求选择变换方式

电炉有热惯性，可按整周期改变平均功率；灯光需要逐半周改变有效值；接触器功能只需接通或切断，反并联晶闸管可作无触点交流开关。三者均保留电源周期作为控制基准。调速还要改变旋转磁场转速，因此需要变频。见 05-1 p.1–4、05-2 p.1–8。

## 2. 单相相控调压

### 纯电阻的积分区间

<figure class="fig-compact"><img src="/images/power-electronics/ch05/resistor.png" alt="05-1 p.5 反并联晶闸管与电阻波形 图1" /><figcaption>05-1 p.5 反并联晶闸管与电阻波形 图1</figcaption></figure>

取 $x=\omega t$，正半周从过零推迟 $\alpha$ 触发，至 $\pi$ 电流过零关断，负半周平移半周期取反。由两半周平方相同，

$$
U_o^2=\frac{2U_1^2}{\pi}\int_\alpha^\pi \sin^2x\,dx
=U_1^2\left(\frac{\pi-\alpha}{\pi}+\frac{\sin2\alpha}{2\pi}\right).
$$

根号取正即得 $U_o$。两管均分电流平方积分，$I_T=I_o/\sqrt2$。电源始终以全波有效值计视在功率，所以 $\lambda=P/(U_1I_o)=U_o/U_1$。延迟触发留下零电流区，基波移位和波形畸变都使功率因数下降。

### 阻感负载的熄灭点

<div class="fig-grid-2">
<figure class="fig-compact"><img src="/images/power-electronics/ch05/angle.png" alt="05-1 p.10–11 导通角与电流工况 图1" /><figcaption>05-1 p.10–11 导通角与电流工况 图1</figcaption></figure>
<figure class="fig-compact"><img src="/images/power-electronics/ch05/inductor.png" alt="05-1 p.10–11 导通角与电流工况 图2" /><figcaption>05-1 p.10–11 导通角与电流工况 图2</figcaption></figure>
</div>

令 $Z=\sqrt{R^2+(\omega L)^2}$，$\varphi=\arctan(\omega L/R)$。由 $Li'+Ri=u_1$，在稳态正弦特解上加满足 $i(\alpha)=0$ 的衰减项，得

$$
i=\frac{\sqrt2 U_1}{Z}\left[\sin(x-\varphi)-\sin(\alpha-\varphi)e^{-(x-\alpha)\cot\varphi}\right].
$$

下一零点为 $\alpha+\theta$。当 $\alpha>\varphi$，导通不足半周；相等时暂态消失，恰好半周。小于阻抗角时首管跨过另一管的触发时刻，窄脉冲可能漏触发而单管整流，宽脉冲使电流自然交替，稳态失去调压作用。因此有效范围为 $\varphi\le\alpha\le\pi$。

将前式积分上限改成熄灭点，使用 $2\sin^2x=1-\cos2x$ 得

$$
U_o=U_1\sqrt{\frac{\theta}{\pi}+\frac{\sin2\alpha-\sin(2\alpha+2\theta)}{2\pi}}.
$$

对称触发时 $i(x+\pi)=-i(x)$，偶次相消，只余基波及 3、5、7 等奇次，电感对高次分量阻碍更强。见 05-1 p.5–15、精简版 p.14–15。

两管对称导通时，单管电流平方积分只占负载的半数，所以即使电流拖尾，仍有 $I_T=I_o/\sqrt2$。纯阻负载平方积分开方后可直接写作

$$
U_o=U_1\sqrt{\frac{\pi-\alpha}{\pi}+\frac{\sin2\alpha}{2\pi}}.
$$

## 3. 三相回路与可控电抗

<div class="fig-grid-2">
<figure class="fig-compact"><img src="/images/power-electronics/ch05/star.png" alt="05-1 p.20、24 星形与支路控制 图1" /><figcaption>05-1 p.20、24 星形与支路控制 图1</figcaption></figure>
<figure class="fig-compact"><img src="/images/power-electronics/ch05/tcr.png" alt="05-1 p.20、24 星形与支路控制 图2" /><figcaption>05-1 p.20、24 星形与支路控制 图2</figcaption></figure>
</div>

精简版 p.16–19 区分星形、线路控制三角形、支路控制三角形及中点控制三角形。三线星形没有中线，至少两相形成通路。按全控桥 1 至 6 顺序每隔 $60^\circ$ 触发一次，采用宽于 $60^\circ$ 的脉冲或同时补发前一管脉冲。电阻负载从自然换相点移至 $150^\circ$ 时可用线电压区间消失。三相对称时三倍次同相、无返回通路，故线电流谐波为 $6k\pm1$。

晶闸管控制电抗器 TCR 的 $\varphi=90^\circ$，故控制范围为 $90^\circ$ 至 $180^\circ$。推迟触发使吸收减少，与固定电容并联便能改变 SVC 净注入。参见 [低电压能力边界](../renewable-planning/ch09-voltage-reactive-control)。

## 4. 高频斩控与整周调功

<div class="fig-grid-2">
<figure class="fig-compact"><img src="/images/power-electronics/ch05/chopper.png" alt="05-1 p.26、36 双向斩波及整周对照 图1" /><figcaption>05-1 p.26、36 双向斩波及整周对照 图1</figcaption></figure>
<figure class="fig-compact"><img src="/images/power-electronics/ch05/cycles.png" alt="05-1 p.26、36 双向斩波及整周对照 图2" /><figcaption>05-1 p.26、36 双向斩波及整周对照 图2</figcaption></figure>
</div>

串联双向开关接通电源，并联双向开关供感性电流续流。可用两只带反并联二极管的全控器件反串。令 $E(t)$ 在接通时为 1，续流时为 0，则 $u_o=E(t)\sqrt2 U_1\sin\omega t$。固定占空比 $D$ 的平均项产生同相基波，开关项与正弦相乘产生 $nf_s\pm f_1$ 边带。理想位移因数为 1，电流纹波足够小时总功率因数接近 1。

互补驱动若同时接通会短路，死区又可能截断电感电流并激发过压。非互补方案按电流方向预置续流路径，再切换主开关。见 05-1 p.25–36、精简版 p.22–24。

| 方式 | 控制量 | 波形与用途 |
| --- | --- | --- |
| 相控调压 | 每半周延迟角 | 缺角产生低次谐波，适合连续调光 |
| 通断调功 | $M$ 周通 $N$ 周 | 电阻过零切换，$P=(N/M)U_1^2/R$，无缺角谐波，仍有低频包络与闪变 |

## 5. 交交变频的换组与换相

[05-2 p.5–21](https://drive.google.com/file/d/1cyzFdc8gFmRPArtJNjT1XsU1Ofu9zoWJ/view)

间接变频经整流、直流储能和逆变，输出频率由逆变器设定。直接变频靠正反两组桥拼接电源片段，适合低速大功率传动。**换组节奏决定输出周期，控制角决定各段平均值**，正组平均值为 $U_{d0}\cos\alpha$，反组参考极性相反。

<div class="fig-grid-2">
<figure class="fig-compact"><img src="/images/power-electronics/ch05/converter.png" alt="05-2 p.9、11 双桥与六区段 图1" /><figcaption>05-2 p.9、11 双桥与六区段 图1</figcaption></figure>
<figure class="fig-compact"><img src="/images/power-electronics/ch05/zones.png" alt="05-2 p.9、11 双桥与六区段 图2" /><figcaption>05-2 p.9、11 双桥与六区段 图2</figcaption></figure>
</div>

看电流定组，再看瞬时功率定状态。按 p.11 的电流过零与换组死区划分，从正电压、负电流开始，区段 1 反组逆变，区段 2 电流过零封锁，区段 3 正组整流，区段 4 正组逆变，区段 5 再过零封锁，区段 6 反组整流。四个工况按电压、电流符号依次为正负、正正、负正、负负。换组须等原组电流归零并留关断时间。

余弦交点法比较两相邻候选电压的误差。令 $u_R-u_i=u_{i+1}-u_R$，得 $u_R=(u_i+u_{i+1})/2$。交点后下一段更接近目标。六脉波每输出半周只有 $3f_i/f_o$ 段，频率越高越难逼近正弦。常限于输入的三分之一至二分之一，50 Hz 时约取 20 Hz。

<figure class="fig-compact"><img src="/images/power-electronics/ch05/frequency.png" alt="05-2 p.17 输出频率与拼接段数 图1" /><figcaption>05-2 p.17 输出频率与拼接段数 图1</figcaption></figure>

精简版 p.36–46 中，六脉波单相输出电压边带为 $6kf_i\pm(2l+1)f_o$；输入电流频率为 $\lvert(6k\pm1)f_i\pm2lf_o\rvert$ 及 $\lvert f_i\pm2lf_o\rvert$，$k$ 为正整数，$l$ 从零起。三相合成输入时将 $2l$ 换为 $6l$。

每相正反各六管，三相共 $3\times2\times6=36$ 管。输出星接共点时进线用独立变压器隔离；共交流进线时负载各相绕组须独立。三相参考同时加同一直流偏置或三次交流零序分量，线电压相减时抵消，可让工作组减小触发延迟、提高输入功率因数和电压利用率。

## 本章作业与解析

下列 05-1、05-2 题号采用 PDF 页码。未标色的选择题按前文电路条件推导。

### 05-1 p.8：220 V、0.8 Ω、60°，求功率、波形及功率因数。

<details>
<summary>标准答案与解析</summary>

正半周 60° 至 180° 跟随电源，负半周 240° 至 360° 跟随，其余为零。代入第一式得 197.33 V，平方除电阻得 48672.18 W，除电源电压得 0.8969，缺角造成畸变。

</details>

### 05-1 p.14：阻感移相下限是零、90° 还是阻抗角？

<details>
<summary>标准答案与解析</summary>

D。取阻抗角至 180°，更早触发无法保证对称调节。

</details>

### 05-1 p.15：220 V、314 rad/s、0.7 Ω 串 0.6 Ω 感抗，求范围、有效值、最大电流及阻断峰值。

<details>
<summary>标准答案与解析</summary>

用第二节阻感有效值式，起点 $\arctan(0.6/0.7)=40.60^\circ$，终点 180°。导通角 180° 时 $220/\sqrt{0.7^2+0.6^2}=238.62$ A；关断耐压按 $220\sqrt2=311.13$ V。

</details>

### 05-1 p.17：单相全控桥交流侧有哪些谐波？

<details>
<summary>标准答案与解析</summary>

A。半波反对称保留奇次，六脉波规律用于三相桥。

</details>

### 05-1 p.21：三线星接触发顺序是否同三相桥？

<details>
<summary>标准答案与解析</summary>

A。按正负组交替，每次推进 60°。

</details>

### 05-1 p.23：单相有奇次、谐波总体衰减、三相三线与全控桥同次数，如何选？

<details>
<summary>标准答案与解析</summary>

ABC。半波对称消偶次，三线再消三倍次。衰减描述频谱总体趋势。

</details>

### 05-1 p.34：交流斩控与直流斩波是否都能保持逐脉冲等占空比？

<details>
<summary>标准答案与解析</summary>

A。固定工作点下通断比可恒定，交流脉冲高度随瞬时输入变化。

</details>

### 05-2 p.4：间接变频需要哪些基本环节？

<details>
<summary>标准答案与解析</summary>

整流先形成直流，经滤波储能后由逆变桥重新合成交流。

</details>

### 05-2 p.13：图中第三至第四时刻谁导通，能量流向哪里？

<details>
<summary>标准答案与解析</summary>

电流在零轴下方，反组导通。电压也为负，乘积为正，反组整流向负载送能。

</details>

### 05-2 p.22：三相桥式三相输出至少需几管？

<details>
<summary>标准答案与解析</summary>

D。每相两桥各六管，共 36 管。

</details>

### 05-2 p.23：调压是否变频、交交能否兼调幅、直接与间接范围是否一致、调功与调压目的是否一致？

<details>
<summary>标准答案与解析</summary>

B。交交换组时可改变控制角。调压保频，直接变频受段数限制，调功控制跨周期平均功率。

</details>
