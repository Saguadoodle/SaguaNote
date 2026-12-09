# 第 1 章 电力电子器件

> **参考资料**：[《01-1_第1章_电力电子器件_动画讲义》PDF p.1–122](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.1–121](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.1–1.6（PDF p.20–60）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)  
> **考纲定位**：掌握不可控、半控与全控器件的工作原理、静动态特性、额定电流有效值换算、驱动保护与串并联均压均流  
> **讲义对照说明**：`01-1` 动画讲义在 p.55 增设了晶闸管额定电流分步求解页，自 p.56 起页序较 `01-2` 标准讲义顺延 1 页（即 `01-1` p.$k$ 对应 `01-2` p.$(k-1)$），下文均按各自实际 PDF 页序精确标注。

电力电子器件是构成一切变流电路的物理开关核心。本章沿「不可控（电力二极管）$\rightarrow$ 半控（晶闸管）$\rightarrow$ 全控（GTO、GTR、电力 MOSFET、IGBT）$\rightarrow$ 宽禁带新器件（SiC、GaN）$\rightarrow$ 驱动、保护、散热与串并联」的脉络展开，核心在于理解**通断控制能力、导通压降（电导调制）与开关速度（少子存储）之间的物理权衡**。

## 1. 电力电子器件的特征与分类

### 1.1 主要工作特征

与信息电子器件相比，电力电子器件处理电功率的能力高出数个数量级，通常具有以下共性特征：
1. **以开关状态运行**：为降低自身损耗，器件只在导通与阻断两种极端状态间切换；
2. **损耗决定散热与定额**：器件总损耗包括**通态损耗**（通常占比最大）、**断态漏流损耗**与**开关损耗**（高频化后显著上升）。<span class="hl-warn">任何器件的额定电流都是在指定管壳温度与冷却条件（自然风冷、强迫风冷或循环水冷）下给出的</span>；
3. **需要驱动与隔离**：主电路承受高电压、大电流，须经独立驱动电路实现信号放大与强弱电隔离。

### 1.2 三维分类体系

| 分类维度 | 类别 | 代表器件 | 物理与控制特征 |
| :--- | :--- | :--- | :--- |
| **按控制能力** | <span class="hl-term">不可控器件</span> | 电力二极管（Power Diode） | 通断完全由外电路电压电流决定，无控制端 |
| **按控制能力** | <span class="hl-term">半控型器件</span> | 晶闸管（SCR）及其派生器件 | <mark>门极只能控制开通，不能控制关断</mark>；关断依赖外电路换流 |
| **按控制能力** | <span class="hl-term">全控型器件</span> | GTO、GTR、电力 MOSFET、IGBT | 开通与关断均由控制端决定，具备自关断能力，使高频 PWM 成为可能 |
| **按载流子性质** | <span class="hl-term">单极型</span> / <span class="hl-term">双极型</span> / <span class="hl-term">复合型</span> | MOSFET（单极）；二极管、SCR、GTO、GTR（双极）；IGBT（复合） | **单极型开关快但高压通态压降大；双极型因电导调制压降小但存在少子存储、开关较慢** |
| **按驱动信号** | **电流驱动型** / **电压驱动型** | SCR、GTO、GTR（电流驱动）；电力 MOSFET、IGBT（电压驱动） | 电压（场控）型输入阻抗极高、稳态驱动功率近零，是高频化首选 |

[《01-1_第1章_电力电子器件_动画讲义》PDF p.2–14](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.2–14](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.1（PDF p.20–21）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 2. 不可控器件：电力二极管

### 2.1 结构与电导调制效应

电力二极管通常采用 **$\mathrm{P}^+\text{–}\mathrm{N}^-\text{–}\mathrm{N}^+$** 垂直导电结构，中间厚而低掺杂的 $\mathrm{N}^-$ 漂移区用于承受高反向电压。若仅靠原有低浓度多子导电，如此厚的漂移区将导致极高的通态电阻；但在正向导通时，两侧重掺杂区向漂移区注入大量少数载流子，使漂移区载流子浓度剧增、体电阻大幅下降——这一物理机制称为 <span class="hl-term">电导调制效应</span>。

> **物理直觉（贯穿双极型器件的统一主线）**：电导调制效应让电力二极管、晶闸管和 IGBT 在承受数千伏高耐压的同时，仍能保持 $1\text{–}3\,\mathrm{V}$ 级别的较低通态压降；然而它的硬币反面是**少子存储效应**——关断时必须先把这些注入的少子抽走或复合完毕，从而引出反向恢复时间（二极管）与拖尾电流（IGBT）。

### 2.2 静态特性与动态反向恢复特性

- **静态伏安特性**：正向电压越过门槛电压 $U_{\mathrm{TO}}$ 后电流迅速上升；反向仅流过极小漏电流，若反向电压超过雪崩击穿值则电流剧增（电击穿若限流可恢复，热击穿则永久损坏）。
- **动态开关过程**：
  - **开通过程**：存在 <span class="hl-term">正向恢复时间</span> $t_{\mathrm{fr}}$，由于电导调制尚未完全建立，管压降会出现短暂的正向过冲 $U_{\mathrm{FP}}$ 后回落至稳态压降 $U_F$。
  - **关断过程**：外加反向电压时，正向电流 $I_F$ 以斜率 $\mathrm{d}i_F/\mathrm{d}t$ 下降过零后不能立即归零，而是出现反向恢复电流峰值 $I_{\mathrm{RP}}$ 及反向过电压尖峰 $U_{\mathrm{RP}}$。从电流过零时刻 $t_0$ 到反向电流衰减至接近零（$t_2$）的总时长称为 <span class="hl-term">反向恢复时间</span> $t_{\mathrm{rr}} = t_d + t_f$（延迟时间 $t_d$ 与下降时间 $t_f$ 之和）。

<figure>

![电力二极管开通过程的正向恢复与关断过程的反向恢复波形](/images/power-electronics/ch01/diode-dynamic.png)

<figcaption>图 1-1　电力二极管的动态特性：开通过程正向恢复与关断过程反向恢复。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.21（同 《01-2》 p.21）。</figcaption>
</figure>

### 2.3 主要参数与类型

- **正向平均电流 $I_{F(\mathrm{AV})}$**：在指定管壳温度与散热条件下，允许流过的最大**工频正弦半波电流平均值**。由正弦半波波形系数 $K_f = I_{\mathrm{RMS}} / I_{\mathrm{AV}} = \frac{I_m/2}{I_m/\pi} = \frac{\pi}{2} \approx 1.57$，器件允许的最大电流有效值被锁定为 $I_{F,\mathrm{RMS},\max} = 1.57 I_{F(\mathrm{AV})}$。
- **反向重复峰值电压 $U_{\mathrm{RRM}}$**：允许重复施加的最高反向峰值电压，选型时通常按电路最大反向峰值的 $2\text{–}3$ 倍留取安全裕量。
- **三大类型**：普通整流管（工频、$t_{\mathrm{rr}}$ 较大）、快恢复二极管（FRD，$t_{\mathrm{rr}}$ 数百 ns 级，广泛用作 IGBT 续流二极管）、肖特基势垒二极管（SBD，单极型、无少子存储、$t_{\mathrm{rr}}$ 极短且压降低，但耐压较低；SiC 肖特基二极管已将耐压提升至千伏级）。

[《01-1_第1章_电力电子器件_动画讲义》PDF p.15–27](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.15–27](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.2（PDF p.22–25）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 3. 半控型器件：晶闸管（SCR）

### 3.1 四层三端结构与双晶体管正反馈模型

<span class="hl-term">晶闸管</span>（Thyristor / SCR）具有阳极 $A$、阴极 $K$、门极 $G$ 三个引出端和 $\mathrm{P}_1\mathrm{N}_1\mathrm{P}_2\mathrm{N}_2$ 四层半导体结构（含 $J_1, J_2, J_3$ 三个 PN 结）。将其沿中间斜切，可等效为一个 PNP 管 $T_1$ 与一个 NPN 管 $T_2$ 交叉耦合的正反馈电路（图 1-2）。

<figure>

![晶闸管双晶体管等效模型与正反馈工作原理电路](/images/power-electronics/ch01/scr-structure-model.png)

<figcaption>图 1-2　晶闸管双晶体管等效模型（e）及正反馈工作原理（f）。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.33（同 《01-2》 p.33）。</figcaption>
</figure>

设 $T_1, T_2$ 的共基极电流增益分别为 $\alpha_1, \alpha_2$，共基极漏电流分别为 $I_{\mathrm{CBO1}}, I_{\mathrm{CBO2}}$。由基尔霍夫电流定律列写阳极电流 $I_A$ 与集电极电流关系：

$$
\begin{aligned}
I_{C1} &= \alpha_1 I_A + I_{\mathrm{CBO1}}, \\
I_{C2} &= \alpha_2 I_K + I_{\mathrm{CBO2}} = \alpha_2 (I_A + I_G) + I_{\mathrm{CBO2}}, \\
I_A &= I_{C1} + I_{C2}.
\end{aligned}
$$

联立消去 $I_{C1}, I_{C2}$，解得晶闸管阳极电流表达式：

$$
I_A = \frac{\alpha_2 I_G + I_{\mathrm{CBO1}} + I_{\mathrm{CBO2}}}{1 - (\alpha_1 + \alpha_2)}.
$$

<div class="hl-key">

**晶闸管导通与关断核心判据**：
1. **阻断态**：当 $I_G = 0$ 时电流极小，$\alpha_1 + \alpha_2 \ll 1$，$I_A$ 仅为微弱漏电流；
2. **正常导通条件**：<mark>阳极与阴极间加正向电压（$U_{AK} > 0$）且门极与阴极间同时施加适当正向触发电流 $I_G$</mark>，引起 $\alpha_1, \alpha_2$ 增大并形成强烈正反馈，当 $\alpha_1 + \alpha_2 \to 1$ 时分母趋于零，器件迅速进入饱和导通状态，电流由外电路负载决定；
3. **半控本质与关断条件**：一旦导通，即使撤除 $I_G$，内部正反馈仍维持导通（门极失去控制作用）；<span class="hl-warn">要使已导通晶闸管关断，必须依靠外电路使阳极电流 $I_A$ 降至维持电流 $I_H$ 以下</span>（或加反向阳极电压维持足够关断时间 $t_q$）。

</div>

::: warning 晶闸管的三种非正常误导通途径
在 $I_G = 0$ 时，以下三种异常工况也会触发晶闸管误导通，工程中必须设法防范：
1. **阳极正向电压过高**（超过正向转折电压 $U_{\mathrm{BO}}$，引发雪崩倍增）；
2. **断态电压上升率 $\mathrm{d}u/\mathrm{d}t$ 过高**（通过 $J_2$ 结寄生电容产生位移电流充当触发电流）；
3. **结温过高**（漏电流 $I_{\mathrm{CBO}}$ 剧增引起 $\alpha_1+\alpha_2$ 增大）。
:::

### 3.2 静态伏安特性、开关过程与关键参数

<figure>

![晶闸管静态伏安特性曲线及电压电流关键参数标注](/images/power-electronics/ch01/scr-vi-curve.png)

<figcaption>图 1-3　晶闸管静态伏安特性与主要电压电流参数。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.38（同 《01-2》 p.38）。</figcaption>
</figure>

| 参数符号 | 参数名称 | 物理定义与工程选型口径 |
| :--- | :--- | :--- |
| $U_{\mathrm{DRM}}, U_{\mathrm{RRM}}$ | 断态 / 反向重复峰值电压 | 取二者中**较小值**标定为晶闸管额定电压 $U_N$；工程选型取电路最大正/反向峰值电压的 **$2\text{–}3$ 倍** |
| $I_{T(\mathrm{AV})}$ | <span class="hl-term">通态平均电流</span> | 环境 $40\,^\circ\mathrm{C}$、标准散热下允许的最大工频正弦半波电流平均值；<mark>非标准波形必须按有效值相等原则换算</mark>：$I_{T(\mathrm{AV})} = (1.5\text{–}2)\,I_T / 1.57$ |
| $I_H$ | <span class="hl-term">维持电流</span> | 维持晶闸管继续导通所需的最小阳极电流（数十至数百 mA）；**结温越高，$I_H$ 越小** |
| $I_L$ | <span class="hl-term">擎住电流</span> | 晶闸管刚从断态转入通态并**移除门极触发信号后**能维持导通所需的最小阳极电流；通常 <span class="hl-warn">$I_L \approx (2\text{–}4)\,I_H$</span> |
| $t_{\mathrm{gt}}, t_q$ | 开通时间 / 关断时间 | $t_{\mathrm{gt}} = t_d + t_r$（约数 $\mu\mathrm{s}$，触发脉冲宽度须略大于 $t_{\mathrm{gt}}$）；$t_q = t_{\mathrm{rr}} + t_{\mathrm{gr}}$（数十至数百 $\mu\mathrm{s}$，直接制约有源逆变最小逆变角 $\beta_{\min}$） |
| $\mathrm{d}u/\mathrm{d}t, \mathrm{d}i/\mathrm{d}t$ | 断态电压 / 通态电流临界上升率 | 超过 $\mathrm{d}u/\mathrm{d}t$ 易误导通；超过 $\mathrm{d}i/\mathrm{d}t$ 会因导通区来不及扩展而引发局部过热烧毁 |

> **派生器件速览**：快速晶闸管（FST，$t_q$ 缩至数十 $\mu\mathrm{s}$）、双向晶闸管（TRIAC，等效两只反并联 SCR，仅一个门极，广泛用于交流调压）、逆导晶闸管（RCT，内部反并联快恢复二极管）、光控晶闸管（LTT，光纤触发实现高压天然隔离，用于特高压直流输电换流阀）。

[《01-1_第1章_电力电子器件_动画讲义》PDF p.30–55](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.30–54](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.3（PDF p.26–34）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 4. 全控型器件：GTO、GTR、电力 MOSFET 与 IGBT

### 4.1 早期全控器件：GTO 与 GTR

- **门极可关断晶闸管（GTO）**：虽同为 PNPN 四层三端结构，但采用阴极—门极多元细条集成设计；门极加正脉冲开通，加**大电流负脉冲**抽走空穴电流破坏正反馈实现关断。缺陷在于<span class="hl-warn">关断增益极低（仅 $3\text{–}5$）</span>，导致门极关断驱动与吸收电路庞大，现已基本被 IGCT 与大功率 IGBT 替代。
- **电力晶体管（GTR）**：耐高压大电流的双极型三极管（BJT），电流驱动、通态压降低，但存在**电流放大倍数低、驱动功率大**及严重的 <span class="hl-term">二次击穿</span> 现象——局部热集中形成负阻导致永久烧毁，其安全工作区（SOA）被最高耐压 $U_{\mathrm{CEM}}$、最大电流 $I_{\mathrm{CM}}$、最大功耗 $P_{\mathrm{CM}}$ 与二次击穿临界线四重边界围限。

### 4.2 电力 MOSFET

<span class="hl-term">电力 MOSFET</span> 以 N 沟道增强型垂直导电多元结构（VDMOS）为主，属于**电压驱动型单极器件**（仅多子参与导电，无少子存储问题），因此开关速度极快（工作频率可达数百 kHz 至 MHz 级），且**通态电阻 $R_{\mathrm{DS(on)}}$ 具有正温度系数**，天然利于并联均流。其主要局限在于高压下 $\mathrm{N}^-$ 漂移区变厚且缺乏电导调制，通态电阻急剧上升，故传统硅基 MOSFET 主要应用于**低压高频**场景。

<figure>

![电力 MOSFET 转移特性与输出特性三个工作区](/images/power-electronics/ch01/mosfet-characteristics.png)

<figcaption>图 1-4　电力 MOSFET 转移特性（a）与输出特性（b）。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.65（同 《01-2》 p.64）。</figcaption>
</figure>

::: warning 术语口径辨析：MOSFET 的「饱和区」与双极型器件完全相反
- 在 **电力 MOSFET 输出特性**（图 1-4(b)）中：紧靠纵轴的低压降区域称为 <span class="hl-warn">非饱和区（可变电阻区）</span>，右侧恒流平坦区称为 <span class="hl-warn">饱和区（恒流区）</span>；作开关使用时工作在**截止区与非饱和区**，饱和区仅用于短路限流保护。
- 而在 **GTR / IGBT 输出特性**中：紧靠纵轴的低压降导通区称为**饱和区**，中间平坦区称为**有源区（放大区）**；作开关使用时工作在**正向阻断（截止）区与饱和区**。阅读题目时务必先看清器件类型。
:::

- **动态特性与极间电容**：电力 MOSFET 的开关延迟本质上是对栅源电容 $C_{\mathrm{GS}}$、栅漏电容 $C_{\mathrm{GD}}$（存在米勒效应）与漏源电容 $C_{\mathrm{DS}}$ 的充放电过程；驱动电路须具备足够的瞬时拉/灌电流能力以缩短开关时间，同时薄栅氧层极易受静电击穿。

### 4.3 绝缘栅双极型晶体管（IGBT）

<span class="hl-term">IGBT</span>（Insulated Gate Bipolar Transistor）是电力 MOSFET 与 GTR 的复合器件，在结构上相当于在垂直导电功率 MOSFET 底部增加一层 $\mathrm{P}^+$ 注入区，等效电路为**用电力 MOSFET 驱动一只 PNP 功率三极管**（图 1-5）。它集成了 MOSFET **电压驱动、高输入阻抗、开关较快**与双极型器件 **电导调制、高压通态压降低** 的双重优势，成为当今中大功率变流器的核心主力器件。

<figure>

![IGBT 基本结构、等效电路与电气图形符号](/images/power-electronics/ch01/igbt-structure-equiv.png)

<figcaption>图 1-5　N 沟道 IGBT 基本结构（a）、等效电路（b）与图形符号（c）。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.71（同 《01-2》 p.70）。</figcaption>
</figure>

- **静态特性与温度系数**：导通由栅射电压 $U_{\mathrm{GE}} > U_{\mathrm{GE(th)}}$ 控制；开启电压 $U_{\mathrm{GE(th)}}$ 具有负温度系数，老一代穿通型（PT）IGBT 压降呈负温度系数、不可直接简单并联（现代沟槽场截止型 IGBT 在大电流段已改善为正温度系数，但仍须注意均流）。
- **动态特性与拖尾电流**：开通速度较快；关断时集电极电流 $I_C$ 先随 MOS 沟道关闭快速跌落（$t_{\mathrm{fi1}}$ 段），随后因 PNP 管漂移区存储的少子空穴只能靠内部复合消失而出现缓慢的 <span class="hl-term">拖尾电流</span>（$t_{\mathrm{fi2}}$ 段，图 1-6）。<mark>拖尾电流与上升后的高 $U_{\mathrm{CE}}$ 交叠产生显著关断损耗，是制约 IGBT 最高工作频率（通常数十 kHz 以内）的根本原因</mark>。

<figure>

![IGBT 开关过程栅压、集电极电流拖尾及管压降波形](/images/power-electronics/ch01/igbt-switching-tail.png)

<figcaption>图 1-6　IGBT 动态开关过程波形，注意关断阶段的拖尾电流 <i>t</i><sub>fi2</sub>。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.75（同 《01-2》 p.74）。</figcaption>
</figure>

- **擎住效应（Latch-up）**：IGBT 内部四层结构天然形成一只寄生晶闸管；当集电极电流过大或 $\mathrm{d}u/\mathrm{d}t$ 过高时，P 体区横向空穴电流在体电阻 $R_s$ 上产生的压降足以使寄生 NPN 管导通，触发寄生晶闸管自锁，导致<span class="hl-warn">栅极彻底失去关断控制能力直至烧毁</span>（静态擎住与动态擎住）。实际使用中需严控最大集电极电流、选用合适栅极电阻 $R_G$ 并在保管时对栅射极防静电短接。

### 4.4 主流电力电子器件综合对照

| 器件 | 可控性 | 驱动类型 | 导通压降（高压） | 开关频率 | 当前工程定位 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **电力二极管** | 不可控 | 无 | 低（双极电导调制） | 工频 / 快恢复中高频 | 不可控整流、续流与钳位主力 |
| **晶闸管（SCR）** | 半控 | 电流驱动 | 极低 | 低（工频至数百 Hz） | 特高压直流输电、超大功率相控整流主力 |
| **GTO / GTR** | 全控 | 电流驱动 | 低 / 较低 | 低 | 已基本停产或被 IGBT / IGCT 替代 |
| **电力 MOSFET** | 全控 | 电压驱动 | 高（单极无电导调制） | 高（$100\,\mathrm{kHz}$–MHz） | 低压大电流、高频开关电源主要应用场景 |
| **IGBT** | 全控 | 电压驱动 | 低（电导调制） | 中（数 kHz–$50\,\mathrm{kHz}$） | 新能源逆变、高铁、工业变频中大功率主力 |
| **SiC MOSFET** | 全控 | 电压驱动 | 很低 | 很高（数十至数百 kHz） | $650\text{–}1700\,\mathrm{V}$ 及以上高压高频，逐步替代硅 IGBT |
| **GaN HEMT** | 全控 | 电压驱动 | 极低 | 极高（数百 kHz–MHz） | 快充、数据中心电源，替代低压硅 MOSFET |

[《01-1_第1章_电力电子器件_动画讲义》PDF p.57–83](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.56–82](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.4（PDF p.35–46）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 5. 新型器件与宽禁带半导体（SiC / GaN）

现代大功率硅器件还衍生出<strong>集成门极换流晶闸管（IGCT）</strong>（硬驱动关断、大电流高压中大功率）、<strong>电子注入增强栅晶体管（IEGT）</strong>与 **MOS 控制晶闸管（MCT）**。近年来快速发展的是以<strong>碳化硅（SiC）</strong>和<strong>氮化镓（GaN）</strong>为代表的 <span class="hl-term">宽禁带半导体</span>（Wide Bandgap, WBG）器件：

| 物理参数 | Si（传统硅） | GaAs | **SiC（碳化硅）** | **GaN（氮化镓）** | 工程优势对应 |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 禁带宽度（eV） | $1.1$ | $1.4$ | **$3.2$** | **$3.4$** | 高耐温、低本征漏电流 |
| 临界击穿电场（MV/cm） | $0.3$ | $0.4$ | **$3.5$** | **$3.3$** | 约 $10$ 倍于硅，漂移区大幅减薄、耐高压且低阻 |
| 电子迁移率（$\mathrm{cm^2/(V\cdot s)}$） | $1500$ | $8500$ | $650$ | **$2000$** | 极低导通阻抗与高速开关 |
| 饱和漂移速度（$10^7\,\mathrm{cm/s}$） | $1.0$ | $2.0$ | **$2.0$** | **$2.5$** | 支持极高开关频率 |
| 导热系数（$\mathrm{W/(cm\cdot K)}$） | $1.5$ | $0.54$ | **$4.9$** | $2.2$ | SiC 散热能力超过硅 $3$ 倍，适合高功率密度模块 |

<figure>

![Si、GaN 与 SiC 三种半导体材料五维物理性能雷达对比图](/images/power-electronics/ch01/wbg-radar.png)

<figcaption>图 1-7　Si、GaN 与 SiC 核心物理性能对比雷达图。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.95（同 《01-2》 p.94）。</figcaption>
</figure>

[《01-1_第1章_电力电子器件_动画讲义》PDF p.86–100](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.85–99](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.5（PDF p.47–52）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 6. 电力电子器件的驱动、保护、缓冲与串并联

### 6.1 典型驱动参数与隔离

- **晶闸管触发电路**：要求脉冲前沿陡峭、幅值与宽度足够（宽于开通时间 $t_{\mathrm{gt}}$），常采用**脉冲变压器隔离**或**光耦隔离**。
- **电力 MOSFET / IGBT 驱动**：典型开通栅压——**MOSFET 取 $+10\text{–}15\,\mathrm{V}$**，**IGBT 取 $+15\text{–}20\,\mathrm{V}$**（经典值 $+15\,\mathrm{V}$）；<mark>关断时施加负偏压 $-5\,\mathrm{V} \sim -15\,\mathrm{V}$</mark>，既能加快关断、降低关断损耗，又能有效防止米勒效应引起的误导通。

### 6.2 过压/过流保护与缓冲电路（Snubber）

- **过流保护**：快速熔断器、直流快速断路器及电子封锁保护（检测 $U_{\mathrm{CE}}$ 退饱和或霍尔电流信号，微秒级封锁驱动）。
- **过压保护**：避雷器、阻容吸收电路、硒堆或压敏电阻（MOV），吸收变压器合闸及关断瞬间由线路电感 $\Delta i/\Delta t$ 引起的尖峰过电压。
- **缓冲电路**：
  - **关断缓冲（$\mathrm{d}u/\mathrm{d}t$ 抑制电路）**：与开关器件并联电容/阻容二极管网络（图 1-8），关断瞬间分流以限制 $\mathrm{d}u/\mathrm{d}t$、吸收关断过电压并减少开关交叠损耗；其中 **RCD 充放电型（c）** 与 **RCD 放电阻止型（d）** 利用二极管 $VD_s$ 实现「关断低阻快速吸收、开通限流平缓放电」。
  - **开通缓冲（$\mathrm{d}i/\mathrm{d}t$ 抑制电路）**：在开关支路中**串联小电感**（并配续流泄放支路），限制开通瞬间电流上升率并减小开通损耗。

<figure>

![C型、RC型、RC-VD充放电型与RC-VD放电阻止型四种关断缓冲电路](/images/power-electronics/ch01/snubber-circuits.png)

<figcaption>图 1-8　四种常用关断缓冲电路（图 1-44）。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.114（同 《01-2》 p.113）。</figcaption>
</figure>

### 6.3 器件串联均压与并联均流

| 连接目的 | 工程难题 | 静态均衡措施 | 动态均衡措施 |
| :--- | :--- | :--- | :--- |
| **串联（提耐压）** | 漏电流差异导致静态电压分配不均；开通/关断延迟差异导致动态某管独承全压 | 挑选参数一致器件；**并联静态均压电阻 $R_P$**（满足 $R_P \ll R_{\text{断态漏阻}}$） | **并联 $RC$ 动态均压缓冲电路**；采用**同步强触发脉冲**减小开通时刻分散性 |
| **并联（扩电流）** | 通态压降差异与负温度系数引发热失控（电流越大的管子越热、压降越低、抢流更严重） | 挑选通态特性一致器件；**串联均流电阻或均流电抗器** | 采用**强触发脉冲**与对称母排布线（减小寄生电感不对称）；<span class="hl-warn">既串又并时通常采用「先串后并」</span> |

[《01-1_第1章_电力电子器件_动画讲义》PDF p.102–121](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.101–120](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view) · [王鲁杨《电力电子技术》（第 2 版）§1.6（PDF p.53–58）](https://drive.google.com/file/d/1F-y6PNM1XwOoPnFpCHuuWfGqcEXM2O1F/view)

## 7. 本章作业与解析

### 例 1-1（动画讲义 p.53–55 典型计算题）：由额定电流反推非正弦半波最大允许电流

**题目**：某晶闸管额定通态平均电流 $I_{T(\mathrm{AV})} = 100\,\mathrm{A}$，它所通过的周期电流波形如下图所示（每周期 $2\pi$ 内在 $\omega t \in [\pi/3, \pi]$ 段导通正弦波 $i(\omega t) = I_m \sin\omega t$，其余时段为零）。在不计安全裕量的理论极限下，求该晶闸管实际所能输出的最大平均电流 $I_d$ 及相应的电流峰值 $I_m$。

<figure>

![晶闸管在每个周期 π/3 至 π 区间导通正弦波的电流波形](/images/power-electronics/ch01/scr-current-ex.png)

<figcaption>图 1-9　例 1-1 晶闸管通态电流波形。来源 《01-1_第1章_电力电子器件_动画讲义》，PDF p.55。</figcaption>
</figure>

**解**：
1. **明确热等效核心原则**：器件发热取决于电流有效值，额定通态平均电流 $I_{T(\mathrm{AV})} = 100\,\mathrm{A}$ 所锁定的是最大允许电流有效值：
   $$
   I_{T,\max} = 1.57\,I_{T(\mathrm{AV})} = 1.57 \times 100 = 157\,\mathrm{A}.
   $$
2. **求题设截断正弦波的有效值 $I_T$（用峰值 $I_m$ 表示）**：
   $$
   \begin{aligned}
   I_T^2 &= \frac{1}{2\pi}\int_{\pi/3}^{\pi} (I_m \sin\omega t)^2\,\mathrm{d}(\omega t)
          = \frac{I_m^2}{2\pi}\int_{\pi/3}^{\pi}\frac{1 - \cos 2x}{2}\,\mathrm{d}x \\
         &= \frac{I_m^2}{2\pi}\left[\frac{x}{2} - \frac{\sin 2x}{4}\right]_{\pi/3}^{\pi}
          = \frac{I_m^2}{2\pi}\left(\frac{\pi}{3} + \frac{\sqrt{3}}{8}\right)
          \approx \frac{1.2637}{2\pi}I_m^2 \approx 0.2011\,I_m^2,
   \end{aligned}
   $$
   开方得 $I_T = 0.4485\,I_m$。
3. **令 $I_T = I_{T,\max}$ 反解电流峰值 $I_m$**：
   $$
   0.4485\,I_m = 157\,\mathrm{A} \implies I_m = \frac{157}{0.4485} \approx 350.1\,\mathrm{A} \approx 350\,\mathrm{A}.
   $$
4. **回算实际最大平均电流 $I_d$**：
   $$
   I_d = \frac{1}{2\pi}\int_{\pi/3}^{\pi} I_m \sin\omega t\,\mathrm{d}(\omega t)
       = \frac{I_m}{2\pi}\left[-\cos\omega t\right]_{\pi/3}^{\pi}
       = \frac{I_m}{2\pi}\left(1 + \frac{1}{2}\right)
       = \frac{3I_m}{4\pi}
       \approx 0.2387 \times 350 \approx 83.6\,\mathrm{A}.
   $$

::: tip 解题复核要点
当导通角由 $180^\circ$ 缩减为 $120^\circ$（$\pi/3 \to \pi$）时，电流波形更尖陡、波形系数 $K_f = I_T / I_d = 0.4485 / 0.2387 \approx 1.88 > 1.57$，因此在相同有效值（相同发热量）约束下，**实际允许输出的平均电流 $83.6\,\mathrm{A}$ 明显低于铭牌标称的 $100\,\mathrm{A}$**，不可直接套用 $I_d = I_{T(\mathrm{AV})}$。
:::

[《01-1_第1章_电力电子器件_动画讲义》PDF p.53–55](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.53–54](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view)

### 课件随堂题 1（p.52 单选题）：晶闸管正常工作特性辨析

**题目**：晶闸管正常工作特性中，（ ）的描述是正确的。
A. 由于负载电感的作用，晶闸管可能流过反向阳极电流  
B. 只要门极有触发电流，晶闸管就能开通  
C. 晶闸管一旦导通，门极就失去控制作用  
D. 若要使已导通的晶闸管关断，只需使流过晶闸管的阳极电流降到擎住电流以下

**解析**：
- 选 **C**。
- 逐项排错：A 错，晶闸管具有单向导电性，负载电感只能维持**正向**阳极电流续流，不可能流过稳态反向阳极电流；B 错，还必须满足阳极—阴极承受**正向电压**的前提；D 错，维持导通的关断下限是**维持电流 $I_H$**，而非擎住电流 $I_L$（$I_L \approx 2\text{–}4\,I_H$，电流降至 $I_L$ 以下但仍高于 $I_H$ 时不会关断）。

[《01-1_第1章_电力电子器件_动画讲义》PDF p.45、p.52](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.45、p.52](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view)

### 课件随堂题 2（01-1 p.85、p.101 单选题）：器件驱动端与电流容量对比

**题目**：
1. IGBT 属于电压驱动型器件，它的驱动控制信号加在（ ）之间。（A. 阳极与阴极；B. 门极与阴极；C. 集电极与发射极；D. 栅极与发射极）
2. 下列电力电子器件中，电流容量最大的是（ ）。（A. SCR；B. GTR；C. Power MOSFET；D. IGBT）

**解析**：
1. 选 **D（栅极与发射极）**。IGBT 三端为栅极（G）、集电极（C）和发射极（E），驱动电压加在 G–E 之间（典型 $+15\,\mathrm{V}$ 开通、$-5\,\mathrm{V} \sim -15\,\mathrm{V}$ 关断）。
2. 选 **A（SCR）**。普通晶闸管（SCR）单管耐压可达数千伏至十千伏级、通流容量可达数千安培，仍是特高压直流输电等超大功率领域容量最大的器件。

[《01-1_第1章_电力电子器件_动画讲义》PDF p.85、p.101](https://drive.google.com/file/d/1DsrN2kaUb26OCTs7MvBgtLQnwAdZ4-HM/view) · [《01-2_第1章_电力电子器件_标准讲义》PDF p.84、p.100](https://drive.google.com/file/d/1DkZCkGymB90Sf5Wafi-ETHuWzeKfyoH3/view)
