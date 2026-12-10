# 第 2 章 恒定电场

> 本章处理电源外的恒定传导场。先用电流守恒确定通量，再求势与导电损耗。复习着重非理想介质界面、静电比拟和半球接地。[课件《恒定电场》 · PDF 第 3–26 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=3) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 84–111 页（第 2 章，印刷页 74–101）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=84)

## 2.1 电流密度、欧姆与焦耳定律

电流 $I=\iint_S\mathbf J\cdot\mathrm d\mathbf S$ 是过截面的电荷流率，$\mathbf J$ 单位为 $\mathrm A/\mathrm m^2$。源外的各向同性欧姆介质满足 $\mathbf J=\gamma\mathbf E$，电导率 $\gamma$（亦记 $\sigma$）以 $\mathrm S/\mathrm m$ 为单位。单位体积内单位时间的耗散为 $p=\mathbf J\cdot\mathbf E=\gamma E^2=J^2/\gamma$。均匀直导体长 $\ell$、面积 $A$ 时，用 $U=E\ell,\ I=JA$ 得 $R=\ell/(\gamma A)$，体积分给 $P=UI=I^2R$。电极尺寸改变时应回到局部量计算。[课件《恒定电场》 · PDF 第 4–7 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=4)

电源内化学或机械作用可用局外场 $\mathbf E_{\mathrm i}$ 表示，$\mathbf J=\gamma(\mathbf E+\mathbf E_{\mathrm i})$。沿规定方向对局外场积分得电动势。稳态 $\mathbf E$ 仍可由电位表示，源内也必须把局外作用计入传导方程。[课件《恒定电场》 · PDF 第 7–9 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=7)

<figure>

![直流电源内的局外场与电流参考方向](/images/electromagnetics/impressed-field.png)

<figcaption>直流电源内的局外场与电流参考方向。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=8">课件《恒定电场》 · PDF 第 8 页（图 2.2.3）</a>。</figcaption>
</figure>

## 2.2 连续性、边界与折射

固定体积中的电荷增量等于净流入电流，因而 $\mathrm d\int_V\rho_{\mathrm f}\mathrm dV/\mathrm dt=-\iint_{\partial V}\mathbf J\cdot\mathrm d\mathbf S$。体积任意，得 $\nabla\cdot\mathbf J=-\partial_t\rho_{\mathrm f}$。稳态时右端为零。外电路的稳态势方程为
$\nabla\cdot(\gamma\nabla\varphi)=0$，在常 $\gamma$ 区域化为 $\nabla^2\varphi=0$。电极常给定势或总电流，绝缘边界给 $J_n=0$。[课件《恒定电场》 · PDF 第 8–13 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=8)

用跨界面扁柱检查稳态流量，用狭长环路检查电场环量。设法向 $\mathbf n$ 由介质 1 指向 2，得到 $J_{1n}=J_{2n}$ 和 $\mathbf E_{1t}=\mathbf E_{2t}$。若 $\theta_i$ 相对法线，$\tan\theta_i=\gamma_i E_t/J_n$，故 $\tan\theta_1/\tan\theta_2=\gamma_1/\gamma_2$。在绝缘界面取原始条件 $J_n=0$，直接处理场线沿面情形。[课件《恒定电场》 · PDF 第 10–12 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=10)

<figure>

![导电介质界面的电流折射](/images/electromagnetics/current-refraction.png)

<figcaption>导电介质界面的电流折射。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=10">课件《恒定电场》 · PDF 第 10 页（图 2.3.1）</a>。</figcaption>
</figure>

### 非理想电介质的自由面电荷

稳态法向电流连续并允许电位移跳变。将 $E_{in}=J_n/\gamma_i$ 代入 $D_{2n}-D_{1n}$，得

<div class="hl-key hl-formula">

$$
\sigma_{\mathrm f}=J_n\left(\frac{\varepsilon_2}{\gamma_2}-\frac{\varepsilon_1}{\gamma_1}\right).
$$

</div>

对 $\gamma_i>0$ 且 $J_n\ne0$ 的界面，$\sigma_{\mathrm f}=0$ 等价于 $\varepsilon_1/\gamma_1=\varepsilon_2/\gamma_2$。比例的单位是秒。若 $J_n=0$，两侧均为有限非零电导率时 $E_{in}=0$，同样得到零面电荷；理想绝缘区应从原始场方程另求 $E_n$。[课件《恒定电场》 · PDF 第 10–15 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=10)

<figure>

![两种非理想媒质的界面与电流路径](/images/electromagnetics/leaky-interface.png)

<figcaption>两种非理想媒质的界面与电流路径。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=13">课件《恒定电场》 · PDF 第 13 页（图 2.3.3）</a>。</figcaption>
</figure>

## 2.3 静电比拟

<span class="hl-term">静电比拟</span>是在同一几何、同一电极电压和对应边界条件下，用无自由体电荷的静电边值问题解电源外传导问题。$-\nabla\cdot(\varepsilon\nabla\varphi)=0$ 换成 $-\nabla\cdot(\gamma\nabla\varphi)=0$，静电的 $D_n=0$ 面对应绝缘壁 $J_n=0$，无自由面电荷的静电界面对应等流入流出的传导面。分片介质若要直接复用原场的势分布，通常要求各片 $\gamma_i=k\varepsilon_i$，共享同一常数 $k$，确保界面通量条件同形。[课件《恒定电场》 · PDF 第 14–17 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=14)

| 静电问题 | 稳恒传导问题 |
| --- | --- |
| 电位 $\varphi$、场 $\mathbf E$ | 相同边界电压下的 $\varphi$、$\mathbf E$ |
| $\mathbf D=\varepsilon\mathbf E$ | $\mathbf J=\gamma\mathbf E$ |
| 电极自由电荷 $Q$ | 电极注入电流 $I$ |
| 电容 $C=Q/U$（F） | 电导 $G=I/U$（S） |

均匀同形场中 $G=(\gamma/\varepsilon)C$。$k$ 的单位是 $\mathrm s^{-1}$。<span class="hl-warn">传导问题的真实电位移仍为 $\mathbf D=\varepsilon\mathbf E$</span>，计算界面自由电荷时须使用实际介电常数。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 95–101 页（第 2 章第 3–4 节，印刷页 85–91）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=95)

<figure>

![平行板静电场与传导场的比拟模型](/images/electromagnetics/analogy-model.png)

<figcaption>平行板静电场与传导场的比拟模型。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=16">课件《恒定电场》 · PDF 第 16 页（图 2.4.2）</a>。</figcaption>
</figure>

## 2.4 电导、部分电导与接地

端电压固定，先求 $\varphi$，求 $\mathbf J=-\gamma\nabla\varphi$，再对注入电极通量积分，最后作 $G=I/U$。如同轴绝缘层半径 $a,b$、长 $\ell$，$I=2\pi s\ell J_s$，所以
$U=\int_a^b J_s/\gamma\,\mathrm ds=I\ln(b/a)/(2\pi\gamma\ell)$，单位长度漏电导 $G'=2\pi\gamma/\ln(b/a)$。多电极系统通过逐列固定一个电极的单位电压、其余电极为零来得到端口电导矩阵；其负的非对角元为互有部分电导，行和为对参考电极的部分电导。[课件《恒定电场》 · PDF 第 17–23 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=17)

<figure>

![扇形导电板的电极位置与几何尺寸](/images/electromagnetics/sector-conductor.png)

<figcaption>扇形导电板的电极位置与几何尺寸。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=20">课件《恒定电场》 · PDF 第 20 页</a>。</figcaption>
</figure>

深埋球可近似视为均匀全空间，球面面积 $4\pi r^2$；贴地表的半球半径 $a$，在空气绝缘、土壤均匀且回流电极足够远时用 $2\pi r^2$。若取远方零位，半球土壤中的 $J_r=I/(2\pi r^2)$，$\varphi(r)=I/(2\pi\gamma r)$。对半球表面与无穷远求压降得 $R_g=1/(2\pi\gamma a)$。同一径向上两脚半径 $r$、$r+s$ 的跨步电压为

$$
U_{\mathrm{step}}=\varphi(r)-\varphi(r+s)
=\frac{I}{2\pi\gamma}\frac{s}{r(r+s)},\qquad r\ge a .
$$

一般脚点使用到电极的两个半径分别代入势函数。两同半径接地极相距 $d\gg a$ 时，给两极注入 $+I,-I$，零阶以各自半球场叠加，得 $R_{12}\simeq(\gamma\pi)^{-1}(1/a-1/d)$；$1/d$ 为两个电极互相抬升或降低局部电位的修正。[课件《恒定电场》 · PDF 第 24–26 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=24) · [《工程电磁场课程教学习题课》 · 第二章例 6–7](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

<figure>

![浅埋半球接地极与全空间镜像模型](/images/electromagnetics/hemisphere-ground.png)

<figcaption>浅埋半球接地极与全空间镜像模型。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=26">课件《恒定电场》 · PDF 第 26 页（图 2.5.6）</a>。</figcaption>
</figure>

<figure>

![接地极附近的地表跨步电压](/images/electromagnetics/step-voltage.png)

<figcaption>接地极附近的地表跨步电压。来源 <a href="https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=26">课件《恒定电场》 · PDF 第 26 页（图 2.5.7）</a>。</figcaption>
</figure>

## 本章作业与解析

### 2-A 二层平板的漏电与面电荷

面积 $A$ 的理想平板间有两层介质，厚 $d_1,d_2$，电导率与介电常数分别为 $\gamma_i,\varepsilon_i$。电压 $U$ 使电流从层 1 流入层 2，忽略边缘，求 $I$ 与界面自由面电荷。来源 [《工程电磁场课程教学习题课》 · 第二章例 1](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)。

<details>
<summary>展开推导</summary>

两层串联且电流稳恒，$J$ 相等，故 $U=J(d_1/\gamma_1+d_2/\gamma_2)$，再取 $I=AJ$。法向从 1 到 2 时，界面电荷为 $J(\varepsilon_2/\gamma_2-\varepsilon_1/\gamma_1)$。两个弛豫时间相等时，即使有漏电流，结果仍为零。

</details>

### 2-B 扇形导电片的径向电阻

均匀导电片厚 $h$，占 $a<r<b$、角宽 $\alpha$（弧度），内外圆弧接电极，其余壁绝缘，求电阻。来源 [《工程电磁场课程教学习题课》 · 第二章例 3(b)](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)。

<details>
<summary>展开推导</summary>

径向等势面使 $J_r=I/(\alpha r h)$，$E_r=I/(\gamma\alpha r h)$。沿 $a$ 到 $b$ 积分，$R=U/I=\ln(b/a)/(\gamma\alpha h)$。令 $\alpha=2\pi$ 即恢复全圆环模型；若交换电极至两个径向侧壁，则截面和路径均改变。

</details>
