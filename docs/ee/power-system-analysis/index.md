# 电力系统分析 · 课程概览

本课程第 1–6 章研究电力系统正常运行。先建立元件模型，再求解电压和功率分布，最后讨论如何调节频率和电压。章节精要以 14 份 2026 年授课讲义为首要资料，韦钢《电力系统分析基础》第 2 版补充元件模型、数学推导和调压计算。各章链接标注 PDF 页序或教材节号。

| 章节 | 学习内容 |
| --- | --- |
| [第 1 章 电力系统基本概念](./ch01-basic-concepts) | 构成、电压等级、接线、负荷特性、中性点接地 |
| [第 2 章 电力系统等值电路](./ch02-equivalent-circuits) | 线路、变压器、发电机和负荷模型，标幺值归算 |
| [第 3 章 简单电力系统潮流计算](./ch03-simple-power-flow) | 损耗和压降，开式网络、闭式环网及循环功率 |
| [第 4 章 复杂电力系统潮流分布计算](./ch04-complex-power-flow) | 节点导纳矩阵、牛顿–拉夫逊法、P-Q 分解法 |
| [第 5 章 电力系统频率的特性与调整](./ch05-frequency-control) | 有功备用、一次与二次调频、联络线和经济调度 |
| [第 6 章 电力系统无功功率平衡与电压调整](./ch06-voltage-control) | 无功平衡、中枢点电压、变压器分接头与补偿 |

用[期末核心公式与潮流速查](./exam-cheatsheet)检查符号、基准和公式适用条件。用[ETAP 仿真与潮流实验笔记](./etap-labs)复现牛顿法与 P-Q 分解法对比、调压与无功越限实验。

教材目录见 [韦钢《电力系统分析基础》第 2 版 PDF p.6–8](https://drive.google.com/file/d/1gG2pNfe5t3QvR0e_ce3Q_u0yYjKho_Gf/view)。第 7–10 章涵盖短路故障与同步运行稳定性，可按目录查阅。完整课程资料分类见仓库的 `sources/drive-catalog.md`。

如需在本地按章查阅，第二版第 1 章对应 PDF p.11–36。按该页序切分可获得章节缓存，教材原件和切分文件均放在本地忽略目录。

~~~bash
python3 scripts/split_pdf.py toc 'sources/raw/power-system-analysis/教材_电力系统分析基础_韦钢.pdf'
python3 scripts/split_pdf.py slice 'sources/raw/power-system-analysis/教材_电力系统分析基础_韦钢.pdf' \
  --start 11 --end 36 --out sources/chapters/psa-ch01.pdf
~~~
