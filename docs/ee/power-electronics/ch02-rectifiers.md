# 第 2 章 交流–直流（AC–DC）变换：可控整流与有源逆变

> **参考资料**：[《02-1_第2章_整流概述与单相可控整流》PDF p.1–49](https://drive.google.com/file/d/1j1TMGYnQ-C0iwhEbwxWEfLDD6FCKhQwU/view) · [《02-2_第2章_三相可控整流》PDF p.1–61](https://drive.google.com/file/d/1WZMW-bzz2iI4tGu-78KecN8z-c75bsQa/view) · [《02-3_第2章_变压器漏感与电容滤波》PDF p.1–23](https://drive.google.com/file/d/1ZzQHNK4P1l4VWHBVUVdGuZRMjKl0ydMt/view) · [《02-4_第2章_谐波与功率因数》PDF p.1–30](https://drive.google.com/file/d/1UeIcz42258-EVZufalkRbJozHBb-1iTX/view) · [《02-5_第2章_多重化与有源逆变》PDF p.1–27](https://drive.google.com/file/d/1S5yxm_Yt2KeE-bp86Ac1ZrPNv3ycu2Z3/view) · [王鲁杨《电力电子技术》（第 2 版）§2.1–2.8（PDF p.62–108）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)  
> **考纲定位**：熟练掌握单/三相相控整流波形分析、测量点判别、$U_d$ 与器件电流推导、漏感换相压降 $\Delta U_d$ 与重叠角 $\gamma$、网侧谐波与功率因数双因子分解、多重化及有源逆变 $\beta_{\min}$ 约束

本章是全书篇幅最长、计算题与波形识图题最密集的核心章节。一切相控整流电路遵循同一套分析闭环：**由拓扑与触发脉冲定开关导通顺序 $\rightarrow$ 绘出 $u_d, i_d, i_{VT}, i_2, u_{VT}$ 波形 $\rightarrow$ 积分求平均与有效电量 $\rightarrow$ 核定器件定额与网侧电能质量**。全文设变压器二次侧相电压有效值为 $U_2$，工频角频率为 $\omega = 2\pi f$。

## 1. 整流电路概述与基本角定义

按所用器件与控制方式，整流分为**不可控整流**（二极管）、**相控整流**（晶闸管，靠改变触发脉冲相位调压）与**斩控/PWM 整流**（IGBT 等全控器件，可实现单位功率因数与双向能量流）。

- <span class="hl-term">自然换相点</span>：若将电路中晶闸管全部换作理想二极管，各管自然导通换相的时刻（单相为电源过零点，三相为相邻相电压交点）。<mark>触发延迟角（控制角）$\alpha$ 必须以自然换相点为起点计量</mark>。
- <span class="hl-term">导通角 $\theta$</span>：单个晶闸管在一个电源周期（$2\pi$）内实际处于通态的电角度。
- **移相范围**：控制角 $\alpha$ 可使直流输出电压平均值 $U_d$ 从最大值平滑调至 $0$ 的变化范围。

[《02-1_第2章_整流概述与单相可控整流》PDF p.3–11](https://drive.google.com/file/d/1j1TMGYnQ-C0iwhEbwxWEfLDD6FCKhQwU/view)

## 2. 单相可控整流电路

### 2.1 单相半波可控整流

设二次侧电压 $u_2 = \sqrt{2} U_2 \sin\omega t$，自然换相点在 $\omega t = 0$。

1. **电阻性负载**：仅在 $\omega t \in [\alpha, \pi]$ 导通，$\theta = \pi - \alpha$，移相范围 $0^\circ\text{–}180^\circ$：
   $$
   U_d = \frac{1}{2\pi}\int_{\alpha}^{\pi}\sqrt{2}U_2\sin\omega t\,\mathrm{d}(\omega t)
       = \frac{\sqrt{2}U_2}{2\pi}(1 + \cos\alpha)
       = 0.45\,U_2\frac{1+\cos\alpha}{2}.
   $$
   晶闸管承受最大正向电压与最大反向电压均为 $\sqrt{2} U_2$。
2. **阻感性负载（无续流二极管）**：$\omega t = \pi$ 处 $u_2$ 过零变负，但电感磁能阻止电流突变，电感感应电动势 $u_L = L\frac{\mathrm{d}i_d}{\mathrm{d}t}$ 维持晶闸管继续正偏导通，直至电感储能释放完毕、$i_d$ 归零为止。期间 $u_d = u_2 < 0$（直流侧向交流侧回馈能量），导通角 $\theta > \pi - \alpha$，输出平均电压 $U_d$ 显著下降；若 $\omega L \gg R$，甚至会出现 $u_d$ 正负面积接近相等而无法有效输出直流。
3. **阻感性负载加装 <span class="hl-term">续流二极管</span> $V_{\mathrm{DR}}$**：在负载两端反并联 $V_{\mathrm{DR}}$（图 2-1）。一旦 $u_2$ 过零变负，$V_{\mathrm{DR}}$ 立即承受正向电压导通并把负载电压钳位为 $u_d = 0$，同时负的 $u_2$ 经 $V_{\mathrm{DR}}$ 直接加在晶闸管 $V$ 两端使其可靠反偏关断。

<figure>

![单相半波带阻感负载加装续流二极管的电路及各点波形](/images/power-electronics/ch02/single-phase-half-freewheel.png)

<figcaption>图 2-1　单相半波带阻感负载加续流二极管（VDR）的电路与工作波形（图 2-6）。来源 《02-1_第2章_整流概述与单相可控整流》，PDF p.24。</figcaption>
</figure>

- 加装 $V_{\mathrm{DR}}$ 后的重要结论（大电感 $i_d \approx I_d$ 平直时）：
  - $u_d$ 负面积完全消除，$U_d = 0.45 U_2 \frac{1+\cos\alpha}{2}$ 恢复与阻性负载相同，移相范围 $0^\circ\text{–}180^\circ$；
  - 晶闸管导通角 $\theta_V = \pi - \alpha$，续流二极管导通角 $\theta_{\mathrm{VD}} = \pi + \alpha$；
  - 晶闸管电流平均值 $I_{dV} = \frac{\pi-\alpha}{2\pi}I_d$、有效值 $I_V = \sqrt{\frac{\pi-\alpha}{2\pi}}I_d$；续流管电流平均值 $I_{d\mathrm{VD}} = \frac{\pi+\alpha}{2\pi}I_d$、有效值 $I_{\mathrm{VD}} = \sqrt{\frac{\pi+\alpha}{2\pi}}I_d$。

> **工程局限**：单相半波电路脉动大，且变压器二次侧仅流过单向脉动电流，含有严重直流分量，会引起变压器铁心**直流磁化**（饱和发热），故仅用于极小功率场合。

### 2.2 单相桥式全控整流电路

四个晶闸管构成全控桥（$V_1, V_4$ 为正半周对角桥臂，$V_2, V_3$ 为负半周对角桥臂），两组触发脉冲相差 $180^\circ$，变压器二次侧电流正负对称、无直流磁化。

1. **电阻性负载**：每半周期在 $[\alpha, \pi]$ 导通，脉波数 $m=2$，移相范围 $0^\circ\text{–}180^\circ$：
   $$
   U_d = \frac{1}{\pi}\int_{\alpha}^{\pi}\sqrt{2}U_2\sin\omega t\,\mathrm{d}(\omega t)
       = \frac{\sqrt{2}U_2}{\pi}(1 + \cos\alpha)
       = 0.9\,U_2\frac{1+\cos\alpha}{2}.
   $$
   晶闸管电流均值 $I_{dV} = \frac{1}{2}I_d$、有效值 $I_V = \frac{1}{\sqrt{2}}I$（$I$ 为负载电流有效值）；<span class="hl-warn">电阻性负载断流期间由两个串联的关断管平分正向电源电压，故单管承受最高正向电压为 $\frac{\sqrt{2}}{2}U_2$，最高反向电压为 $\sqrt{2}U_2$</span>。

2. **阻感性负载（$L$ 足够大，电流连续平直 $i_d \approx I_d$）**：
   $u_2$ 过零变负后，原导通对管（如 $V_1, V_4$）受大电感续流作用继续导通，直到 $\omega t = \pi + \alpha$ 触发另一对管（$V_2, V_3$）导通，负的 $u_2$ 立即加在 $V_1, V_4$ 两端使其强迫反偏关断完成**换流**（图 2-2）。每对管严格导通 $180^\circ$，移相范围缩为 <mark>$0^\circ\text{–}90^\circ$</mark>：
   $$
   U_d = \frac{1}{\pi}\int_{\alpha}^{\pi+\alpha}\sqrt{2}U_2\sin\omega t\,\mathrm{d}(\omega t)
       = \frac{2\sqrt{2}}{\pi}U_2\cos\alpha
       = 0.9\,U_2\cos\alpha.
   $$
   此时 $I_{dV} = \frac{1}{2}I_d$，$I_V = \frac{1}{\sqrt{2}}I_d$，变压器二次电流 $i_2$ 为幅值 $\pm I_d$ 的对称方波（有效值 $I_2 = I_d$），<span class="hl-warn">晶闸管承受的最高正向与最高反向电压均为 $\sqrt{2} U_2$</span>（因另一对管始终导通，全部电源电压直接加在关断管上）。

<figure>

![单相桥式全控整流电路带大电感阻感负载的全套电压电流波形](/images/power-electronics/ch02/single-phase-bridge-rl-waves.png)

<figcaption>图 2-2　单相桥式全控整流带大电感阻感负载工作波形（图 2-13）。来源 《02-1_第2章_整流概述与单相可控整流》，PDF p.33。</figcaption>
</figure>

3. **反电动势负载（蓄电池、直流电动机）**：
   - **无平波电抗器时**：仅当 $|u_2| > E$ 晶闸管才承受正偏电压；当 $|u_2|$ 降至 $E$ 时电流 $i_d = (|u_2|-E)/R$ 提前归零关断，定义**停止导电角（提前关断角）** $\delta = \arcsin\left(\frac{E}{\sqrt{2}U_2}\right)$。此时要求触发角 $\alpha \ge \delta$（否则脉冲到来时管子反偏无法触发），且电流断续、峰值极大。
   - **串联足够大平波电抗器 $L$ 使电流连续时**：$u_d$ 波形与大电感阻感负载完全相同，$U_d = 0.9\,U_2\cos\alpha$，直流平均电流为：
     $$
     I_d = \frac{U_d - E}{R}.
     $$

::: info 拓展补充：单相桥式半控整流与「失控」现象
2026 年授课课件与王鲁杨教材 §2.2 正文重点讲授单相半波与单相全控桥；在综合练习与行业应用中常遇到**单相桥式半控整流**（两只晶闸管 + 两只二极管）。带阻感负载时，电源过零变负后同桥臂的晶闸管与二极管天然构成续流回路，故 $u_d$ 不出现负值，$U_d = 0.9 U_2 \frac{1+\cos\alpha}{2}$，移相范围 $0^\circ\text{–}180^\circ$。但若突发撤去触发脉冲或 $\alpha$ 突增至 $180^\circ$，在大电感作用下已导通晶闸管在每个正半周持续续流无法关断，引起**失控现象**——工程中在负载两端**并联一只续流二极管 $V_{\mathrm{DR}}$** 即可彻底消除失控。
:::

[《02-1_第2章_整流概述与单相可控整流》PDF p.12–47](https://drive.google.com/file/d/1j1TMGYnQ-C0iwhEbwxWEfLDD6FCKhQwU/view) · [王鲁杨《电力电子技术》（第 2 版）§2.2（PDF p.62–71）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 3. 三相可控整流电路

大功率直流负荷普遍采用三相供电以提高脉波数、降低纹波并实现电网三相平衡。三相相电压 $u_a = \sqrt{2}U_2\sin\omega t$，$u_b, u_c$ 依次滞后 $120^\circ$。

### 3.1 三相半波可控整流（共阴极接法）

- **自然换相点**：三相相电压正半周交点，位于 $\omega t = 30^\circ, 150^\circ, 270^\circ$（间隔 $120^\circ$）。共阴极组总是**阳极电位最高的一相**在受触发后导通，并立即给其余两管施加反向线电压（如 $V_1$ 导通时 $u_{V2} = u_b - u_a = u_{ba}$）使其关断。
- **临界连续角与输出电压推导**：
  - **电阻性负载**：当 $\alpha \le 30^\circ$ 时 $u_d$ 始终大于零、电流连续，每管导通 $120^\circ$：
    $$
    U_d = \frac{1}{2\pi/3}\int_{\frac{\pi}{6}+\alpha}^{\frac{5\pi}{6}+\alpha}\sqrt{2}U_2\sin\omega t\,\mathrm{d}(\omega t)
        = \frac{3\sqrt{6}}{2\pi}U_2\cos\alpha
        = 1.17\,U_2\cos\alpha \quad (\alpha \le 30^\circ).
    $$
    当 $30^\circ < \alpha \le 150^\circ$ 时，相电压在 $\omega t = \pi$ 提前过零，电流断续，积分上限变为 $\pi$：
    $$
    U_d = \frac{3}{2\pi}\int_{\frac{\pi}{6}+\alpha}^{\pi}\sqrt{2}U_2\sin\omega t\,\mathrm{d}(\omega t)
        = \frac{3\sqrt{2}}{2\pi}U_2\left[1 + \cos\left(\alpha + \frac{\pi}{6}\right)\right]
        = 0.675\,U_2\left[1 + \cos\left(\alpha + 30^\circ\right)\right] \quad (30^\circ < \alpha \le 150^\circ).
    $$
    移相范围为 $0^\circ\text{–}150^\circ$。
  - **阻感性负载（$L$ 足够大，电流连续）**：即使 $\alpha > 30^\circ$ 出现 $u_d < 0$ 段，电感续流仍维持每管导通 $120^\circ$（图 2-3），故 <mark>$U_d = 1.17\,U_2\cos\alpha$ 在整个移相范围 $0^\circ\text{–}90^\circ$ 均成立</mark>。
- **电流与耐压**：电流连续时，晶闸管与变压器二次绕组电流相同，$I_{dV} = \frac{1}{3}I_d$，$I_V = I_2 = \frac{1}{\sqrt{3}}I_d$；晶闸管承受最大正/反向电压均为线电压峰值 $\sqrt{6} U_2 = 2.45\,U_2$。
- **共阳极接法**：自然换相点位于三相相电压**负半周交点**，总是阴极电位最低的一相导通，$u_d$ 为负半周包络线。注意三相半波无论共阴还是共阳，二次侧均有直流分量，存在**变压器直流磁化**问题。

<figure>

![三相半波可控整流带大电感阻感负载的电压电流及管压降波形](/images/power-electronics/ch02/three-phase-half-rl-waves.png)

<figcaption>图 2-3　共阴极三相半波可控整流带阻感负载工作波形（<i>u</i><sub>d</sub>, <i>i</i><sub>a</sub>, <i>i</i><sub>b</sub>, <i>i</i><sub>c</sub>, <i>i</i><sub>d</sub>, <i>u</i><sub>V1</sub>）。来源 《02-2_第2章_三相可控整流》，PDF p.13。</figcaption>
</figure>

### 3.2 三相桥式全控整流电路（工业主力）

由共阴极组（$V_1, V_3, V_5$，接直流正端 $d_1$）与共阳极组（$V_4, V_6, V_2$，接直流负端 $d_2$）串联而成（图 2-4）。

<figure>

![三相桥式全控整流主电路原理图](/images/power-electronics/ch02/three-phase-bridge-circuit.png)

<figcaption>图 2-4　三相桥式全控整流电路原理图（图 2-27）。来源 王鲁杨《电力电子技术》（第 2 版）§2.3.2，印刷 p.68 / PDF p.78（对应课件 《02-2》 p.26）。</figcaption>
</figure>

<div class="hl-key">

**三相桥式全控整流四项基本运行规律**：
1. **双管同时导通**：任一时刻共阴极组、共阳极组必须各有一只**不同相**的晶闸管导通，构成 6 个导通区间，依次为 $(V_1,V_6) \to (V_1,V_2) \to (V_3,V_2) \to (V_3,V_4) \to (V_5,V_4) \to (V_5,V_6)$；
2. **触发脉冲顺序与要求**：按 $V_1 \to V_2 \to V_3 \to V_4 \to V_5 \to V_6$ 顺序依次滞后 **$60^\circ$**（同组相邻差 $120^\circ$，同相上下桥臂如 $V_1$ 与 $V_4$ 差 $180^\circ$）。<span class="hl-warn">为保证合闸启动或电流断续时两管能同时导通，必须采用宽脉冲（宽度 $60^\circ\text{–}120^\circ$）或双窄脉冲（主脉冲后隔 $60^\circ$ 补发一次脉冲）</span>；
3. **6 脉波线电压包络**：$u_d = u_{d1} - u_{d2}$，每周期脉动 $6$ 次，每 $60^\circ$ 切换一段线电压，最低次谐波升至 6 次（$300\,\mathrm{Hz}$）；
4. **无直流磁化**：每相二次电流在正、负半周各导通 $120^\circ$，正负对称，直流分量为零。

</div>

- **核心定量公式推导**：
  - **电阻性负载**：临界连续角为 $\alpha = 60^\circ$（图 2-5）。
    - $\alpha \le 60^\circ$（电流连续）：每 $60^\circ$ 积分一段线电压（有效值 $\sqrt{3}U_2$，峰值 $\sqrt{6}U_2$），共阴与共阳输出均值叠加恰为三相半波的 2 倍：
      $$
      U_d = \frac{1}{\pi/3}\int_{\frac{\pi}{3}+\alpha}^{\frac{2\pi}{3}+\alpha}\sqrt{6}U_2\sin\omega t\,\mathrm{d}(\omega t)
          = \frac{3\sqrt{6}}{\pi}U_2\cos\alpha
          = 2.34\,U_2\cos\alpha \quad (\alpha \le 60^\circ).
      $$
    - $60^\circ < \alpha \le 120^\circ$（电流断续，线电压在 $\pi$ 处提前过零）：
      $$
      U_d = \frac{3}{\pi}\int_{\frac{\pi}{3}+\alpha}^{\pi}\sqrt{6}U_2\sin\omega t\,\mathrm{d}(\omega t)
          = 2.34\,U_2\left[1 + \cos\left(\alpha + 60^\circ\right)\right] \quad (60^\circ < \alpha \le 120^\circ).
      $$
    - 自检技巧：$\alpha = 60^\circ$ 时两式均给出 $U_d = 1.17\,U_2$；移相范围 $0^\circ\text{–}120^\circ$。
  - **阻感性负载（$L$ 足够大，电流连续）**：在全部移相范围 <mark>$0^\circ\text{–}90^\circ$</mark> 内恒有 $U_d = 2.34\,U_2\cos\alpha$。
  - **电流与电压定额（电流连续平直 $I_d$）**：
    - 每只晶闸管每周期导通 $120^\circ$：$I_{dV} = \frac{1}{3}I_d$，$I_V = \frac{1}{\sqrt{3}}I_d$；
    - 变压器二次相电流 $i_a = i_{V1} - i_{V4}$ 为正负各宽 $120^\circ$ 的方波，有效值 <mark>$I_2 = \sqrt{\frac{2}{3}}\,I_d \approx 0.816\,I_d$</mark>（易与单管有效值 $I_d/\sqrt{3}$ 混淆，计算时需严格区分单管电流与变压器二次绕组电流）；
    - 晶闸管承受最大正/反向电压为线电压峰值 $\sqrt{6}\,U_2 = 2.45\,U_2$。

<figure>

![三相全控桥带电阻负载在临界角 α=60° 时的全套波形](/images/power-electronics/ch02/three-phase-bridge-alpha60.png)

<figcaption>图 2-5　三相桥式全控整流带电阻负载 <i>α</i> = 60° 临界连续工作波形（含双窄脉冲 <i>u</i><sub>g1</sub>、<i>u</i><sub>d</sub>、<i>u</i><sub>V1</sub>、<i>i</i><sub>V1</sub>、<i>i</i><sub>a</sub>）。来源 《02-2_第2章_三相可控整流》，PDF p.34。</figcaption>
</figure>

### 3.3 整流波形与电压/电流测量点判别方法

课程分析与实验中常给出同一电路不同测点的数幅示波器波形，要求反推各波形对应的物理量与控制角 $\alpha$。依据以下「四步识图法」可实现准确判别：

| 待判物理量 | 波形典型特征（大电感电流连续工况） | 与相邻测点的本质区分 |
| :--- | :--- | :--- |
| **直流输出电压 $u_d$** | 全周期连续脉动，**无恒零平段**；单相桥 2 脉波（宽 $180^\circ$），三相半波 3 脉波（宽 $120^\circ$），三相全控桥 **6 脉波（每 $60^\circ$ 一段线电压）** | 若出现 $3$ 脉波且每段宽 $120^\circ$，则是三相桥单组输出 $u_{d1}$（共阴对中性点）或三相半波 $u_d$，而非三相桥总输出 $u_d$ |
| **单管两端电压 $u_{VT}$** | 必有一段**严格恒为零的导通平段**（单相桥占 $180^\circ$；三相半波/三相桥均占 **$120^\circ$**），其余 $180^\circ$ 或 **$240^\circ$ 关断段**由两段线电压（三相）或电源电压（单相）拼接而成，存在突变阶跃 | <span class="hl-warn">零段与非零段宽度比 = $120^\circ : 240^\circ = 1:2$</span>，这是三相整流管压降 $u_{VT}$ 的典型识别特征 |
| **单管电流 $i_{VT}$** | **单极性**脉冲（恒 $\ge 0$），每周期导通一次（单相桥宽 $180^\circ$，三相桥宽 $120^\circ$） | 仅取正值，无负半周 |
| **变压器二次相电流 $i_2$（$i_a$）** | 桥式电路中为**正负对称双极性方波**（单相桥正负各 $180^\circ$；三相桥正负各 $120^\circ$、中间有 $60^\circ$ 零休段），直流分量为 $0$ | 单相/三相半波电路中 $i_2 = i_{VT}$ 仅单向；桥式电路中 $i_a = i_{V1} - i_{V4}$ 必双向对称 |

> **从 $u_d$ 波形直接读取控制角 $\alpha$**：以**自然换相点**为 $0^\circ$ 参考线，量取 $u_d$ 向上跳变前沿落后于该交点的角度即得 $\alpha$；特殊工况判别——三相全控桥带大电感负载时，若 $u_d$ 每段线电压末尾**恰好跌至零点**，可直接判定 $\alpha = 60^\circ$；若正负面积相等（均值 $U_d=0$），则 $\alpha = 90^\circ$；若整个 $u_d$ 均在横轴下方，则已进入有源逆变区（$\alpha > 90^\circ$）。

[《02-2_第2章_三相可控整流》PDF p.2–55](https://drive.google.com/file/d/1WZMW-bzz2iI4tGu-78KecN8z-c75bsQa/view) · [王鲁杨《电力电子技术》（第 2 版）§2.3（PDF p.71–82）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 4. 变压器漏感影响与电容滤波不可控整流

### 4.1 换相重叠角 $\gamma$ 与换相压降 $\Delta U_d$

实际整流变压器每相存在折算至二次侧的等效漏感 $L_B$（漏抗 $X_B = \omega L_B = 2\pi f L_B$）。因电感电流不能突变，相间换相无法瞬时完成，而是经历一段两相同时导通的过渡期，对应电角度称为 <span class="hl-term">换相重叠角</span> $\gamma$（图 2-6）。

<figure>

![考虑变压器漏感时三相半波电路的换相重叠角 γ、电压缺口与相电流波形](/images/power-electronics/ch02/commutation-overlap-wave.png)

<figcaption>图 2-6　考虑变压器漏感时的换相过程、<i>u</i><sub>d</sub> 缺口与重叠角 <i>γ</i>（图 2-38）。来源 王鲁杨《电力电子技术》（第 2 版）§2.4，印刷 p.74 / PDF p.84（对应课件 《02-3》 p.6）。</figcaption>
</figure>

**核心公式推导（以三相半波 $a \to b$ 换相为例）**：
1. 换相期间 $V_1, V_2$ 同时导通，$i_a + i_b = I_d$，设换相环流 $i_k = i_b$（从 $0$ 升至 $I_d$），则 $i_a = I_d - i_k$，故 $\frac{\mathrm{d}i_a}{\mathrm{d}t} = -\frac{\mathrm{d}i_k}{\mathrm{d}t}$；
2. 回路方程：$u_a - L_B\frac{\mathrm{d}i_a}{\mathrm{d}t} = u_b - L_B\frac{\mathrm{d}i_b}{\mathrm{d}t} = u_d$，两式相加除以 $2$ 得换相期间输出电压恰好取两相中值：
   $$
   u_d = \frac{u_a + u_b}{2} \quad \text{（即图中 } u_d \text{ 缺口的由来）}；
   $$
   两式相减得换相环流微分方程：
   $$
   u_b - u_a = 2L_B\frac{\mathrm{d}i_k}{\mathrm{d}t} \implies \mathrm{d}i_k = \frac{u_b - u_a}{2L_B}\,\mathrm{d}t = \frac{\sqrt{6}U_2}{2X_B}\sin\left(\omega t - \frac{5\pi}{6}\right)\mathrm{d}(\omega t).
   $$
3. **换相压降 $\Delta U_d$**：每次换相损失的伏秒面积为 $\int(u_b - u_d)\,\mathrm{d}(\omega t) = \int_0^{I_d} \omega L_B\,\mathrm{d}i_k = X_B I_d$。一周期共换相 $m$ 次（单相桥 $m=2$，三相半波 $m=3$，三相全控桥 $m=6$），故通用换相压降为：
   $$
   \Delta U_d = \frac{m X_B}{2\pi}I_d, \qquad
   U_d = U_d' - \Delta U_d = U_d' - \frac{m X_B}{2\pi}I_d.
   $$
   等效电路见图 2-7——<mark>换相过程在直流侧等效于串联了一只阻值为 $R_{\text{comm}} = \frac{m X_B}{2\pi}$ 的等效电阻（但该电阻不消耗有功功率，能量以无功形式在漏感与电源间往返）</mark>。

<figure>

![考虑变压器漏感后直流侧串联等效换相电阻 mXB/2π 的等效电路](/images/power-electronics/ch02/commutation-equiv-circuit.png)

<figcaption>图 2-7　考虑变压器漏感的整流电路直流等效电路（图 2-39）。来源 《02-3_第2章_变压器漏感与电容滤波》，PDF p.8。</figcaption>
</figure>

4. **换相重叠角 $\gamma$ 的计算方程**：对 $\mathrm{d}i_k$ 从 $\frac{5\pi}{6}+\alpha$ 积分至 $\frac{5\pi}{6}+\alpha+\gamma$（对应 $i_k: 0 \to I_d$）：
   $$
   \cos\alpha - \cos(\alpha + \gamma) = \frac{2 X_B I_d}{\sqrt{6} U_2} \quad \text{（三相半波与三相全控桥通用实用式）}.
   $$

::: warning 教材通用式（2-50）在三相桥中的应用口径辨析
王鲁杨教材式（2-50）写作 $\cos\alpha - \cos(\alpha+\gamma) = \frac{X_B I_d}{\sqrt{2}U_2\sin(\pi/m)}$，该式推导背景是 **$m$ 相半波电路**（取 $m=3$ 时 $\sqrt{2}\sin(\pi/3)=\sqrt{6}/2$，即 $\frac{2X_B I_d}{\sqrt{6}U_2}$）。对于**三相桥式全控整流**，尽管脉波数 $m=6$（故 $\Delta U_d = \frac{6X_B}{2\pi}I_d = \frac{3}{\pi}X_B I_d$），但每次换相仍发生在单个三相半波组内部、驱动换相的电压仍是线电压 $\sqrt{6}U_2$，因此 <span class="hl-warn">三相桥求 $\gamma$ 必须使用 $\cos\alpha - \cos(\alpha+\gamma) = \frac{2X_B I_d}{\sqrt{6}U_2}$</span>（与课件 《02-3》 例 2-4 结果 $\gamma=4.723^\circ$ 及 《02-5》 p.21「三相桥实用形态」完全一致）。切勿盲目将 $m=6$ 代入 $\sin(\pi/m)$。
:::

- **漏感对整流电路的五方面影响**：（1）输出电压平均值降低 $\Delta U_d$；（2）直流输出特性变软；（3）引起换相重叠角 $\gamma$（$I_d$ 越大、$X_B$ 越大、或 $\alpha \le 90^\circ$ 内 $\alpha$ 越小，则 $\gamma$ 越大）；（4）产生换相电压缺口与高频干扰；（5）有源逆变时缩小允许的逆变工作范围（增大 $\beta_{\min}$）。

### 4.2 电容滤波的不可控整流电路

多级变流器（如变频器前端、开关电源输入级）常采用二极管桥 + 直流母线大电解电容 $C$ 滤波。其工作状态由无量纲时间常数 **$\omega R C$** 唯一决定：
- 仅当电源电压瞬时值高于电容电压时二极管导通充电，电流呈窄而高的**尖顶脉冲**（导通角 $\theta$ 随 $\omega R C$ 增大而急剧缩小，网侧电流畸变严重、功率因数低）；
- 空载（$R=\infty$）时 $U_d = \sqrt{2} U_2$；负载加重后 $U_d$ 逐步回落，纯电阻重载（$C \to 0$）时趋近于 $0.9 U_2$（单相桥）或 $2.34 U_2$（三相桥）。工程中常在直流侧串入小电抗器以抑制合闸与稳态尖峰冲击电流。

[《02-3_第2章_变压器漏感与电容滤波》PDF p.2–22](https://drive.google.com/file/d/1ZzQHNK4P1l4VWHBVUVdGuZRMjKl0ydMt/view) · [王鲁杨《电力电子技术》（第 2 版）§2.4–2.5（PDF p.83–88）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 5. 整流电路的谐波与功率因数分析

### 5.1 交流侧特征谐波与直流侧输出谐波

在理想正弦电源、大电感平直电流 $I_d$ 条件下，对网侧非正弦周期电流与直流侧脉动电压分别作傅里叶分解，可归纳出必须牢记的**两套次数规律**：

| 电路类型 | 脉波数 <i>m</i> | 交流侧特征谐波次数（<mark><i>n</i> = <i>mk</i> ± 1</mark>） | 交流侧基波电流有效值 <i>I</i><sub>1</sub> 与总有效值 <i>I</i> | 直流侧输出电压谐波次数（<mark><i>n</i> = <i>mk</i></mark>） |
| :--- | :---: | :--- | :--- | :--- |
| **单相桥式全控** | $2$ | $n = 2k \pm 1 = 3, 5, 7, 9, \dots$（全部奇次，含 3 倍次） | $I_1 = \frac{2\sqrt{2}}{\pi}I_d$，$I = I_d$ | $2, 4, 6, \dots$（偶次） |
| **三相桥式全控** | $6$ | $n = 6k \pm 1 = 5, 7, 11, 13, \dots$（**不含 3 倍次**） | $I_1 = \frac{\sqrt{6}}{\pi}I_d$，$I = \sqrt{\frac{2}{3}}I_d$ | $6, 12, 18, \dots$ |
| **12 脉波二重整流** | $12$ | $n = 12k \pm 1 = 11, 13, 23, 25, \dots$（**消除 5、7 次**） | 5、7、17、19 次在变压器原边相互抵消 | $12, 24, 36, \dots$ |

- **幅值反比规律**：上述理想方波/阶梯波各次谐波有效值与次数成反比，即 $I_n = \frac{I_1}{n}$。
- **总谐波畸变率（THD）**：$\mathrm{THD}_i = \frac{\sqrt{\sum_{n=2}^{\infty} I_n^2}}{I_1} = \frac{\sqrt{I^2 - I_1^2}}{I_1}$。
- **直流侧纹波系数**：$r_u = \frac{U_a}{U_d}$，其中 $U_a = \sqrt{\sum_{n=1}^{\infty} U_n^2}$ 为输出电压中全部交流分量（教材口径包含基波 $U_1$ 及各次谐波）的总有效值。脉波数 $m$ 越高，$r_u$ 越小、滤波越容易。

### 5.2 功率因数双因子拆解与畸变功率 $D$

在正弦电源电压（有效值 $U$）与非正弦网侧电流（有效值 $I$，基波有效值 $I_1$，基波滞后电压相角 $\varphi_1$）下，只有同频基波电流才产生平均有功功率 $P = U I_1 \cos\varphi_1$，而视在功率 $S = U I$。由此得到**功率因数双因子公式**：

$$
\lambda = \frac{P}{S} = \frac{U I_1 \cos\varphi_1}{U I} = \underbrace{\frac{I_1}{I}}_{\text{基波因数 }\nu} \cdot \underbrace{\cos\varphi_1}_{\text{位移因数}}
= \nu\cos\varphi_1, \qquad
\nu = \frac{1}{\sqrt{1 + \mathrm{THD}_i^2}}.
$$

- **相控整流重要结论**（大电感忽略漏感时，基波滞后角 $\varphi_1 = \alpha$）：
  - 单相全控桥：$\nu = \frac{2\sqrt{2}}{\pi} \approx 0.900$，$\lambda = 0.900\cos\alpha$；
  - 三相全控桥：$\nu = \frac{3}{\pi} \approx 0.955$，$\lambda = 0.955\cos\alpha$（因不含 3 倍次谐波，同等 $\alpha$ 下总功率因数比单相桥高约 $6\%$）。
- **视在功率三元分解**：引入由谐波电流引起的 <span class="hl-term">畸变功率</span> $D = U\sqrt{\sum_{n=2}^{\infty} I_n^2}$ 与基波无功功率 $Q = U I_1 \sin\varphi_1$，满足三维勾股关系：
  $$
  S^2 = P^2 + Q^2 + D^2.
  $$

::: warning 三对易混概念辨析（《02-4》p.30 总结）
1. **$mk \pm 1$ vs $mk$**：交流侧特征谐波是脉波数整倍数少 $1$ 或多 $1$（如 6 脉波对应 $5, 7, 11, 13$ 次）；直流侧电压谐波是脉波数整倍数（$6, 12, 18$ 次）。
2. **$\lambda$ vs $\cos\varphi_1$**：仅在纯正弦电流（$\nu=1$）下 $\lambda = \cos\varphi_1$；相控整流中恒有 <span class="hl-warn">$\lambda < \cos\varphi_1$</span>，差额来源于谐波畸变分量。
3. **$Q$ vs $D$**：基波无功 $Q$ 可用并联电力电容器补偿；<span class="hl-warn">谐波畸变功率 $D$ 无法靠普通电容补偿</span>（反可能引发谐振），须借助多脉波多重化、无源/有源电力滤波器（APF）或 PWM 整流治理。
:::

[《02-4_第2章_谐波与功率因数》PDF p.3–30](https://drive.google.com/file/d/1UeIcz42258-EVZufalkRbJozHBb-1iTX/view) · [王鲁杨《电力电子技术》（第 2 版）§2.6（PDF p.89–96）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 6. 整流电路多重化与有源逆变

### 6.1 多重化整流（串联型 12 脉波）

将两台相同的三相全控桥分别由整流变压器的 **$\mathrm{Y}$ 接**与 **$\Delta$ 接**二次绕组供电，使两桥交流线电压幅值相等（变比相差 $\sqrt{3}$ 倍）且相位严格互差 **$30^\circ$**，再将直流输出端串联（适合特高压直流输电 HVDC 升压）或经平衡电抗器并联（适合大电流电解），即构成 **12 脉波二重整流电路**（图 2-8）。

<figure>

![采用 Y/Δ 移相 30° 变压器供电的串联型 12 脉波二重整流电路](/images/power-electronics/ch02/twelve-pulse-rectifier.png)

<figcaption>图 2-8　串联型 12 脉波二重整流电路（图 2-51）。来源 《02-5_第2章_多重化与有源逆变》，PDF p.3。</figcaption>
</figure>

- **消谐原理**：由于两桥电源移相 $30^\circ$，对于 $5$ 次和 $7$ 次谐波，相位差分别放大为 $5\times 30^\circ = 150^\circ$（加绕组反相折算等效 $180^\circ$ 反相）与 $7\times 30^\circ = 210^\circ$（折算反相），折算至变压器一次侧相加时**5、7、17、19 次谐波相互抵消**，交流侧仅保留 $12k \pm 1$ 次特征谐波，直流侧脉动周期缩短至 $30^\circ$。现代柔性直流输电已进一步从相控多重化演进为基于全控 IGBT 的**模块化多电平换流器（MMC）**。

### 6.2 有源逆变的工作原理与三大必要条件

将直流侧能量经可控变流器**送回交流电网**（由交流电网提供换相电压）的过程称为 <span class="hl-term">有源逆变</span>，典型场景包括直流电机再生制动、绕线异步电机串级调速与特高压直流输电受端换流站。

<div class="hl-key">

**有源逆变产生的三个必要条件（缺一不可）**：
1. **外部直流电动势条件**：直流侧必须存在直流电动势 $E$，且其极性须与晶闸管单向导通方向一致（即 $E$ 驱动电流 $I_d$ 仍沿正向流过晶闸管）；
2. **内部控制角与幅值条件**：<mark>控制角满足 $\alpha > 90^\circ$（使变流器直流侧平均电压 $U_d < 0$），且满足 $|E| > |U_d|$</mark>（保证净电压驱动能量从直流源 $E$ 流向交流网）；
3. **工程续流前提**：直流回路串有足够大的平波电抗器 $L$，保证电流连续。

</div>

> **核心概念辨析（$U_d$ 变负而非 $I_d$ 反向）**：因为晶闸管具有严格的单向导电性，<span class="hl-warn">从整流切换到有源逆变时，直流电流 $I_d$ 的方向始终保持不变</span>；实现能量从交流 $\to$ 直流翻转为直流 $\to$ 交流的唯一途径，是把 $\alpha$ 移过 $90^\circ$ 使**平均电压 $U_d$ 的极性反转**（由正变负）。

工程中常用 <span class="hl-term">逆变角 $\beta$</span> 描述逆变深度，定义为控制角 $\alpha$ 距 $180^\circ$ 的余角：

$$
\beta = \pi - \alpha \quad (\text{即 } \alpha + \beta = 180^\circ).
$$

图 2-9 给出了三相全控桥在 $\beta = 60^\circ, 45^\circ, 30^\circ$ 三种逆变角下的输出电压波形：$\beta$ 越小（$\alpha$ 越接近 $180^\circ$），$u_d$ 负得越深，$|U_d| = 2.34\,U_2\cos\beta$ 越大，回馈电网的功率越大。

<figure>

![三相桥式电路在逆变角 β=60°、45°、30° 三种工况下的有源逆变输出波形](/images/power-electronics/ch02/active-inverter-waves.png)

<figcaption>图 2-9　三相桥式全控电路有源逆变状态波形（<i>β</i> = 60°, 45°, 30°）。来源 《02-5_第2章_多重化与有源逆变》，PDF p.16。</figcaption>
</figure>

### 6.3 逆变颠覆与最小逆变角 $\beta_{\min}$ 的限制

若触发脉冲丢失、交流电网突发失压、或逆变角 $\beta$ 过小，会导致换相失败：本应关断的晶闸管未能关断或重新导通，使对应交流相电压进入正半周后与直流电源 $E$ **顺极性串联形成短路**，引发极大的短路电流烧毁装置——这一严重事故称为 <span class="hl-term">逆变颠覆（逆变失败）</span>（图 2-10）。

<figure>

![换相重叠角 γ 小于或大于逆变角 β 时导致换相成功与逆变颠覆的机理对比](/images/power-electronics/ch02/inversion-failure-beta.png)

<figcaption>图 2-10　换相重叠角 <i>γ</i> 对有源逆变的影响：<i>β</i> &gt; <i>γ</i> 换相成功与 <i>β</i> &lt; <i>γ</i> 逆变颠覆。来源 《02-5_第2章_多重化与有源逆变》，PDF p.19。</figcaption>
</figure>

::: danger 安全边界：最小逆变角 $\beta_{\min}$ 约束
逆变角 $\beta$ 实质上是「从开始换相到自然换相点 $p$ 之间可用于换相及施加反压恢复阻断的总角度窗口」。为防止逆变颠覆，必须限制触发脉冲不得进入 $\beta < \beta_{\min}$ 禁区（即 $\alpha_{\max} = 180^\circ - \beta_{\min}$）：
$$
\beta_{\min} = \delta + \gamma + \theta',
$$
其中：
- **$\delta = \omega t_q$**：晶闸管关断时间折算角（$t_q \approx 200\text{–}300\,\mu\mathrm{s}$ 时 $\delta \approx 4^\circ\text{–}5^\circ$）；
- **$\gamma$**：换相重叠角（由 $\cos(\beta - \gamma) - \cos\beta = \frac{2 X_B I_d}{\sqrt{6} U_2}$ 求得，随 $I_d$ 与 $X_B$ 增大而增大，典型 $15^\circ\text{–}20^\circ$）；
- **$\theta'$**：安全裕量角（计及触发脉冲不对称与电网波动，通常取约 $10^\circ$）。

工程中一般取 <mark>$\beta_{\min} = 30^\circ\text{–}35^\circ$</mark>（对应 $\alpha_{\max} \approx 145^\circ\text{–}150^\circ$）。
:::

[《02-5_第2章_多重化与有源逆变》PDF p.2–26](https://drive.google.com/file/d/1S5yxm_Yt2KeE-bp86Ac1ZrPNv3ycu2Z3/view) · [王鲁杨《电力电子技术》（第 2 版）§2.7–2.8（PDF p.97–104）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 7. 本章作业与解析

### 例 2-1（《02-2》p.52 波形与测量点判别综合题）：三相桥式全控整流五问

**题目**：三相桥式全控整流电路，已知变压器二次相电压 $U_2 = 100\,\mathrm{V}$，负载 $R = 3\,\Omega$，$L$ 值极大，实测电路与三幅电压波形如下图所示。试求：（1）三幅波形中哪幅是 $u_d$、哪幅是 $u_{T1}$？（2）描述二次侧相电流 $i_u$ 的波形特征；（3）此时控制角 $\alpha = ?$（4）求 $U_d, I_d, I_{dT}, I_T$；（5）指出晶闸管最大反向电压出现位置及数值。

<figure>

![三相桥式全控整流主电路及三幅待判别电压波形](/images/power-electronics/ch02/three-phase-bridge-probe-ex.png)

<figcaption>图 2-11　例 2-1 三相桥式全控整流主电路与待辨识的三幅电压波形。来源 《02-2_第2章_三相可控整流》，PDF p.52。</figcaption>
</figure>

**解**：
1. **测点识别**：
   - **第②幅为总输出电压 $u_d$**：每周期 6 个脉波（每 $60^\circ$ 一段线电压），无恒零平段；
   - **第③幅为晶闸管 $VT_1$ 两端电压 $u_{T1}$**：具有清晰的 $120^\circ$ 恒零导通段与 $240^\circ$ 非零关断段（宽度比 $1:2$）；
   - 第①幅为共阴极组对中性点电位 $u_{d1}$（3 脉波，每 $120^\circ$ 一段相电压）。
2. **二次电流 $i_u$ 波形**：因 $L$ 极大，$i_d \approx I_d$ 平直；$VT_1$ 导通 $120^\circ$ 时 $i_u = +I_d$，$VT_4$ 导通 $120^\circ$ 时 $i_u = -I_d$，其余两个 $60^\circ$ 区间为零，构成正负对称的 $120^\circ$ 双向方波，直流分量为 $0$。
3. **反推控制角 $\alpha$**：观察第②幅 $u_d$，每 $60^\circ$ 一段线电压恰好在区间末尾单调降为零点（即每个脉波起始于线电压过零前 $60^\circ$，滞后自然换相点 $60^\circ$），故 **$\alpha = 60^\circ$**。
4. **电量计算**：
   $$
   \begin{aligned}
   U_d &= 2.34\,U_2\cos\alpha = 2.34 \times 100 \times \cos 60^\circ = 117\,\mathrm{V}, \\
   I_d &= \frac{U_d}{R} = \frac{117}{3} = 39\,\mathrm{A}, \\
   I_{dT} &= \frac{I_d}{3} = 13\,\mathrm{A}, \qquad
   I_T = \frac{I_d}{\sqrt{3}} \approx 22.5\,\mathrm{A}.
   \end{aligned}
   $$
5. **最大反向电压**：出现在晶闸管关断期间（第③幅波谷处），等于线电压峰值 $U_{\mathrm{RM}} = \sqrt{6} U_2 = 2.45 \times 100 = 245\,\mathrm{V}$。

[《02-2_第2章_三相可控整流》PDF p.48–52](https://drive.google.com/file/d/1WZMW-bzz2iI4tGu-78KecN8z-c75bsQa/view)

### 例 2-2（《02-3》p.10–12 例 2-4）：计及变压器漏感的三相全控桥计算

**题目**：三相桥式全控整流电路带反电动势阻感负载，已知 $E_m = 160\,\mathrm{V}$，$R = 1\,\Omega$，$L$ 极大，变压器每相折算漏感 $L_B = 1\,\mathrm{mH}$（$f = 50\,\mathrm{Hz}$），交流相电压 $U_2 = 200\,\mathrm{V}$，控制角 $\alpha = 60^\circ$。求整流输出电压 $U_d$、直流电流 $I_d$ 与换相重叠角 $\gamma$。

**解**：
1. 求漏抗与理想直流输出电压（$m=6$）：
   $$
   X_B = 2\pi f L_B = 2\pi \times 50 \times 10^{-3} \approx 0.3142\,\Omega, \qquad
   \frac{m X_B}{2\pi} = \frac{6 \times 0.3142}{2\pi} = 0.300\,\Omega,
   $$
   $$
   U_d' = 2.34\,U_2\cos 60^\circ = 2.34 \times 200 \times 0.5 = 234\,\mathrm{V}.
   $$
2. 由直流等效回路（图 2-7）$U_d' = E_m + \left(\frac{m X_B}{2\pi} + R\right)I_d$ 解 $I_d$ 与 $U_d$：
   $$
   I_d = \frac{U_d' - E_m}{\frac{m X_B}{2\pi} + R} = \frac{234 - 160}{0.300 + 1} = 56.92\,\mathrm{A},
   $$
   $$
   U_d = E_m + R I_d = 160 + 1 \times 56.92 = 216.92\,\mathrm{V}.
   $$
3. 用三相桥重叠角实用式求 $\gamma$：
   $$
   \cos\alpha - \cos(\alpha + \gamma) = \frac{2 X_B I_d}{\sqrt{6} U_2}
   = \frac{2 \times 0.3142 \times 56.92}{\sqrt{6} \times 200} = 0.07301,
   $$
   $$
   \cos(60^\circ + \gamma) = 0.5 - 0.07301 = 0.4270 \implies 60^\circ + \gamma = 64.723^\circ \implies \gamma = 4.723^\circ.
   $$

[《02-3_第2章_变压器漏感与电容滤波》PDF p.10–12](https://drive.google.com/file/d/1ZzQHNK4P1l4VWHBVUVdGuZRMjKl0ydMt/view)

### 例 2-3（《02-5》p.22–23 综合题）：三相全控桥有源逆变与送回功率计算

**题目**：三相全控桥变流器带反电动势阻感负载，$R = 1\,\Omega$，$L = \infty$，$U_2 = 220\,\mathrm{V}$，$L_B = 1\,\mathrm{mH}$（$f=50\,\mathrm{Hz}$），直流电动势 $E_m = -400\,\mathrm{V}$，逆变角 $\beta = 60^\circ$。求 $U_d$、$I_d$、换相重叠角 $\gamma$ 及送回电网的平均功率。

**解（按授课课件 p.23 标准口径）**：
1. 核查逆变条件与理想逆变平均电压（$\alpha = 180^\circ - \beta = 120^\circ$）：
   $$
   U_d = -2.34\,U_2\cos\beta = -2.34 \times 220 \times \cos 60^\circ = -257.4\,\mathrm{V}.
   $$
   因 $|E_m| = 400\,\mathrm{V} > |U_d| = 257.4\,\mathrm{V}$，满足有源逆变条件。
2. 求直流电流 $I_d$：
   $$
   I_d = \frac{U_d - E_m}{R} = \frac{-257.4 - (-400)}{1} = 142.6\,\mathrm{A}.
   $$
3. 求换相重叠角 $\gamma$（$X_B = 2\pi \times 50 \times 10^{-3} = 0.314\,\Omega$）：
   $$
   \cos(\beta - \gamma) - \cos\beta = \frac{2 X_B I_d}{\sqrt{6} U_2}
   = \frac{2 \times 0.314 \times 142.6}{\sqrt{6} \times 220} \approx 0.166,
   $$
   $$
   \cos(60^\circ - \gamma) = 0.5 + 0.166 = 0.666 \implies 60^\circ - \gamma \approx 48.2^\circ \implies \gamma \approx 11.8^\circ.
   $$
4. 求送回电网的平均功率（直流源发出功率扣除回路电阻损耗）：
   $$
   P_{\text{送回}} = |E_m| I_d - R I_d^2 = |U_d| I_d = 257.4 \times 142.6 \approx 36.7\,\mathrm{kW}.
   $$

::: info 口径说明：若将换相等效电阻联立计入直流回路
上述步骤与授课课件 p.23 完全一致（忽略 $\Delta U_d$ 对 $I_d$ 的二次修正）。若按《02-3》例 2-4 严密口径在直流回路中联立计入 $R_{\text{comm}} = \frac{3}{\pi}X_B = 0.30\,\Omega$，则：
- $I_d = \frac{-257.4 - (-400)}{1 + 0.30} = 109.7\,\mathrm{A}$；
- 变流器端口电压 $U_d = E_m + R I_d = -400 + 109.7 = -290.3\,\mathrm{V}$（$= U_d' - \Delta U_d$）；
- 重叠角 $\gamma = 8.90^\circ$，送回电网功率 $P_{\text{送回}} = |U_d| I_d = 31.8\,\mathrm{kW}$。考试中视题干是否要求计入换相压降灵活选用。
:::

[《02-5_第2章_多重化与有源逆变》PDF p.21–23](https://drive.google.com/file/d/1S5yxm_Yt2KeE-bp86Ac1ZrPNv3ycu2Z3/view)

### 例 2-4（《02-5》p.24–25 高压直流输电综合题）：双换流阀工作状态与极性判断

**题目**：高压直流输电原理图如下，阀 1、阀 2 分别位于长江上游和华东地区，长江上游处于丰水期满负荷发电。试回答：① 功率传送方向；② 标出直流电流 $I_d$ 的方向；③ 标出电压 $U_{d1}, U_{d2}$ 的极性；④ 阀 1、阀 2 各工作在何种状态及各自控制角取值范围。

<figure>

![长江上游阀 1 至华东地区阀 2 的高压直流输电双换流阀电路图](/images/power-electronics/ch02/hvdc-valves-ex.png)

<figcaption>图 2-12　例 2-4 高压直流输电双换流阀原理图。来源 《02-5_第2章_多重化与有源逆变》，PDF p.24。</figcaption>
</figure>

**解**：
1. **功率传送方向**：长江上游（丰水期送端）$\rightarrow$ 华东地区（受端）。
2. **直流电流 $I_d$ 方向**：观察阀 1 晶闸管阴极均朝上、阀 2 晶闸管阳极均朝上，由单向导电性唯一确定 **$I_d$ 在上母线向右流动、下母线向左回流（顺时针回路）**。
3. **电压 $U_{d1}, U_{d2}$ 极性**：阀 1 向直流线路输出功率，故 **$U_{d1}$ 上正下负**；阀 2 吸收直流线路功率回送交流网，其线路端口电压 **$U_{d2}$ 同样上正下负**（且 $|U_{d1}| > |U_{d2}|$ 以克服线路压降；若相对阀 2 自身整流正向参考极性——阴极正、阳极负即下正上负——则其整流口径平均电压为负值，体现「极性与整流相反」）。
4. **工作状态与控制角范围**：
   - **阀 1**：工作在**整流状态**（AC–DC），控制角范围 $0^\circ < \alpha_1 < 90^\circ$；
   - **阀 2**：工作在**有源逆变状态**（DC–AC），控制角范围 $90^\circ < \alpha_2 < 180^\circ - \beta_{\min}$（工程中一般取 $90^\circ < \alpha_2 < 145^\circ\text{–}150^\circ$，以防逆变颠覆）。

[《02-5_第2章_多重化与有源逆变》PDF p.24–25](https://drive.google.com/file/d/1S5yxm_Yt2KeE-bp86Ac1ZrPNv3ycu2Z3/view)
