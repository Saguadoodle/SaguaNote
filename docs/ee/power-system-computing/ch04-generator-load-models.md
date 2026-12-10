# 第 4 章 发电机组和负荷的数学模型

> 本章给出元件模型及其网络接口。复习课 16:39–18:30 指向转子运动方程和多机功角特性。 [教材第 1–4 节，印刷页 123–136 / PDF 页 131–144](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 1. 转子运动、机端方程与初始化

设转子电角度相对同步参考为 $\delta$，电角速度标幺偏差为 $\Delta\omega=(\omega-\omega_s)/\omega_s$。<span class="hl-term">惯性常数</span> $H$ 为额定同步转速下转子动能除以容量基准，单位为秒。电磁和机械功率按同一基准标幺化。接近同步转速时，轴上转矩标幺值近似等于功率标幺值，转子加速度由净加速功率决定：

$$
\dot\delta=\omega_s\Delta\omega,\qquad
2H\,\Delta\dot\omega=P_m-P_e-D\Delta\omega.
$$

教材式 4-2 用绝对电角速度 $\omega$ 和惯性时间常数 $T_J$ 写相同关系，$T_J=2H$。式 4-3 将转速改为标幺值。正文附加的 $D\Delta\omega$ 表示等值线性阻尼。<span class="hl-warn">角度用 rad</span>，若速度状态已经用 rad/s 表达，则 $\dot\delta=\omega-\omega_s$。 [教材第 1 节，印刷页 123–125 / PDF 页 131–133](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

详细模型将三相量通过派克变换写为随转子旋转的 $d,q,0$ 分量。平衡运行时零序分量为零，定子电压的代数关系把 $d,q$ 轴电流与各暂态电动势耦合。以单轴模型为例：

$$
T_{d0}'\dot E_q'=E_{fd}-E_q'-(X_d-X_d')I_d ,
$$

其中 $T_{d0}'$ 为开路暂态时间常数，$E_{fd}$ 来自励磁系统，$I_d$ 按该方程的发电机电流正方向。在经典二阶模型中，采用恒定幅值的内电动势 $E'$，忽略定子电阻和凸极电抗差，保留功角和速度两类状态。潮流给出机端复电压 $U$ 及发电机实际送出的复功率 $S_G$，由 $I_G=(S_G/U)^*$ 得到

$$
E'=U+jX_d'I_G,\qquad
\delta_0=\arg E',\qquad
P_{m0}=P_{e0},\quad \Delta\omega_0=0 .
$$

> 当同一母线带本地负荷时，从潮流的节点净注入恢复机组出力，再用该出力计算机组电流。详细模型应将潮流电流旋转到机组坐标系，使初始各状态导数均为零。

### 稳态初始化算例

机端 $U=1\angle0$，$S_G=0.8+j0.3$，$X_d'=0.25$，均为标幺值。$I_G=0.8-j0.3$，故 $jX_d'I_G=0.075+j0.20$，$E'=1.075+j0.20$，幅值约 $1.09345$，相角约 $10.54^\circ$。电抗不吸收有功，初始 $P_m=P_e=0.8$。

## 2. 网络消元与多机功角特性

<figure>

![发电机内电动势节点与原网络接口](/images/power-system-computing/ch04/machine-network.png)

<figcaption>图 4-1　发电机内电动势节点与原网络接口。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 1 节，印刷页 126 / PDF 页 134</a>。</figcaption>
</figure>

将发电机内电动势引为额外节点，恒阻抗负荷进入原网络对角元。用 $G$ 表示保留的机内节点组，用 $N$ 表示待消去的网络节点组，分块写成

$$
\begin{bmatrix}I_G\\0\end{bmatrix}
=\begin{bmatrix}Y_{GG}&Y_{GN}\\Y_{NG}&Y_{NN}\end{bmatrix}
\begin{bmatrix}E\\U_N\end{bmatrix}.
$$

当 $Y_{NN}$ 可逆时，由第二行求出 $U_N=-Y_{NN}^{-1}Y_{NG}E$，再代入第一行：

$$
I_G=Y_{\mathrm{red}}E,\qquad
Y_{\mathrm{red}}=Y_{GG}-Y_{GN}Y_{NN}^{-1}Y_{NG}.
$$

计算实现可求解线性方程组完成消元。设 $Y_{\mathrm{red},ij}=G_{ij}+jB_{ij}$，$E_i=\mathcal E_i e^{j\delta_i}$。对 $E_i I_{Gi}^*$ 取实部得到与教材式 4-23 等价的直角参数形式：

$$
\begin{aligned}
P_{ei}&=\mathcal E_i^2G_{ii}+\sum_{j\ne i}\mathcal E_i\mathcal E_j
          \bigl(G_{ij}\cos(\delta_i-\delta_j)\\
       &\hspace{8em}+B_{ij}\sin(\delta_i-\delta_j)\bigr).
\end{aligned}
$$

<div class="hl-key">

教材印刷页 127 的两条结论可由上式直接得到。第一，<mark>各机组的电磁功率经网络相互耦合</mark>，一个机组的状态变化可改变其他机组的功率。第二，电动势幅值给定时，单台机组的功角特性通常是多个相对转角的函数。所有功角同时增加相同角度时，各相对转角保持原值。

</div>

[教材第 1 节，式 4-19 至 4-26，印刷页 126–127 / PDF 页 134–135](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

## 3. 励磁、调速与负荷

励磁调节器检测机端电压，以参考值与测量值之差为主要输入，动态输出 $E_{fd}$。电力系统稳定器根据速度、功率或频率等信号产生附加调节量，用于改善低频振荡阻尼。框图中的带限幅一阶环节在非饱和范围内可由 $T\dot z=-z+Ku$ 表达。越限时将限幅或抗饱和规则纳入仿真。

<figure>

![励磁调节与系统稳定器的反馈结构](/images/power-system-computing/ch04/excitation-loop.png)

<figcaption>图 4-4　励磁调节与系统稳定器的反馈结构。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 128 / PDF 页 136</a>。</figcaption>
</figure>

<figure>

![晶闸管励磁调节系统传递函数框图](/images/power-system-computing/ch04/thyristor-excitation.png)

<figcaption>图 4-6　晶闸管励磁调节系统传递函数框图。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 2 节，印刷页 129 / PDF 页 137</a>。</figcaption>
</figure>

调速器根据速度偏差改变阀门或导叶开度，原动机进一步给出机械功率 $P_m$。一次调频静态特性在参考值固定时可写成 $\Delta P_m=-\Delta\omega/R$，$R$ 是调差率。水轮机受水流惯性影响，导叶变化后功率的初始变化方向可与稳态变化方向相反。 [教材第 2–3 节，印刷页 127–133 / PDF 页 135–141](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![水轮机及其调速系统](/images/power-system-computing/ch04/hydro-governor.png)

<figcaption>图 4-10　水轮机及其调速系统。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 3 节，印刷页 132 / PDF 页 140</a>。</figcaption>
</figure>

令 $v=|U|/|U_0|$，<span class="hl-term">ZIP 静态负荷</span>将有功和无功分别表达为恒阻抗、恒电流和恒功率三部分：

$$
\begin{aligned}
P_L&=P_{L0}(a_Z v^2+a_Iv+a_P),\\
Q_L&=Q_{L0}(b_Z v^2+b_Iv+b_P).
\end{aligned}
$$

两组系数分别相加等于 1。恒阻抗模型 $Y_L=S_{L0}^*/|U_0|^2$ 可直接并入 $Y$；恒电流模型在功率因数固定时功率随幅值成正比；恒功率模型通过 $I_L=S_L^*/U^*$ 随电压改变电流幅值。感应电动机可用动态转差 $s$ 表达机械过程，$r_2/s$ 随转差变化。若定义 $s=1-\omega_r/\omega_s$，则电磁转矩低于负载转矩时转差增加。 [教材第 4 节，印刷页 133–136 / PDF 页 141–144](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)

<figure>

![感应电动机含转差的等值电路](/images/power-system-computing/ch04/induction-motor.png)

<figcaption>图 4-11　感应电动机含转差的等值电路。来源 <a href="https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view">教材第 4 节，印刷页 133 / PDF 页 141</a>。</figcaption>
</figure>

### 电压跌落算例

设负荷初值 $S_{L0}=0.8+j0.3$、$|U_0|=1$，跌落到 $|U|=0.9$。恒阻抗 $Y_L=0.8-j0.3$，此时 $S_L=|U|^2Y_L^*=0.648+j0.243$。恒电流给出 $0.72+j0.27$，恒功率保持 $0.8+j0.3$，后者的电流幅值上升至初值的 $1/0.9$ 倍。

## 本章作业与解析

::: info 框图与状态方程

区分输入、状态与输出。一阶滞后环节输出通常是状态，理想静态增益和纯代数求和可代回其他方程。总模型应能从当前状态与网络变量同时算出 $P_m$、$P_e$ 和 $E_{fd}$。

:::

- **教材例题式推导复习。** 复算式 4-19 至 4-23，先消去原网络节点，再取复功率实部。两个内电动势间若仅有无损串联电抗 $X$，则 $P_{e1}=\mathcal E_1\mathcal E_2\sin(\delta_1-\delta_2)/X$，$P_{e2}=-P_{e1}$。 [教材第 1 节，印刷页 125–127 / PDF 页 133–135](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
- **习题 4-3。** 从图 4-5 的晶闸管励磁系统选取各一阶环节输出作状态，用上游信号写成 $T\dot z+z=Ku$，超前–滞后环节先作传递函数分解。饱和与限幅按框图位置施加，反馈电压从误差信号中扣除。初始化令各导数为零，求参考值及反馈状态。 [教材第 2 节及章末习题，印刷页 129、137 / PDF 页 137、145](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view)
