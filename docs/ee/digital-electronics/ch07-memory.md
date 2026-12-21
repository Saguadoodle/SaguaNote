# 第 7 章 半导体存储器

> 参考资料：[基础版课件 PDF p.1–16](https://drive.google.com/file/d/1bW5QEgCgHXcHT5LVFl1ctnl-3Y5f59Z_/view) · [241028 修订版课件 PDF p.1–21](https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view) · [康华光《电子技术基础（数字部分）》第 7 版 §7.1–7.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view) · [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)。课件页码均采用 PDF 页序。

## 存储容量与分类

<span class="hl-term">存储单元</span>保存一位二进制信息。同一地址下同时存取的数据构成一个字，字长为字包含的位数。地址是字的编号，数据线传输字内各位，控制线确定读写及是否选中芯片。容量与读写访问时间是课程关注的两个主要指标。

若地址线共 $m$ 根、数据线共 $k$ 根，且每种地址均有效，则

$$
M=2^m k\ \text{bit},\qquad N_{\text{字}}=2^m.
$$

::: tip 容量单位
存储组织以「字数 × 字长」表示，$1\text{K}=2^{10}$，$1\text{M}=2^{20}$。例如 $4\text{K}\times 8$ 有 4096 个字、32768 个存储位，需 12 根地址线和 8 根数据线。
:::

| 类型 | 存储机理与读写特点 | 断电 |
| --- | --- | --- |
| SRAM | 双稳态锁存结构，供电期间无需刷新，常用于高速缓存 | 易失 |
| SSRAM | 读写由时钟协调的 SRAM | 易失 |
| DRAM | MOS 管与电容存储电荷，需要周期刷新，密度高 | 易失 |
| 固定 ROM | 制造时确定存储内容 | 保持 |
| PROM | 一次性编程 | 保持 |
| EPROM | 紫外光擦除后再编程 | 保持 |
| E²PROM | 电擦除、电编程，可按较细粒度改写 | 保持 |
| Flash | 电擦写，通常分块擦除，适合大容量非易失存储 | 保持 |

ROM 正常读出时内容预先确定，可存放常数、码表和程序。RAM 可随时按地址读写。可编程逻辑器件可借助配置的逻辑阵列实现用户定义的逻辑功能。

[基础版 p.3–7](https://drive.google.com/file/d/1bW5QEgCgHXcHT5LVFl1ctnl-3Y5f59Z_/view#page=3) · [修订版 p.3–8、14](https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=3)。

## ROM 的结构与组合逻辑实现

<figure>

![ROM 的地址译码、存储矩阵与输出控制](/images/digital-electronics/ch07/rom-block.png)

<figcaption>图 7-1　ROM 的地址译码、存储矩阵与输出控制。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=9">第 7 章修订版课件 PDF p.9</a>。</figcaption>
</figure>

地址译码器将二进制地址变为唯一有效的字线，存储矩阵在被选中的字线上形成各位数据，输出控制电路在使能时送出该字，禁止输出时呈高阻态。

<figure>

![二极管 PROM 的 4×4 存储矩阵](/images/digital-electronics/ch07/rom-matrix.png)

<figcaption>图 7-2　二极管 PROM 的 4×4 存储矩阵。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=11">第 7 章修订版课件 PDF p.11</a>。</figcaption>
</figure>

图示二极管 PROM 为 $4\times 4$ 位。低有效字线选中时，有二极管的交点使相应位线被拉低，再由反相输出级变成 1，无二极管则输出 0。按课件 p.12 的数据表，在 $\overline{OE}=0$ 时有：

| $A_1A_0$ | $D_3D_2D_1D_0$ |
| --- | --- |
| 00 | 1011 |
| 01 | 1101 |
| 10 | 0100 |
| 11 | 1110 |

因此每个数据端相当于以地址为自变量的逻辑函数，例如 $D_3=\sum m(0,1,3)$，$D_2=\sum m(1,2,3)$，$D_1=\sum m(0,3)$，$D_0=\sum m(0,1)$。用 ROM 实现任意 $m$ 输入、$k$ 输出组合逻辑，所需组织为 $2^m\times k$ 位，按输入真值表逐地址写入输出字。

<figure>

![二维译码与列选择器](/images/digital-electronics/ch07/row-column.png)

<figcaption>图 7-3　二维译码与列选择器。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=13">第 7 章修订版课件 PDF p.13</a>。</figcaption>
</figure>

容量较大时采用二维选址，分别译码行地址与列地址。修订版 p.13 的 8 位地址分成两组 4 位，行译码选择 16 条字线之一，列选择器从 16 位中选出一位，因此容量 $16\times16=256$ bit，组织为 $256\times1$ 位。该 MOS 矩阵交点有管对应 0；存储值需按具体电路的输出极性判断。

[修订版 p.9–13](https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=9)。

## RAM 的读写控制

<figure>

![六管 SRAM 存储单元及行列访问晶体管（印刷页 343，图 7.2.2）](/images/digital-electronics/ch07/sram-cell.png)

<figcaption>图 7-4　六管 SRAM 存储单元及行列访问晶体管（印刷页 343，图 7.2.2）。来源 <a href="https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view#page=370">康华光第 7 版教材 PDF p.370</a>。</figcaption>
</figure>

典型 CMOS SRAM 单元由两个交叉耦合反相器（图中 T₁–T₄）形成锁存器，另有两个访问晶体管 T₅、T₆，列控制管 T₇、T₈ 负责将位线接至数据线。字线有效时，互补位线与内部存储结点相连；写入时由位线驱动改变锁存状态，读出时由原状态引起的位线电压差经灵敏放大器判别。字线无效时单元保持。DRAM 的电容电荷会泄漏，读出还需恢复电荷，故要刷新。

| 片选 $\overline{CE}$ | 写使能 $\overline{WE}$ | 输出使能 $\overline{OE}$ | 工作 |
| --- | --- | --- | --- |
| 1 | 任意 | 任意 | 未选中，输出高阻 |
| 0 | 0 | 任意 | 写入地址对应的字 |
| 0 | 1 | 0 | 读出地址对应的字 |
| 0 | 1 | 1 | 输出高阻 |

以上按常见低有效 SRAM 控制口径；时序与写周期内输出状态以具体芯片功能表为准。教材印刷页 342–343（PDF p.369–370）给出具体 SRAM 控制表与电路。共用数据总线时，确保仅一组选中芯片驱动同一数据位。

## 容量扩展

设芯片组织为 $N_c\times k_c$，目标组织为 $N_s\times k_s$，均为整数倍扩展。每组并联 $k_s/k_c$ 片，组数 $N_s/N_c$，总片数为

$$
n=\frac{N_s}{N_c}\frac{k_s}{k_c}.
$$

### 位扩展

<figure>

![4K×4 芯片并联位扩展](/images/digital-electronics/ch07/bit-expansion.png)

<figcaption>图 7-5　4K×4 芯片并联位扩展。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=15">第 7 章修订版课件 PDF p.15</a>。</figcaption>
</figure>

将四片 $4\text{K}\times4$ 扩为 $4\text{K}\times16$。12 根地址及使能线共接，各片承担连续 4 位数据范围。访问某一地址时四片同时读写。

### 字扩展

<figure>

![74139 译码片选字扩展](/images/digital-electronics/ch07/word-expansion.png)

<figcaption>图 7-6　74139 译码片选字扩展。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=18">第 7 章修订版课件 PDF p.18</a>。</figcaption>
</figure>

四片 $8\text{K}\times8$ 扩为 $32\text{K}\times8$，每片使用 $A_0$ 至 $A_{12}$；系统另用 $A_{14}A_{13}$ 驱动 74139 的低有效片选输出，数据线、写控制线共接。片内地址 $0000H$ 至 $1FFFH$，每片区间长度 $2000H$。

| $A_{14}A_{13}$ | 片选 | 系统地址（十六进制） |
| --- | --- | --- |
| 00 | 0 | 0000H–1FFFH |
| 01 | 1 | 2000H–3FFFH |
| 10 | 2 | 4000H–5FFFH |
| 11 | 3 | 6000H–7FFFH |

### 字位同时扩展

<figure>

![256×4 芯片的字位联合扩展](/images/digital-electronics/ch07/word-bit.png)

<figcaption>图 7-7　256×4 芯片的字位联合扩展。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=19">第 7 章修订版课件 PDF p.19</a>。</figcaption>
</figure>

目标 $512\times8$，芯片 $256\times4$。先两片拼成 $256\times8$ 的一组，再以 $A_8$ 和其反相分别选通两组，计四片。低 8 位地址、读写端全体共接，两组各自拼接 $D_7\ldots D_0$ 后接总线。低地址组 $000H$ 至 $0FFH$，高地址组 $100H$ 至 $1FFH$。

[修订版 p.15–19](https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=15) · [基础版 p.10–13](https://drive.google.com/file/d/1bW5QEgCgHXcHT5LVFl1ctnl-3Y5f59Z_/view#page=10)。

## 地址范围计算

<figure>

![2112 与 6116 地址译码及区间](/images/digital-electronics/ch07/address-decode.png)

<figcaption>图 7-8　2112 与 6116 地址译码及区间。来源 <a href="https://drive.google.com/file/d/1ZMgIxdXZapttSr9b3U7aLOCe_Xhe1Ym7/view#page=20">第 7 章修订版课件 PDF p.20</a>。</figcaption>
</figure>

<span class="hl-key">先固定片外地址，再令全部片内地址由 0 扫至 1</span>。若芯片字数为 $2^m$，固定片外地址的二进制值为 $P$，则

$$
A_{\min}=P\,2^m,\qquad A_{\max}=(P+1)2^m-1.
$$

- 2112 为 $256\times4$，片外 $A_9A_8=10$ 时，$P=2$、$m=8$，故 $200H$ 至 $2FFH$。
- 6116 为 $2\text{K}\times8$，按图 74LS138 使能要求 $A_{15}=0$、$A_{14}=1$，低有效输出 $Y_1$ 选中要求 $A_{13}A_{12}A_{11}=001$，固定五位为 01001。因此 $P=9$，$m=11$，得到 $4800H$ 至 $4FFFH$。

<figure>

![四片 2112 的译码器与数据总线](/images/digital-electronics/ch07/address-example.png)

<figcaption>图 7-9　四片 2112 的译码器与数据总线。来源 <a href="https://drive.google.com/file/d/1bW5QEgCgHXcHT5LVFl1ctnl-3Y5f59Z_/view#page=15">第 7 章基础版课件 PDF p.15</a>。</figcaption>
</figure>

基础版 p.15–16 的四片 2112 已构成两个 $256\times8$ 组，总容量 $512\times8$。74LS138 由 $A_{11}=1$ 使能，$A_{10}A_9A_8$ 分别取 001、110，于是两组范围分别为 $900H$ 至 $9FFH$、$E00H$ 至 $EFFH$。若改为 $B00H$ 至 $BFFH$ 与 $C00H$ 至 $CFFH$，高位改为 011、100，对应低有效 $Y_3$ 与 $Y_4$。若需 $2\text{K}\times8$，需 $8\times2=16$ 片。

::: warning 片选译码
高位地址有未参与译码的位时，<span class="hl-warn">同一芯片可出现镜像地址区间</span>。逐个检查译码器所有使能端，不能只按输出编号计算。
:::

## 雨课堂自测

<details><summary>基础版 p.7、修订版 p.7：1024 字 RAM 的地址线及八进制范围</summary>

$1024=2^{10}$，故地址线 10 根。地址从 0 至 1023 十进制，即八进制 $0$ 至 $1777$（四位写成 $0000$ 至 $1777$）。

</details>

<details><summary>基础版 p.9、修订版 p.10：三类信号线</summary>

数据线、**地址线**、控制线。地址选择存储字，控制线决定读写和使能。

</details>

## 本章作业与解析

来源 [作业题汇编 PDF p.6](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view#page=6)，修订版 p.21 列出教材 p.351 三题。

<details><summary>7.1.1　由存储组织求存储单元数、最少地址线和数据线数</summary>

设组织为 $2^m\times k$，存储位数为 $2^m k$，需 $m$ 根地址线、$k$ 根数据线。逐项计算：

| 组织 | 字数 | 一位存储单元总数 | 地址线 | 数据线 |
| --- | ---: | ---: | ---: | ---: |
| 64K×1 | 65536 | 65536 | 16 | 1 |
| 256K×4 | 262144 | 1048576 | 18 | 4 |
| 1M×1 | 1048576 | 1048576 | 20 | 1 |
| 128K×8 | 131072 | 1048576 | 17 | 8 |

</details>

<details><summary>7.2.4　16K×1 芯片组成 32K×8 系统</summary>

系统字数 $32\text{K}=2^{15}$，故 15 根地址线；字长 8，故 8 根数据线。每组 8 片，即 16K×8。两组由 $A_{14}$ 选通，片内 $A_{13}\ldots A_0$ 及读写控制共接。芯片总计 $2\times8=16$ 片。容量复核 $16\times16\text{K}=256\text{K}$ bit。

</details>

<details><summary>7.2.5　用 8K×8 SRAM 设计 16K×16 系统</summary>

题设芯片具有低有效片选、输出使能、读写控制。每组两片拼成 8K×16，需两组共四片；$A_0\ldots A_{12}$ 以及 $\overline{OE}$、$\overline{WE}$ 全部共接。用 $A_{13}$ 与反相后的 $A_{13}$ 作为两组片选。

| 芯片 | 片选电平 | 数据接线 |
| --- | --- | --- |
| U0 | $A_{13}$ | $D_0\ldots D_7$ |
| U1 | $A_{13}$ | $D_8\ldots D_{15}$ |
| U2 | $\overline{A_{13}}$ | $D_0\ldots D_7$ |
| U3 | $\overline{A_{13}}$ | $D_8\ldots D_{15}$ |

逻辑连接示意（各片低位地址和读写控制均共接）：

```text
A13 ────────┬─ CE(U0) ─ D[7:0]
            └─ CE(U1) ─ D[15:8]
A13 ─ NOT ──┬─ CE(U2) ─ D[7:0]
            └─ CE(U3) ─ D[15:8]
A[12:0], OE, WE ── U0 U1 U2 U3
```

组 0 在 $0000H$ 至 $1FFFH$，组 1 在 $2000H$ 至 $3FFFH$。两组不会同时驱动相同的总线位，且任一地址均可读写 16 位数据。

</details>
