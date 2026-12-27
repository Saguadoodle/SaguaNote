---
pageClass: course-material
---

# 电力电子技术 · 期末核心公式与波形速查表

> **适用范围**：覆盖第 0–5 章（绪论、电力电子器件、可控整流与有源逆变、逆变电路与 PWM、直流斩波电路、交流变换），按课程核心知识点与典型分析方法浓缩。符号约定沿用 2026 年授课课件与王鲁杨《电力电子技术》（第 2 版）：$U_2$ 为变压器二次相电压有效值，$U_d$ 为直流输出平均电压，$D = t_{\mathrm{on}}/T_s$ 为斩波占空比。

## 1. 电力电子器件选型与额定电流换算

| 器件 | 可控性 | 驱动类型 / 典型栅压 | 载流子 / 压降特征 | 开关频率 | 关键分析要点 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **电力二极管** | 不可控 | 无 | 双极（电导调制，低压降） | 工频 / FRD 快恢复 | 关断存在反向恢复时间 $t_{\mathrm{rr}} = t_d + t_f$ |
| **晶闸管（SCR）** | 半控 | 电流触发（只控通） | 双极，耐压/电流容量最大 | 低（$\le 500\,\mathrm{Hz}$） | <span class="hl-warn">关断须使 $I_A < I_H$（维持电流），非 $I_L$</span>（$I_L \approx 2\text{–}4\,I_H$） |
| **电力 MOSFET** | 全控 | 电压驱动（$+10\text{–}15\,\mathrm{V}$） | 单极（无电导调制，高压阻大） | 很高（$100\,\mathrm{kHz}$–MHz） | <span class="hl-warn">开关导通在「非饱和区」</span>，正温度系数易并联 |
| **IGBT** | 全控 | 电压驱动（$+15\text{–}20\,\mathrm{V}$ / $-5\,\mathrm{V} \sim -15\,\mathrm{V}$） | 复合（MOS 驱动 + PNP 电导调制） | 中（数 kHz–$50\,\mathrm{kHz}$） | 关断存在**拖尾电流**限制频率；须防寄生晶闸管**擎住效应** |
| **SiC / GaN** | 全控 | 电压驱动 | 宽禁带（$E_g > 3.2\,\mathrm{eV}$），高击穿场强 | 极高 | SiC 高压高导热（取代 IGBT）；GaN 高频低压（取代 MOSFET） |

- **<mark>额定电流有效值等效原则</mark>**（二极管 $I_{F(\mathrm{AV})}$ 与晶闸管 $I_{T(\mathrm{AV})}$ 均按工频正弦半波标定，波形系数 $K_f = \pi/2 \approx 1.57$）：
  $$
  I_{T,\max} = 1.57\,I_{T(\mathrm{AV})}, \qquad
  I_{T(\mathrm{AV})\text{选型}} = (1.5\text{–}2)\,\frac{I_T}{1.57}, \qquad
  U_{N\text{选型}} = (2\text{–}3)\,U_{\max}.
  $$
- **驱动与串并联**：串联静态均压**并电阻**、动态均压**并 $RC$ + 强触发**；并联均流**串电抗器/电阻 + 强触发**；<span class="hl-warn">既串又并采用「先串后并」</span>。

[第 1 章完整推导与例 1-1](./ch01-devices)

## 2. 可控整流电路 $U_d$、移相范围与定额总表

| 电路拓扑 | 负载性质 | 输出平均电压 <i>U</i><sub>d</sub> | 移相范围 | 电流连续分界角 | 单管均值 <i>I</i><sub>dV</sub> / 有效值 <i>I</i><sub>V</sub>（<i>L</i> → ∞） | 二次电流有效值 <i>I</i><sub>2</sub>（<i>L</i> → ∞） | 单管最大正 / 反压 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **单相半波** | 电阻 / 阻感+$V_{\mathrm{DR}}$ | $0.45\,U_2\frac{1+\cos\alpha}{2}$ | $0^\circ\text{–}180^\circ$ | — | $\frac{\pi-\alpha}{2\pi}I_d$ / $\sqrt{\frac{\pi-\alpha}{2\pi}}I_d$ | 同 $I_V$（有直流磁化） | $\sqrt{2}U_2$ / $\sqrt{2}U_2$ |
| **单相桥式全控** | 电阻 | $0.9\,U_2\frac{1+\cos\alpha}{2}$ | $0^\circ\text{–}180^\circ$ | — | $\frac{1}{2}I_d$ / $\frac{1}{\sqrt{2}}I$ | $I$ | <span class="hl-warn">$\frac{\sqrt{2}}{2}U_2$</span> / $\sqrt{2}U_2$ |
| **单相桥式全控** | 阻感（$L\to\infty$） | <mark>$0.9\,U_2\cos\alpha$</mark> | **$0^\circ\text{–}90^\circ$** | 始终连续 | $\frac{1}{2}I_d$ / $\frac{1}{\sqrt{2}}I_d$ | $I_d$（无直流磁化） | $\sqrt{2}U_2$ / $\sqrt{2}U_2$ |
| **三相半波** | 电阻 | $\alpha\le 30^\circ$: $1.17\,U_2\cos\alpha$<br>$\alpha>30^\circ$: $0.675\,U_2[1+\cos(\alpha+30^\circ)]$ | $0^\circ\text{–}150^\circ$ | $\alpha = 30^\circ$ | — | 有直流磁化 | $\sqrt{6}U_2$ / $\sqrt{6}U_2$ |
| **三相半波** | 阻感（$L\to\infty$） | <mark>$1.17\,U_2\cos\alpha$</mark> | **$0^\circ\text{–}90^\circ$** | 始终连续 | $\frac{1}{3}I_d$ / $\frac{1}{\sqrt{3}}I_d$ | $\frac{1}{\sqrt{3}}I_d$ | $\sqrt{6}U_2$ / $\sqrt{6}U_2$ |
| **三相桥式全控** | 电阻 | $\alpha\le 60^\circ$: $2.34\,U_2\cos\alpha$<br>$\alpha>60^\circ$: $2.34\,U_2[1+\cos(\alpha+60^\circ)]$ | $0^\circ\text{–}120^\circ$ | $\alpha = 60^\circ$ | — | 无直流磁化 | $\sqrt{6}U_2$ / $\sqrt{6}U_2$ |
| **三相桥式全控** | 阻感（$L\to\infty$） | <mark>$2.34\,U_2\cos\alpha$</mark> | **$0^\circ\text{–}90^\circ$** | 始终连续 | $\frac{1}{3}I_d$ / $\frac{1}{\sqrt{3}}I_d$ | <mark>$\sqrt{\frac{2}{3}}I_d \approx 0.816\,I_d$</mark> | $\sqrt{6}U_2$ / $\sqrt{6}U_2$ |

- **反电动势大电感连续负载**：$U_d$ 仍套对应阻感连续式，直流电流 $I_d = \frac{U_d - E}{R}$；无平波电抗器时停止导电角 $\delta = \arcsin\frac{E}{\sqrt{2}U_2}$，要求 $\alpha \ge \delta$。
- **三相全控桥触发脉冲**：按 $V_1\text{–}V_6$ 依次差 $60^\circ$，须采用 **宽脉冲（$60^\circ\text{–}120^\circ$）** 或 **双窄脉冲（间隔 $60^\circ$）** 确保同时导通两管。

## 3. 整流波形与测量点四步判别法

| 波形形态特征（大电感电流连续） | 对应测量点 | 判别依据与易错说明 |
| :--- | :--- | :--- |
| 每周期 **6 脉波**（每 $60^\circ$ 一段线电压），无恒零平段 | **三相全控桥总输出 $u_d$** | 段末恰跌至零 $\Rightarrow \alpha = 60^\circ$；正负面积相等 $\Rightarrow \alpha = 90^\circ$；全在横轴下方 $\Rightarrow$ 有源逆变 |
| 每周期 **3 脉波**（每 $120^\circ$ 一段相电压） | **三相半波 $u_d$** 或 **三相桥共阴极电位 $u_{d1}$** | 切勿把 $3$ 脉波误认成三相全控桥总输出 $u_d$ |
| 存在 **严格恒零平段** + 非零阶跃段（三相为 **$120^\circ : 240^\circ = 1:2$**；单相桥为 $180^\circ : 180^\circ$） | **单只晶闸管管压降 $u_{VT}$** | 恒零段即该管导通区间；关断段极值即最大正/反向耐压（三相为 $\sqrt{6}U_2$） |
| **正负对称双极性方波**（三相桥正负各宽 $120^\circ$、零休 $60^\circ$；单相桥各 $180^\circ$） | **桥式变压器二次相电流 $i_2$** | 直流分量为 $0$；若仅单极性正脉冲，则是单管电流 $i_{VT}$ 或半波二次电流 |

## 4. 换相压降、谐波、功率因数与有源逆变

$$
\Delta U_d = \frac{m X_B}{2\pi}I_d \quad (X_B = 2\pi f L_B), \qquad
\cos\alpha - \cos(\alpha + \gamma) = \frac{2 X_B I_d}{\sqrt{6}\,U_2} \quad \text{（三相半波与三相全控桥）}.
$$

$$
\lambda = \frac{P}{S} = \nu\cos\varphi_1, \qquad
\nu = \frac{I_1}{I} = \frac{1}{\sqrt{1+\mathrm{THD}_i^2}}, \qquad
S^2 = P^2 + Q^2 + D^2.
$$

- **两套特征谐波**：交流侧电流为 **$n = mk \pm 1$**（单相桥全奇次，三相桥 $5,7,11,13,\dots$，12 脉波消 $5,7$ 次余 $11,13,\dots$），幅值 $I_n = I_1/n$；直流侧输出电压为 **$n = mk$**（三相桥 $6,12,18,\dots$）。
- **两类桥式功率因数（大电感忽略漏感，$\varphi_1 = \alpha$）**：单相全控桥 $\lambda = 0.900\cos\alpha$；三相全控桥 $\lambda = 0.955\cos\alpha$。
- **有源逆变三条件**：① 直流侧有同向驱动电动势 $E$；② $\alpha > 90^\circ$ 使 $U_d < 0$ 且 $|E| > |U_d|$；③ 串大平波电抗器。记住 <span class="hl-warn">$I_d$ 方向永不变，靠 $U_d$ 极性反转实现能量回馈</span>。
- **防逆变颠覆判据**：逆变角 $\beta = \pi - \alpha$，必须满足
  $$
  \beta \ge \beta_{\min} = \delta + \gamma + \theta' \approx 30^\circ\text{–}35^\circ \qquad (\alpha_{\max} = 180^\circ - \beta_{\min} \approx 145^\circ\text{–}150^\circ).
  $$

[第 2 章完整推导与四道综合例题](./ch02-rectifiers)

## 5. 逆变电路与 SPWM 核心公式

- **VSI vs CSI**：VSI 直流侧**并大电容**（输出矩形电压波、须反并联续流管、**严禁上下桥臂直通**）；CSI 直流侧**串大电感**（输出矩形电流波、**严禁直流侧开路**）。
- **方波逆变电压与谐波**：
  - 单相全桥 $180^\circ$ 方波：幅值 $\pm U_d$（半桥 $\pm U_d/2$），含全部奇次谐波，基波幅值 $\frac{4U_d}{\pi}$；
  - 三相全桥 $180^\circ$ 导通（仅含 $6k\pm 1$ 次谐波）：
    - 假想中点电压 $u_{AN'}$：$\pm \frac{U_d}{2}$ 方波（辅助量）；
    - **线电压 $u_{AB}$**：$120^\circ$ 准方波（$\pm U_d$），$U_{AB} = \sqrt{\frac{2}{3}}U_d \approx 0.816\,U_d$，$U_{AB1} = \frac{\sqrt{6}}{\pi}U_d \approx 0.780\,U_d$；
    - **真实负载相电压 $u_{AN}$**：**六阶梯波**（$\pm \frac{U_d}{3}, \pm \frac{2U_d}{3}$），$U_{AN} = \frac{\sqrt{2}}{3}U_d \approx 0.471\,U_d$，$U_{AN1} = \frac{\sqrt{2}}{\pi}U_d \approx 0.450\,U_d$。
- **SPWM 核心定义与特性**：
  - 理论基石：**冲量（面积）等效原理**；调制度 $M = U_{rm}/U_{cm} \in (0, 1]$，载波比 $N = f_c/f_r$（三相**同步调制**取 $N$ 为 **3 的奇数倍**，工程常用分段同步调制）；
  - 线性区三相 SPWM 线电压基波幅值 $U_{UV1m} = \frac{\sqrt{3}}{2}M U_d$（SVPWM 可提升 $15.47\%$ 达 $U_d$）；
  - 谐波分布：不含低次谐波，集中在 **$n\omega_c \pm k\omega_r$**；三相公用载波时线电压抵消 $\omega_c$ 整倍次，主谐波为 $\omega_c \pm 2\omega_r$ 与 $2\omega_c \pm \omega_r$；
  - **感性负载导通判定准则**：**有驱动信号 + 实际电流方向与开关单向导通方向一致**才通开关管 $V$，反向则由同位**反并联二极管 $VD$ 续流**。
- **NPC 三电平与软开关**：NPC 相电压三电平（$\pm U_d/2, 0$）、线电压五电平、器件关断耐压减半为 $U_d/2$；ZVS（零电压开通）/ ZCS（零电流关断）靠 $LC$ 谐振消除开关交叠损耗。

[第 3 章完整推导与换流/SPWM 例题](./ch03-inverters)

## 6. 直流斩波电路（DC–DC）增益与临界电感总表

> **两项稳态基本平衡**：电感伏秒平衡 $\int_0^{T_s} u_L\,\mathrm{d}t = 0$；电容安秒平衡 $\int_0^{T_s} i_C\,\mathrm{d}t = 0$。

| 基本拓扑 | CCM 电压增益 <i>U</i><sub>o</sub> / <i>U</i><sub>i</sub> | 输出极性 | 电流纹波 Δ<i>I</i><sub>L</sub> | CCM/DCM 临界电感 <i>L</i><sub>crit</sub> | 输出电压纹波 Δ<i>U</i><sub>o</sub> | 特殊边界警示 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Buck** | <mark>$D$</mark> | 同相 | $\frac{U_o(1-D)}{L f_s}$ | <mark>$\frac{(1-D)R}{2 f_s}$</mark> | $\frac{U_o(1-D)}{8 L C f_s^2}$ | DCM 时 $U_o > D U_i$ |
| **Boost** | <mark>$\frac{1}{1-D}$</mark> | 同相 | $\frac{U_i D}{L f_s}$ | <mark>$\frac{D(1-D)^2 R}{2 f_s}$</mark> | $\frac{U_o D}{R C f_s}$ | <span class="hl-warn">严禁空载（否则 $U_o \to \infty$）</span> |
| **Buck–Boost** | <mark>$\frac{D}{1-D}$</mark> | **反相** | $\frac{U_i D}{L f_s}$ | <mark>$\frac{(1-D)^2 R}{2 f_s}$</mark> | $\frac{U_o D}{R C f_s}$ | $D<0.5$ 降压，$D>0.5$ 升压 |
| **Cuk / Sepic / Zeta** | $\frac{D}{1-D}$ | Cuk 反相<br>Sepic/Zeta 同相 | 双电感均缓变 | — | — | Cuk 输入/输出电流均连续低脉动 |

- **复合与多相斩波**：
  - **电流可逆斩波（两象限）**：$V_1/VD_1$ 降压（第 1 象限电动），$V_2/VD_2$ 升压（第 2 象限再生制动），严禁 $V_1, V_2$ 直通；
  - **桥式可逆斩波（四象限）**：两套电流可逆组合，$V_4$ 常通供第 1、2 象限，$V_2$ 常通供第 3、4 象限；
  - **$N$ 相多重斩波**：脉冲错相 $T_s/N$，总脉动频率提高至 $N$ 倍，<mark>最大电流脉动率与 $N^2$ 成反比</mark>。

[第 4 章完整推导与斩波例题](./ch04-choppers)

## 7. [交流变换判据](./ch05-ac-ac)与[样卷训练](./exam-review)

| 场景 | 公式或判据 |
| --- | --- |
| 电阻 | $F=1-\alpha/\pi+\sin(2\alpha)/(2\pi)$，$U_o=U_1\sqrt F$，功率因数为 $\sqrt F$ |
| 阻感 | 从阻抗角移至 180°，$U_o^2/U_1^2=\theta/\pi+[\sin2\alpha-\sin(2\alpha+2\theta)]/(2\pi)$ |
| 三线星接 | 电阻 0° 至 150°，每隔 60° 触发，线流谐波 $6k\pm1$ |
| 调功 | 整周占比 $N/M$ 等于纯阻功率标幺值 |
| 交交变频 | 电流定组，同号整流，异号逆变；三相桥式三相输出至少 36 管 |
