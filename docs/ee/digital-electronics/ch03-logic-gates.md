# 第 3 章 逻辑门电路

逻辑符号规定功能，器件的电压、电流和时序规格决定多个门能否可靠互连。

## MOS 开关与 CMOS 门

增强型 nMOS 在 $V_{GS}>V_{TN}$ 时形成导电沟道，增强型 pMOS 在 $V_{SG}>|V_{TP}|$ 时导通。CMOS 反相器将 pMOS 接为上拉、nMOS 接为下拉，两栅接输入，两漏接输出。输入为低电平时 pMOS 将输出拉到 $V_{DD}$，输入为高电平时 nMOS 将输出拉到地。实际切换过程中两管可短时间同时导通，且负载电容需要充放电。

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

题图中四只管的 $|V_T|=0.5\,\mathrm V$，$R_d=2\,\mathrm{k}\Omega$，导通时 $I_D=0.5\,\mathrm{mA}$。分别根据各栅偏置判断工作状态。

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
