# 第 2 章 逻辑代数

逻辑代数把电路功能写成布尔表达式。化简必须保留每个有效输入组合的输出，门数和级数则取决于可用的器件。

## 定律、推理规则与函数展开

| 定律 | 代表形式 |
| --- | --- |
| 常量与幂等 | $A+0=A,\ A+1=1,\ A\cdot1=A,\ A\cdot0=0,\ A+A=AA=A$ |
| 互补与还原 | $A+\overline A=1,\ A\overline A=0,\ \overline{\overline A}=A$ |
| 交换、结合 | $A+B=B+A,\ AB=BA$，连续与或连续或可重新分组 |
| 分配 | $A(B+C)=AB+AC,\ A+BC=(A+B)(A+C)$ |
| 吸收 | $A+AB=A,\ A(A+B)=A,\ A+\overline A B=A+B$ |
| 反演 | $\overline{A+B}=\overline A\,\overline B,\ \overline{AB}=\overline A+\overline B$ |

例如 $A+\overline A B=(A+\overline A)(A+B)=A+B$。共识项消去可由 $BC=(A+\overline A)BC$ 得到，因此 $AB+\overline A C+BC=AB+\overline A C$。共识项在第 4 章可用于抑制门延迟导致的毛刺。

- **代入**要求同一变量的每次出现同时替换为同一逻辑函数。
- **反演**互换与、或，互换 $0,1$，并将变量与其反变量互换。保留原式分组。
- **对偶**互换与、或及 $0,1$，保持变量的极性。再取一次对偶可还原原式。

按某一输入 $A$ 分解有 $F=\overline A F(0,\ldots)+AF(1,\ldots)$。当 $A=0$ 时只保留第一项，当 $A=1$ 时只保留第二项。逐变量重复分解可生成标准展开，也是数据选择器实现逻辑函数的依据。

[第 2 章课件 p.3–14](https://drive.google.com/file/d/1HyeYBn5WXgGrfRMBA4IdnRTCcPOJz7IT/view) · [《电子技术基础（数字部分）》第 7 版 §2.1](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 标准与或式与标准或与式

固定变量的高低位。例如在 $ABC$ 中，编号 $5$ 对应 `101`。最小项 $m_5=A\overline BC$ 仅在 `101` 为 $1$，最大项 $M_5=\overline A+B+\overline C$ 仅在 `101` 为 $0$。同编号互补，即 $M_i=\overline{m_i}$。不同最小项互斥，全部最小项之和为 $1$，全部最大项之积为 $0$。

若 $I$ 为输出为 $1$ 的编号集合，$J$ 为输出为 $0$ 的编号集合，则 $F=\sum_{i\in I}m_i=\prod_{j\in J}M_j$，完整函数的 $I,J$ 互补。普通积项若缺 $X$，乘 $(X+\overline X)$ 补齐。普通和项若缺 $X$，用 $(S+X)(S+\overline X)=S$ 补齐。例：$AB+\overline ABC=AB(\overline C+C)+\overline ABC=\sum m(3,6,7)$，对应 $\prod M(0,1,2,4,5)$。

[第 2 章课件 p.15–24](https://drive.google.com/file/d/1HyeYBn5WXgGrfRMBA4IdnRTCcPOJz7IT/view) · [《电子技术基础（数字部分）》第 7 版 §2.2](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 化简与门电路变换

代数化简可用分配律合并仅一项不同的积，例如 $ABC+AB\overline C=AB$。还可用吸收律删去被其他积项覆盖的项。将与或式改为两级与非门时，把全式取两次反。例如 $AB+CD=\overline{\overline{AB}\,\overline{CD}}$。将或与式改为两级或非门时，同理有 $(A+B)(C+D)=\overline{\overline{(A+B)}+\overline{(C+D)}}$。若只有一种门，可把该门的两个输入相连来反相。

卡诺图用 `00,01,11,10` 排列相邻行和列，首尾也相邻。化简与或式时用面积为 $2^k$ 的矩形覆盖全部 $1$，允许跨边和重叠，组内可纳入无关项且不能纳入必为 $0$ 的格。每组中保持不变的变量组成积项，变化的 $k$ 个变量被消去。化简或与式时圈 $0$，每组写一个在该组取 $0$ 的和项。若题设约束 $G=0$，将使 $G=1$ 的输入标为无关项。

<figure>

![卡诺图中从相邻两格逐步合并为八格](/images/digital-electronics/ch02/karnaugh-group.png)

<figcaption>图 2-1　卡诺图相邻项合并。来源 第 2 章课件 PDF p.45。</figcaption>
</figure>

例：$\sum m(1,3,5)+\sum d(7)$ 按 $ABC$ 填图，四格均有 $C=1$，只有 7 为无关项，成一组得 $F=C$。若没有该无关项，编号 7 必为 $0$，四格不能合并。

[第 2 章课件 p.25–32、p.34–60](https://drive.google.com/file/d/1HyeYBn5WXgGrfRMBA4IdnRTCcPOJz7IT/view) · [《电子技术基础（数字部分）》第 7 版 §2.3–2.4](https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view)

## 本章作业与解析

按[《数字电子技术_作业题汇编》PDF p.1](https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view) 的题号和小题序号编排。最小项按字母顺序编号。

### 2.1.4 从对偶式求原式与反演式

已知 $L^{\prime}=\overline A B\cdot(\overline{BC}+\overline D)$ 是 $L$ 的对偶式，求 $L$ 和 $\overline L$。对 $L^\prime$ 再取对偶得到 $L=(\overline A+B)+\overline{(B+C)}\,\overline D$。对原式取反得 $\overline L=A\overline B(B+C+D)=A\overline B(C+D)$。

### 2.2.1 转换为与或式

1. $\overline{A\oplus B}\oplus\overline{C\oplus D}$。同时反相异或的两个操作数不改变奇偶性。四变量的奇校验条件给出 $\sum m(1,2,4,7,8,11,13,14)$，即 $\overline A\,\overline B\,\overline C D+\overline A\,\overline B C\overline D+\overline A B\overline C\,\overline D+\overline A BCD+A\overline B\,\overline C\,\overline D+A\overline B CD+AB\overline CD+ABC\overline D$。
2. $\overline{\overline{A+B}+\overline{C+D}}+\overline{\overline{C+D}+\overline{A+D}}$。反演后为 $(A+B)(C+D)+(C+D)(A+D)$。提取 $(C+D)$ 得 $(C+D)(A+B+D)$，吸收后为 $AC+BC+D$。
3. $\overline{\overline{\overline{AC}\cdot\overline{BD}}\cdot\overline{\overline{BC}\cdot\overline{AB}}}$。内层化为 $AC+BD$ 与 $BC+AB$。外层用反演得到 $(\overline A+\overline C)(\overline B+\overline D)+\overline B+\overline A\,\overline C$，展开并吸收得 $\overline B+\overline A\,\overline C+\overline A\,\overline D+\overline C\,\overline D$。

### 2.2.3 写出最小项表达式

| 小题和原式 | 补项、化简或取补集 | 最小项表达式 |
| --- | --- | --- |
| (1) $A\overline CD+\overline BC\overline D+ABCD$ | 前两项分别缺 $B$ 和 $A$，展开得到编号 $9,13$ 和 $2,10$ | $\sum m(2,9,10,13,15)$ |
| (2) $\overline{\overline A(B+\overline C)}$ | 化为 $A+\overline BC$，分别覆盖编号 $4,5,6,7$ 与 $1,5$ | $\sum m(1,4,5,6,7)$ |
| (3) $\overline{\overline{AB}+ABD}(B+\overline CD)$ | 先得 $AB\overline D(B+\overline CD)=AB\overline D$，再补 $C$ | $\sum m(12,14)$ |
| (4) $\overline{(A\overline B+B\overline C)\overline{AB}}$ | 外层横线内的函数在 $2,4,5$ 为 $1$，取补集 | $\sum m(0,1,3,6,7)$ |

### 2.3.1 用代数法求最简与或式

1. $\overline{\overline{(\overline A+B)}+\overline{(A+B)}+\overline{(\overline A B)}\,\overline{(A\overline B)}}$。前两项相加为 $\overline B$，后两因子之积为 $AB+\overline A\,\overline B$。外层取反得 $\overline{(\overline B+A)}=\overline A B$。
2. $\overline B+ABC+\overline{AC}+\overline{AB}$。已有 $ABC+\overline{AC}=B+\overline{AC}$，与 $\overline B$ 相加为 $1$，故全式为 $1$。
3. $ABC\overline D+ABD+BC\overline D+ABCD+B\overline C$。第一项被 $BC\overline D$ 吸收，第四项被 $ABD$ 吸收。余式为 $B(C\overline D+AD+\overline C)=B(\overline C+\overline D+A)$。最简与或式为 $B\overline C+B\overline D+AB$。
4. $\overline{\overline{AC+\overline A BC}+\overline BC+AB\overline C}$。消去内层冗余得 $AC+\overline A BC=C(A+B)$。外层取反后为 $C(A+B)(B+\overline C)(\overline A+\overline B+C)$，用 $C(B+\overline C)=BC$ 得 $BC$。

### 2.3.3 用非门和二输入与非门实现

记 $N(X,Y)=\overline{XY}$。按表中的信号顺序逐级连线。

| 原式 | 第一层 | 第二层与输出 |
| --- | --- | --- |
| (1) $AB+AC$ | $U=N(A,B),\ V=N(A,C)$ | $L=N(U,V)$ |
| (2) $\overline{D(A+C)}$ | 反相 $A,C$ | $U=N(\overline A,\overline C)$，再接 $L=N(D,U)$ |
| (3) $\overline{(A+B)(C+D)}$ | 反相 $A,B,C,D$ | $U=N(\overline A,\overline B),\ V=N(\overline C,\overline D)$，再接 $L=N(U,V)$ |


![第 1 小题的逻辑门及输入接线](/images/digital-electronics/ch02/solution-2-3-3-1.png)

第 (1) 小题接线。相同信号名表示同一网络。


![第 2 小题的逻辑门及输入接线](/images/digital-electronics/ch02/solution-2-3-3-2.png)

第 (2) 小题接线。相同信号名表示同一网络。


![第 3 小题的逻辑门及输入接线](/images/digital-electronics/ch02/solution-2-3-3-3.png)

第 (3) 小题接线。相同信号名表示同一网络。

### 2.4.3 用卡诺图化简指定小题

- **(2)** 扫描版上方横线略有偏移，按以下原式的反变量及括号范围读取。利用幂等律、分配律和德摩根律展开。

  $$
  \begin{aligned}
  L&=A\overline BCD+D(\overline B\,\overline CD)\\
   &\quad+(A+C)B\overline D+\overline A\overline{(\overline B+C)}\\
   &=A\overline BCD+\overline B\,\overline CD+AB\overline D\\
   &\quad+BC\overline D+\overline AB\overline C\\
   &=\sum m(1,4,5,6,9,11,12,14)
  \end{aligned}
  $$

  按 $AB$ 行、$CD$ 列的格雷码顺序 $00,01,11,10$ 填图。圈 $(4,6,12,14)$（跨左右边）得 $B\overline D$，圈 $(9,11)$ 得 $A\overline BD$，圈 $(1,5)$ 得 $\overline A\,\overline CD$。三圈覆盖全部为 $1$ 的格，最简与或式为 $L=B\overline D+A\overline BD+\overline A\,\overline CD$。
- **(4)** 已知 $L=\sum m(0,4,6,13,14,15)+\sum d(1,2,3,5,7,9,10,11)$。仅编号 $8,12$ 是必为 $0$ 的格。将 $0$ 至 $7$ 圈为 $\overline A$，将 $2,3,6,7,10,11,14,15$ 圈为 $C$，将全部奇数编号圈为 $D$。故 $L=\overline A+C+D$。
