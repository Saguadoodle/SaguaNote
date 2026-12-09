# 第 4 章 直流–直流（DC–DC）变换：直流斩波电路

> **参考资料**：[《04-1_第4章_基本斩波电路》PDF p.1–46](https://drive.google.com/file/d/1FEqUpf0cGSnyNQrzk-ZrHXGM0gYcyST4/view) · [《04-2_第4章_复合与多重斩波电路》PDF p.1–15](https://drive.google.com/file/d/1nABUWsLB32cPX3YsdmzqjRzKus8RtBeU/view) · [王鲁杨《电力电子技术》（第 2 版）§4.1–4.4（PDF p.143–158）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)  
> **考纲定位**：熟练掌握 Buck、Boost、Buck–Boost、Cuk / Sepic 基本斩波电路的伏秒平衡与安秒平衡推导、CCM / DCM 临界电感判据、纹波计算、电流可逆/四象限桥式复合斩波及多相多重斩波

<span class="hl-term">直流斩波电路</span>（DC Chopper，又称直接 DC–DC 变换电路）利用全控开关器件的高频周期通断，将一种固定电压的直流电直接变换为另一种电压可调的直流电，兼具高效率与动态快响应优势。设开关周期为 $T_s = 1/f_s$，开关导通时间为 $t_{\mathrm{on}}$，关断时间为 $t_{\mathrm{off}} = T_s - t_{\mathrm{on}}$，定义核心控制变量 <span class="hl-term">占空比</span>：

$$
D = \frac{t_{\mathrm{on}}}{T_s} \in (0, 1).
$$

## 1. 稳态分析的两大普适守恒律

所有电感–电容型 DC–DC 变换器在周期稳态下，均服从以下两项基本平衡方程（推导全部电压增益与电流关系的统一分析依据）：

<div class="hl-key">

1. **<span class="hl-term">电感伏秒平衡（Volt-Second Balance）</span>**：稳态下电感电流周期重复（$i_L(T_s) = i_L(0)$），由 $u_L = L\frac{\mathrm{d}i_L}{\mathrm{d}t}$ 积分得一个周期内电感电压平均值为零：
   $$
   \int_0^{T_s} u_L(t)\,\mathrm{d}t = 0 \implies u_{L,\mathrm{on}}\cdot D T_s + u_{L,\mathrm{off}}\cdot (1 - D) T_s = 0 \quad \text{（CCM 模式）}.
   $$
2. **<span class="hl-term">电容安秒平衡（Amp-Second / Charge Balance）</span>**：稳态下电容电压周期重复（$u_C(T_s) = u_C(0)$），由 $i_C = C\frac{\mathrm{d}u_C}{\mathrm{d}t}$ 积分得一个周期内流过电容的电流平均值为零：
   $$
   \int_0^{T_s} i_C(t)\,\mathrm{d}t = 0.
   $$

</div>

> **三种占空比控制策略**：改变占空比 $D = t_{\mathrm{on}}/T_s$ 有三种策略——**脉宽调制（PWM）**（$T_s$ 固定、调 $t_{\mathrm{on}}$，频谱固定、滤波器最易设计，工程最常用）、**脉冲频率调制（PFM）**（$t_{\mathrm{on}}$ 固定、调 $T_s$）与混合调制。

## 2. 四大类基本斩波电路

### 2.1 降压斩波电路（Buck Chopper）

开关管 $S$ 串联在输入电源 $U_i$（教材亦记 $E$）与 $LC$ 低通滤波环节之间，续流二极管 $VD$ 并联在开关输出端（图 4-1）。典型用途包括开关电源降压级、直流电动机调速拖动与蓄电池充电。

<figure>

![降压斩波电路在电感电流连续模式下的两种开关状态等效电路](/images/power-electronics/ch04/buck-switch-states.png)

<figcaption>图 4-1　降压斩波电路（Buck）在 CCM 模式下的两种开关状态。来源 《04-1_第4章_基本斩波电路》，PDF p.11。</figcaption>
</figure>

<figure>

![降压斩波电路 CCM 模式下的开关信号、管压降、电感电流与开关电流波形](/images/power-electronics/ch04/buck-ccm-waves.png)

<figcaption>图 4-2　降压斩波电路（Buck）CCM 模式核心波形。来源 《04-1_第4章_基本斩波电路》，PDF p.11。</figcaption>
</figure>

**核心公式推导（CCM 连续导电模式）**：
1. **电压增益（电感伏秒平衡）**：$S$ 导通时 $u_L = U_i - U_o$，$S$ 关断（$VD$ 续流）时 $u_L = -U_o$，故
   $$
   (U_i - U_o) D T_s - U_o (1 - D) T_s = 0 \implies U_o = D U_i \quad (0 < U_o < U_i).
   $$
   带反电动势 $E_M$ 阻感负载时，负载平均电流 $I_o = \frac{D U_i - E_M}{R}$，输入平均电流 $I_1 = D I_o$，理想无损下满足 $U_i I_1 = U_o I_o$，等效为一台**直流降压变压器**。
2. **电感电流纹波与 CCM/DCM 临界电感**：
   - 峰峰值电感电流脉动：$\Delta I_L = \frac{(U_i - U_o) D T_s}{L} = \frac{U_o (1 - D)}{L f_s}$；
   - 由电容安秒平衡知电感平均电流 $I_L = I_o = U_o / R$；当电感电流在周期末恰好触零（$I_{L,\min} = I_L - \frac{1}{2}\Delta I_L = 0$）时处于连续/断续临界态：
     $$
     \frac{1}{2}\frac{U_o(1 - D)}{L_{\mathrm{crit}} f_s} = \frac{U_o}{R} \implies L_{\mathrm{crit,Buck}} = \frac{(1 - D) R}{2 f_s}.
     $$
3. **输出电压纹波（电容安秒平衡）**：电感交流三角波电流全数流入输出电容 $C$，半周期内正面积电荷 $\Delta Q = \frac{1}{2} \cdot \frac{T_s}{2} \cdot \frac{\Delta I_L}{2} = \frac{\Delta I_L T_s}{8}$，故输出电压峰峰值纹波为：
   $$
   \Delta U_o = \frac{\Delta Q}{C} = \frac{\Delta I_L}{8 C f_s} = \frac{U_o (1 - D)}{8 L C f_s^2}.
   $$
4. **DCM 断续模式特征**：当 $L < L_{\mathrm{crit}}$（或负载极轻 $R$ 很大）时，电感电流提前归零进入断续模式，死区期间 $S$ 与 $VD$ 均关断、续流管两端电压升至 $U_o$（而非 $0$），且<span class="hl-warn">实际输出电压 $U_o > D U_i$，随负载电流减小而升高</span>（电压外特性变软）。

### 2.2 升压斩波电路（Boost Chopper）

电感 $L$ 串联在输入电源端，开关管 $S$ 并联于电感之后，二极管 $VD$ 单向向输出电容 $C$ 与负载供电（图 4-3、图 4-4）。

<figure>

![升压斩波电路在电感电流连续模式下的两种开关状态等效电路](/images/power-electronics/ch04/boost-switch-states.png)

<figcaption>图 4-3　升压斩波电路（Boost）在 CCM 模式下的两种开关状态。来源 《04-1_第4章_基本斩波电路》，PDF p.28。</figcaption>
</figure>

<figure>

![升压斩波电路 CCM 模式下的驱动、管压降、电感电流与开关电流波形](/images/power-electronics/ch04/boost-ccm-waves.png)

<figcaption>图 4-4　升压斩波电路（Boost）CCM 模式工作波形。来源 《04-1_第4章_基本斩波电路》，PDF p.28。</figcaption>
</figure>

**核心公式推导（CCM 连续导电模式）**：
1. **电压增益（伏秒平衡）**：$S$ 导通时电感储能 $u_L = U_i$；$S$ 关断时电感感应电动势与电源 $U_i$ **串联叠加**向输出泵升能量，$u_L = U_i - U_o < 0$：
   $$
   U_i D T_s + (U_i - U_o)(1 - D) T_s = 0 \implies U_o = \frac{U_i}{1 - D} \quad (U_o > U_i).
   $$
2. **输入与电感平均电流（安秒平衡）**：$S$ 导通时电容独自向负载供电（$i_C = -I_o$），$S$ 关断时电感电流分流至电容与负载（$i_C = I_L - I_o$），由安秒平衡：
   $$
   (-I_o) D T_s + (I_L - I_o)(1 - D) T_s = 0 \implies I_L = I_1 = \frac{I_o}{1 - D}.
   $$
3. **电流纹波、临界电感与输出电压纹波**：
   - $\Delta I_L = \frac{U_i D}{L f_s} = \frac{U_o D (1 - D)}{L f_s}$；
   - 临界连续条件（图 4-5）$\frac{1}{2}\Delta I_L = I_L = \frac{U_o}{(1 - D) R}$：
     $$
     L_{\mathrm{crit,Boost}} = \frac{D (1 - D)^2 R}{2 f_s}.
     $$
   - 输出电压峰峰值纹波（开关导通期电容恒流释放电荷 $I_o D T_s$）：
     $$
     \Delta U_o = \frac{I_o D T_s}{C} = \frac{U_o D}{R C f_s}.
     $$

<figure>

![升压斩波电路处于电感电流连续与断续临界状态时的开关信号、电感电流与电感电压波形](/images/power-electronics/ch04/boost-boundary-wave.png)

<figcaption>图 4-5　升压斩波电路电感电流临界连续工作波形（图 5-14）。来源 《04-1_第4章_基本斩波电路》，PDF p.32。</figcaption>
</figure>

::: danger 安全约束：升压斩波电路严禁空载运行
在电感电流断续模式（DCM）下，恒有 $U_o > \frac{U_i}{1-D}$ 且负载越轻输出电压越高；<span class="hl-warn">当输出空载（$R \to \infty$）时，每个周期泵入电容的能量无处泄放，理想输出电压 $U_o \to \infty$</span>，极易产生极高过电压击穿开关管与滤波电容。实际电路必须加装过压保护或假负载电阻。
:::

### 2.3 升降压斩波电路（Buck–Boost）与 Cuk / Sepic / Zeta 电路

1. **升降压斩波电路（Buck–Boost，图 4-6）**：
   - $V$ 导通时电源 $E$ 仅向电感 $L$ 储能（$u_L = E$）；$V$ 关断时电感经 $VD$ 向电容与负载释放能量（$u_L = -U_o$，**输出电压上负下正，与输入电源反极性**）。
   - 由电感伏秒平衡 $E t_{\mathrm{on}} = U_o t_{\mathrm{off}}$ 得：
     $$
     U_o = \frac{D}{1 - D} E \quad \text{（}0 < D < 0.5\text{ 降压，}0.5 < D < 1\text{ 升压）}.
     $$
   - 电流关系：$I_2 = \frac{1 - D}{D} I_1$，$I_L = I_1 + I_2 = \frac{I_2}{1 - D}$；临界电感 $L_{\mathrm{crit,BB}} = \frac{(1 - D)^2 R}{2 f_s}$。

<figure>

![升降压斩波电路主电路原理图与输入输出电流工作波形](/images/power-electronics/ch04/buck-boost-topology-wave.png)

<figcaption>图 4-6　升降压斩波电路（Buck–Boost）原理图（a）与电流波形（b）（图 4-6）。来源 王鲁杨《电力电子技术》（第 2 版）§4.2.3，印刷 p.139 / PDF p.149（对应课件 《04-1》 p.40）。</figcaption>
</figure>

2. **Cuk 斩波电路（图 4-7）**：采用两只电感（$L, L_1$）与一只串联储能转移电容 $C_1$。稳态下分别对 $L$ 与 $L_1$ 列伏秒平衡：$E D + (E - U_{C1})(1 - D) = 0$ 与 $(U_{C1} + U_o)D + U_o(1 - D) = 0$，消去中间电容电压 $U_{C1} = \frac{E}{1-D}$ 得 **$U_o = -\frac{D}{1-D}E$**（输出反极性）。其显著优势是<mark>输入电源电流与输出负载电流均串有电感，因而输入输出电流均连续且脉动极小</mark>，极易滤波。
3. **Sepic 与 Zeta 斩波电路（图 4-8）**：同样具有两电感一耦合电容结构，CCM 电压增益均为 **$U_o = \frac{D}{1-D}E$**，最大工程改进是**输出电压与输入电源同极性**；其中 Sepic 输入端串联电感 $L_1$ 使输入电流连续，非常适合单相功率因数校正（PFC）场合。

<figure>

![Cuk 斩波电路原理图](/images/power-electronics/ch04/cuk-topology.png)

<figcaption>图 4-7　Cuk 斩波电路原理图（图 4-7）。来源 王鲁杨《电力电子技术》（第 2 版）§4.2.3，印刷 p.140 / PDF p.150（对应课件 《04-1》 p.43）。</figcaption>
</figure>

<figure>

![Sepic 斩波电路原理图](/images/power-electronics/ch04/sepic-topology.png)

<figcaption>图 4-8　Sepic 斩波电路原理图（图 4-8）。来源 王鲁杨《电力电子技术》（第 2 版）§4.2.3，印刷 p.141 / PDF p.151（对应课件 《04-1》 p.45）。</figcaption>
</figure>

### 2.4 基本直流斩波电路核心参数对照总表（CCM 模式）

| 拓扑 | 电压增益 <i>U</i><sub>o</sub> / <i>U</i><sub>i</sub> | 输出极性 | 电感电流脉动 Δ<i>I</i><sub>L</sub> | CCM/DCM 临界电感 <i>L</i><sub>crit</sub> | 器件耐压 | 核心特征 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Buck（降压）** | $D$ | 同相 | $\frac{U_o(1-D)}{L f_s}$ | $\frac{(1-D)R}{2 f_s}$ | $U_i$ | 输出电流连续，输入电流脉动 |
| **Boost（升压）** | $\frac{1}{1-D}$ | 同相 | $\frac{U_i D}{L f_s}$ | $\frac{D(1-D)^2 R}{2 f_s}$ | $U_o$ | 输入电流连续，<span class="hl-warn">严禁空载</span> |
| **Buck–Boost** | $\frac{D}{1-D}$ | **反相** | $\frac{U_i D}{L f_s}$ | $\frac{(1-D)^2 R}{2 f_s}$ | $U_i + U_o$ | 升降压皆可，输入输出电流均断续 |
| **Cuk** | $\frac{D}{1-D}$ | **反相** | 双电感均连续 | — | $U_i + U_o$ | 电容传能，输入/输出电流脉动均极小 |
| **Sepic / Zeta** | $\frac{D}{1-D}$ | **同相** | Sepic 输入连续 | — | $U_i + U_o$ | 同极性升降压，Sepic 适合 PFC |

[《04-1_第4章_基本斩波电路》PDF p.3–46](https://drive.google.com/file/d/1FEqUpf0cGSnyNQrzk-ZrHXGM0gYcyST4/view) · [王鲁杨《电力电子技术》（第 2 版）§4.1–4.2（PDF p.143–151）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 3. 复合斩波、多相多重斩波与间接 DC–DC 概述

### 3.1 电流可逆斩波（两象限）与桥式可逆斩波（四象限）

1. **<span class="hl-term">电流可逆斩波电路</span>（两象限运行，图 4-9）**：将一套 Buck（$V_1, VD_1$）与一套 Boost（$V_2, VD_2$）反并联组合，拖动直流电动机负载。输出电压 $u_o$ 始终为正，但电枢电流 $i_o$ 可正可负：
   - **$V_1, VD_1$ 工作（降压模式）**：电源向电机供电，$u_o > 0, i_o > 0$，工作于**第 1 象限（正向电动）**；
   - **$V_2, VD_2$ 工作（升压模式）**：电机反电动势 $E_M$ 经电感 $L$ 与 $V_2$ 储能，再经 $VD_2$ 泵回电源 $E$，$u_o > 0, i_o < 0$，工作于**第 2 象限（再生制动回馈能量）**；
   - <span class="hl-warn">关键安全约束：严禁同桥臂 $V_1$ 与 $V_2$ 同时导通造成电源直通短路。</span>

<figure>

![电流可逆斩波主电路及正负切换电流波形](/images/power-electronics/ch04/reversible-chopper-ex.png)

<figcaption>图 4-9　电流可逆斩波电路（两象限）及典型分段导通波形。来源 《04-2_第4章_复合与多重斩波电路》，PDF p.6。</figcaption>
</figure>

2. **<span class="hl-term">桥式可逆斩波电路</span>（四象限运行，图 4-10）**：由两组电流可逆斩波组成 H 桥，实现电压、电流双极性全可逆：
   - 令 $V_4$ 常通，$(V_1, VD_1)$ 与 $(V_2, VD_2)$ 斩波 $\implies u_o > 0$，工作于**第 1、2 象限**（正转电动 / 正转再生制动）；
   - 令 $V_2$ 常通，$(V_3, VD_3)$ 与 $(V_4, VD_4)$ 斩波 $\implies u_o < 0$，工作于**第 3、4 象限**（反转电动 / 反转再生制动）。

<figure>

![由两组电流可逆斩波构成的 H 桥式四象限可逆斩波电路](/images/power-electronics/ch04/bridge-four-quadrant.png)

<figcaption>图 4-10　桥式可逆斩波电路（四象限，图 4-11）。来源 《04-2_第4章_复合与多重斩波电路》，PDF p.8。</figcaption>
</figure>

### 3.2 多相多重斩波电路与间接 DC–DC 变换概述

- **多相多重斩波电路（图 4-11）**：将 $N$ 个结构相同的基本斩波单元并联，控制脉冲按 $T_s/N$ 依次错相触发（交错并联）。总输出平均电流为单相的 $N$ 倍、脉动频率提升至 $N$ 倍，各支路脉动分量相互错峰抵消，从而<mark>使总输出电流最大脉动率与相数的平方（$N^2$）成反比</mark>，大幅减轻平波电抗器重量，且各单元互为冗余备用。

<figure>

![三相三重降压斩波电路拓扑与错相触发叠加后的低脉动输出波形](/images/power-electronics/ch04/multiphase-chopper.png)

<figcaption>图 4-11　三重降压斩波电路（a）及错相工作波形（b）（图 4-12）。来源 王鲁杨《电力电子技术》（第 2 版）§4.3.3，印刷 p.143 / PDF p.153（对应课件 《04-2》 p.12）。</figcaption>
</figure>

- **间接 DC–DC 变换电路（直–交–直）**：在输入与输出之间引入高频逆变与**高频隔离变压器**，适用于需要电气隔离、多路独立输出或超大变比的场合（如通信电源、车载充电机）。分为**单端电路**（正激 Forward、反激 Flyback，变压器磁通单向脉动、需磁复位绕组）与**双端电路**（推挽、半桥、全桥，变压器流过正负对称交流电流、磁心双向对称磁化利用率高，适合中大功率）。

[《04-2_第4章_复合与多重斩波电路》PDF p.2–15](https://drive.google.com/file/d/1nABUWsLB32cPX3YsdmzqjRzKus8RtBeU/view) · [王鲁杨《电力电子技术》（第 2 版）§4.3–4.4（PDF p.151–158）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 4. 本章作业与解析

### 例 4-1（《04-1》p.26 主观题）：降压斩波电路参数与工作过程分析

**题目**：某斩波电路由直流电源 $E = 40\,\mathrm{V}$ 经串联开关管 $V$、并联续流二极管 $VD$ 向直流电动机阻感负载（$L, R, E_M$）供电，器件开关频率 $f_s = 40\,\mathrm{kHz}$，输出平均电压 $U_o = 26\,\mathrm{V}$。试求：① 电路名称；② 描述电流连续条件下 $u_o, i_o$ 波形；③ 计算导通时间 $t_{\mathrm{on}}$；④ 简述工作过程。

**解**：
1. **电路名称**：**降压斩波电路（Buck 电路）**。
2. **波形特征（CCM 模式）**：输出电压 $u_o$ 为幅值 $40\,\mathrm{V}$、周期 $T_s = 25\,\mu\mathrm{s}$、高电平宽 $t_{\mathrm{on}}$、低电平 $0\,\mathrm{V}$ 宽 $t_{\mathrm{off}}$ 的矩形脉冲波；输出电流 $i_o$ 在均值 $I_o = (U_o - E_M)/R$ 附近呈连续的锯齿形脉动（$t_{\mathrm{on}}$ 段上升、$t_{\mathrm{off}}$ 段下降，恒大于零）。
3. **计算导通时间 $t_{\mathrm{on}}$**：
   $$
   T_s = \frac{1}{f_s} = \frac{1}{40 \times 10^3} = 25\,\mu\mathrm{s}, \qquad
   D = \frac{U_o}{E} = \frac{26}{40} = 0.65,
   $$
   $$
   t_{\mathrm{on}} = D T_s = 0.65 \times 25 = 16.25\,\mu\mathrm{s}.
   $$
4. **工作过程**：
   - **$0 \sim t_{\mathrm{on}}$ 时段**：开关管 $V$ 导通，$VD$ 承受反压 $E$ 截止，电源经 $V$ 向负载供电并向电感 $L$ 储能，$u_o = E = 40\,\mathrm{V}$，$i_o$ 随电感储能上升；
   - **$t_{\mathrm{on}} \sim T_s$ 时段**：开关管 $V$ 关断，电感释放磁场能维持正向电流经续流二极管 $VD$ 续流，负载两端电压被钳位为 $u_o = 0$，$i_o$ 逐渐下降。

[《04-1_第4章_基本斩波电路》PDF p.11–18、p.26](https://drive.google.com/file/d/1FEqUpf0cGSnyNQrzk-ZrHXGM0gYcyST4/view)

### 例 4-2（《04-2》p.6 主观题）：电流可逆斩波电路象限与导通器件判别

**题目**：电流可逆斩波电路及 $u_o, i_o$ 波形如图 4-9 所示。试判断在 $t_1 \sim t_2$ 期间电路中哪只电力电子器件导通？此时直流电动机工作在什么运行状态？并补充分析其余各时段导通器件。

**解**：
1. **$t_1 \sim t_2$ 期间判别**：观察图 4-9 波形，在 $t_1 \sim t_2$ 内输出电压 **$u_o = E > 0$**，且负载电流 **$i_o > 0$（向右流）并线性上升**。电流只能从电源正端经上管 **$V_1$** 流向负载与电机，电源向电机输送能量，故 **$V_1$ 导通，直流电动机工作在正向电动运行状态（第 1 象限）**。
2. **全周期四段完整复核（巩固两象限切换逻辑）**：
   - **$t_1 \sim t_2$**：$u_o = E, i_o > 0$ 上升 $\implies$ **$V_1$ 导通**（电动供能）；
   - **$t_2 \sim t_3$**：$u_o = 0, i_o > 0$ 下降 $\implies$ **$VD_1$ 续流**（电感释能维持正向电流）；
   - **$t_3 \sim t_4$**：$u_o = 0, i_o < 0$ 反向增大 $\implies$ **$V_2$ 导通**（电机反电动势 $E_M$ 经 $V_2$ 短路向电感 $L$ 储能，开始再生制动）；
   - **$t_4 \sim t_5$**：$u_o = E, i_o < 0$ 绝对值减小 $\implies$ **$VD_2$ 续流**（$E_M$ 与 $L$ 串联泵升，经 $VD_2$ 将能量回馈至直流电源 $E$，完成第 2 象限再生制动）。

[《04-2_第4章_复合与多重斩波电路》PDF p.3–6](https://drive.google.com/file/d/1nABUWsLB32cPX3YsdmzqjRzKus8RtBeU/view)
