# 第 3 章 逻辑门电路

逻辑符号规定功能，器件的电压、电流和时序规格决定多个门能否可靠互连。

## MOS 开关与 CMOS 门

### MOS 管电极与电压控制特性

MOSFET（金属-氧化物-半导体场效应晶体管）利用栅极电场改变半导体表面的载流子分布，是一种<span class="hl-term">电压控制型器件</span>。栅极与半导体之间有绝缘氧化层，理想直流输入电流近似为零，但栅电容在切换时仍需充放电。增强型 MOS 管在零栅源电压下没有预先形成的导电沟道，施加足够的栅源电压后才建立反型沟道。

| 电极 | 物理作用与常规接法 |
| --- | --- |
| G（Gate，栅极） | 通过电场控制沟道，CMOS 门中接逻辑输入。 |
| D（Drain，漏极） | 与源极构成主电流通路，CMOS 反相器中两管漏极相连形成输出。 |
| S（Source，源极） | 向沟道提供主要载流子，以其电位为栅极控制电压的参考。常规 CMOS 反相器中 nMOS 源极接低电位，pMOS 源极接高电位。 |
| B（Body，衬底 / 体端） | 与源、漏形成 PN 结，并通过体偏置影响阈值。CMOS 中 nMOS 体端通常接最低电位 $V_{SS}$，pMOS 体端通常接最高电位 $V_{DD}$，使体结保持反偏或零偏。独立三端 MOS 管通常在内部连接 B 与 S。 |

电路符号中与沟道隔开的电极是 G，体端箭头体现 PN 结方向，简化符号可能省略 B。增强型器件的常见 CMOS 门符号还可用栅极小圆圈辨认 pMOS。分析应结合题图的沟道类型、端子标识及连接方式。

[第 3 章课件 p.6–8、p.11](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view)

### 核心参数与电路符号

设 $V_G$、$V_D$、$V_S$ 为相对于同一参考点的电位，双下标电压按前一端电位减后一端电位定义。

| 参数或符号 | 定义与工程意义 |
| --- | --- |
| $V_T$ 阈值电压 | 沟道开始形成的栅源电压。增强型 nMOS 的 $V_{TN}>0$，增强型 pMOS 的 $V_{TP}<0$，幅值统一记作 $\lvert V_T \rvert$。 |
| $V_{GS}$ 栅源电压 | $V_{GS}=V_G-V_S$，nMOS 常用的控制电压。 |
| $V_{SG}$ 源栅电压 | $V_{SG}=V_S-V_G$<br>$V_{SG}=-V_{GS}$，pMOS 常用正值进行判定。 |
| $V_{DS}$ 漏源电压 | $V_{DS}=V_D-V_S$，nMOS 正常工作时取非负值。 |
| $V_{SD}$ 源漏电压 | $V_{SD}=V_S-V_D$，pMOS 正常工作时取非负值。 |
| $I_D$ 漏极电流 | 若规定流入 D 为正，正常导通时 nMOS 为正、pMOS 为负。课件及开关题也常以正值表示电流幅值。对于 nMOS 漏极串接上拉电阻且无其他支路的电路，$I_D=(V_{DD}-V_D)/R_D$。 |
| $R_D$ 漏极电阻 | 漏极回路的外接负载电阻，课件也写作 $R_d$。器件的导通电阻另记为 $R_{\mathrm{on}}$。 |
| $g_m$ 跨导 | $g_m=\partial I_D/\partial V_{GS}$，在漏源电压及体偏置固定时描述栅源电压对漏极电流的小信号控制能力，单位为西门子（S）。 |
| $V_{DD}$、$V_{SS}$ | 场效应管电路沿用漏极（D）和源极（S）的电源命名习惯。在常规 CMOS 中分别指高、低电位电源轨，$V_{SS}$ 常取地电位。 |

以课件 p.13 的电阻负载 nMOS 电路为例，源极接地，漏极经 $R_D$ 接 $V_{DD}$，由回路电压定律得 $V_{DD}=I_DR_D+V_D$。因此已知电流时，可先求漏极电位，再计算 $V_{DS}$ 以判定工作区。

[第 3 章课件 p.8–14、p.16](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view)

### 三种工作区域与导通判定

以下采用增强型 MOS 管的理想长沟道静态模型，假设体结未正向导通，阈值已包含所给体偏置的影响。nMOS 取 $V_{DS}\ge 0$，pMOS 取 $V_{SD}\ge 0$，忽略亚阈值漏电和沟道长度调制。定义<span class="hl-term">过驱动电压</span> $V_{\mathrm{ov}}$ 为超过开启阈值的控制电压。

<div class="hl-key hl-formula">

$$
\begin{aligned}
V_{\mathrm{ov},n}&=V_{GS}-V_{TN},\\
V_{\mathrm{ov},p}&=V_{SG}-\lvert V_{TP} \rvert
\end{aligned}
$$

</div>

栅源电压超过阈值后，漏源电压进一步改变沟道沿程的电位分布。以 nMOS 为例，当漏端的栅漏电压降至阈值，即 $V_{GD}=V_{GS}-V_{DS}=V_{TN}$ 时，漏端沟道出现夹断。移项得分界条件 $V_{DS}=V_{\mathrm{ov},n}$，继续提高 $V_{DS}$，电流近似保持不变。pMOS 对应地在 $V_{SD}=V_{\mathrm{ov},p}$ 时到达分界。

| 工作区、电流与开关等效 | 增强型 NMOS / PMOS 电压条件 |
| --- | --- |
| **截止区（Cutoff）**<br>$I_D\approx 0$，等效断开的开关。 | NMOS：$V_{\mathrm{ov},n}\le 0$<br>PMOS：$V_{\mathrm{ov},p}\le 0$ |
| **可变电阻区（Triode，线性区）**<br>沟道连续，电流幅值随漏源电压幅值增大而增大。小漏源电压下等效为受栅压控制的导通电阻。 | NMOS：$V_{\mathrm{ov},n}>0$<br>$0\le V_{DS}<V_{\mathrm{ov},n}$<br>PMOS：$V_{\mathrm{ov},p}>0$<br>$0\le V_{SD}<V_{\mathrm{ov},p}$ |
| **饱和区（Saturation，恒流区）**<br>漏端夹断，电流幅值主要由过驱动电压决定，近似为受控电流源，沟道仍可传导电流。 | NMOS：$V_{\mathrm{ov},n}>0$<br>$V_{DS}\ge V_{\mathrm{ov},n}$<br>PMOS：$V_{\mathrm{ov},p}>0$<br>$V_{SD}\ge V_{\mathrm{ov},p}$ |

<div class="hl-warn">

**饱和区辨析**：MOS 管的饱和区具有近似恒流特性，常用于放大或开关切换过程。双极型三极管（BJT）的饱和区对应发射结、集电结均正向偏置，集射电压通常较小，常用作闭合开关。MOS 的低阻闭合状态通常对应可变电阻区。

</div>

**导通与工作区判定三步法**

1. 识别沟道类型、G/D/S/B 及各端电位。对于源漏结构对称且体结偏置合适的 MOS 电路，nMOS 以较低电位侧作有效源极，pMOS 以较高电位侧作有效源极。若器件指定 S、D 或有内部体二极管，须按实际端子和体结方向检查。若节点电位待求，可先假定导通或截止，按回路关系求电位并回代验证。
2. 计算控制电压。nMOS 比较 $V_{GS}$ 与 $V_{TN}$，pMOS 比较 $V_{SG}$ 与 $\lvert V_{TP} \rvert$。控制电压**大于阈值幅值**时沟道形成，否则在理想模型下截止。
3. 已形成沟道时，再比较 $V_{DS}$ 与 $V_{GS}-V_{TN}$（nMOS），或 $V_{SD}$ 与 $V_{SG}-\lvert V_{TP} \rvert$（pMOS）。漏源电压幅值小于过驱动电压时处于可变电阻区，达到或超过时处于饱和区。最后按相应工作区复核电流和节点电位。

本章作业 3.2.1 只要求判断导通与截止，可按前两步及电阻压降回代完成。需要进一步判定工作区时，再执行第三步。

[第 3 章课件 p.8–14](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view)

### NMOS 与 PMOS 对比及 CMOS 门

| 比较项目 | 增强型 NMOS | 增强型 PMOS |
| --- | --- | --- |
| 沟道主要载流子 | 电子 | 空穴 |
| 阈值电压极性 | $V_{TN}>0$ | $V_{TP}<0$ |
| 导通条件 | $V_{GS}$ 大于 $V_{TN}$ | $V_{SG}$ 大于 $\lvert V_{TP} \rvert$ |
| 有效源极电位 | 通常为主电流通路低电位侧 | 通常为主电流通路高电位侧 |
| CMOS 网络分工 | 下拉网络（趋向 $V_{SS}$） | 上拉网络（趋向 $V_{DD}$） |

CMOS 反相器将 pMOS 接为上拉、nMOS 接为下拉，两栅接输入，两漏接输出。输入为低电平时 pMOS 将输出拉到 $V_{DD}$，输入为高电平时 nMOS 将输出拉到地。实际切换过程中两管可短时间同时导通，且负载电容需要充放电。

<figure>

![CMOS 反相器的 pMOS 上拉与 nMOS 下拉结构](/images/digital-electronics/ch03/cmos-inverter.png)

<figcaption>图 3-1　CMOS 反相器。来源 第 3 章课件 PDF p.16。</figcaption>
</figure>

| 门 | nMOS 下拉网络 | pMOS 上拉网络 | 输出 |
| --- | --- | --- | --- |
| 与非 | 串联，所有输入为高时才拉低 | 并联，任一输入为低即可上拉 | $\overline{AB}$ |
| 或非 | 并联，任一输入为高即可拉低 | 串联，所有输入为低才上拉 | $\overline{A+B}$ |
| 传输门 | nMOS 与 pMOS 并联，栅输入互补 | 导通时在两端传递电平 | 关断时隔离信号，导通时可双向传输 |

构造与门或或门可在相应的与非、或非输出后加反相器。传输门用 nMOS 传低电平、pMOS 传高电平的特性互补，可用于数据选择和锁存。

[第 3 章课件 p.6–28](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view) · [《电子技术基础（数字部分）》第 7 版 §3.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 传输特性、噪声容限与动态参数

电压传输特性是 $V_O$ 随 $V_I$ 改变的曲线。$V_{IH(\min)}$ 是保证识别为高的最低输入电压，$V_{IL(\max)}$ 是保证识别为低的最高输入电压。接收端与驱动端的最坏情况差值给出允许的电压扰动。

$$
NM_H=V_{OH(\min)}-V_{IH(\min)},\qquad
NM_L=V_{IL(\max)}-V_{OL(\max)}
$$

<figure>

![CMOS 反相器的静态电压和电流传输曲线](/images/digital-electronics/ch03/transfer-curves.png)

<figcaption>图 3-2　CMOS 反相器的传输曲线。来源 第 3 章课件 PDF p.18。</figcaption>
</figure>

输出高到低的延迟为 $t_{PHL}$，输出低到高的延迟为 $t_{PLH}$，用规定测量电平（常为摆幅的 $50\%$）计算，平均延迟为 $(t_{PHL}+t_{PLH})/2$。CMOS 每充电一次，电源提供能量 $C_L V_{DD}^2$，故负载切换功耗近似为 $P_{\mathrm{dyn}}=\alpha f C_LV_{DD}^2$，其中 $\alpha f$ 是单位时间低到高的跳变数。静态漏电和切换短路电流另计。

**例**：驱动端保证 $V_{OH}\ge3.1\,\mathrm V$ 和 $V_{OL}\le0.2\,\mathrm V$，接收端门限为 $2.0\,\mathrm V$ 和 $0.8\,\mathrm V$。由两电平的最坏值分别相减，得 $NM_H=1.1\,\mathrm V$、$NM_L=0.6\,\mathrm V$。

[第 3 章课件 p.18–20、p.37–39](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view) · [《电子技术基础（数字部分）》第 7 版 §3.2–3.3](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## TTL 与非门、开路输出与三态门

TTL 为晶体管-晶体管逻辑。基本模型包含输入级、相位分离级与推挽输出级。将课件的 TTL 反相器输入级扩展为多发射极结构，任一输入低时，对应发射结导通并限制相位分离级基极驱动，下拉管截止、上拉支路导通，输出为高。各输入均高时，输入级把电流送给相位分离级，下拉管导通，输出为低。实际 LS 系列的内部实现与输出额定值按具体器件查阅。

<figure>

![TTL 反相器的输入级、相位分离级与输出级](/images/digital-electronics/ch03/ttl-inverter.png)

<figcaption>图 3-3　TTL 反相器三级结构。来源 第 3 章课件 PDF p.41。</figcaption>
</figure>

输入特性 $I_I(V_I)$ 给出不同电平下的输入电流。TTL 低电平输入通常向前级流出电流，高电平输入只需较小输入电流。输出特性给出 $V_O$ 随输出负载电流的变化。用额定电流幅值估算同系列门的静态扇出时，取低态灌电流和高态拉电流允许数量的较小值。

$$
N_{\mathrm{fan}}=\left\lfloor
\min\left(\frac{|I_{OL(\max)}|}{|I_{IL(\max)}|},
          \frac{|I_{OH(\max)}|}{|I_{IH(\max)}|}\right)
\right\rfloor
$$

TTL 静态供电功耗近似为 $V_{CC}I_{CC}$。若高、低输出时间相同，使用两种静态电源电流的平均值，开关和外部负载造成的额外功耗需单独核算。

| 输出结构 | 工作方式 | 连接约束 |
| --- | --- | --- |
| 推挽 | 主动输出高或低 | 并接输出可能出现电流冲突 |
| OC（集电极开路）/ OD（漏极开路） | 主动下拉，关断后由外接 $R_P$ 上拉 | 多个输出共线时，全部释放才为高，正逻辑实现线与 |
| TSL（三态逻辑） | 使能时驱动，禁用时为高阻 $Z$ | 总线同一时刻仅允许一个推挽驱动器使能 |

开路输出的 $R_P$ 越小，上升越快，低电平所需的灌电流越大。简化为上拉电阻与总线电容 $C_L$ 时，$10\%$ 至 $90\%$ 的上升时间约为 $2.2R_PC_L$。应同时检查灌电流、释放时的漏电与上升时间。

CMOS 输入应有确定电位。多余与/与非输入接高，或/或非输入接低，也可在负载和边沿要求允许时并到已用输入。互连时检查接收门限、输出保证值、输入耐压及负载电流。5 V TTL 的保证高电平可能低于 5 V HC CMOS 的高电平门限，HCT 的 TTL 兼容门限或合适的电平转换器可解决这一问题。

[第 3 章课件 p.29–44、p.47–54](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view) · [《电子技术基础（数字部分）》第 7 版 §3.3–3.6](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

将同一套电压改按负逻辑解释时，原变量与新变量互补。以物理正逻辑关系 $Y=AB$ 为例，令 $A'=\overline A$、$B'=\overline B$、$Y'=\overline Y$，得 $Y'=A'+B'$。画等效符号时，同样可用德摩根定律把输出反相转换成各输入反相并互换与、或门。

[第 3 章课件 p.47–54](https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view) · [《电子技术基础（数字部分）》第 7 版 §3.6–3.7](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 本章作业与解析

题目及器件数据来自[《数字电子技术_作业题汇编》PDF p.2](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view)。

### 3.2.1 判断 MOS 的导通状态

题图中四只管的 $|V_T|=0.5\,\mathrm V$，$R_d=2\,\mathrm{k}\Omega$，导通时电流幅值 $I_D=0.5\,\mathrm{mA}$。分别根据各栅偏置判断工作状态。按前文「三种工作区域与导通判定」的三步法，先确定有效源极电位，再比较控制电压与阈值。本题的 $R_d$ 即参数表中的外接电阻 $R_D$。

<figure>

![四种 MOS 开关电路及其栅极和电源电压](/images/digital-electronics/ch03/hw-3-2-1.png)

<figcaption>图 3-4　题 3.2.1 的四个 MOS 电路。来源 《数字电子技术_作业题汇编》PDF p.2。</figcaption>
</figure>

导通时电阻压降是 $I_DR_d=1\,\mathrm V$，电阻下端为 $1.5\,\mathrm V$。截止时电阻压降近似为零。

| 小图 | 阈值核对 | 结论 |
| --- | --- | --- |
| (a) | nMOS 源极接地，$V_{GS}=2.5\,\mathrm V>0.5\,\mathrm V$ | 导通 |
| (b) | nMOS 的 $V_{GS}=0$ | 截止 |
| (c) | pMOS 高电位侧在截止假设下为 $2.5\,\mathrm V$，$V_{SG}=0$ | 截止 |
| (d) | pMOS 高电位侧导通时为 $1.5\,\mathrm V$，$V_{SG}=1.5\,\mathrm V>0.5\,\mathrm V$ | 导通 |

### 3.2.3 验证 3.3 V 供电的 74LVC 与非门输入为低

判断输入接地、接低于 $0.8\,\mathrm V$ 的电源、接同类门的低电平输出 $0.2\,\mathrm V$、经 $10\,\mathrm{k}\Omega$ 接地时，为何均属于逻辑 $0$。题页表 3.3.2 给出 $V_{IL(\max)}=0.8\,\mathrm V$。

1. 前三种输入分别为 $0$、小于 $0.8\,\mathrm V$、$0.2\,\mathrm V$，均落在低电平输入范围内。
2. 第四种输入由电阻下拉。忽略瞬态且无其他源驱动时，设流出输入端的漏电流为 $|I_I|$，则 $V_I=|I_I|\times10\,\mathrm{k}\Omega$。只要 $|I_I|<80\,\mathrm{\mu A}$ 即满足题设门限。按具体器件的最大输入漏电流验证该条件。
