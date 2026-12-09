# 电力系统分析 · 期末核心公式与潮流速查

本页按第 1–6 章整理。除第 4 章明确采用节点净注入外，线路受端负荷和无功损耗以吸收为正。有名值公式采用三相功率、线电压和每相阻抗。有名值计算统一用 MW、Mvar、MVA、kV、Ω 或统一用 SI 基本单位。

## 1. 基本概念

| 题型 | 判据与公式 |
| --- | --- |
| 设备额定电压 | 升压变一次侧接发电机额定电压，降压变一次侧接电网额定电压，二次侧按题设通常取网级的 $1.10$ 或 $1.05$ 倍 |
| 平均额定电压 | 常用 10、35、110、220 kV 级分别取 10.5、37、115、230 kV |
| 中性点不接地 | 对称且金属性单相接地时，健全相对地电压升为线电压，接地点电流为正常每相电容电流的 3 倍 |
| 电能质量与负荷 | $\varepsilon_U=(U-U_N)/U_N$，日负荷率 $W/(24P_{\max})$ |

[第 1 章接线、负荷和中性点解析](./ch01-basic-concepts)

## 2. 元件模型、标幺值与有名值

$$
I_B=\frac{S_B}{\sqrt3 U_B},\quad Z_B=\frac{U_B^2}{S_B},\quad
Z_*=\frac{Z}{Z_B},\qquad
Z_{*,2}=Z_{*,1}\frac{S_{B2}}{S_{B1}}\left(\frac{U_{B1}}{U_{B2}}\right)^2.
$$

| 题型 | 操作或复核 |
| --- | --- |
| 线路 | 短线仅计 $Z$；标称 $\Pi$ 型每端 $Y/2$；长线 $Z'=Z_c\sinh(\gamma\ell)$，$Y'=2[\cosh(\gamma\ell)-1]/Z'$ |
| 双绕组变压器 | $R_T=P_k U_N^2/S_N^2$，$X_T\simeq u_k U_N^2/S_N$，$G_T=P_0/U_N^2$，$B_T\simeq i_0 S_N/U_N^2$ |
| 三绕组变压器 | 所有试验量先统一基准，例如 $Z_1=(Z_{12}+Z_{31}-Z_{23})/2$ |
| 多电压级 | 有名值阻抗按电压比平方归算。精确标幺法保留 $k_*=k/(U_{B1}/U_{B2})$。简化近似法按平均额定电压，近似取 $k_*=1$ |

[第 2 章等值电路和归算例题](./ch02-equivalent-circuits)

## 3. 简单网络潮流

$$
\Delta U=\frac{PR+QX}{U_2},\quad
\delta U=\frac{PX-QR}{U_2},\quad
\Delta S_Z=\frac{|S_2|^2}{U_2^2}Z,\quad
\Delta S_Y=U^2Y^* .
$$

$S_2$ 必须是进入串联支路计算的受端功率，包括受端并联支路。$U_1=\sqrt{(U_2+\Delta U)^2+\delta U^2}$，$U_1-U_2$ 是电压损耗，$(U-U_N)/U_N$ 是电压偏移率。

| 题型 | 解题顺序 |
| --- | --- |
| 辐射网、已知首端电压 | 用当前电压由末端回代支路负荷及损耗，从首端前推电压，再迭代 |
| 两端供电 | A 端基本分配系数为 $Z_{iB}^*/Z_\Sigma^*$，循环项为 $U_N(\dot U_A-\dot U_B)^*/Z_\Sigma^*$ |
| 环网 | 同一电源拆为两端，找功率分点后按开式网复算。不同变比可能引入环路电势 |
| 电能损耗 | $\Delta W=\int 3I^2R\,\mathrm dt=\Delta P_{\max}\tau$，$\tau$ 以电流平方归一化 |

[第 3 章电压相量、两端供电与网损推导](./ch03-simple-power-flow)

## 4. 复杂网络潮流

| 节点 | 指定量 | 求解量 |
| --- | --- | --- |
| PQ | $P,Q$ | $U,\theta$ |
| PV | $P,U$ | $Q,\theta$，达到 $Q$ 限值后按 PQ 更新 |
| 平衡 | $U,\theta$ | $P,Q$，同时承担功率平衡 |

- 普通支路 $y=1/Z$ 的贡献为对角 $y$、互项 $-y$。实数变比 $t$ 置于 $i$ 端时，贡献为 $Y_{ii}\mathrel{+}=y/t^2$、$Y_{jj}\mathrel{+}=y$、$Y_{ij},Y_{ji}\mathrel{+}=-y/t$。
- 功率计算用 $S_i=\dot U_i(\sum_jY_{ij}\dot U_j)^*$。牛顿法用当前点雅可比解 $J\Delta x=w_{\rm spec}-g(x)$ 并更新电压。
- $B',B''$ 分别为 $\operatorname{Im}Y$ 去平衡节点、只保留 PQ 节点所得的子阵。课件符号下迭代式为 $D_P^{-1}\Delta P=-B'D_P\Delta\theta$、$D_Q^{-1}\Delta Q=-B''\Delta U$。$D_P,D_Q$ 为对应幅值的对角阵。

[第 4 章矩阵、雅可比和 P-Q 分解法](./ch04-complex-power-flow)

## 5. 频率和经济调度

$$
K_G=\frac{P_{GN}}{\sigma_* f_N},\qquad K_L=\frac{K_{L*}P_{LN}}{f_N},\qquad
K_S=\sum K_G+K_L,\qquad
\Delta f=\frac{\Delta P_{\rm set}-\Delta P_D}{K_S}.
$$

| 场景 | 判据 |
| --- | --- |
| 一次调频 | $\Delta P_{\rm set}=0$，有余量机组 $\Delta P_G=-K_G\Delta f$ |
| 二次调频 | $\Delta P_{\rm set}$ 补足负荷扰动时恢复额定频率，受可调容量约束 |
| 联络线 | 以 A 出口为正，$\Delta P_{AB}=\Delta P_{{\rm set},A}-\Delta P_{D,A}-K_A\Delta f$ |
| 经济调度 | 无网损的未触限机组 $F_i'=\lambda$，计网损时用 $F_i'/(1-\partial P_{\rm loss}/\partial P_i)=\lambda$ |

[第 5 章调频例题与联络线功率](./ch05-frequency-control)

## 6. 无功及电压调整

| 题型 | 计算与复核 |
| --- | --- |
| 无功平衡 | 线路 $Q_{\rm line}=3I^2X-B(U_1^2+U_2^2)/2$。检查局部无功支援、设备容量和电压范围 |
| 中枢点 | 各负荷端允许电压加上本路径压降，取区间交集。逆调压峰高谷低，顺调压峰低谷高，恒调压采用同一设定 |
| 降压变分接头 | $U_{H,\rm tap}\simeq(U_H-\Delta U_T)U_{LN}/U_{L,\rm target}$。由两工况选离散档，再回算两端工况 |
| 并联与串联补偿 | 并联 $Q_C\simeq U\Delta U_{\rm gain}/X$，串联 $X_C\simeq U\Delta U_{\rm gain}/Q$。两式使用同一电压侧且为小偏差估算 |

[第 6 章电压特性与选档例题](./ch06-voltage-control) · [ETAP 潮流实验](./etap-labs)
