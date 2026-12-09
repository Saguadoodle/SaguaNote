# 电机学 · 期末核心公式与对比总表

交流量默认有效值，$p$ 为极对数。三相功率用 $\sqrt3 U_L I_L\cos\varphi$ 或 $3U_\phi I_\phi\cos\varphi$。Y 接 $U_L=\sqrt3 U_\phi,\ I_L=I_\phi$；$\Delta$ 接 $U_L=U_\phi,\ I_L=\sqrt3 I_\phi$。角度用于求转速时须区分机械角与电角。

## 磁路与转换

| 任务 | 公式与复核 |
| --- | --- |
| 磁路计算 | $\Phi=BS,\ \mathcal R=\ell/(\mu S),\ Ni=\sum H_j\ell_j$。饱和铁心按工作点查 $H$ |
| 感应与受力 | $e=-\mathrm d\psi/\mathrm dt$，各匝同磁通时 $\psi=N\Phi$；正交直导体 $F=B\ell i$ |
| 电感及铁耗 | 线性时 $L=N^2/\mathcal R$、$X=\omega L$；铁耗含磁滞和涡流损耗 |

[第 1 章 磁路基础](./ch01-intro)

## 变压器

$$
E_\phi=4.44fN\Phi_m,\quad
k=\frac{N_1}{N_2},\quad U'_2=kU_2,\quad I'_2=I_2/k,\quad Z'_2=k^2Z_2.
$$

| 题型 | 计算顺序 |
| --- | --- |
| 空载 / 短路试验 | 每相 $Z=U/I,\ R=P_\phi/I^2,\ X=\sqrt{Z^2-R^2}$；分别对应串联励磁参数和短路参数 |
| 基准 / 短路电压 | $I_B=S_B/(\sqrt3 U_B)$，$Z_B=U_B^2/S_B$；额定电流时 $u_k^*=\sqrt{r_k^{*2}+x_k^{*2}}$ |
| 负载端压 / 效率 | $\Delta u\simeq\beta(r_k^*\cos\varphi+x_k^*\sin\varphi)$；$\eta=P_2/(P_2+P_0+\beta^2P_k)$；最大效率点 $\beta_m=\sqrt{P_0/P_k}$ |
| 联结组 | 核对同名端、实际连线及相序，从高压线电压顺时针量到低压对应线电压。$30^\circ$ 为 1 组 |
| 并联 | 对应端电压相位与幅值须一致。$u_k^*$ 和阻抗角相等时按铭牌比例分配负荷 |
| 特种变压器 | 自耦 $S_{\rm em}/S_N=1-U_L/U_H$；三绕组统一基准后 $Z_1=(Z_{12}+Z_{13}-Z_{23})/2$ |

[第 2 章 变压器](./ch02-transformer) · [模拟试题 01 第 2–3 题、模拟试题 02 第 2–3 题](./exercises-and-exams)

## 交流绕组

$$
\alpha=360^\circ p/Z,\quad \tau=Z/(2p),\quad q=Z/(2pm),\quad
k_{p\nu}=\sin\frac{\nu\pi y_1}{2\tau},\quad
k_{d\nu}=\frac{\sin(q\nu\alpha/2)}{q\sin(\nu\alpha/2)}.
$$

- $k_{w\nu}=k_{p\nu}k_{d\nu}$。每相每支路串联 $N$ 匝时，$E_1=4.44f_1Nk_{w1}\Phi_1$。同速旋转的磁场谐波用 $\nu f_1$ 及自身每极磁通。
- 单相 $F_{A1}=F_{\phi1}\cos\alpha_s\cos\omega t$，$F_{\phi1}=0.90NI k_{w1}/p$。单相脉振可拆成两支幅值 $F_{\phi1}/2$ 的反向行波；对称三相的正向行波叠加到 $1.5F_{\phi1}$，反向分量抵消。
- $n_1=60f_1/p$，调换两相可反转。对称三相基频电流的空间五次磁动势反转、七次正转，速率为 $n_1/\nu$。

[第 3 章 交流绕组](./ch03-ac-windings) · [模拟试题 01 第 7 题、模拟试题 02 第 4 题](./exercises-and-exams)

## 同步电机

发电机输出电流取正。隐极机 $\dot E_0=\dot U+(R_a+jX_s)\dot I$。凸极机先找 $\dot E_q=\dot U+(R_a+jX_q)\dot I$ 的方向，$\delta=\arg\dot E_q-\arg\dot U$，再投影 $I_d=I\sin(\delta+\varphi)$。由 $\dot E_0=\dot E_q+j(X_d-X_q)\dot I_d$ 求励磁电势。$\psi=\delta+\varphi>0$ 时直轴分量去磁，$\psi<0$ 时增磁。电抗可由同励磁的空载和稳态短路数据估计，短路比 $k_c=I_{f0}/I_{fk}$。

忽略 $R_a$，三相功角式为

$$
P_e=\frac{3UE_0}{X_d}\sin\delta+
\frac{3U^2}{2}\left(\frac1{X_q}-\frac1{X_d}\right)\sin2\delta.
$$

隐极机 $X_d=X_q=X_s$，只保留正弦项。静态稳定取 $\mathrm dP_e/\mathrm d\delta>0$ 支路。并网核对电压、频率、相序、相位。定有功近似调励磁改变无功，输出电流过励滞后、欠励超前。V 形曲线最低点为 $Q=0$。

[第 4 章 同步电机](./ch04-synchronous-machines) · [模拟试题 01 第 8 题、模拟试题 02 第 7–9 题](./exercises-and-exams)

## 异步电机

$$
s=\frac{n_1-n}{n_1},\quad f_2=|s|f_1,\quad
P_{\rm Cu2}=sP_{\rm em},\quad P_{\rm m}=(1-s)P_{\rm em},\quad
T_e=P_{\rm em}/\Omega_1.
$$

- T 型电路的 $R'_2/s$ 可分作铜耗电阻 $R'_2$ 与机械功率等值电阻 $(1-s)R'_2/s$。$P_{\rm em}=P_1-P_{\rm Cu1}-P_{\rm Fe}$，轴输出再从 $P_{\rm m}$ 扣机械、附加损耗。
- 简化 $\Gamma$ 型，$s_m=R'_2/\sqrt{R_1^2+X_k^2}$。忽略 $R_1$ 再用 $T/T_{\max}\simeq2/(s/s_m+s_m/s)$。固定频率降压使 $T\propto U^2$；绕线转子串阻移动 $s_m$。恒转矩负载稳定点通常在 $0<s<s_m$。
- 星—三角起动的线路电流与转矩约为直接 $\Delta$ 接的 $1/3$。变频时基频以下近似保持 $U/f$，过基频后弱磁。

[第 5 章 异步电机](./ch05-asynchronous-machines) · [模拟试题 01 第 4–5 题、模拟试题 02 第 5 题](./exercises-and-exams)

## 直流电机

$$
E_a=C_e\Phi n,\quad T_e=C_T\Phi I_a,\quad
C_T=60C_e/(2\pi).
$$

发电 $\ U=E_a-I_aR_a-U_b$，电动 $\ U=E_a+I_aR_a+U_b$。并励发电 $I_a=I_L+I_f$，并励电动 $I=I_a+I_f$。恒磁通电动机机械特性的截距为 $(U-U_b)/(C_e\Phi)$，斜率为 $-(R_a+R_s)/(C_eC_T\Phi^2)$。调端压主要移截距，串阻增加下垂，弱磁提高理想空载转速。起动时 $E_a=0$，必须限流。

[第 6 章 直流电机](./ch06-dc-machines) · [模拟试题 02 第 6 题](./exercises-and-exams)

## 四类电机对比

| 设备 | 磁场与能量路径 | 稳态变量 | 关键判据 |
| --- | --- | --- | --- |
| 变压器 | 主磁通耦合两侧，漏磁计入漏抗 | 变比、负载率 | 联结组和变比相容才可并联 |
| 同步机 | 转子直流与定子旋转磁场耦合 | $n=n_1$，功角随负载变动 | $\mathrm dP_e/\mathrm d\delta>0$ |
| 异步机 | 定子场以转差感应转子电流 | $n=(1-s)n_1$ | 恒转矩负载优先检查高速支路 |
| 直流机 | 电刷和换向器连接电枢与直流端 | $n$ 由端压、磁通和电枢压降决定 | 以 $U-E_a$ 的符号判定电枢电流和转矩方向，正磁通时成立 |
