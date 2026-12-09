# 第 2 章 变压器

变压器的铁心提供低磁阻主磁路，绕组经同一主磁通耦合。只与本侧绕组交链的漏磁通折算为漏抗。取一次电流流入、二次电流流出，沿用课件的感应电动势正方向。以下量值默认每相有效值，三相铭牌电压和电流按线值读取，容量为三相总值。

## 空载运行与额定值

由 $e=-N\,\mathrm d\Phi/\mathrm dt$，设 $\Phi=\Phi_m\sin\omega t$，则 $e=-N\omega\Phi_m\cos\omega t$，取有效值 $E=\omega N\Phi_m/\sqrt2=4.44fN\Phi_m$。一次电压满足 $\dot U_1=-\dot E_1+\dot I_0Z_1$，二次空载有 $\dot U_{20}=\dot E_2$。忽略一次压降，则相变比 $k=N_1/N_2\simeq U_{1\phi}/U_{20\phi}$。额定容量 $S_N=U_NI_N$（单相）或 $\sqrt3 U_{LN}I_{LN}$（三相）。

以 $-\dot E_1$ 为励磁支路电压，铁耗分量 $I_{\rm Fe}$ 与支路电压同相，励磁分量 $I_\mu$ 滞后 $90^\circ$。正弦电压使主磁通近似正弦。磁路越接近饱和，磁通峰值附近所需的安匝增加越快，励磁电流越呈尖顶。空载输入功率包括铁耗和少量一次铜耗。

<figure>

![正弦磁通经非线性磁化曲线产生尖顶励磁电流](/images/electric-machinery/ch02/excitation-wave.png)

<figcaption>图 2-1　正弦磁通经非线性磁化曲线产生尖顶励磁电流。来源 《变压器》课件 PDF p.22。</figcaption>
</figure>

[《变压器》课件 PDF p.8–24](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view) · [《电机学》第 2 版 §2.4、§3.1](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 负载磁动势平衡、绕组折算与相量图

负载电流产生二次磁动势，一次电流随之改变，使主磁通近似由施加电压与频率决定。由 $\dot I_1N_1+\dot I_2N_2=\dot I_mN_1$ 得 $\dot I_1=\dot I_m-\dot I'_2$，其中 $\dot I'_2=\dot I_2/k$ 仍沿课件的二次参考方向。为使感应电势、磁动势、铜耗和漏磁无功等效，取

$$
\dot E'_2=k\dot E_2,\quad
\dot U'_2=k\dot U_2,\quad
Z'_2=k^2 Z_2,\qquad
|\dot I_2'|^2R_2'=|\dot I_2|^2R_2.
$$

T 型将 $Z_1=R_1+jX_{1\sigma}$、$Z'_2=R'_2+jX'_{2\sigma}$ 放在励磁支路两边。移出励磁支路须接受一次压降对支路电压的近似误差，得到 $\Gamma$ 型。再忽略励磁电流，则只用 $Z_k=Z_1+Z_2'$。严格按课件参考方向作图时 $\dot U'_2=\dot E'_2-\dot I'_2Z'_2$，而 $\dot E'_2=\dot E_1$。作简化电路压降图时，可将二次量整体改参照为 $\dot U_{2e}=-\dot U'_2,\ \dot I_{2e}=-\dot I'_2$。从 $\dot U_{2e}$ 起，依次叠加同相的 $\dot I_{2e}R_k$ 和超前电流 $90^\circ$ 的 $j\dot I_{2e}X_k$，得到 $\dot U_1$。

<figure>

![T 型和 Γ 型等值电路及其近似过程](/images/electric-machinery/ch02/equivalent-circuits.png)

<figcaption>图 2-2　T 型和 Γ 型等值电路及其近似过程。来源 《变压器》课件 PDF p.40。</figcaption>
</figure>

<figure>

![变压器带负载时的电压电流相量图](/images/electric-machinery/ch02/load-phasors.png)

<figcaption>图 2-3　变压器带负载时的电压电流相量图。来源 《变压器》课件 PDF p.42。</figcaption>
</figure>

[《变压器》课件 PDF p.25–42](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view) · [《电机学》第 2 版 §3.2](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 标幺值与试验参数

取三相基准 $S_B$ 和各侧对应线电压 $U_B$，则 $I_B=S_B/(\sqrt3 U_B)$，星形每相等值的 $Z_B=U_B^2/S_B$。两侧 $U_B$ 按对应线电压变比选取时，阻抗折算与基准变换的比例抵消，标幺值不变。单相取 $I_B=S_B/U_B$。若直接求绕组的每相阻抗，先按 Y 或 $\Delta$ 把试验线值换为相值。

| 试验 | 测试条件 | 从每相量求参数 |
| --- | --- | --- |
| 空载 | 一侧开路，常在低压侧施加额定频率、额定电压 | 按课件串联励磁表示，$Z_m\simeq U_0/I_0$，$R_m\simeq P_{0\phi}/I_0^2$，$X_m=\sqrt{Z_m^2-R_m^2}$ |
| 短路 | 一侧短接，另一侧从低电压升至额定电流 | $Z_k=U_k/I_k$，$R_k=P_{k\phi}/I_k^2$，$X_k=\sqrt{Z_k^2-R_k^2}$ |

空载试验的总功率用相数除后得到 $P_{0\phi}$。短路时电压低，励磁支路可近似忽略。绕组电阻随温度改变，换算到题定温度时仅修正短路电阻，再用漏抗重算短路阻抗。若采用并联励磁表示，$G_m=P_{0\phi}/U_0^2$，$B_m=\sqrt{(I_0/U_0)^2-G_m^2}$，其支路导纳为 $G_m-jB_m$。

[《变压器》课件 PDF p.43–61](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view) · [《电机学》第 2 版 §3.3–3.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 电压变化率与效率

取 $\beta=I_2/I_{2N}$，$\varphi_2>0$ 为滞后。将简化相量图的串联压降投影到输出电压方向并忽略二阶横向分量，得到标幺电压变化率

$$
\Delta u=\frac{U_{20}-U_2}{U_{2N}}
\simeq\beta(r_k^*\cos\varphi_2+x_k^*\sin\varphi_2).
$$

超前负载的 $\varphi_2<0$，电抗项变号，电压变化率可能为负。在额定电压附近取输出 $P_2\simeq\beta S_N\cos\varphi_2$，固定损耗近似 $P_0$，铜耗按 $\beta^2 P_k$ 变动。效率

$$
\eta=\frac{P_2}{P_2+P_0+\beta^2P_k}.
$$

固定功率因数时，对损耗与输出之比 $(P_0/\beta+\beta P_k)/(S_N\cos\varphi_2)$ 求极小值，得 $\beta_m=\sqrt{P_0/P_k}$。若 $\beta_m$ 超出允许负载范围，则在允许区间内比较效率。

[《变压器》课件 PDF p.62–69](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view) · [《电机学》第 2 版 §3.5](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 三相联结与并联

按同名端标注每相绕组首末端，以相序 $ABC$ 绘出电压相量。Y 接取 $\dot U_{AB}=\dot U_{AN}-\dot U_{BN}$，$\Delta$ 接从实际端子连线读出对应的绕组电压及正负方向。高压对应线电压置于 12 点，顺时针量到低压对应线电压，除以 $30^\circ$ 得组号，12 与 0 同义。

<figure>

![Yd5 联结组线电压的时钟表示](/images/electric-machinery/ch02/clock.png)

<figcaption>图 2-4　Yd5 联结组线电压的时钟表示。来源 《变压器》课件 PDF p.84。</figcaption>
</figure>

三次谐波在三相中同相。无中线 Y 接阻断三次谐波线电流，可能使磁通与相电势畸变。$\Delta$ 可给三次谐波电流提供内部闭合路径，线电压中的同相三次谐波因相减抵消。组式和三柱心式的零序磁路不同，三次谐波磁通的大小也不同。

并联前核对变比、相序和联结组，要求对应二次同名线端空载电压幅值与相位一致，否则 $\dot I_c=(\dot U_{20a}-\dot U_{20b})/(Z_{ka}+Z_{kb})$。空载电压一致时，负载按实际欧姆阻抗的倒数作复数分配。折算至共同电压侧，短路阻抗标幺值与阻抗角分别相等时，两台机按额定容量同百分比负载。

[《变压器》课件 PDF p.71–107](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view) · [《电机学》第 2 版 §4.2–4.4、§5.1–5.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 自耦与三绕组变压器

自耦变压器的公共绕组使两侧有电气连接。令 $K=U_H/U_L>1$，串联绕组承担 $U_H-U_L$ 和 $I_H$。于是 $S_{\rm em}=(1-1/K)S_N$，传导容量 $S_{\rm cond}=S_N/K$。同样的绕组电磁容量可对应更大的端口容量。还须同时核对绝缘、电压相加极性和短路电流。

三绕组变压器折算到同一侧及统一容量基准。令第三绕组开路，依次测得 $Z_{12},Z_{13},Z_{23}$，联立 $Z_{ij}=Z_i+Z_j$ 得 $Z_1=(Z_{12}+Z_{13}-Z_{23})/2$，其余循环置换。三条星形支路是端口等值参数，可用于各绕组负载不同的稳态计算。

[《电机学》第 2 版 §7.1–7.2（课件未列此两节）](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 本章作业与解析

### 课件并联例题

两台三相变压器变比和联结组相同，额定容量分别为 $1000$、$1600\,\mathrm{kVA}$，短路电压分别为 $5.5\%$、$6.5\%$。按相同阻抗角近似，求第一台刚满载时第二台的负载及两台的总出力。

1. 公共母线电压下，两支路等值压降相同。用各自基准有 $\beta_a u_{ka}=\beta_b u_{kb}$。
2. $u_{ka}<u_{kb}$，第一台先满载。令 $\beta_a=1$，第二台 $\beta_b=5.5/6.5=0.8462$。
3. 第二台承担 $1353.8\,\mathrm{kVA}$，总出力 $2353.8\,\mathrm{kVA}$，约为合计铭牌容量的 $90.5\%$。

[《变压器》课件 PDF p.104–107](https://drive.google.com/file/d/1hBsFlKGgB7N5Jgdhc5qJ-ZiqanYzjgKm/view) · [模拟卷参数折算与自耦题](./exercises-and-exams)
