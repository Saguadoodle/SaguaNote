# 第 2 章 电力系统等值电路

电网稳态分析通常假设三相对称，用每相阻抗和导纳组成一相等值电路。计算时可用线电压与三相功率，但要统一口径。以下 $Z=R+jX$，线路对地导纳 $Y=G+jB$，变压器励磁支路用 $G_T-jB_T$，其中 $B_T>0$ 表示感性电纳的幅值。

## 架空线路四参数与换位

| 参数 | 物理意义 | 常用计算或取值 |
| --- | --- | --- |
| $r_0$ | 单位长度导线电阻，消耗有功 | $r_{20}=\rho/S_{\rm c}$，温度修正为 $r_t=r_{20}[1+\alpha(t-20)]$，优先采用给定交流电阻 |
| $x_0$ | 单位长度感抗，反映磁场储能 | $x_0=2\pi fL_0$ |
| $g_0$ | 单位长度泄漏和电晕等损耗 | 无显著电晕且绝缘良好时近似为零 |
| $b_0$ | 单位长度容性电纳 | $b_0=2\pi fC_0$，电缆对地电容通常较大 |

三个相间距离为 $D_{ab},D_{bc},D_{ca}$ 时，完全换位使每相在各位置各占三分之一，互感对数项的平均值等于 $\ln[(D_{ab}D_{bc}D_{ca})^{1/3}]$。因此可取 $D_m=(D_{ab}D_{bc}D_{ca})^{1/3}$。忽略地面影响时，$L_0$ 随 $\ln(D_m/D_s)$ 增大，其中 $D_s$ 为导线自几何均距。对电容，电位系数正比于 $\ln(D_m/r_{\rm e})$，由 $C=q/U$ 得电容与该对数成反比。分裂导线增大每相等效半径，因而降低感抗、增大电容，并降低导线表面电场强度。计算感抗时的自几何均距与计算电容时的等效半径分别取值。

[02-1_第2章_电力系统等值电路_讲义1 PDF p.8–20、p.23–24](https://drive.google.com/file/d/1CXlUbFf9uYVKbRhK9DzWqBmYTWVzUtE0/view) · [韦钢《电力系统分析基础》第 2 版 §2.2](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 集中参数与长线等值

设长度为 $\ell$，$z=r_0+jx_0$，$y=g_0+jb_0$。对于短线，若充电功率影响可忽略，只保留串联 $Z=z\ell$。对中等长度线路，按标称 $\Pi$ 型取串联 $Z=z\ell$、两端各 $Y/2=y\ell/2$。课件给出约 200–300 km 的近似参数示意及 500–600 km 的修正参数示意，实际取舍还取决于电缆或架空线的电纳及允许误差。

长线采用分布参数。对以受端为原点、向送端量距的坐标，$\mathrm d\dot U/\mathrm dx=z\dot I$、$\mathrm d\dot I/\mathrm dx=y\dot U$。再微分得 $\dot U''=zy\dot U$，通解由 $e^{\pm\gamma x}$ 组成，$\gamma=\sqrt{zy}$、$Z_c=\sqrt{z/y}$。代入受端边界后，两端矩阵的 $A=D=\cosh(\gamma\ell)$，$B_{\rm ABCD}=Z_c\sinh(\gamma\ell)$。对称 $\Pi$ 型电路的相同系数为 $A=1+Z'Y'/2$、$B_{\rm ABCD}=Z'$，从而

$$
Z'=Z_c\sinh(\gamma\ell),\qquad
Y'=\frac{2[\cosh(\gamma\ell)-1]}{Z'}.
$$

令 $\gamma\ell$ 很小，取 $\sinh x\simeq x$、$\cosh x-1\simeq x^2/2$，即回到 $Z'\simeq z\ell$、$Y'\simeq y\ell$。

<figure>

![长输电线分布参数电路与集中参数 Pi 型等值电路](/images/power-system-analysis/ch02/line-pi.png)

<figcaption>图 2-1　分布参数线路与对称 Π 型等值。来源 02-1《电力系统等值电路》讲义 1，PDF p.21。</figcaption>
</figure>

[02-1_第2章_电力系统等值电路_讲义1 PDF p.20–22](https://drive.google.com/file/d/1CXlUbFf9uYVKbRhK9DzWqBmYTWVzUtE0/view) · [韦钢《电力系统分析基础》第 2 版 §2.2](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 双绕组变压器

$\Gamma$ 型将铁耗和励磁支路移到电源侧，串联阻抗表示绕组铜耗与漏磁，理想变压器保留实际变比。折算到哪一侧，就用该侧的额定线电压 $U_N$。令 $u_k=U_k\%/100$、$i_0=I_0\%/100$，$S_N$ 为三相容量，$P_k,P_0$ 统一用与容量相配的功率单位。

1. 短路试验另一侧短接，施加电压至额定电流 $I_N=S_N/(\sqrt3 U_N)$。由 $P_k=3I_N^2R_T$、$|Z_T|=u_kU_N/(\sqrt3 I_N)$ 得
   $$
   R_T=P_k\frac{U_N^2}{S_N^2},\qquad
   |Z_T|=u_k\frac{U_N^2}{S_N},\qquad
   X_T=\sqrt{|Z_T|^2-R_T^2}.
   $$
2. 空载试验由 $P_0=U_N^2G_T$、$|Y_T|=i_0S_N/U_N^2$ 得
   $$
   G_T=\frac{P_0}{U_N^2},\qquad B_T=\sqrt{\left(i_0\frac{S_N}{U_N^2}\right)^2-G_T^2}.
   $$
3. 课件工程近似取 $X_T\simeq|Z_T|$、$B_T\simeq|Y_T|$。取 kV、MVA、MW 时，阻抗为 $\Omega$，导纳为 S。若输入 kW 或 kVA，须先除以 $1000$ 分别换成 MW 或 MVA。理想变压器 $k=U_{1,\rm tap}/U_{2,\rm tap}$。

<figure>

![双绕组变压器的串联阻抗、励磁支路与理想变压器](/images/power-system-analysis/ch02/two-winding.png)

<figcaption>图 2-2　双绕组变压器一相 Γ 型等值。来源 02-1《电力系统等值电路》讲义 1，PDF p.34（幻灯片编号 35）。</figcaption>
</figure>

[02-1_第2章_电力系统等值电路_讲义1 PDF p.26–38](https://drive.google.com/file/d/1CXlUbFf9uYVKbRhK9DzWqBmYTWVzUtE0/view) · [02-2_第2章_电力系统等值电路_讲义2 PDF p.9–10](https://drive.google.com/file/d/1Q7oVGFW6yL7e4ll9z18V3hYOvW-wTlIM/view) · [韦钢《电力系统分析基础》第 2 版 §2.3](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 三绕组变压器、发电机与负荷

三个绕组均折算到同一电压侧和同一容量基准。第三绕组开路做两两短路试验，测得支路对的等值 $Z_{12}=Z_1+Z_2$、$Z_{23}=Z_2+Z_3$、$Z_{31}=Z_3+Z_1$，以加两式减一式得到

$$
Z_1=(Z_{12}+Z_{31}-Z_{23})/2,\quad
Z_2=(Z_{12}+Z_{23}-Z_{31})/2,\quad
Z_3=(Z_{23}+Z_{31}-Z_{12})/2.
$$

容量不同的绕组对如果以试验容量 $S_{\rm test}$ 为基准，短路损耗先按 $P_{k,N}=P_{k,\rm test}(S_N/S_{\rm test})^2$ 换算，短路电压百分数在同一额定电压基准下按 $u_{k,N}=u_{k,\rm test} S_N/S_{\rm test}$ 换算。应先查数据表所列基准，已折算的参数可直接用。星形支路允许出现很小的负电抗等值，校核的是两两实测阻抗及整个网络模型。

<figure>

![三绕组变压器的三个串联臂与公共励磁支路](/images/power-system-analysis/ch02/three-winding.png)

<figcaption>图 2-3　三绕组变压器星形等值。来源 02-1《电力系统等值电路》讲义 1，PDF p.40（幻灯片编号 41）。</figcaption>
</figure>

| 元件 | 稳态模型 | 决定关系 |
| --- | --- | --- |
| 同步发电机 | 内电势串联同步阻抗，或相应的诺顿电流源 | $\dot E=\dot U+Z_G\dot I$，$\dot I$ 取发电机流出方向 |
| 恒功率负荷 | 给定 $S=P+jQ$ | 等值电流随电压变化，$\dot I=S^*/(3\dot U_\phi^*)$ |
| 恒阻抗负荷 | 给定导纳 $Y_L=(P_0-jQ_0)/U_0^2$ | $P,Q$ 随电压幅值平方变化，$U_0$ 为参考线电压 |
| 恒电流与 ZIP 负荷 | 电流幅值固定，或与恒阻抗、恒功率成分组合 | 功率因数固定时，恒电流的功率幅值与电压成正比 |

讲义 1 讲到同容量三绕组试验关系。容量折算、发电机及负荷等值由教材 §2.3–2.4 补充，负荷静态特性还可回看第 1 章课件。

[02-1_第2章_电力系统等值电路_讲义1 PDF p.39–41](https://drive.google.com/file/d/1CXlUbFf9uYVKbRhK9DzWqBmYTWVzUtE0/view) · [01-1_第1章_电力系统基本概念_讲义1 PDF p.51–55](https://drive.google.com/file/d/1eo5THYSTegnyWsxz04VbTsPQrcpnMu_9/view) · [韦钢《电力系统分析基础》第 2 版 §2.3–2.4](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 有名值与标幺值的多级归算

三相基准容量取统一的 $S_B$，线电压基准在各级取 $U_B$，则

$$
I_B=\frac{S_B}{\sqrt3 U_B},\quad
Z_B=\frac{U_B/\sqrt3}{I_B}=\frac{U_B^2}{S_B},\quad
Y_B=\frac{1}{Z_B},\quad Z_*=\frac{Z}{Z_B}.
$$

| 方法 | 操作 | 变压器模型 |
| --- | --- | --- |
| 有名值精确归算 | 从待归算侧到基本级沿路取变比乘积 $K=U_{\rm 基本侧}/U_{\rm 待归算侧}$。$\dot U'=K\dot U$、$\dot I'=\dot I/K$，故 $Z'=K^2Z$、$Y'=Y/K^2$ | 同一电压级等值的前提是各电压变换路径一致，路径不一致时保留理想变比 |
| 标幺值精确归算 | 选一侧 $U_B$，按实际变比传播至其他电压级，或独立选基准并显式保留标幺变比 | $k_*=k/(U_{B1}/U_{B2})$，当基准之比等于实际变比时 $k_*=1$ |
| 标幺值近似归算 | 各级取平均额定电压，并近似以平均额定电压之比代替实际变比 | $k_*$ 近似取 1。讲义简化近似还把变压器额定电压与同侧基准电压之比取 1 |

任一元件从铭牌基准换到系统基准时，先乘回旧 $Z_B$，再除以新 $Z_B$，因此
$$
Z_{*,\rm new}=Z_{*,\rm old}
\frac{S_{B,\rm new}}{S_{B,\rm old}}
\left(\frac{U_{B,\rm old}}{U_{B,\rm new}}\right)^2 .
$$

对于存在不同实际变比的并联支路，至少有一条支路须保留 $k_*\ne1$，否则会漏掉循环功率。

[02-2_第2章_电力系统等值电路_讲义2 PDF p.1–10](https://drive.google.com/file/d/1Q7oVGFW6yL7e4ll9z18V3hYOvW-wTlIM/view) · [韦钢《电力系统分析基础》第 2 版 §2.5–2.6](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)

## 本章作业与解析

### 讲义 1 p.38 例：110 kV 降压变的等值参数

一台 $20\,\mathrm{MVA}$、高压侧额定线电压 $110\,\mathrm{kV}$ 的降压变压器向 10 kV 网络供电。$P_k=135\,\mathrm{kW}$、$u_k=10.5\%$、$P_0=22\,\mathrm{kW}$、$i_0=0.8\%$。求折算到高压侧的参数。

1. 用 $U_N=110$、$S_N=20$、$P_k=0.135$ 代入，$R_T=0.135\times110^2/20^2=4.084\,\Omega$，$|Z_T|=0.105\times110^2/20=63.525\,\Omega$，精确分离得 $X_T=63.394\,\Omega$。
2. $G_T=0.022/110^2=1.818\times10^{-6}\,\mathrm S$，$|Y_T|=0.008\times20/110^2=1.322\times10^{-5}\,\mathrm S$，分离得 $B_T=1.310\times10^{-5}\,\mathrm S$。
3. 采用课件近似时取 $X_T\simeq63.53\,\Omega$、$B_T\simeq1.32\times10^{-5}\,\mathrm S$。导纳虚部为负。

[02-1_第2章_电力系统等值电路_讲义1 PDF p.37–38](https://drive.google.com/file/d/1CXlUbFf9uYVKbRhK9DzWqBmYTWVzUtE0/view)

### 讲义 2 p.2、p.6 例：比较精确基准与平均额定电压基准

取 T-1 变压器铭牌 $10.5/121\,\mathrm{kV}$、$31.5\,\mathrm{MVA}$、$u_k=10.5\%$，上游发电机为 $10.5\,\mathrm{kV},30\,\mathrm{MVA},x_*=0.26$，下游线路为 $80\,\mathrm{km}$、$x_0=0.4\,\Omega/\mathrm{km}$。取 $S_B=100\,\mathrm{MVA}$，比较该支路参数。讲义 p.2 和 p.6 对 T-1 的容量分别代入 31.5 MVA 和 30 MVA，这里沿用 p.2 的 31.5 MVA，以便仅比较基准差异。

1. 精确法从 10.5 kV 经 T-1 传播到 121 kV，故 $x_G=0.26(100/30)=0.8667$，$x_{T1}=0.105(100/31.5)=0.3333$，线路 $x_L=32(100)/121^2=0.2186$。
2. 平均额定电压取 10.5 和 115 kV。此时 $x_G$ 相同，按讲义简化近似仍取 $x_{T1}\simeq0.3333$，而 $x_L=32(100)/115^2=0.2420$。
3. 若取 115 kV 为线路基准但仍保留铭牌变比，则 $k_*=(10.5/121)/(10.5/115)=115/121$。这时按串联阻抗归属侧换基准，可对照上面的精确法。抽头偏差或电压校核对变比敏感时，应显式建模。

[02-2_第2章_电力系统等值电路_讲义2 PDF p.1–2、p.5–6](https://drive.google.com/file/d/1Q7oVGFW6yL7e4ll9z18V3hYOvW-wTlIM/view)
