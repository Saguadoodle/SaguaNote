# 电力系统分析的计算机基础 · 课程概览

**[期末复习总纲](./final-review-outline)** · 考试范围、典型题解析与完整课堂纪要

本课程从网络方程和稀疏线性求解出发，依次学习稳态潮流、短路与断线、发电机组和负荷建模、大扰动时域仿真，以及运行点附近的小干扰模态分析。期末复习课确定复习范围及手算深度，教材用于核对数学模型、公式、例题及图号。

主教材为邱晓燕、刘天琪、黄媛《电力系统分析的计算机算法》（第 2 版，中国电力出版社，2015 年）。教材链接为受限预览，PDF 页序从第 1 页计，等于印刷页码加 8。

## 章节精要

| 章节 | 核心内容 | 教材 |
| --- | --- | --- |
| [第 1 章 电力网络的数学模型及求解方法](./ch01-network-models) | 节点导纳与阻抗、变压器分接头、支路追加、因子表及优化编号 | [第 1–5 节，印刷页 1–35 / PDF 页 9–43](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| [第 2 章 电力系统潮流计算](./ch02-power-flow) | 节点类型、直角和极坐标方程、牛顿法、P–Q 分解、交直流潮流 | [第 1–7 节，印刷页 36–86 / PDF 页 44–94](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| [第 3 章 电力系统故障分析的计算机算法](./ch03-fault-analysis) | 对称短路、零序通路、复合序网、多故障端口 | [第 1–5 节，印刷页 87–122 / PDF 页 95–130](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| [第 4 章 发电机组和负荷的数学模型](./ch04-generator-load-models) | 转子运动、电磁和调节接口、多机功角、ZIP 及动态负荷 | [第 1–4 节，印刷页 123–137 / PDF 页 131–145](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| [第 5 章 电力系统暂态稳定计算](./ch05-transient-stability) | 微分–代数模型、网络事件、改进欧拉、RK4 及隐式梯形法 | [第 1–6 节，印刷页 138–165 / PDF 页 146–173](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| [第 6 章 电力系统小干扰稳定分析](./ch06-small-signal-stability) | 状态矩阵、模态特性、同步功率系数、多机近似和功率极限 | [第 1–5 节，印刷页 166–189 / PDF 页 174–197](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |

## 复习课时间索引

| 录音进度 | 课堂重点 | 教材定位 |
| --- | --- | --- |
| 00:00–03:30 | [节点方程、导纳装配与因子表](./ch01-network-models) | [第 1 章第 1–4 节，印刷页 1–27 / PDF 页 9–35](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| 03:30–10:57 | [节点类型、两种坐标的牛顿法及 P–Q 分解](./ch02-power-flow) | [第 2 章第 2–5 节，印刷页 38–61 / PDF 页 46–69](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| 10:57–16:39 | [对称短路、故障边界及复合序网](./ch03-fault-analysis) | [第 3 章第 2、4 节，印刷页 88–94、105–114 / PDF 页 96–102、113–122](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| 16:39–18:30 | [转子运动及复杂网络的功角特性](./ch04-generator-load-models) | [第 4 章第 1 节，印刷页 123–127 / PDF 页 131–135](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| 18:30–22:30 | [暂态仿真及数值积分](./ch05-transient-stability) | [第 5 章第 2、4、5 节，印刷页 139–142、148–151、156–159 / PDF 页 147–150、156–159、164–167](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| 22:30–约 24:00 | [小干扰一般过程及恒阻抗负荷流程](./ch06-small-signal-stability) | [第 6 章第 1–2 节，印刷页 167–172 / PDF 页 175–180](https://drive.google.com/file/d/1955ViVRtgcpNwO8cl_xiE0IsLzCOQUkU/view) |
| 约 24:00–30:06 | [六章回顾及课程事务](./review-lecture-notes) | 录音整理 |

## 复习次序与检查

先练四类手算：节点矩阵和因子表、潮流一次迭代、短路端口序量、改进欧拉与 RK4。每类至少写出输入、状态或端口变量、计算结果与独立校核条件。例如用原节点方程核对因子表，用原相量约束核对复合序网。

再按三类分析对象整理流程。故障分析分别掌握对称与简单不对称的网络和边界。暂态稳定按故障前、中、后三个网络阶段推进。小干扰稳定区分一般状态矩阵法和恒阻抗负荷简化法。潮流建模及牛顿迭代贯穿运行点初始化和校核。

- [期末复习课脉络与六道综合自测](./review-lecture-notes)
- [期末核心公式与算法速查表](./exam-cheatsheet)
