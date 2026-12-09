# 电机学 · 模拟试题与典型计算解析

按原卷大题编号定位。题干保留计算和接线所需条件，符号沿用各章精要。两卷均涉及变压器组号、异步机和同步机，卷 01 的三、四、五题主要训练折算、功率流程和起动，卷 02 的三、四、六题分别训练自耦容量、磁动势傅里叶分量和直流机可逆运行。

## 模拟试题 01

### 二 · 两级变压器联结组

Ⅰ为 $10/6.3\,\mathrm{kV}$，Ⅱ为 $6.3/0.4\,\mathrm{kV}$、Dy5。要求读Ⅰ的组别并画出Ⅱ的相量与接线。星号标同名端。

<figure>

![变压器Ⅰ的端子连线与Ⅱ的绕组同名端](/images/electric-machinery/exams/transformer-01.png)

<figcaption>图 1　变压器Ⅰ的端子连线与Ⅱ的绕组同名端。来源 《电机学模拟试题 01》 PDF p.2。</figcaption>
</figure>

1. 取Ⅰ高压相电压 $\dot U_{AN},\dot U_{BN},\dot U_{CN}$ 的角度为 $0^\circ,-120^\circ,120^\circ$，于是 $\dot U_{AB}$ 为 $30^\circ$。低压从左到右三绕组的同名端接 $B_m,C_m,A_m$，非同名端接 $C_m,A_m,B_m$。因此 $\dot U_{A_mB_m}$ 是右侧绕组电压，方向与高压 C 相同名端电压一致，角度为 $120^\circ$。相对高压 AB 超前 $90^\circ$，按顺时针等价转 $270^\circ$，Ⅰ为 **Yd9**。
2. 对Ⅱ单独取高压 $\dot U_{A_mB_m}=U\angle0^\circ$。令高压三个绕组从同名端到另一端依次跨 $B_m\to A_m,\ C_m\to B_m,\ A_m\to C_m$，其电压角分别为 $180^\circ,60^\circ,-60^\circ$。低压三个绕组的不带点端相连成星点，同名端依次接 a、b、c。低压相电压沿上述三方向，故 $\dot U_{ab}$ 的角为 $180^\circ+30^\circ=210^\circ$，即顺时针 $150^\circ$。接线满足 Dy5。

[《电机学模拟试题 01》PDF p.1–2，第 2 题](https://drive.google.com/file/d/1Rkyj1dv3i6Qf39nWgM30ZDD8yU0sryuF/view) · [《变压器》课件 PDF p.75–89](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view)

### 三 · 双侧阻抗与电压变化率

单相 $100\,\mathrm{kVA}$，$6000/230\,\mathrm V$，$50\,\mathrm{Hz}$。$R_1=4.32\,\Omega,\ X_{1\sigma}=8.9\,\Omega,\ R_2=0.0063\,\Omega,\ X_{2\sigma}=0.013\,\Omega$。求两侧短路阻抗及标幺值、短路电压及分量、三种功率因数下满载电压变化率。

1. $k=6000/230$。高压侧 $R_k=R_1+k^2R_2=8.607\,\Omega$，$X_k=X_{1\sigma}+k^2X_{2\sigma}=17.747\,\Omega$，$|Z_k|=19.724\,\Omega$。低压侧依次为 $0.012648,\ 0.026078,\ 0.028983\,\Omega$。
2. 高低压基准分别为 $360\,\Omega$、$0.529\,\Omega$。两侧同得 $r_k^*=0.02391,\ x_k^*=0.04930,\ |z_k^*|=0.05479$。额定电流下三个对应电压百分数为 $2.391\%$、$4.930\%$、$5.479\%$。
3. 满载投影式 $\Delta u\simeq r_k^*\cos\varphi+x_k^*\sin\varphi$。单位功率因数 $2.391\%$，0.8 滞后 $4.870\%$，0.8 超前 $-1.045\%$。超前时电抗项使输出电压可能高于空载电压。

[《电机学模拟试题 01》PDF p.2，第 3 题](https://drive.google.com/file/d/1Rkyj1dv3i6Qf39nWgM30ZDD8yU0sryuF/view) · [《变压器》课件 PDF p.35–47、p.58–64](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view)

### 四、五 · 异步电动机功率流程与转子串阻

**第 4 题。** 三相 Y 接，$380\,\mathrm V$、$50\,\mathrm{Hz}$、$28\,\mathrm{kW}$、$950\,\mathrm{r/min}$、$\cos\varphi=0.88$，定子铜耗和铁耗合计 $2.2\,\mathrm{kW}$，机械损耗 $1.1\,\mathrm{kW}$，附加损耗忽略。求转差率、转子铜耗、效率、定子电流及转子频率。

1. $950\,\mathrm{r/min}$ 接近且低于六极同步速 $1000\,\mathrm{r/min}$，$s=0.05$。$f_2=2.5\,\mathrm{Hz}$。
2. $P_{\rm m}=28+1.1=29.1\,\mathrm{kW}$。$P_{\rm em}=29.1/(1-0.05)=30.632\,\mathrm{kW}$，$P_{\rm Cu2}=sP_{\rm em}=1.532\,\mathrm{kW}$。
3. $P_1=32.832\,\mathrm{kW}$，$\eta=28/32.832=85.28\%$。$I_L=P_1/(\sqrt3 U_L\cos\varphi)=56.68\,\mathrm A$，Y 接时相电流也为该值。

**第 5 题。** 三相四极绕线机，$50\,\mathrm{Hz}$、$150\,\mathrm{kW}$、$380\,\mathrm V$。额定转子铜耗、机械损耗、附加损耗分别为 $2210,\ 2600,\ 1000\,\mathrm W$。已折算的 $R_1=R_2'=0.012\,\Omega$、$X_{1\sigma}=X'_{2\sigma}=0.06\,\Omega$。求气隙功率、额定转差与转速、最大转矩转差与起动串阻。

1. $P_{\rm em}=150+2.6+1+2.21=155.81\,\mathrm{kW}$。$s_N=2.21/155.81=0.01418$，$n_N=1500(1-s_N)=1478.7\,\mathrm{r/min}$。
2. 简化 $\Gamma$ 型 $s_m=R'_2/\sqrt{R_1^2+(X_{1\sigma}+X'_{2\sigma})^2}=0.0995$。
3. 令 $s_m=1$，总转子支路电阻应为 $0.12060\,\Omega$，每相外加 $0.10860\,\Omega$（折算至定子）。实际转子侧需再按题给变比折回。

[《电机学模拟试题 01》PDF p.2，第 4–5 题](https://drive.google.com/file/d/1Rkyj1dv3i6Qf39nWgM30ZDD8yU0sryuF/view) · [《异步电机》课件 PDF p.59–76、p.84–86](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view)

### 六、七 · 差复励与短距绕组

**第 6 题。** 并励直流发电机 $4.6\,\mathrm{kW}$、$230\,\mathrm V$，每极并励 500 匝。额定转速下，为将空载和额定负载端电压都维持为 $230\,\mathrm V$，分别需 $0.8$、$1.2\,\mathrm A$ 的励磁。输出电流 $I_L=20\,\mathrm A$，需补足每极 $500(1.2-0.8)=200\,\mathrm A$ 的安匝。按长并励、串励绕组流过负载电流，取每极 $200/20=10$ 匝，并须接成**积复励**才可补足。原卷要求「差复励」，若同时要求补偿外特性压降，两条件相冲突。若仅问已定差复励的匝数，须另给目标外特性。

**第 7 题。** 三相四极、36 槽双层短距绕组，各线圈 20 匝，$y_1=7\tau/9$，每极 $\Phi_1=7.5\times10^{-3}\,\mathrm{Wb}$。每相有 12 个线圈。原卷写「并联支路数 $2a=1$」，按每相一条有效支路计算，$N=240$。$\alpha=20^\circ,\ q=3,\ k_{p1}=\sin70^\circ,\ k_{d1}=\sin30^\circ/(3\sin10^\circ)$。每相基波电动势 $E_1=7.2081 f_1\,\mathrm V$。题面未给频率，按 50 Hz 补算得 $360.4\,\mathrm V$。

[《电机学模拟试题 01》PDF p.3，第 6–7 题](https://drive.google.com/file/d/1Rkyj1dv3i6Qf39nWgM30ZDD8yU0sryuF/view) · [《电机学》第 2 版 §27.4–27.5](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view) · [《交流绕组的电动势与磁动势》课件 PDF p.43–49](https://drive.google.com/file/d/1zb5zq2Ex6VNPfkPnOIkgdbeADDfgAiZS/view)

### 八 · 凸极同步发电机并网

三相水轮发电机 $5000\,\mathrm{kW}$、$13.8\,\mathrm{kV}$、Y 接、额定功率因数 0.8 滞后，$X_d^*=1.15,\ X_q^*=0.7,\ R_a\simeq0$。求额定点的 $E_0,\delta$，机械输入减 10% 后分别保持励磁、保持无功时的 $E_0,\delta,I,\cos\varphi$。用 $S_B=6.25\,\mathrm{MVA}$、$U_B=13.8\,\mathrm{kV}$，以输入减量等于电磁功率减量为计算近似。

1. 额定点 $P^*=0.8,\ Q^*=0.6,\ \dot I^*=0.8-j0.6$。由 $\dot E_q^*=1+j0.7\dot I^*=1.42+j0.56$ 得 $\delta=21.52^\circ$。再用 $E_0^*=|\dot E_q^*|+(1.15-0.7)I_d^*$ 得 $1.9097$。
2. 固定 $E_0^*=1.9097$，将 $P^*=0.72$ 代入[凸极功角式](./ch04-synchronous-machines#并网条件与功角稳定性)，取稳定支路得 $\delta=19.21^\circ$。由
   $$
   Q^*=\frac{E_0^*\cos\delta-\cos^2\delta}{X_d^*}
       -\frac{\sin^2\delta}{X_q^*}
   $$
   得 $Q^*=0.6381,\ |I^*|=0.9621$，功率因数 $0.7484$ 滞后。
3. 固定 $Q^*=0.6$，直接取 $\dot I^*=0.72-j0.6$ 重作两轴相量图，得 $|I^*|=0.9372,\ \delta=19.54^\circ,\ E_0^*=1.8696$，功率因数 $0.7682$ 滞后。相较额定点应减小励磁。还原单位时相电势基准为 $7.967\,\mathrm{kV}$，线电流基准为 $261.48\,\mathrm A$。

[《电机学模拟试题 01》PDF p.3，第 8 题](https://drive.google.com/file/d/1Rkyj1dv3i6Qf39nWgM30ZDD8yU0sryuF/view) · [《同步电机》课件 PDF p.63–71](https://drive.google.com/file/d/1RwN6d6cP05nIJnpApcfTuQlTkvnRhL60/view) · [《电机学》第 2 版 §13.2–13.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 模拟试题 02

### 二 · 三级变压器的相位闭合

35 kV 至 6 kV 的变压器 1 已标 Yd1。变压器 2 待接 6/0.4 kV，变压器 3 跨 35/0.4 kV，求各段相位关系和并联接法。

<figure>

![35、6 与 0.4 千伏母线及三台变压器接线图](/images/electric-machinery/exams/transformer-02.png)

<figcaption>图 2　35、6 与 0.4 千伏母线及三台变压器接线图。来源 《电机学模拟试题 02》 PDF p.2。</figcaption>
</figure>

1. 取 $\dot U_{AB}(35\,\mathrm{kV})$ 为 $0^\circ$。由变压器 1 标注 Yd1，$\dot U_{A_mB_m}(6\,\mathrm{kV})$ 为 $-30^\circ$。B–C、C–A 两个相量依次再滞后 $120^\circ$。
2. 变压器 3 高压同名端接 A、B、C，低压同名端全接星点，低压相端取异名端。于是低压相量相对同一高压相反向，线电压亦反向，组别 Yyn6。
3. 6/0.4 kV 电压链须使两路 0.4 kV 同名线电压重合，$1+h_2\equiv6\pmod{12}$，故变压器 2 的有效组号为 5。若采用 Dy5，按卷 01 第 2 题从 $A_m,B_m,C_m$ 配置三组反向三角形绕组，低压星形输出对应 a、b、c；需要中性线时须有中性端可引出。变压器 3 的低压相量组为 $-180^\circ,60^\circ,-60^\circ$，核对后同名相接。

[《电机学模拟试题 02》PDF p.1–2，第 2 题](https://drive.google.com/file/d/1mv7S3V2F2rSX2sSJZDO5rnQg1TnXdMlV/view) · [《变压器》课件 PDF p.75–89、p.99–105](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view)

### 三 · 自耦容量、短路与效率

原三相双绕组机 $5600\,\mathrm{kVA}$、$6.3/3.3\,\mathrm{kV}$、Yyn0、$u_k=10.5\%$，铁耗 $25.5\,\mathrm{kW}$，额定铜耗 $62.5\,\mathrm{kW}$。题写改接 $9.9/3.3\,\mathrm{kV}$，要求容量分配、短路电流和 0.8 滞后额定效率。$6.3+3.3=9.6$，与题给 $9.9$ 不一致。

1. **按原绕组额定电压实际串联。** 高压端 $9.6\,\mathrm{kV}$，串联绕组承担 $6.3\,\mathrm{kV}$。同绕组额定电流下 $S_{\rm auto}/S_{\rm two}=9.6/6.3=1.5238$，总容量 $8533.3\,\mathrm{kVA}$，电磁容量 $5600\,\mathrm{kVA}$，传导容量 $2933.3\,\mathrm{kVA}$。
2. 折至串联绕组所在高压端的欧姆短路阻抗相同。$u_{k,\rm auto}=0.105(6.3/9.6)=0.06891$。忽略外电网阻抗，额定高压下稳态短路电流为自耦额定高压侧电流的 $14.51$ 倍，是原双绕组高压侧稳态短路电流的 $1.5238$ 倍。
3. 假设铁耗和额定铜耗维持原值，则 $\eta_{\rm two}=4480/(4480+88)=98.07\%$，$\eta_{\rm auto}=6826.7/(6826.7+88)=98.73\%$，增约 $0.65$ 个百分点。
4. **若按题面的标称变比形式计算。** 取 $K=9.9/3.3=3$，并额外假设串联绕组为 $6.6\,\mathrm{kV}$、其电磁容量仍为 $5600\,\mathrm{kVA}$、对应双绕组百分阻抗及损耗保持题给值，则容量比 $1.5$，$S_{\rm auto}=8400\,\mathrm{kVA}$，传导容量 $2800\,\mathrm{kVA}$，$u_{k,\rm auto}=7\%$，短路电流为额定的 $14.29$ 倍。这个假设下，相对于同取 $6.6\,\mathrm{kV}$ 基准的双绕组机，短路电流比为 $1.5$，效率 $98.71\%$，增约 $0.63$ 个百分点。实际设备须核实绕组额定电压及阻抗后计算。

[《电机学模拟试题 02》PDF p.2，第 3 题](https://drive.google.com/file/d/1mv7S3V2F2rSX2sSJZDO5rnQg1TnXdMlV/view) · [《电机学》第 2 版 §7.1.3–7.1.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

### 四 · 整距线圈的基波和三次磁动势

两极整距线圈 100 匝，分别通 $5\,\mathrm A$ 直流和 $5\sqrt2\sin\omega t\,\mathrm A$。沿气隙得到空间矩形波，幅值 $F_0=Ni/2$。取对称轴作余弦展开，奇次幅值为 $4|F_0|/(\nu\pi)$，三次系数与基波异号。直流时 $F_0=250\,\mathrm A$，基波和三次空间幅值为 $318.3$、$106.1\,\mathrm A$。交流时各空间分量同时乘 $\sqrt2\sin\omega t$，故两个脉振分量的最大幅值为 $450.2$、$150.1\,\mathrm A$。

[《电机学模拟试题 02》PDF p.2，第 4 题](https://drive.google.com/file/d/1mv7S3V2F2rSX2sSJZDO5rnQg1TnXdMlV/view) · [《交流绕组的电动势与磁动势》课件 PDF p.59–70](https://drive.google.com/file/d/1zb5zq2Ex6VNPfkPnOIkgdbeADDfgAiZS/view)

### 五 · 异步机 T 型电路与最大转矩

三相 $\Delta$ 接，$380\,\mathrm V$、$50\,\mathrm{Hz}$、$1450\,\mathrm{r/min}$、$P_2=15\,\mathrm{kW}$。$R_1=R'_2=0.724\,\Omega$，$X_{1\sigma}=X'_{2\sigma}=2.896\,\Omega$，$Z_m=9+j72.4\,\Omega$。求额定功率流程、最大转矩与其转差率，及最大转矩起动的串阻。

1. 四极机 $n_1=1500\,\mathrm{r/min}$，$s_N=1/30$。$\Delta$ 接 $U_\phi=380\,\mathrm V$。设 $Z_1=R_1+jX_{1\sigma}$，转子端戴维南等值为 $\dot U_{\rm th}=\dot U_\phi Z_m/(Z_1+Z_m)$、$Z_{\rm th}=Z_1\parallel Z_m$。由 $\dot I_2'=\dot U_{\rm th}/[Z_{\rm th}+R_2'/s+jX'_{2\sigma}]$ 求得电流，再用气隙节点电压除以 $Z_m$ 得励磁电流，定子电流为两支路电流之和。
2. 得 $P_1=17.548$、$P_{\rm em}=16.266$、$P_{\rm m}=15.724\,\mathrm{kW}$；定子铜耗 $0.674$、励磁电阻损耗 $0.608$、转子铜耗 $0.542\,\mathrm{kW}$，机械与附加损耗合计 $0.724\,\mathrm{kW}$。原题数据只允许确定最后两项之和。
3. 把转矩参数式中的 $U_\phi,R_1,X_k$ 换为 $|U_{\rm th}|,\Re Z_{\rm th},\Im Z_{\rm th}+X'_{2\sigma}$。峰值条件给 $s_m=0.1265$，$T_{\max}=198.8\,\mathrm{N\,m}$。按额定电磁转矩 $P_{\rm em}/\Omega_1=103.6\,\mathrm{N\,m}$，过载倍数约 $1.92$。以轴输出额定转矩 $P_2/(2\pi n_N/60)$ 为基准时约 $1.95$。
4. 令 $s_m=1$，需增加每相等值电阻约 $5.00\,\Omega$，为原转子电阻的 $6.90$ 倍。若机器为笼型，外接串阻属于等值推演，只能在绕线转子可接出的机型实际接入。

[《电机学模拟试题 02》PDF p.2，第 5 题](https://drive.google.com/file/d/1mv7S3V2F2rSX2sSJZDO5rnQg1TnXdMlV/view) · [《异步电机》课件 PDF p.47–76](https://drive.google.com/file/d/1mWup-sJ0YFfK3JBXxxKe5WAw2z5blLmG/view)

### 六 · 直流机发电改电动

并励机原为 $46\,\mathrm{kW}$、$230\,\mathrm V$、$1000\,\mathrm{r/min}$，$p=2$、$R_a=0.03\,\Omega$，刷压降 $2\,\mathrm V$，$R_f=30\,\Omega$。改接 $220\,\mathrm V$ 作电动机，保持电枢电流、磁路不饱和。此题与教材习题 28-11 同数据。依次由发电 $I_a=P_N/U_N+U_N/R_f$、发电和电动各自电压平衡、励磁比 $220/230$ 求得 $I_a=207.67\,\mathrm A$、$E_g=238.23\,\mathrm V$、$E_m=211.77\,\mathrm V$、$n_m=929.3\,\mathrm{r/min}$，两工况电磁转矩分别为 $472.4$、$451.9\,\mathrm{N\,m}$。完整分步见[第 6 章习题 28-11](./ch06-dc-machines#教材习题-28-11-·-并励发电机改作电动机)。

[《电机学模拟试题 02》PDF p.2，第 6 题](https://drive.google.com/file/d/1mv7S3V2F2rSX2sSJZDO5rnQg1TnXdMlV/view) · [《电机学》第 2 版 PDF p.425](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

### 七至九 · 同步机的凸极投影、失励与恒电流

**第 7 题。** $X_d^*=1.0,\ X_q^*=0.6,\ \cos\varphi_N=0.8$ 滞后，忽略电阻。取 $U^*=1,\ \dot I^*=0.8-j0.6$。$\dot E_q^*=1.36+j0.48$，$\delta=19.44^\circ$，$E_0^*=|\dot E_q^*|+0.4I_d^*=1.775$。原题未给有量纲基准，额定电压、容量的实际数值不能由标幺电抗决定。

**第 8 题。** 水轮发电机 $50\,\mathrm{MW}$、$13.8\,\mathrm{kV}$、Y 接、额定功率因数 0.8 滞后，$X_d^*=1.15,\ X_q^*=0.7$。取 $62.5\,\mathrm{MVA}$ 为容量基准。求 $10\,\mathrm{MW}$、单位功率因数时的 $E_0,\delta$，以及保持输入功率到励磁为零时的稳态电流与角度，并作相量图。

1. 初始 $\dot I^*=0.16$，$\dot E_q^*=1+j0.112$，得 $\delta=6.39^\circ,\ E_0^*=1.0143$。
2. 无励磁时 $0.16=\frac12(1/0.7-1/1.15)\sin2\delta$。取 $\mathrm dP/\mathrm d\delta>0$ 的小角分支，$\delta=17.46^\circ$。代入两轴无功式，得 $Q^*=-0.9199$，$\dot I^*=0.16+j0.9199$，$|I^*|=0.9337$（约 $2441\,\mathrm A$），功率因数 $0.1714$ 超前。此为理想稳态平衡，实际能否维持还取决于失励保护与运行限值。
3. 相量图取同一水平轴 $\dot U^*=1$。分别将两工况的 $\dot I^*$ 画成水平与超前矢量。自 $\dot U^*$ 端点加 $jX_q^*\dot I^*$ 得 $\dot E_q^*$，再沿同轴加 $j(X_d^*-X_q^*)\dot I_d^*$；失励工况两段同轴向量抵消为零。

**第 9 题。** 汽轮发电机 $25\,\mathrm{MW}$、$10.5\,\mathrm{kV}$、Y 接，额定功率因数 0.8 滞后，题给 $X_c=1.1$ 按同步电抗标幺值取用，接无穷大电网。比较 $12.5\,\mathrm{MW}$、功率因数 0.5 滞后，与 $20\,\mathrm{MW}$、同电流幅值的两点。$S_B=31.25\,\mathrm{MVA}$，初始 $P^*=0.4$，$|I^*|=0.8$。第二点 $P^*=0.64$，由 $Q^*=\sqrt{0.8^2-P^{*2}}$ 取连续的滞后分支。

| 工况 | $\dot I^*$ | $\dot E_0^*=1+j1.1\dot I^*$ | $E_0^*$ 与 $\delta$ | $Q$ 与功率因数 |
| --- | --- | --- | --- | --- |
| $12.5\,\mathrm{MW}$ | $0.4-j0.6928$ | $1.7621+j0.44$ | $1.8162,\ 14.02^\circ$ | $21.65\,\mathrm{Mvar}$，0.5 滞后 |
| $20\,\mathrm{MW}$ | $0.64-j0.48$ | $1.528+j0.704$ | $1.6824,\ 24.74^\circ$ | $15.00\,\mathrm{Mvar}$，0.8 滞后 |

共用坐标作图时，两电流向量端点落在半径 0.8 的圆上，两 $jX_s\dot I^*$ 的起点均位于 $\dot U^*$ 端点，末端坐标即表中的 $\dot E_0^*$。第二点另有超前解，只有在题意允许改变无功方向时才采用。

[《电机学模拟试题 02》PDF p.3，第 7–9 题](https://drive.google.com/file/d/1mv7S3V2F2rSX2sSJZDO5rnQg1TnXdMlV/view) · [《同步电机》课件 PDF p.58–71](https://drive.google.com/file/d/1RwN6d6cP05nIJnpApcfTuQlTkvnRhL60/view) · [《电机学》第 2 版 §13.2–13.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 笔记附卷 · 变压器试验综合题

2011/2012 学年第 2 学期《电机学（1）》附卷第 6 题。三相变压器 $100\,\mathrm{kVA}$、$10000/400\,\mathrm V$、$50\,\mathrm{Hz}$，接法按 Y/$\Delta$ 读取。低压侧空载 $I_{0L}=10\,\mathrm A$、$P_0=1050\,\mathrm W$；高压侧额定电流短路 $U_{kL}=680\,\mathrm V$、$P_k=2000\,\mathrm W$。求折算至原边的试验参数，以及副边纯阻负载半额定电流时的电压调整率和效率。

1. 低压 $\Delta$ 相电压 $400\,\mathrm V$，相电流 $10/\sqrt3\,\mathrm A$。串联励磁参数 $|Z_m|=69.28\,\Omega,\ R_m=1050/(3I_{0\phi}^2)=10.50\,\Omega,\ X_m=68.48\,\Omega$。乘相变比平方 $(10000/(\sqrt3\times400))^2$，得原边 $R_m=2187.5\,\Omega$、$X_m\simeq14267\,\Omega$。
2. 高压 Y 接每相短路阻抗 $|Z_k|=(680/\sqrt3)/(100000/(\sqrt3\times10000))=68.0\,\Omega$，$R_k=20.0\,\Omega,\ X_k=64.99\,\Omega$。
3. 原边 $Z_B=1000\,\Omega$。$\beta=0.5$ 且 $\varphi=0$，得 $\Delta u\simeq0.5R_k/Z_B=1.00\%$。按额定电压近似，$P_2\simeq50\,\mathrm{kW}$，满额定电流铜耗乘 $0.5^2$ 后为 $0.5\,\mathrm{kW}$，故 $\eta\simeq96.99\%$。

[《电机学（上）笔记与样卷》PDF p.37，附卷第 6 题](https://drive.google.com/file/d/12tIzXHo_ZO0TSl2OLL7aS3ub4YorZpCz/view) · [《变压器》课件 PDF p.48–69](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view)
