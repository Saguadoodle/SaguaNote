# 第 5 章 电力系统频率的特性与调整

同步电网的频率反映系统有功供需共同变化。分析时先分清扰动量、调速器引起的一次响应和改变功率给定值的二次响应，最后检查机组的调节余量。本章以 $f_N=50\,\mathrm{Hz}$ 作课件算例的额定频率，负荷增加取正。课件也用 $K_D$ 表示本文的负荷调节系数 $K_L$。

## 有功平衡、频率偏移与备用

以发电机发出的总功率为起点，有 $\sum P_G=P_{\rm 厂用}+P_D+\Delta P_{\rm 网损}$。若在厂外送出端计量发电功率，厂用电已从发电功率中扣除。扰动后，机械输入与电磁输出暂时失配。由转动能量 $E_k=J\omega^2/2$ 得 $\mathrm dE_k/\mathrm dt=J\omega\,\mathrm d\omega/\mathrm dt=P_m-P_e$。由于电气频率与转速成比例，负荷突然上升、机械输入来不及改变时，转子减速、频率下降。惯量决定频率初始变化速率，以下静态斜率用于计算一次响应后的稳定频率。

| 备用 | 形成方式 | 用途 |
| --- | --- | --- |
| 热备用（旋转备用） | 已并网机组的可增发容量 | 短期负荷波动、部分事故备用，时间与爬坡能力须满足要求 |
| 冷备用 | 停运但可启动的机组容量 | 检修、部分事故与更长时间尺度的需求 |

按用途可区分负荷、事故、检修及国民经济备用。课件在 p.12 给出的负荷备用和事故备用分别为最大负荷的 2%–5% 与 5%–10%，在例题中按给定口径使用。合理分配出力还要服从各机组出力上下限、爬坡和运行约束。

[05-1_第5章_电力系统频率的特性与调整_讲义1 PDF p.2–15](https://drive.google.com/file/d/1nTS_LgL7N7nhUNMwmsDXoTu3QRFLe39O/view) · [韦钢《电力系统分析基础》第 2 版 §5.2–5.3](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 负荷与机组功频静态特性

负荷的频率依赖可用 $P_L/P_{LN}=\sum_k a_k(f/f_N)^k$ 表示，其中 $\sum_k a_k=1$。在 $f_N$ 附近线性化：

$$
\Delta P_{L,f}=K_L\Delta f,\qquad
K_L=K_{L*}\frac{P_{LN}}{f_N},\qquad K_{L*}=\sum_k k a_k .
$$

调速器根据频率偏差改变原动机输入，频率下降使有余量的机组增发。定义正的调差率
$$
\sigma_*=-\frac{\Delta f/f_N}{\Delta P_G/P_{GN}},
\qquad K_{G*}=\frac{1}{\sigma_*},
\qquad K_G=\frac{P_{GN}}{\sigma_* f_N},\qquad
\Delta P_G=-K_G\Delta f .
$$
$K_G$、$K_L$ 的有名值均为 MW/Hz，标幺系数需按各自定义的功率、频率基准换算后才能相加。并联机组在同一稳态频率偏差下改变出力，故斜率相加。已到出力上限的机组不能再升出力，已到下限的机组不能再降出力，需按扰动方向处理饱和。

<figure>

![发电机有功出力随频率升高而降低的静态特性](/images/power-system-analysis/ch05/generator-droop.png)

<figcaption>图 5-1　发电机功频静特性的线性近似。来源 05-1《电力系统频率的特性与调整》讲义 1，PDF p.19。</figcaption>
</figure>

[05-1_第5章_电力系统频率的特性与调整_讲义1 PDF p.16–22](https://drive.google.com/file/d/1nTS_LgL7N7nhUNMwmsDXoTu3QRFLe39O/view) · [韦钢《电力系统分析基础》第 2 版 §5.4](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 一次调频与二次调频

若负荷外部扰动为 $\Delta P_D$，通过频率自调节后，负荷净变化为 $\Delta P_D+K_L\Delta f$。将增量网损忽略或计入 $\Delta P_D$，并设 $K_S=K_L+\sum K_{Gi}$，一次调频满足
$$
-\sum_i K_{Gi}\Delta f=\Delta P_D+K_L\Delta f,
\qquad
\Delta f=-\frac{\Delta P_D}{K_S}.
$$

分段饱和时先用未限幅斜率试算。若机组超过上下限，其参与量锁在可用增减量 $\Delta P_{G,\rm lim}$，从净扰动中扣除此已承担的量，用其余机组和负荷的斜率重新计算。一次调频靠频差驱动，新的平衡点通常留有频差。

<figure>

![一次调频下发电和负荷功频特性相交于新的频率](/images/power-system-analysis/ch05/primary-equilibrium.png)

<figcaption>图 5-2　负荷增加后一次调频形成的平衡点。来源 05-1《电力系统频率的特性与调整》讲义 1，PDF p.24。</figcaption>
</figure>

二次调频改变同一频率下的功率给定值，相当于近似平移机组静特性。设二次调频总给定变化为 $\Delta P_{\rm set}$，则
$$
\Delta f=\frac{\Delta P_{\rm set}-\Delta P_D}{K_S}.
$$
当 $\Delta P_{\rm set}$ 补足扰动且具有足够可调容量时，频率可恢复到额定值。达到额定频率后，一次调频分量归零，新增负荷由二次给定变化承担。调度可由主调频厂、辅助调频厂或自动发电控制分配二次调节。

<figure>

![二次调频通过平移机组功频特性改变稳态工作点](/images/power-system-analysis/ch05/secondary-shift.png)

<figcaption>图 5-3　二次调频的功频特性平移示意。来源 05-1《电力系统频率的特性与调整》讲义 1，PDF p.28。</figcaption>
</figure>

[05-1_第5章_电力系统频率的特性与调整_讲义1 PDF p.23–36](https://drive.google.com/file/d/1nTS_LgL7N7nhUNMwmsDXoTu3QRFLe39O/view) · [05-2_第5章_电力系统频率的特性与调整_讲义2 PDF p.1–10](https://drive.google.com/file/d/1N6RSiU324jCccyzlHMaAzYHUb2oHyvfb/view) · [韦钢《电力系统分析基础》第 2 版 §5.5](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 互联系统与联络线功率

规定 $\Delta P_{AB}$ 为 A 向 B 出口功率相对计划值的增量。忽略联络线增量损耗，A、B 经联络线连成同一同步系统，稳态频差相同。对两区域分别做增量平衡，
$$
\begin{aligned}
\Delta P_{AB}&=\Delta P_{{\rm set},A}-\Delta P_{D,A}-K_A\Delta f,\\
-\Delta P_{AB}&=\Delta P_{{\rm set},B}-\Delta P_{D,B}-K_B\Delta f .
\end{aligned}
$$
两式相加先求 $\Delta f$，再回代求联络线交换功率。若只有 A 负荷增加且两区均一次调频，$\Delta P_{AB}=K_B\Delta f<0$，即 B 向 A 增送功率。仅恢复频率还可能留下交换功率偏差。二次调频若要同时恢复频率与计划交换，应由各区调节自身给定值，面积控制误差可写为 $\mathrm{ACE}_A=\Delta P_{AB}+B_A\Delta f$，$B_A$ 为取正值的频率偏置系数。

<figure>

![两个等值区域的容量、功频参数与联络线交换方向](/images/power-system-analysis/ch05/tie-line.png)

<figcaption>图 5-4　互联系统例 5-3 的两区域等值图。来源 05-2《电力系统频率的特性与调整》讲义 2，PDF p.14。</figcaption>
</figure>

[05-2_第5章_电力系统频率的特性与调整_讲义2 PDF p.11–21，例 5-3](https://drive.google.com/file/d/1N6RSiU324jCccyzlHMaAzYHUb2oHyvfb/view) · [韦钢《电力系统分析基础》第 2 版 §5.5](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 火电机组经济分配

火电机组燃料耗量或成本为 $F_i(P_i)$。忽略网损且无机组触限时，在 $\sum_iP_i=P_D$ 下最小化 $\sum_i F_i(P_i)$。把微量 $\epsilon$ 从机组 $j$ 转给 $i$，总耗量的变化近似为 $(F'_i-F'_j)\epsilon$，最优点要求各参与机组 $F'_i=\lambda$。对二次耗量函数 $F_i=a_i+b_iP_i+c_iP_i^2$，若 $c_i>0$，则 $P_i=(\lambda-b_i)/(2c_i)$。出力触限的机组按该边界重新分配其余负荷，并用边际成本方向验证上下限。若网损是出力的函数，约束改为 $\sum_iP_i-P_{\rm loss}=P_D$，拉格朗日条件为 $F'_i=\lambda(1-\partial P_{\rm loss}/\partial P_i)$，即无约束机组的损耗修正后微增率相等。

[05-2_第5章_电力系统频率的特性与调整_讲义2 PDF p.22–35](https://drive.google.com/file/d/1N6RSiU324jCccyzlHMaAzYHUb2oHyvfb/view) · [韦钢《电力系统分析基础》第 2 版 §5.6](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 本章作业与解析

### 讲义 1 例 5-1：满发机组遇到负荷增减

A 额定 500 MW、调差率 0.04，B 额定 400 MW、调差率 0.05。初始负荷 600 MW、频率 50 Hz，A、B 分别发出 500、100 MW。$K_{L*}=1.5$（按 600 MW 基准）。求负荷增加和切除 50 MW 后的频率和两机出力。忽略增量网损。

1. $K_{GA}=500/(0.04\times50)=250$，$K_{GB}=160$，$K_L=18$，单位均为 MW/Hz。
2. 增加负荷时 A 已到上限，$K_S=160+18=178$。$\Delta f=-50/178=-0.28090\,\mathrm{Hz}$，所以 $f=49.7191\,\mathrm{Hz}$，$P_A=500\,\mathrm{MW}$、$P_B=144.944\,\mathrm{MW}$。
3. 切除负荷时两机均可降出力，$K_S=428$。$\Delta f=50/428=0.11682\,\mathrm{Hz}$，$f=50.1168\,\mathrm{Hz}$，$P_A=470.794\,\mathrm{MW}$、$P_B=81.308\,\mathrm{MW}$。余下负荷的频率自调节增加 $18\times0.11682\simeq2.103\,\mathrm{MW}$，故实际总负荷约为 552.103 MW。

[05-1_第5章_电力系统频率的特性与调整_讲义1 PDF p.24–26](https://drive.google.com/file/d/1nTS_LgL7N7nhUNMwmsDXoTu3QRFLe39O/view)

### 讲义 2 例 5-3：联络线支援量

A、B 容量分别为 1500 和 1000 MW，原交换功率为零。按各区容量为基准，发电机系数为 25、20，负荷系数为 1.5、1.3。以 50 Hz 为额定频率，A 新增负荷 100 MW，求四种一次调频参与条件下的最终频率增量及联络线功率。

先换算出 $K_{GA}=750$、$K_{GB}=400$、$K_{LA}=45$、$K_{LB}=26$，单位均为 MW/Hz。B 没有自己的负荷扰动或二次调频给定变化，故 $\Delta P_{AB}=K_B\Delta f$。每行只计入能够参加一次调频的机组。

| 参加一次调频的区域 | $K_A+K_B$（MW/Hz） | $\Delta f$（Hz） | $\Delta P_{AB}$（MW） |
| --- | ---: | ---: | ---: |
| A、B | 1221 | $-0.0819$ | $-34.89$ |
| 均不参加 | 71 | $-1.4085$ | $-36.62$ |
| 仅 A | 821 | $-0.1218$ | $-3.17$ |
| 仅 B | 471 | $-0.2123$ | $-90.45$ |

均不参加时仍保留负荷的频率效应，表中是线性模型的结果。实际偏差较大时须复核该模型与频率约束。

[05-2_第5章_电力系统频率的特性与调整_讲义2 PDF p.11–15](https://drive.google.com/file/d/1N6RSiU324jCccyzlHMaAzYHUb2oHyvfb/view)

### 讲义 2 p.28 例：机组出力触限后的经济分配

三台火电机的燃料耗量依次为 $4+0.30P_1+0.0007P_1^2$、$3+0.32P_2+0.0004P_2^2$ 和 $3.5+0.30P_3+0.00045P_3^2$，单位 t/h。出力范围依次为 100–200、120–250 和 150–300 MW。忽略网损，分别求负荷 700 MW 与 400 MW 时的分配。

1. 三台机组均自由调节时，将 $(\lambda-0.30)/0.0014$、$(\lambda-0.32)/0.0008$、$(\lambda-0.30)/0.0009$ 代入功率平衡。700 MW 时，机组 2 的计算出力约 270 MW，超过 250 MW 上限。
2. 令 $P_2=250\,\mathrm{MW}$，剩余 450 MW 由机组 1、3 满足。由 $0.0014P_1=0.0009P_3$ 得 $P_1=176.09\,\mathrm{MW}$、$P_3=273.91\,\mathrm{MW}$。机组 2 在上限的边际耗量 0.52 t/MWh 低于两台自由机组的共同微增率约 0.5465 t/MWh，符合上限约束。
3. 400 MW 时，三机自由解给出约 $(98.71,147.74,153.55)\,\mathrm{MW}$，机组 1 低于下限。令 $P_1=100\,\mathrm{MW}$，由 $P_2+P_3=300$ 与 $0.32+0.0008P_2=0.30+0.0009P_3$ 得 $P_2=147.06\,\mathrm{MW}$、$P_3=152.94\,\mathrm{MW}$。机组 1 的边际耗量 0.44 t/MWh 略高于共同微增率约 0.4376 t/MWh，符合下限约束。

[05-2_第5章_电力系统频率的特性与调整_讲义2 PDF p.24–29](https://drive.google.com/file/d/1N6RSiU324jCccyzlHMaAzYHUb2oHyvfb/view)
