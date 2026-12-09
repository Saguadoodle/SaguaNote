# 第 5 章 异步电机

三相定子绕组产生同步转速的气隙磁场。气隙场相对转子运动时，在闭合转子回路中感应电流。转子电流和气隙磁场相互作用产生电磁转矩。笼型转子由导条和短接端环组成，绕线转子的相绕组可经滑环外接电阻。

## 转差率与转子参考系

$$
n_1=60f_1/p,\qquad n=(1-s)n_1,\qquad s=(n_1-n)/n_1.
$$

| 状态 | 相对同步磁场的机械转速 | 电磁转矩 |
| --- | --- | --- |
| 电动 | $0<n<n_1,\ 0<s<1$ | 随同步磁场方向，驱动转子 |
| 发电 | $n>n_1,\ s<0$ | 反向，原动机输入机械功率 |
| 反接制动 | $n<0,\ s>1$ | 随同步磁场方向，与转子运动相反 |

课件电动区取 $f_2=sf_1$，一般频率的大小为 $|s|f_1$，负转差表示相序反转。转子磁动势相对转子的有向转速是 $sn_1$，加上转子自身转速得 $n+sn_1=n_1$。两套基波磁动势相对定子同速，即使机械转速随负载改变，这个关系仍成立。$s=0$ 时转子无感应电流，转子磁动势的转速关系仅作为极限。

[《异步电机》课件 PDF p.4–32、p.39–45](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view) · [《电机学》第 2 版 §17.1–17.3、§18.1–18.2](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 转子折算与等值电路

开路转子可用于理解变压器类比，笼型转子实际闭合。对同一主磁通，转子静止时感应电势 $E_2=4.44f_1N_2k_{w2}\Phi_m$、漏抗 $X_{2\sigma}=2\pi f_1L_{2\sigma}$。转动后，电动区分别变为 $sE_2$ 和 $sX_{2\sigma}$。相量式同时除以 $s$，保持电流幅值和相位关系，得到

$$
\dot I_2=\frac{s\dot E_2}{R_2+jsX_{2\sigma}}
=\frac{\dot E_2}{R_2/s+jX_{2\sigma}}.
$$

再将转子等值到定子。令 $k_e=N_1k_{w1}/(N_2k_{w2})$，按有功对称功率和基波磁动势不变取 $k_i=m_1N_1k_{w1}/(m_2N_2k_{w2})$，得 $E_2'=k_e E_2,\ I_2'=I_2/k_i,\ Z_2'=k_e k_i Z_2$。两侧同相数时 $k_i=k_e$。笼型用课件的等效相数与有效匝数口径，给定已折算参数时可直接用。

T 型电路包括定子漏阻抗、并接在气隙电势节点的励磁支路、转子漏抗及 $R'_2/s$。将末项分解为 $R'_2+(1-s)R'_2/s$，前者耗散转子铜耗，后者代表电磁转换后的总机械功率。移出励磁支路并近似取课件修正系数 $\sigma\simeq1$ 得简化 $\Gamma$ 型。只关心起动电流且励磁电流相对较小时，可忽略励磁支路、令 $s=1$。

<figure>

![异步电机每相 T 型等值电路](/images/electric-machinery/ch05/t-equivalent.png)

<figcaption>图 5-1　异步电机每相 T 型等值电路。来源 《异步电机》课件 PDF p.52。</figcaption>
</figure>

[《异步电机》课件 PDF p.34–57](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view) · [《电机学》第 2 版 §18.1–18.3](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 功率流程与转矩

$$
\begin{aligned}
P_1 &= \sqrt3 U_L I_L\cos\varphi,\\
P_{\rm em} &= P_1-P_{\rm Cu1}-P_{\rm Fe}=3|I_2'|^2R_2'/s,\\
P_{\rm Cu2} &= sP_{\rm em},\qquad P_{\rm m}=(1-s)P_{\rm em},\\
P_2 &= P_{\rm m}-P_{\rm mec}-P_{\rm ad}.
\end{aligned}
$$

<figure>

![异步电动机的功率传递与分段损耗](/images/electric-machinery/ch05/power-flow.png)

<figcaption>图 5-2　异步电动机的功率传递与分段损耗。来源 《异步电机》课件 PDF p.59。</figcaption>
</figure>

若 $\Omega_1=2\pi n_1/60$，$\Omega=2\pi n/60$，由 $P_{\rm m}=T_e\Omega$ 及 $\Omega=(1-s)\Omega_1$ 得 $T_e=P_{\rm em}/\Omega_1$。因此起动时轴速为零但仍可有电磁转矩。轴上输出转矩为 $T_2=P_2/\Omega$，稳态电动有 $T_e=T_2+T_0$，$T_0$ 为机械和附加损耗对应的阻转矩。

从 $P_{\rm em}=3E_2 I_2\cos\psi_2$ 出发，代入静止转子感应电势和 $\Omega_1=2\pi f_1/p$ 得物理式 $T_e=C_T\Phi_m I_2\cos\psi_2$，常数 $C_T=3(4.44)p N_2k_{w2}/(2\pi)$（三相转子）。其中 $\psi_2$ 为转子支路功率因数角。简化 $\Gamma$ 型令 $X_k=X_{1\sigma}+X'_{2\sigma}$，得参数式

$$
T_e=\frac{3U_\phi^2}{\Omega_1}\,
\frac{R_2'/s}{(R_1+R_2'/s)^2+X_k^2}.
$$

取 $x=R'_2/s$，对 $x/[(R_1+x)^2+X_k^2]$ 求导，分子为 $R_1^2+X_k^2-x^2$。电动区峰值条件为 $s_m=R'_2/\sqrt{R_1^2+X_k^2}$。再近似 $R_1=0$，用 $s_m=R'_2/X_k$ 归一化，得实用式 $T_e/T_{\max}\simeq2/(s/s_m+s_m/s)$。这些式子假设电源电压和频率固定，漏抗近似恒定。

<figure>

![异步电机起动点和最大转矩点在机械特性上的位置](/images/electric-machinery/ch05/mechanical-curve.png)

<figcaption>图 5-3　异步电机起动点和最大转矩点在机械特性上的位置。来源 《异步电机》课件 PDF p.70。</figcaption>
</figure>

额定电压、频率与原接线下为固有机械特性。固定 $f$ 降压，曲线转矩按 $U^2$ 缩放，$s_m$ 近似不变。绕线机增加转子电阻，$s_m$ 增大，最大转矩近似不变。平衡点的小扰动恢复条件为 $\mathrm d(T_e-T_L)/\mathrm dn<0$。恒转矩负载在 $0<s<s_m$ 的高速支路通常稳定。

[《异步电机》课件 PDF p.59–76](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view) · [《电机学》第 2 版 §19.1–19.3](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 起动与调速

| 方法 | 电流、转矩或速度的变化 | 适用条件 |
| --- | --- | --- |
| 直接起动 | 端电压全加，起动电流大 | 电网与机械可承受 |
| 星—三角起动 | 起动每相电压至直投 $\Delta$ 的 $1/\sqrt3$，线路起动电流和转矩约为直投的 $1/3$ | 正常为 $\Delta$ 接、六端可接出，起动负载较轻 |
| 自耦降压起动 | 输出电压比为 $k_a$，转矩与电网侧电流约为直接起动的 $k_a^2$ 倍 | 分清电机侧与电网侧电流 |
| 绕线转子串电阻 | 可使起动点更接近最大转矩点 | 起动后分段切除，持续串阻增加损耗 |
| 变频调速 | 改变 $n_1$，基频以下通常维持近似恒 $U/f$，低频补偿定子压降 | 基频以上受电压限制进入弱磁，允许转矩下降 |
| 变极、变定子电压或转子串阻调速 | 变极改变 $p$，变压或串阻主要改变负载平衡时的 $s$ | 变极为有级调速，串阻只适用于可接出转子回路的机器 |

[《异步电机》课件 PDF p.78–94](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view) · [《电机学》第 2 版 §20.1–20.4、§21.1–21.5](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 本章作业与解析

### 课件例题与习题 18-4

四极电机接 50 Hz 电源，$s=5\%$。由 $n_1=60\times50/2=1500\,\mathrm{r/min}$，得转子磁动势相对转子转速 $75\,\mathrm{r/min}$，转子本体 $1425\,\mathrm{r/min}$，转子电流频率 $2.5\,\mathrm{Hz}$。两转速之和回到 $1500\,\mathrm{r/min}$。

习题 18-4 问电路的近似层次及机械功率等值电阻可否用电抗替代。由 $3|I'_2|^2(1-s)R'_2/s=P_{\rm m}$ 可见，该支路表示有功转换。理想电感或电容只交换无功能量，不能代替它。T 型保留气隙节点，精确 $\Gamma$ 变换保留修正系数，简化 $\Gamma$ 近似令系数为 1，起动模型可进一步忽略励磁并置 $s=1$。

[《异步电机》课件 PDF p.43、p.48–57、p.95](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view)
