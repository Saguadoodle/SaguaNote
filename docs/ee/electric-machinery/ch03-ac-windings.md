# 第 3 章 交流绕组的电动势与磁动势

电动势从磁场扫描导体求出，磁动势从绕组电流及其空间位置求出。两者共用极对数、槽距角和绕组因数。本章建立的旋转磁动势用于[同步电机电枢反应](./ch04-synchronous-machines)与[异步电机转差分析](./ch05-asynchronous-machines)。

## 槽、极与相带

设定子槽数 $Z$、极对数 $p$、相数 $m$。一圈机械角对应 $p$ 圈电角，因而槽距电角 $\alpha=360^\circ p/Z$，极距（槽数）$\tau=Z/(2p)$，每极每相槽数 $q=Z/(2pm)$。三相整数槽 $60^\circ$ 相带每带有 $q$ 个槽。线圈两有效边的槽距为 $y_1$，整距时 $y_1=\tau$，短距时 $y_1<\tau$。

绘槽电动势星形图时，定第 1 槽相量为参考，相邻槽相差 $\alpha$。将相量按 $60^\circ$ 相带分组，把相反相带的线圈组反接，使同相电动势相加。展开图按实际槽号排布，单层每槽一边，双层每槽上、下层各一边，不能只按星形图的重合角度决定槽位。

<figure>

![24 槽四极绕组的槽电动势星形图](/images/electric-machinery/ch03/slot-star.png)

<figcaption>图 3-1　24 槽四极绕组的槽电动势星形图。来源 《交流绕组的电动势与磁动势》课件 PDF p.24。</figcaption>
</figure>

<figure>

![三相单层分布绕组展开图及端子](/images/electric-machinery/ch03/winding-layout.png)

<figcaption>图 3-2　三相单层分布绕组展开图及端子。来源 《交流绕组的电动势与磁动势》课件 PDF p.36。</figcaption>
</figure>

[《交流绕组的电动势与磁动势》课件 PDF p.9–39](https://drive.google.com/file/d/1zb5zq2Ex6VNPfkPnOIkgdbeADDfgAiZS/view) · [《电机学》第 2 版 §8.2–8.3](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 从导体到相绕组的电动势

设气隙基波 $B_1(x)=B_{1m}\sin(\pi x/\tau_\ell)$，$\tau_\ell$ 为长度口径的极距、$\ell$ 为导体有效长。积分得每极磁通 $\Phi_1=2B_{1m}\tau_\ell\ell/\pi$。磁场速度 $v=2\tau_\ell f_1$，由 $e=B\ell v$ 得单根导体 $E_{c1}=\pi f_1\Phi_1/\sqrt2\simeq2.22f_1\Phi_1$。

线圈两边相隔电角 $\gamma=\pi y_1/\tau$，串联时取两根导体感应电动势之差。两等长相量差的模为 $2E_{c1}\sin(\gamma/2)$。第 $\nu$ 次空间谐波的角度乘以 $\nu$，故 $k_{p\nu}=\sin(\nu\gamma/2)$。若用短距角 $\epsilon=\pi-\gamma$ 表示，奇次谐波可写作 $k_{p\nu}=(-1)^{(\nu-1)/2}\cos(\nu\epsilon/2)$。负号表示相位，算有效值幅值时取绝对值。

分布的 $q$ 个线圈相量间隔 $\nu\alpha$，等比级数给出

$$
\sum_{h=0}^{q-1}e^{jh\nu\alpha}
=e^{j(q-1)\nu\alpha/2}
\frac{\sin(q\nu\alpha/2)}{\sin(\nu\alpha/2)},\qquad
k_{d\nu}=\frac{\sin(q\nu\alpha/2)}{q\sin(\nu\alpha/2)}.
$$

分母为零时由原相量和取极限。令 $N$ 为每相每条并联支路的串联匝数，$k_{w\nu}=k_{p\nu}k_{d\nu}$，则相绕组 $E_1=4.44f_1Nk_{w1}\Phi_1$。对同速旋转的空间磁场谐波，$E_\nu=4.44\nu f_1N|k_{w\nu}|\Phi_\nu$，$\Phi_\nu$ 为该谐波自身每极磁通幅值。Y 接对称基波线电势为 $\sqrt3E_1$，同相的三次谐波在线电压中抵消。短距 $y_1=5\tau/6$ 能同时压低五、七次谐波，并保留约 $0.966$ 的基波短距因数。

<figure>

![集中与分布线圈组及其电动势相量叠加](/images/electric-machinery/ch03/distribution.png)

<figcaption>图 3-3　集中与分布线圈组及其电动势相量叠加。来源 《交流绕组的电动势与磁动势》课件 PDF p.46。</figcaption>
</figure>

[《交流绕组的电动势与磁动势》课件 PDF p.40–56](https://drive.google.com/file/d/1zb5zq2Ex6VNPfkPnOIkgdbeADDfgAiZS/view) · [《电机学》第 2 版 §8.4–8.5](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 单相脉振与三相旋转磁动势

忽略铁心磁压降，气隙均匀，槽电流集中于槽中心。一个整距 $N_c$ 匝线圈产生跨极翻转的矩形磁动势 $\pm N_ci/2$，系数来自同一磁回路跨两个相等气隙。矩形波基波是幅值的 $4/\pi$ 倍，分布和短距再引入相应绕组因数。对 $p$ 对极、相电流有效值 $I$ 的单相绕组，基波为

$$
F_A(\alpha_s,t)=F_{\phi1}\cos\alpha_s\cos\omega t,\qquad
F_{\phi1}=\frac{4}{\pi}\frac{\sqrt2 NI k_{w1}}{2p}
\simeq 0.90\frac{NI k_{w1}}p.
$$

$\alpha_s$ 是从 A 相轴量起的空间电角。积化和差将单相脉振分成 $\tfrac12F_{\phi1}\cos(\omega t-\alpha_s)$ 与 $\tfrac12F_{\phi1}\cos(\omega t+\alpha_s)$，两者幅值相等、转向相反。空间轴和电流相位分别移 $0,120^\circ,240^\circ$ 时，正向分量同相叠加，反向三相分量相差 $240^\circ$ 后抵消，得到

$$
F(\alpha_s,t)=\frac32F_{\phi1}\cos(\omega t-\alpha_s),\qquad
n_1=\frac{60 f_1}{p}.
$$

圆形旋转磁动势的峰值线跟随当前正向电流峰值所在相轴，交换任意两相供电，转向反转。三相电流不对称时，正、负序基波合成的正反转分量通常不等。选取时间与空间原点使两者在初始时同轴，则合成矢量分量为 $(F_++F_-)\cos\omega t$、$(F_+-F_-)\sin\omega t$，故轨迹为椭圆。$F_-=0$ 为圆，$F_+=F_-$ 退化为直线脉振。对称三相基频电流产生的空间五次波反转、七次波正转，速率分别为 $n_1/5$、$n_1/7$。

<figure>

![正序与反序三相电流对应的基波合成磁动势](/images/electric-machinery/ch03/rotating-wave.png)

<figcaption>图 3-4　正序与反序三相电流对应的基波合成磁动势。来源 《交流绕组的电动势与磁动势》课件 PDF p.96。</figcaption>
</figure>

[《交流绕组的电动势与磁动势》课件 PDF p.57–102](https://drive.google.com/file/d/1zb5zq2Ex6VNPfkPnOIkgdbeADDfgAiZS/view) · [《电机学》第 2 版 §9.1–9.4（含椭圆）](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 本章作业与解析

### 课件例 1 · 24 槽四极单层绕组

给定 $Z=24$、$2p=4$、三相单层分布绕组，画槽电势星形图和绕组展开图。用整距连接，兼求基波分布因数。

1. $\alpha=30^\circ,\ \tau=6,\ q=2$。令 1 号槽为 $0^\circ$，沿课件星形图方向依次标 $30^\circ$。13 至 24 号槽的相量与 1 至 12 号重合。
2. 按课件相带取 A 相正带槽 1、2 与 13、14，对应负带槽 7、8 与 19、20。选 1–7、2–8、13–19、14–20 四个整距跨槽，连接时使各线圈电势相加。沿槽号依次每两槽划一相带，顺序为 A、Z、B、X、C、Y，再重复一次，便可绘出另外两相。
3. 两同相线圈的基波相量差 $30^\circ$，故 $k_{d1}=\sin30^\circ/(2\sin15^\circ)\simeq0.966$，整距 $k_{p1}=1$。

[《交流绕组的电动势与磁动势》课件 PDF p.23–36、p.46–47](https://drive.google.com/file/d/1zb5zq2Ex6VNPfkPnOIkgdbeADDfgAiZS/view)
