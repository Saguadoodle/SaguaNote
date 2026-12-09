# 第 1 章 绪论与磁路基础

变压器通过交变磁场在两个电路间传递能量。发电机由原动机驱动，将机械功率转换为电功率。电动机由电源供电，经电磁转矩输出机械功率。三者均可从电路、磁路和能量平衡入手，旋转电机还须区分定子与转子两个参考系。

[《绪论》课件 PDF p.4–7](https://drive.google.com/file/d/1kL__qaLlXkLf5mjugaww0qARgIpC0un7/view) · [《电机学》第 2 版 §1.5–1.6](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 磁通、电磁定律与正方向

穿过面积 $S$ 的磁通为 $\Phi=\int_S\mathbf B\cdot\mathrm d\mathbf S$。截面上磁密均匀且垂直于截面时 $\Phi=BS$。磁场强度 $H$ 的单位为 A/m，磁密 $B$ 的单位为 T。线性介质可取 $B=\mu H$，铁心的 $\mu$ 随工作点而变。

| 定律 | 表达式 | 使用条件与方向 |
| --- | --- | --- |
| 全电流定律 | $\oint_L\mathbf H\cdot\mathrm d\mathbf l=\sum_j N_ji_j$ | 在电机的准静态磁场中按右手定则为穿过回路的安匝计号 |
| 法拉第定律 | $e=-\mathrm d\psi/\mathrm dt$，$\psi=N\Phi$ | 各匝交链同一磁通时可用 $N\Phi$，负号体现楞次定律 |
| 电磁力定律 | $\mathbf F=i\int\mathrm d\boldsymbol\ell\times\mathbf B$ | 均匀场中直导体与 $\mathbf B$ 正交时 $F=B\ell i$ |
| 磁通连续 | $\oint_S\mathbf B\cdot\mathrm d\mathbf S=0$ | 对磁路节点按流入、流出计号，$\sum\Phi=0$ |

对于串联分段磁路，忽略漏磁和气隙边缘效应，铁心和气隙通过同一磁通。将 $B_j=\Phi/S_j$ 代入安匝方程，得

$$
Ni=\sum_j H_j\ell_j
=\Phi\sum_j\frac{\ell_j}{\mu_j S_j},\qquad
\mathcal R_j=\frac{\ell_j}{\mu_j S_j}.
$$

已知 $\Phi$ 时，非线性铁心应先求 $B_j$，再据磁化曲线查 $H_j$。已知 $Ni$ 时，可试取 $\Phi$，调整至各段磁压降之和等于 $Ni$。并联磁路的汇合点按磁通连续列式，各闭合回路按安匝平衡列式。

<figure>

![带单气隙的铁心磁路](/images/electric-machinery/ch01/air-gap.png)

<figcaption>图 1-1　带单气隙的铁心磁路。来源 《绪论》课件 PDF p.15。</figcaption>
</figure>

[《绪论》课件 PDF p.9–18](https://drive.google.com/file/d/1kL__qaLlXkLf5mjugaww0qARgIpC0un7/view) · [《电机学》第 2 版 §1.1–1.4](https://drive.google.com/file/d/1iD3KDTcnPzmTZrYujVTgFtDfwBjmAt3a/view)

## 磁化曲线、电抗与铁耗

铁磁材料接近饱和时，$H$ 增加较多才能获得小幅的 $B$ 增量。在线性单磁路内，由 $Ni=\Phi\mathcal R$ 和 $\psi=N\Phi$ 得 $L=N^2/\mathcal R$。线圈按电动机惯例有 $u=Ri+\mathrm d\psi/\mathrm dt$。在线性、正弦稳态条件下，$\dot U=(R+j\omega L)\dot I$，感抗 $X=\omega L$。

<figure>

![铁磁材料磁化曲线与磁导率随场强的变化](/images/electric-machinery/ch01/magnetization.png)

<figcaption>图 1-2　铁磁材料磁化曲线与磁导率随场强的变化。来源 《绪论》课件 PDF p.11。</figcaption>
</figure>

| 铁耗成分 | 产生原因 | 常见抑制方法 |
| --- | --- | --- |
| 磁滞损耗 | 反复改变磁化方向，每周期单位体积的能量耗散对应磁滞回线面积 | 选用磁滞回线较窄的软磁材料 |
| 涡流损耗 | 时变磁通在铁心内感应电流，产生焦耳热 | 用相互绝缘的薄片沿磁通方向叠装，限制涡流回路 |

对同类叠片铁心，课件用 $p_{\rm Fe}\simeq Gp_{1/50}(f/50)^\beta B_m^2$ 估算总铁耗，$G$ 为铁心质量，$B_m$ 以 T 代入，$p_{1/50}$ 为 1 T、50 Hz 的单位质量损耗。指数取值和损耗常数与材料及制造工艺有关。

[《绪论》课件 PDF p.11、p.20–26](https://drive.google.com/file/d/1kL__qaLlXkLf5mjugaww0qARgIpC0un7/view)

## 本章作业与解析

### 串联铁心与气隙

**改编自课件磁路模型。** 铁心平均磁路长 $0.30\,\mathrm m$，单气隙长 $1.0\,\mathrm{mm}$，截面均为 $4.0\,\mathrm{cm^2}$。取铁心相对磁导率 2000，线圈 200 匝，目标磁密 $0.80\,\mathrm T$。忽略漏磁和边缘效应，求磁通、励磁电流及气隙磁压降占比。

1. $\Phi=0.80\times4.0\times10^{-4}=3.2\times10^{-4}\,\mathrm{Wb}$。
2. 用 $\mu_0=4\pi\times10^{-7}\,\mathrm{H/m}$，得铁心磁压降 $0.80\times0.30/(2000\mu_0)=95.5\,\mathrm{A}$，气隙磁压降 $0.80\times0.001/\mu_0=636.6\,\mathrm{A}$。
3. $i=(95.5+636.6)/200=3.66\,\mathrm A$。气隙承担约 $87\%$ 的总磁压降。

[《绪论》课件 PDF p.14–15](https://drive.google.com/file/d/1kL__qaLlXkLf5mjugaww0qARgIpC0un7/view)
