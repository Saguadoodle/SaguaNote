# 期末总复习与典型习题精解

> 依照 2023 总复习的四组主题组织本页。习题课的第四部分是均匀传输线，时变场计算题补用第 4 章授课课件和教材第 4 章。题设按同一套符号重述，改动条件时标为改编。[《2023 电磁场总复习》 · 四部分复习提纲](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [《工程电磁场课程教学习题课》 · 各章例题](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

| 复习主线 | 从哪条关系入手 | 结果复核 |
| --- | --- | --- |
| 静电场 | 高斯通量、零环量、界面条件及势方程 | 对称面是否适用，镜像域和能量约束是否正确 |
| 恒定电场 | 电流连续、微分欧姆定律和绝缘边界 | 各截面总电流、面电荷跳量与 $G/C$ 比例 |
| 恒定磁场 | 安培环路、磁通连续和磁性介质分界面 | 场量选 $B$ 或 $H$，磁链是否计入匝数及方向 |
| 时变电磁场 | 麦克斯韦两条旋度方程和两条散度方程 | 感应负号、峰值相量、能流方向与功率平衡 |

## 一、静电场

先区分给的是电荷分布还是边界电位。对称电荷适合高斯三步法，导体感应适合验证边界的镜像；场已知后再积分求势差与电容。涉及受力，先写出虚位移与固定的电荷或电压。[《2023 电磁场总复习》 · 静电场部分](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [静电场章节精要](./ch01-electrostatics)

### 1. 均匀带电球的场、散度和旋度

球半径 $a$，均匀体电荷总量 $Q$，内外为真空，求各区 $\mathbf E$ 及其散度、旋度。[《工程电磁场课程教学习题课》 · 第一章例 1](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

<details>
<summary>展开分步解答</summary>

1. 由球对称性，半径 $r$ 的球面上 $E_r$ 为常数。球内 $\rho_v=3Q/(4\pi a^3)$，包围 $Q r^3/a^3$；球外包围 $Q$。
2. 用 $4\pi r^2\varepsilon_0 E_r=Q_{\mathrm{enc}}$，得球内 $E_r=Qr/(4\pi\varepsilon_0a^3)$，球外 $E_r=Q/(4\pi\varepsilon_0r^2)$。
3. 球坐标散度为 $r^{-2}\partial_r(r^2E_r)$，在球内是 $\rho_v/\varepsilon_0$，球外为零。径向分量无角度依赖，旋度处处为零；在 $r=a$ 处法向连续，散度无额外面奇项。原点的场由内区极限取零。

</details>

### 2. 双线电轴的电位和面电荷极值

空气中两无限长圆柱半径 $a=6\,\mathrm{cm}$，轴距 $d=20\,\mathrm{cm}$，电压 $U=1000\,\mathrm V$。以中垂面零位，求两柱外电位及正极表面的电荷密度极值。[《工程电磁场课程教学习题课》 · 第一章例 6](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view) · [课件《静电场（二）》 · PDF 第 21–23 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=21)

<details>
<summary>展开分步解答</summary>

1. 设 $c=d/2=0.10\,\mathrm m$，两电轴距中心 $h=\sqrt{c^2-a^2}=0.08\,\mathrm m$，$\chi=\ln[(c+h)/a]=\ln3$。由两极电势差定出 $\lambda=\pi\varepsilon_0 U/\chi$。
2. 对距正、负电轴分别为 $R_+,R_-$ 的场点，$\varphi=[U/(2\chi)]\ln(R_-/R_+)$。
3. 梯度的大小为 $E=\lambda(2h)/(2\pi\varepsilon_0 R_+R_-)$。正柱表面 $R_-/R_+$ 固定，故当 $R_+$ 最短（内侧 $x=c-a$）时 $\sigma=\varepsilon_0E$ 最大，外侧 $x=c+a$ 时最小。分别把 $(R_+,R_-)=(0.04,0.12)$、$(0.08,0.24)\,\mathrm m$ 代入，得约 $1.34\times10^{-7}$ 与 $3.36\times10^{-8}\,\mathrm{C/m^2}$。

</details>

### 3. 带电球膜的静电压力

孤立球形薄膜半径 $R$，电荷 $q$ 固定，外部为空气。求均匀径向膨胀对应的压力。[《工程电磁场课程教学习题课》 · 第一章球形薄膜受力例题](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view) · [课件《静电场（二）》 · PDF 第 43 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=43)

<details>
<summary>展开分步解答</summary>

1. 球外 $E=q/(4\pi\varepsilon_0r^2)$，从 $R$ 积分到无穷远得 $C=4\pi\varepsilon_0 R$。
2. 储能 $W_e=q^2/(8\pi\varepsilon_0 R)$，固定 $q$ 对 $R$ 取负导数得广义力 $F_R=q^2/(8\pi\varepsilon_0R^2)>0$。
3. 均匀膨胀的虚功为 $p\,4\pi R^2\,\mathrm dR$，所以 $p=q^2/(32\pi^2\varepsilon_0 R^4)$，方向向外。

</details>

### 4. 同轴电容的最大耐压

同轴外导体内半径 $b=2\,\mathrm{cm}$，均匀介质击穿场强 $E_b=200\,\mathrm{kV/cm}$。内导体半径 $a$ 可选。求最大耐压与对应半径，忽略端部。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 80 页（第 1 章习题 1-8，印刷页 70）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=80)

<details>
<summary>展开分步解答</summary>

1. 由同轴场 $E_r=U/[r\ln(b/a)]$，场强先在内圆柱表面达到 $E_b$，于是允许电压 $U_b(a)=E_b a\ln(b/a)$。
2. 对 $a$ 求导得 $E_b[\ln(b/a)-1]$，零点 $a=b/e$，二阶导为 $-E_b/a<0$。两个区间端点的耐压极限均为零。
3. 得 $a\simeq0.736\,\mathrm{cm}$，$U_{\max}=E_b b/e\simeq147\,\mathrm{kV}$。

</details>

## 二、恒定电场

先把流出/流入电流写成截面通量，再由欧姆定律求压降。界面分析先用 $J_n$ 连续求场，最后使用实际 $\varepsilon$ 求自由面电荷。具有同样电极和边界的静电模型可用于计算电导。[《2023 电磁场总复习》 · 恒定电场部分](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [恒定电场章节精要](./ch02-steady-electric-field)

### 5. 深埋球电极的场量

半径 $a$ 的理想球电极深埋在均匀土壤中，介电常数 $\varepsilon$、电导率 $\gamma$、注入电流 $I$ 已知。忽略地表，求球外 $\mathbf J,\mathbf E,\varphi,\mathbf D$。[《工程电磁场课程教学习题课》 · 第二章例 2](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

<details>
<summary>展开分步解答</summary>

1. 球面必须通过 $I$，故 $\mathbf J=I\mathbf e_r/(4\pi r^2)$，本构给 $\mathbf E=I\mathbf e_r/(4\pi\gamma r^2)$。
2. 取无穷远零位，$\varphi(r)=\int_r^\infty E_r\,\mathrm dr=I/(4\pi\gamma r)$。
3. 由真实土壤介电常数求 $\mathbf D=\varepsilon I\mathbf e_r/(4\pi\gamma r^2)$。在 $r=a$ 则 $R_g=\varphi(a)/I=1/(4\pi\gamma a)$。

</details>

### 6. 地表半球的接地电阻与跨步电压

改编自习题课的地表跨步模型。半球半径 $a=0.2\,\mathrm m$，土壤 $\gamma=10^{-4}\,\mathrm{S/m}$，注入 $I=100\,\mathrm A$。规定近脚 $A$ 距球心 $5.2\,\mathrm m$，远脚 $B$ 沿径向再远 $0.8\,\mathrm m$，求 $R_g$ 和 $U_{AB}$。[《工程电磁场课程教学习题课》 · 第二章例 6](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view) · [课件《恒定电场》 · PDF 第 26 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=26)

<details>
<summary>展开分步解答</summary>

1. 忽略空气电流，半球面的面积为 $2\pi r^2$，$\varphi(r)=I/(2\pi\gamma r)$。于是 $R_g=1/(2\pi\gamma a)\simeq7.96\,\mathrm{k}\Omega$。
2. 两脚到球心的距离分别是 $5.2,6.0\,\mathrm m$，故 $U_{AB}=100[(1/5.2)-(1/6.0)]/(2\pi\,10^{-4})\simeq4.08\,\mathrm{kV}$。
3. 正值表示 $A$ 电位较高。该数值来自题设的理想土壤与注入电流。

</details>

### 7. 径向并联的双介质同轴漏电导

长为 $\ell$ 的同轴圆柱内半径 $a$、外导体内半径 $b$，两种介质各占一个半圆，轴向贯通，电导率为 $\gamma_1,\gamma_2$，内外极加 $U$。忽略端部，求两半区电流及总电导。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 109 页（第 2 章习题 2-5，印刷页 99，图 2-21）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=109)

<details>
<summary>展开分步解答</summary>

1. 取 $\varphi(b)=0$，$\varphi(a)=U$。试取两区共同的 $\varphi(r)=U\ln(b/r)/\ln(b/a)$。它满足各区拉普拉斯式，穿过径向分界面的 $J_n$ 为零，且切向电场相同。
2. 半圆电流通道截面为 $\pi r\ell$。故 $I_i=\pi\gamma_i\ell U/\ln(b/a)$。
3. 两路电流相加，得 $G=\pi(\gamma_1+\gamma_2)\ell/\ln(b/a)$。两电导率相等时化为完整同轴公式。

</details>

### 8. 双层板界面自由电荷的符号

两块均匀非理想介质层串在平板之间，截面积 $A$，厚度 $d_i$，参数 $\varepsilon_i,\gamma_i>0$。直流电压 $U$ 从第 1 层到第 2 层下降；求 $I$、电荷及改变电源极性的影响。[《工程电磁场课程教学习题课》 · 第二章例 1、例 8](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

<details>
<summary>展开分步解答</summary>

1. 恒定时法向 $J$ 相同，故 $U=J(d_1/\gamma_1+d_2/\gamma_2)$，$I=AJ$。
2. 取正法向从 1 到 2，$D_{2n}-D_{1n}=J(\varepsilon_2/\gamma_2-\varepsilon_1/\gamma_1)$。若 $J>0$ 且第 2 层的 $\varepsilon/\gamma$ 较大，界面电荷为正。
3. 极性反转后 $J$ 和界面电荷同时反号。两参数比值相等时界面电荷始终为零。

</details>

## 三、恒定磁场

先区分可用对称性从安培环路解出的场量和需要毕奥–萨伐尔积分的场量。电感从磁链或磁能计算；求力时对固定电流用共能，对固定磁链用场能。[《2023 电磁场总复习》 · 恒定磁场部分](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [恒定磁场章节精要](./ch03-magnetostatics)

### 9. 有限、无限和半无限螺线管

空气芯密绕圆柱形单层螺线管长 $\ell$、半径 $R$、匝数 $N$，通 $I$。求轴上 $z$ 处的 $B_z$；在保持单位长度匝数 $n=N/\ell$ 不变时，求无限长和半无限长开口中心的极限。以管中心为轴向原点，绕向使磁场沿 $+z$。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 154 页（第 3 章习题 3-3，印刷页 144，图 3-43）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=154)

<details>
<summary>展开分步解答</summary>

1. 在 $z'$ 处宽 $\mathrm dz'$ 内有 $n\,\mathrm dz'$ 匝。把每个圆环的轴向场叠加，被积式为 $\mu_0 nIR^2/[2(R^2+(z-z')^2)^{3/2}]$。
2. 对 $z'$ 从 $-\ell/2$ 到 $\ell/2$ 积分得 $B_z=(\mu_0 n I/2)[f(z+\ell/2)-f(z-\ell/2)]$，其中 $f(u)=u/\sqrt{R^2+u^2}$。
3. 两端同时趋于 $\pm\infty$ 时结果为 $\mu_0nI$；只保留 $z=0$ 一端、线圈延伸至一侧无穷远时，开口中心为 $\mu_0 n I/2$。

</details>

### 10. 直线电流与矩形回路的互感

空气中，一根无限长导线与 $N=1000$ 匝矩形线圈共面。线圈的平行边长 $5\,\mathrm m$，到导线距离为 $2$ 与 $5\,\mathrm m$。线圈法向取与矩形内的磁场同向，求互感。[《工程电磁场课程教学习题课》 · 第三章例 10](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

<details>
<summary>展开分步解答</summary>

1. 安培环路给 $B(y)=\mu_0 I/(2\pi y)$。矩形条带面积为 $5\,\mathrm dy$。
2. 一匝磁通 $\Phi=(5\mu_0 I/2\pi)\ln(5/2)$，磁链 $\Psi=N\Phi$。
3. 得 $M=\Psi/I=(5000\mu_0/2\pi)\ln(5/2)\simeq0.916\,\mathrm{mH}$。回路翻转时符号反向。

</details>

### 11. 双气隙 U 形电磁铁的虚位移力

以习题课 U 形磁路为原型。两极气隙各宽 $g$，截面积均 $A$，可动衔铁平移使两隙同步增宽，$N$ 匝绕组通恒定电流 $I$。忽略铁心磁阻、漏磁和边缘场，求自感及沿增大 $g$ 的力。[《工程电磁场课程教学习题课》 · 第三章例 12](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

<details>
<summary>展开分步解答</summary>

1. 两气隙串联，$2gH=NI$，主磁通 $\Phi=\mu_0 NIA/(2g)$，故 $L=N\Phi/I=\mu_0N^2 A/(2g)$。
2. 固定 $I$ 对共能 $I^2L/2$ 求导，得 $F_g=-\mu_0N^2AI^2/(4g^2)$。
3. 每个极面的吸力大小为 $B^2A/(2\mu_0)$，两极合计 $\mu_0N^2AI^2/(4g^2)$。两种方法都指向减小气隙。

</details>

## 四、时变电磁场

由全电流保持曲面无关，再用法拉第式求电动势。把方程写成相量形式后，先决定幅值约定，然后计算复能流。[《2023 电磁场总复习》 · 麦克斯韦方程组部分](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [时变电磁场章节精要](./ch04-time-varying-fields)

### 12. 电容间隙的全电流

圆形极板面积 $A$、间距 $d$，填理想介质 $\varepsilon$，端电压 $u=U_m\cos\omega t$。略去边缘效应，比较安培环路取穿过引线的曲面和穿过间隙的曲面。改编自 [课件《时变电磁场》 · PDF 第 6–7 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=6)。

<details>
<summary>展开分步解答</summary>

1. 电荷 $Q=Cu$，$C=\varepsilon A/d$，引线电流 $I=\dot Q=-\omega C U_m\sin\omega t$。
2. 极板间 $D=\varepsilon u/d$，其导数乘 $A$ 得 $I_d=-\omega C U_m\sin\omega t$。
3. 对同一环路采用同向法线，两曲面的全电流相等。用峰值相量则二者都为 $j\omega C U_m$，电流相对电压超前 $90^\circ$。

</details>

### 13. 非均匀磁场激起的线圈有效值

正方形线圈位于 $0<x<a,\ 0<y<b$，$a=b=1\,\mathrm m$，$N=5$ 匝，法向为 $+z$。磁感应强度沿法向，幅值 $3\sin(\pi x/a)\sin(\pi y/b)\,\mathrm T$，以 $1000\,\mathrm{Hz}$ 简谐变化。求感应电动势有效值。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 191 页（第 4 章习题 4-13，印刷页 181）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=191)

<details>
<summary>展开分步解答</summary>

1. 磁通峰值 $\Phi_m=3(2a/\pi)(2b/\pi)=12ab/\pi^2$。
2. 法拉第定律 $\mathcal E=-N\dot\Phi$，峰值 $\mathcal E_m=2\pi f N\Phi_m$。
3. 用 $\sqrt2$ 折算有效值，得 $24 f N ab/(\pi\sqrt2)\simeq2.70\times10^4\,\mathrm V$。题中幅值随空间变化，先积分再求导。

</details>

### 14. 同轴功率的能流积分

同轴内外导体理想，介质无耗，内半径 $a$、外导体内半径 $b$。内极相对外极电压 $U>0$，内导体中的直流 $I$ 沿 $+z$。求介质内能流及穿过横截面的总功率。[课件《时变电磁场》 · PDF 第 17 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=17)

<details>
<summary>展开分步解答</summary>

1. 对同轴高斯面与安培环路分别求 $E_s=U/[s\ln(b/a)]$、$H_\phi=I/(2\pi s)$。
2. $\mathbf e_s\times\mathbf e_\phi=\mathbf e_z$，故 $S_z=UI/[2\pi s^2\ln(b/a)]$。
3. 横截面上积分 $\int_a^b S_z\,2\pi s\,\mathrm ds=UI$，与负载端口功率一致。若 $U,I$ 改为峰值相量，平均功率为 $\operatorname{Re}(\tilde U\tilde I^*)/2$。

</details>
