# 第 4 章 同步电机

转子直流励磁产生相对于转子固定的磁场，定子三相电流产生随时间转动的基波磁动势。稳态下两者同以 $n_1=60f/p$ 相对于定子旋转，才有恒定的空间夹角和平均电磁转矩。本章采用发电机惯例，电枢电流沿端口流出，$\dot U$、$\dot I$ 为每相有效值相量。

## 结构、空载与电枢反应

| 转子类型 | 气隙及结构 | 典型应用 |
| --- | --- | --- |
| 隐极 | 表面近圆柱，气隙近似均匀，励磁绕组放在槽中 | 高速汽轮发电机 |
| 凸极 | 主极凸出，直轴穿过极中心，交轴穿过极间，交轴磁阻较大 | 低速、多极水轮发电机 |

<figure>

![凸极同步机直轴和交轴的磁路](/images/electric-machinery/ch04/pole-paths.png)

<figcaption>图 4-1　凸极同步机直轴和交轴的磁路。来源 《同步电机》课件 PDF p.64。</figcaption>
</figure>

空载时 $I=0$，由励磁产生的每极基波 $\Phi_0$ 在定子绕组中感应 $E_0=4.44fNk_{w1}\Phi_0$。负载时，以励磁磁动势为直轴，$\dot E_0$ 滞后励磁磁通 $90^\circ$。取 $\psi=\arg\dot E_0-\arg\dot I$，$\delta=\arg\dot E_0-\arg\dot U$，$\varphi=\arg\dot U-\arg\dot I$，故 $\psi=\delta+\varphi$。课件记功角为 $\theta$，下文统一写 $\delta$。

电枢基波磁动势随 $\dot I$ 取时空方向，$I_d=I\sin\psi$ 的正值对应直轴去磁，$I_q=I\cos\psi$ 对应交轴。$\psi=0$ 为纯交轴，$\psi=90^\circ$ 为纯去磁，$\psi=-90^\circ$ 为纯增磁。$0<|\psi|<90^\circ$ 时两轴兼有，因此判断时须用内功率因数角 $\psi$。

<figure>

![阻感负载时同步发电机交轴与直轴去磁电枢反应](/images/electric-machinery/ch04/armature-reaction.png)

<figcaption>图 4-2　阻感负载时同步发电机交轴与直轴去磁电枢反应。来源 《同步电机》课件 PDF p.48。</figcaption>
</figure>

[《同步电机》课件 PDF p.2–21、p.29–51](https://drive.google.com/file/d/1RwN6d6cP05nIJnpApcfTuQlTkvnRhL60/view) · [《电机学》第 2 版 §10.1–10.6、§11.1–11.2](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 从电枢反应到同步电抗

磁路线性时，电枢反应感应电势与电流成正比。隐极转子各轴等效，电枢反应电势为 $-jX_a\dot I$。把它和漏抗压降合并，$X_s=X_a+X_\sigma$（课件记 $X_t$），有 $\dot E_0=\dot U+(R_a+jX_s)\dot I$。相量图从 $\dot U$ 的端点加 $R_a\dot I$，再加超前电流 $90^\circ$ 的 $jX_s\dot I$。

<figure>

![隐极同步发电机的相量图和含电枢电阻的每相等值电路](/images/electric-machinery/ch04/round-rotor.png)

<figcaption>图 4-3　隐极同步发电机的相量图和含电枢电阻的每相等值电路。来源 《电机学》第 2 版 PDF p.206（印刷页 189，图 11-14）。</figcaption>
</figure>

凸极气隙不均匀，直轴磁导大于交轴，故 $X_d=X_{ad}+X_\sigma>X_q=X_{aq}+X_\sigma$。对两轴电流分别计反应电势，

$$
\dot E_0=\dot U+R_a\dot I+jX_d\dot I_d+jX_q\dot I_q
=\dot U+(R_a+jX_q)\dot I+j(X_d-X_q)\dot I_d.
$$

取 $R_a\simeq0$，令 $\dot U=U\angle0$。先作 $\dot E_q=\dot U+jX_q\dot I$，与 $\dot E_0$ 同轴，从其坐标求 $\delta=\arg\dot E_q$。再由 $\psi=\delta+\varphi$ 求 $I_d$，得 $E_0=|\dot E_q|+(X_d-X_q)I_d=U\cos\delta+X_d I_d$。在线性模型内 $X_d=X_q$ 时退化为隐极式。

<figure>

![凸极发电机的直交轴电抗压降与相量投影](/images/electric-machinery/ch04/salient-phasors.png)

<figcaption>图 4-4　凸极发电机的直交轴电抗压降与相量投影。来源 《同步电机》课件 PDF p.71。</figcaption>
</figure>

[《同步电机》课件 PDF p.52–71](https://drive.google.com/file/d/1RwN6d6cP05nIJnpApcfTuQlTkvnRhL60/view) · [《电机学》第 2 版 §11.3–11.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 空载、稳态短路与电压变化

空载特性 $E_0=f(I_f)$ 在额定转速下测得，随饱和偏离气隙线。稳态三相短路时 $U=0$，忽略 $R_a$，$I_k$ 几乎全为直轴去磁电流，合成气隙磁通较小，$I_k=f(I_f)$ 近似直线。取同一励磁下气隙线电势和短路电流的比值得不饱和 $X_d$。令 $I_{f0}$ 使空载 $U=U_N$，$I_{fk}$ 使短路 $I_k=I_N$，则短路比 $k_c=I_{f0}/I_{fk}$，可写成额定空载点所对应饱和直轴电抗标幺值的倒数。

<figure>

![空载与短路特性及短路比读图](/images/electric-machinery/ch04/short-circuit-ratio.png)

<figcaption>图 4-5　空载与短路特性及短路比读图。来源 《同步电机》课件 PDF p.79。</figcaption>
</figure>

外特性固定转速、励磁和功率因数，看 $U=f(I)$。端电压额定负载到空载的变化率为 $(E_0-U_N)/U_N$，其中 $E_0$ 取额定工况励磁下的空载值。调节特性固定转速、端电压和功率因数，看 $I_f=f(I)$。

[《同步电机》课件 PDF p.72–85](https://drive.google.com/file/d/1RwN6d6cP05nIJnpApcfTuQlTkvnRhL60/view) · [《电机学》第 2 版 §12.1–12.2、§12.4–12.7](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 并网条件与功角稳定性

准确同步合闸须满足对应相的电压有效值相等、频率相等、相序相同、相位相同。相序在合闸前核对，调原动机转速使频差接近零，调励磁使幅值一致，在同步指示符合幅值、频差和相角整定条件时合闸。实操见[同步发电机并联实验](./labs)。

无穷大电网令 $U,f$ 固定。以下忽略电枢电阻，取励磁电流不变。由凸极机的两轴相量投影，

$$
I_q=\frac{U\sin\delta}{X_q},\qquad
I_d=\frac{E_0-U\cos\delta}{X_d}.
$$

将 $\varphi=\psi-\delta$ 代入 $P_e\simeq 3UI\cos\varphi$，有 $P_e=3U(I_q\cos\delta+I_d\sin\delta)$。再代上式得

$$
P_e=
\frac{3UE_0}{X_d}\sin\delta+
\frac{3U^2}{2}\left(\frac1{X_q}-\frac1{X_d}\right)\sin2\delta.
$$

第一项来自励磁，第二项来自凸极磁阻差。隐极机第二项为零。机械输入平衡点附近，$\delta$ 微增时 $P_e$ 增大，电磁制动力矩增量抵消使转子加速的扰动。小扰动恢复要求 $K_s=\mathrm dP_e/\mathrm d\delta>0$，临界点 $K_s=0$。隐极发电正常支路的临界角为 $90^\circ$，凸极机应由两项的导数求首个峰值。

<figure>

![隐极与凸极同步发电机的功角特性](/images/electric-machinery/ch04/power-angle.png)

<figcaption>图 4-6　隐极与凸极同步发电机的功角特性。来源 《电机学》第 2 版 PDF p.235（印刷页 218，图 13-8）。</figcaption>
</figure>

[《电机学》第 2 版 §13.1–13.3（课件范围之后）](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 恒定有功下的无功调节与 V 形曲线

以隐极机说明，$\dot I=(E_0e^{j\delta}-U)/(jX_s)$，代入 $P+jQ=3\dot U\dot I^*$，得到 $P=3UE_0\sin\delta/X_s$，$Q=3U(E_0\cos\delta-U)/X_s$。并网后提高原动机输入，主要改变 $\delta$ 和有功。保持 $P$ 不变而提高励磁时，稳定支路上 $E_0\sin\delta$ 近似固定，$E_0\cos\delta$ 增大，所以 $Q$ 增大。

$|I|=\sqrt{P^2+Q^2}/(3U)$，故定 $P$ 时 $Q=0$ 的电流最小。欠励吸收无功且输出电流超前，过励发出无功且输出电流滞后。不同有功负载得到不同 V 形曲线，欠励侧受静态稳定边界限制。

<figure>

![同步发电机不同有功负载下的 V 形曲线](/images/electric-machinery/ch04/v-curves.png)

<figcaption>图 4-7　同步发电机不同有功负载下的 V 形曲线。来源 《电机学》第 2 版 PDF p.240（印刷页 223，图 13-14）。</figcaption>
</figure>

[《电机学》第 2 版 §13.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 本章作业与解析

### 教材习题 13-4 · V 形曲线最低点

求最低点随有功负载增大的移动方向。用隐极机、无穷大电网、忽略 $R_a$ 的模型。最低点有 $Q=0$，故 $E_0\cos\delta=U$，且 $E_0\sin\delta=PX_s/(3U)$。两式平方相加得 $E_0=\sqrt{U^2+[PX_s/(3U)]^2}$。因此 $P$ 增大时 $I_{\min}=P/(3U)$ 增大，所需 $I_f$ 也随空载电势增大，最低点向右上方移动。

[《电机学》第 2 版 PDF p.241，习题 13-4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)
