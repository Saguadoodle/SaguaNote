# 第 9 章 DAC 与 ADC

> 依据 [模数与数模转换器课件 PDF p.1–43](https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view)、[康华光《电子技术基础（数字部分）》第 7 版 §10.1–10.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)。课件自身按 9.1 D/A、9.2 A/D 编排，课件 p.43 标记的 P461 9.1.2 与第 7 版题号存在差异，见章末作业说明。以下页码均为 PDF 页序，教材印刷页另行注明。

## D/A 转换器（DAC）

传感器输出为连续电压时，ADC 将其变成数字量供控制器计算；DAC 再将计算结果变成与代码对应的模拟电压或电流，驱动模拟控制对象。

<figure>

![DAC 模拟开关、译码网络与求和电路](/images/digital-electronics/ch09/dac-block.png)

<figcaption>图 9-1　DAC 模拟开关、译码网络与求和电路。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=8">DAC 与 ADC 课件 PDF p.8</a>。</figcaption>
</figure>

<span class="hl-term">DAC</span> 将输入码按各位权重转换成模拟电流并求和。四个基本组成部分为电子模拟开关、电阻解码网络、参考电源、求和放大器；数码寄存器用于保存待转换代码，接口可以串行或并行。

设输入无符号二进制码为 $D_{n-1}\ldots D_0$，其整数值为

$$
N=\sum_{i=0}^{n-1}D_i2^i,\qquad D_i\in\{0,1\}.
$$

理想 DAC 输出与 $N$ 成比例，比例系数及输出极性由网络、电源、运放接法决定。

### 权电阻网络

<figure>

![权电阻 DAC 电路](/images/digital-electronics/ch09/weighted-resistor.png)

<figcaption>图 9-2　权电阻 DAC 电路。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=9">DAC 与 ADC 课件 PDF p.9</a>。</figcaption>
</figure>

运算放大器同相端接地并有负反馈，反相端近似虚地。以课件四位网络为例，权电阻从最低位至最高位依次取 $R,R/2,R/4,R/8$。开关接入参考电源时产生电流

$$
i_i=\frac{D_i V_{REF}}{R/2^i}=\frac{V_{REF}}{R}D_i2^i.
$$

忽略开关电阻及运放误差，电流经反馈电阻 $R_f$ 求和：

$$
v_o=-R_f\sum_{i=0}^{3}i_i
=-\frac{R_f}{R}V_{REF}N.
$$

权电阻的最大与最小值相差 $2^{n-1}$ 倍，位数较高时对阻值匹配与开关电阻提出较高要求。

### 倒 T 形 R-2R 电阻网络

<figure>

![四位倒 T 形 R-2R 电阻网络](/images/digital-electronics/ch09/r2r.png)

<figcaption>图 9-3　四位倒 T 形 R-2R 电阻网络。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=14">DAC 与 ADC 课件 PDF p.14</a>。</figcaption>
</figure>

每个开关在 $D_i=1$ 时接求和运放虚地，$D_i=0$ 时接实际地。两者电位理想相同，所以切换码值不会改变梯形网络内的电流分配。网络只需 $R$ 与 $2R$ 两种阻值。

<figure>

![R-2R 网络逐级电流分配](/images/digital-electronics/ch09/r2r-current.png)

<figcaption>图 9-4　R-2R 网络逐级电流分配。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=13">DAC 与 ADC 课件 PDF p.13</a>。</figcaption>
</figure>

从最左端开始，两个 $2R$ 并联等效为 $R$，再与横向电阻 $R$ 串联等效 $2R$，与下一支路的 $2R$ 并联又等效为 $R$。递推至最右端，基准源看到的等效电阻为 $R$，总电流 $I=V_{REF}/R$。每到一级遇到两条等值路径，电流各分一半，故

$$
I_3=I/2,\quad I_2=I/4,\quad I_1=I/8,\quad I_0=I/16.
$$

推广到 $n$ 位，第 $i$ 位支路电流为 $V_{REF}2^i/(R2^n)$，仅被置 1 的支路流入求和端。

<div class="hl-key hl-formula">

$$
v_o=-R_f\sum_{i=0}^{n-1}D_i I_i
=-\frac{R_f}{R}\frac{V_{REF}}{2^n}
\sum_{i=0}^{n-1}D_i2^i.
$$

</div>

例：四位 DAC，$R_f=R$、$V_{REF}=8\text{ V}$，输入 1011。$N=8+2+1=11$，$v_o=-5.5\text{ V}$。若要求正输出，可采用负参考电压，或者另加反相级。

### 权电流与集成 DAC

权电流型以恒流源产生各位权电流，开关决定电流进入求和端或地，对开关导通压降的敏感性较低。常见 DAC 还可按译码网络区分 T 形、倒 T 形、权电流、权电阻，按模拟开关器件区分 CMOS 与双极型。

集成乘法 DAC 可实现数字可编程增益。课件 p.21 将 DAC 网络置于运放反馈支路，令 $v_i/R=I_{OUT1}$、$v_o=V_{REF}$，按图符号约定得 $A_v=-2^{10}/N$，限 $N\ne0$ 且运放在线性区。输入码改变反馈系数便改变增益。

<figure>

![AD7520 与十进制计数器产生阶梯波](/images/digital-electronics/ch09/dac-stair.png)

<figcaption>图 9-5　AD7520 与十进制计数器产生阶梯波。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=22">DAC 与 ADC 课件 PDF p.22</a>。</figcaption>
</figure>

课件 p.22 的 AD7520 接十进制计数器，计数 0000 至 1001，参考电压为负，输出呈逐级增加的正阶梯；计数器回零后重新上升。该图标出了约 19.5 mV 的阶差，按实际引脚权重确定输入位所对应的有效分辨率。

[课件 p.6–22](https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=6)。

### DAC 主要技术指标

| 指标 | 物理意义 |
| --- | --- |
| 分辨率 | $n$ 位理想 DAC 有 $2^n$ 个代码电平，相邻阶差为 1 LSB |
| 转换精度 | 实际输出与理论输出的最大偏差，含增益、失调、非线性误差 |
| 建立时间 | 代码突变至输出进入规定误差带且保持所需时间 |

倒 T 形 DAC 的阶差大小为 $\lvert R_f V_{REF}/R\rvert/2^n$。若分辨率用阶差与最大码输出幅值之比表示，则为 $1/(2^n-1)$（课件 p.19 口径）。电阻比值、参考电压稳定性、开关压降和导通电阻均影响精度，建立时间还决定更新速率。

## A/D 转换器（ADC）

### 四个转换步骤

1. **采样**：以间隔 $T_s=1/f_s$ 取得输入瞬时值，把时间连续信号变为时间离散信号。
2. **保持**：在量化、编码期间保持采样电压相对稳定。
3. **量化**：连续幅值归入有限等级，使幅值离散化。
4. **编码**：用二进制或其他数字码表示量化等级。

<figure>

![采样保持电路与波形](/images/digital-electronics/ch09/sample-hold.png)

<figcaption>图 9-6　采样保持电路与波形。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=29">DAC 与 ADC 课件 PDF p.29</a>。</figcaption>
</figure>

采样开关接通时保持电容 $C_H$ 跟踪输入，开关断开后缓冲器从电容取得近似恒定电压。课件的奈奎斯特条件写为 $f_s\ge 2f_{\max}$；理想带限信号的工程采样通常选 $f_s>2f_{\max}$ 并<span class="hl-warn">留出抗混叠滤波器过渡带</span>。

### 量化与误差

<span class="hl-term">量化单位</span> $\Delta=1\,\text{LSB}$，即相邻两量化等级的间隔。量化误差为实际采样电压与量化后代表电压之差。

<figure>

![舍尾量化与 3 位编码](/images/digital-electronics/ch09/quantization.png)

<figcaption>图 9-7　舍尾量化与 3 位编码。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=32">DAC 与 ADC 课件 PDF p.32</a>。</figcaption>
</figure>

课件以 0–1 V、3 位编码示例比较两种量化规则：

| 规则 | 量化单位 | 误差范围 |
| --- | --- | --- |
| 舍尾取整 | $\Delta=1/8\text{ V}$，代表值 $0,\Delta,\ldots,7\Delta$ | $0\le\varepsilon<1\text{ LSB}$（上端极限为 1 LSB） |
| 四舍五入（课件端点划分） | $\Delta=2/15\text{ V}$，代表值 $0,\Delta,\ldots,7\Delta$ | $\lvert\varepsilon\rvert\le1/2\text{ LSB}=1/15\text{ V}$ |

课件 p.33 将上限设为 $7.5\Delta$，因而取 $\Delta=2/15$ V，p.32 上限则为 $8\Delta$。一般若已明确 ADC 满量程跨度和 $2^n$ 等宽区间，使用其规格定义的 $\Delta$。对就近量化且无过载时误差最多半个 LSB。

[课件 p.24–33](https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=24)。

## 三类 ADC

### 并行比较型

<figure>

![三位并行比较型 ADC 的比较与编码](/images/digital-electronics/ch09/flash-adc.png)

<figcaption>图 9-8　三位并行比较型 ADC 的比较与编码。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=35">DAC 与 ADC 课件 PDF p.35</a>。</figcaption>
</figure>

$2^n-1$ 个比较器同时将输入与等间距阈值比较，锁存结果后优先编码。三位例中七个阈值由下至上为 $V_{REF}/15,3V_{REF}/15,\ldots,13V_{REF}/15$。当 $v_i=8V_{REF}/15$ 时，低四个阈值被越过，编码输出为 100。电路复杂度随分辨率指数增长。

### 逐次逼近型（SAR）

<figure>

![逐次逼近型 ADC 框图（印刷页 428，图 10.2.8）](/images/digital-electronics/ch09/sar-block.png)

<figcaption>图 9-9　逐次逼近型 ADC 框图（印刷页 428，图 10.2.8）。来源 <a href="https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view#page=445">康华光第 7 版教材 PDF p.445</a>。</figcaption>
</figure>

采样保持输出接比较器一端，另一端接内部 DAC，逐次逼近寄存器（SAR）从最高位到最低位进行试探。令第 $i$ 位为 1，若 DAC 代表值不大于输入则保留，否则清除，再试下一位。一个 $n$ 位结果需 $n$ 次主要比较。

例如 4 位、$\Delta=1\text{ V}$、输入 13 V，逐次试 8 V（保留），12 V（保留），14 V（清除该位），13 V（保留），最终码 1101。这与课件 p.36 的砝码逐次称重过程一致。

### 双积分型

<figure>

![双积分型 ADC 原理电路（印刷页 430，图 10.2.11）](/images/digital-electronics/ch09/dual-slope.png)

<figcaption>图 9-10　双积分型 ADC 原理电路（印刷页 430，图 10.2.11）。来源 <a href="https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view#page=447">康华光第 7 版教材 PDF p.447</a>。</figcaption>
</figure>

将未知输入的平均电压转换为时间再计数。先对输入 $v_i$ 积分固定时间 $T_1$，再接入反极性基准电压 $-V_{REF}$ 反向积分至零，时间为 $T_2$。由反相积分器两段增量相抵：

$$
-\frac{1}{RC}\int_0^{T_1}v_i(t)\,\mathrm dt+
\frac{V_{REF}}{RC}T_2=0.
$$

记平均输入为 $\overline v_i$，则 $T_2=T_1\overline v_i/V_{REF}$。以频率 $f_c$ 的时钟计数，$N=f_cT_2$，从而得到输入大小。积分时间取工频周期的整数倍（例如 50 Hz 下 20 ms 的整数倍），可使该频率正弦干扰积分为零。

| 类型 | 硬件与时间 | 优点与限制 | 典型应用 |
| --- | --- | --- | --- |
| 并行比较 | $2^n-1$ 比较器，一次并行比较；课件 p.25 约 10 ns–1 μs | 最快，电路复杂、功耗高 | 高速采样 |
| SAR | 比较器、DAC、寄存器；数 μs–100 μs | 速度与精度折中 | 数据采集 |
| 双积分 | 积分器、基准、计数器；数百 μs–数 ms，精密测量更长 | 抗工频干扰强，转换慢 | 数字万用表 |

课件 p.39 另给 8 位并行比较型小于 50 ns、SAR 10–50 μs、间接型 10–1000 ms 的典型范围。实际指标与芯片及工作模式有关。转换精度由分辨率和实际码值偏差共同描述；转换时间从启动至有效数字量稳定。

[课件 p.25、34–39](https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=34)。

## 集成 ADC 的接口与接地

<figure>

![集成 ADC 启动、结束与读数时序](/images/digital-electronics/ch09/adc-timing.png)

<figcaption>图 9-11　集成 ADC 启动、结束与读数时序。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=40">DAC 与 ADC 课件 PDF p.40</a>。</figcaption>
</figure>

课件 p.40 示意低有效 CS、WR、INTR、RD 接口。选中芯片后 WR 脉冲启动转换；转换期间不应读取未完成结果，INTR 拉低表示转换结束，选中芯片并使 RD 有效后读取数字总线，撤销读使能后数据输出返回高阻态。图示约 100 μs，实际以型号规定的时序为准。零点、满刻度与参考电压决定转换比例。

<figure>

![模拟地与数字地单点连接](/images/digital-electronics/ch09/adc-ground.png)

<figcaption>图 9-12　模拟地与数字地单点连接。来源 <a href="https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=41">DAC 与 ADC 课件 PDF p.41</a>。</figcaption>
</figure>

数字开关电流的地线压降会叠加于模拟输入和参考电压。课件 p.41 要求模拟器件的 AGND、数字器件的 DGND 分别相连，并在转换器附近一点相连，避免数字回流经过敏感模拟回路。课件 p.42 标题为 ADC0809，图中器件却标为 ADC0804，因此此处采用 p.40 的时序及图中 ADC0804 类接口含义；教材印刷页 435–436（PDF p.452–453）给出了 ADC0809 的对应时序：在 ALE 上升沿锁存通道地址，START 下降沿开始转换，EOC 返回高电平后令 OE 为高，读出数据。

[课件 p.40–42](https://drive.google.com/file/d/1BdJqbYB2C2-Z2NLQINdidRGxK46ZXfdI/view#page=40)。

## 课堂思考题与随堂测验

<details><summary>p.3 思考题 1：D/A 转换器主要组成</summary>

电子模拟开关、译码电阻网络、基准电源、求和放大器。输入寄存器用于保存数字码。

</details>

<details><summary>p.3 思考题 2：N 位 DAC 的模拟电压值个数</summary>

理想 DAC 有 $2^N$ 种有效输入码，最多对应 $2^N$ 个不同电平。

</details>

<details><summary>p.3 思考题 3：常用 D/A 转换网络</summary>

权电阻、T 形电阻、倒 T 形 R-2R 电阻、权电流网络（课件 p.11）。

</details>

<details><summary>p.3 思考题 4：10 位 DAC，参考 10 V，输入 0101001100</summary>

二进制数值 $N=256+64+8+4=332$。采用倒 T 形网络且 $R_f=R$，

$$
v_o=-\frac{10\times332}{1024}\text{ V}
=-3.2421875\text{ V}.
$$

若采用同相输出定义，则为正 3.2421875 V；题目未明确接法与增益，应写明采用的网络假设。

</details>

<details><summary>p.3 思考题 5：A/D 转换四步骤</summary>

采样、保持、量化、编码。

</details>

<details><summary>雨课堂 p.10、23、26：三道单选</summary>

- p.10 DAC 的四大基本组成中待填为电子模拟开关（A）。
- p.23 N 位 DAC 有 $2^N$ 个输出电压值（D）。
- p.26 常用数字万用表采用双积分 ADC（A），因抗工频干扰能力强。

</details>

## 本章作业与解析

<details><summary>课件 P461 9.1.2 的对应 DAC 练习：康华光第 7 版 10.1.2</summary>

课件 p.43 仅给出题号和页码。已核对 [康华光第 7 版印刷页 438（PDF p.455），习题 10.1.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view#page=455)。该教材印刷页 461（PDF p.474）属于数字系统设计章节，教材习题 9.1.2 是单稳态电路（印刷页 397，PDF p.418）。以下按第 7 版 DAC 专项题 10.1.2 解析，课件标记的原题仍待与任课教师使用的具体版本核实。

已知图 10.1.2 的四位倒 T 形 R-2R DAC，$V_{REF}=5\text{ V}$、$R_f=R=10\,\text{k}\Omega$。求四组代码的输出电压、给定输出 $-1.25\text{ V}$ 时的输入代码，以及 $V_{LSB}$、$V_{FSR}$ 和分辨率。

1. 代入 $v_o=-5N/16\text{ V}$，逐一换算输入码：

   | 输入码 | 十进制 N | 输出电压（V） |
   | --- | ---: | ---: |
   | 0001 | 1 | -0.3125 |
   | 0110 | 6 | -1.875 |
   | 1010 | 10 | -3.125 |
   | 1111 | 15 | -4.6875 |

2. 由 $-1.25=-5N/16$ 反求 $N=4$，输入码 0100。
3. 最低有效位阶差幅值 $V_{LSB}=5/16=0.3125\text{ V}$。从零码至最大码的满刻度输出跨度 $V_{FSR}=15V_{LSB}=4.6875\text{ V}$，归一化分辨率 $V_{LSB}/V_{FSR}=1/15\approx6.67\%$。以理想参考电压跨度为分母时阶差占 $1/16$，需区分分母口径。

</details>
