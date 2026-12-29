---
pageClass: course-material
---

# 新能源电力系统规划与运行 · 课程概览

**[期末复习总纲](./final-review-outline)** · 考试范围、典型题解析与完整课堂纪要

本课程面向高比例风电、光伏接入背景下的现代电力系统，系统讲授从基础概念、工程数据与净负荷建模、负荷与新能源功率预测、电力系统经济学原理、电力电量平衡，到单母线与多母线电源扩建规划、经济调度（ED）与最优潮流（OPF），以及计及新能源不确定性的随机、鲁棒、机会约束与风险运行优化的完整方法体系。章节精要严格遵循<strong>「11 份 2026 年授课课件 PDF（共 615 页，第一优先级）」</strong>原则编排，各节均标注对应授课课件的精确 PDF 页序（从 1 开始计数）与公式、算例及课堂练习出处。

## 章节精要导览（第 1–9 章）

| 章节 | 核心内容 | 对应授课课件（Google Drive 受限预览） |
| :--- | :--- | :--- |
| [第 1 章 课程导引与新能源电力系统基本概念](./ch01-foundations) | 电力系统多时间尺度分解、规划–运行–市场决策边界、10 道摸底思考题完整解析、风电（DFIG / PMSG）与光伏（隔离 / 非隔离）并网拓扑、微电网与智能电网 | [《00_课程导引与摸底思考》PDF p.1–50](https://drive.google.com/file/d/1Gw97W2ptjWA0MZ4nWW8au_O4Ie03emGN/view) · [《01_第1章_新能源电力系统基本概念》PDF p.1–56](https://drive.google.com/file/d/1P_Uoar-Q_HzcdHFOnwJXM_Vlv6m7JdU_/view) |
| [第 2 章 工程数据、净负荷与功率预测](./ch02-net-load-and-forecasting) | 新海地区 6 节点数据字典与四步质量核查、容量因子、净负荷与爬坡率、鸭子曲线（Duck Curve）、预测误差指标（MAE / MAPE / RMSE / $R^2$）、弹性系数法、LSTM、Weibull 风速模型、TSI 云团预测与分位数概率预测 | [《02_工程数据与净负荷》PDF p.1–16](https://drive.google.com/file/d/18WDUXQTeJaV7_kXlYdzjVc4Cl_gfYObB/view) · [《03_负荷预测》PDF p.1–39](https://drive.google.com/file/d/1JMH5HYP3CZRL5Hf6rqui-Sa7eSdKRd06/view) |
| [第 3 章 电力系统经济学基本原理](./ch03-economics) | 资金时间价值、折旧与残值、六大复利等值换算公式（$F/P, P/F, F/A, A/F, P/A, A/P$）、现值法（PW）、年费用法（AC / EUAC）与收益率法（IRR）、15 年供电扩建三方案比选与风光 4 时段经济校核 | [《04_电力系统经济学原理》PDF p.1–102](https://drive.google.com/file/d/1dL7ddNDJTMWwPb1yl7k6lz_WGiiCgyYE/view) |
| [第 4 章 电力电量平衡与新能源消纳](./ch04-power-energy-balance) | 电力平衡与电量平衡方程、四类代表水文年、六类系统容量组成与三类备用、各电源在负荷曲线上的工作位置、低谷调峰约束、机组组合（UC）与风电消纳能力六步量化流程 | [《05_电力电量平衡》PDF p.1–70](https://drive.google.com/file/d/1aTYmAUzOMaUG_Gst6OboYCZ9RYBdGujc/view) |
| [第 5 章 单母线电源扩建规划](./ch05-single-bus-gep) | 筛选曲线法（Screening Curve）与年利用小时数经济分界点、持续负荷曲线（LDC）、强迫停运率（FOR）与失负荷概率（LOLP / EENS）手算、单母线动态扩建整数规划、WASP-IV 架构与高比例风光时序生产模拟 | [《06_单母线电源扩建规划》PDF p.1–60](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view) |
| [第 6 章 多母线发电扩展规划](./ch06-multi-bus-gep) | 联络线阻塞与局部缺电机理、直流潮流（DC Power Flow）基本方程与 Garver 5 节点 6 线路逐项校核、区域功率灵敏度与 LP 扩建模型、过载两类处理策略及遗传算法（GA）离散机组选址 | [《07_多母线发电扩展规划》PDF p.1–72](https://drive.google.com/file/d/11qx4f0Hhqv-OlkqhNwvgLT8dK4zOIbBp/view) |
| [第 7 章 经济调度与最优潮流](./ch07-ed-and-opf) | 机组耗量二次特性与耗量微增率、等微增量准则与越限固定重算、计及网损的协调方程与惩罚因子、最优潮流（OPF / SCOPF）、两节点输电阻塞与节点边际电价（LMP）及市场出清机制 | [《08_经济调度与最优潮流》PDF p.1–27](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view) · [《09_新能源不确定性运行》PDF p.1](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view) |
| [第 8 章 新能源并网与不确定性运行](./ch08-uncertainty-operation) | 新能源反调峰与弱惯量系统冲击、凸优化基础、确定性备用、两阶段随机优化与日前/实时市场算例、单/两阶段鲁棒优化（RO）、机会约束（CCO）、VaR/CVaR 风险调度、上下界优化对比与多能灵活性资源 | [《09_新能源不确定性运行》PDF p.1–85](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view) |
| [第 9 章 电压与无功控制](./ch09-voltage-reactive-control) | 电压偏差、动态补偿与西葡停电 | [《电压与无功电力技术导则》PDF p.1–38](https://drive.google.com/file/d/1jUj8B6GEAF0CfCYIvo5SwRcI8ENMX0BF/view) |

- 考前系统复习与公式查验请直接使用 [期末核心公式与模型速查表](./exam-cheatsheet)，浓缩全课程 9 章核心定义、复利等值因子、电力电量平衡、筛选曲线与 LOLP、直流潮流与 LP 灵敏度、等微增量准则、网损协调方程、LMP、不确定性优化范式及电压与无功导则。

## 授课推荐参考书目

以下参考书目摘录自 [《00_课程导引与摸底思考》PDF p.4](https://drive.google.com/file/d/1Gw97W2ptjWA0MZ4nWW8au_O4Ie03emGN/view) 与 [《01_第1章_新能源电力系统基本概念》PDF p.54](https://drive.google.com/file/d/1P_Uoar-Q_HzcdHFOnwJXM_Vlv6m7JdU_/view)：

1. 刘纯、黄越辉、石文辉等，《新能源电力系统生产模拟》，北京：中国电力出版社，2019。
2. 王伟胜、何国庆等，《分布式新能源发电规划与运行技术》，北京：中国电力出版社，2019。
3. 王锡凡 主编，《电力系统规划基础》，西安：西安交通大学出版社，1994。
4. 夏道止 主编，《电力系统分析》（第二版），北京：中国电力出版社，2010。
5. 延伸阅读（光伏并网逆变器控制）：张兴、曹仁贤，《太阳能光伏并网发电及其逆变器控制》（第 3–4 章）。

## 授课课件完整索引（Google Drive 受限预览）

全部 11 份 2026 年授课课件均归档于 Google Drive「电气工程专业课资料 / 新能源电力系统规划与运行 / 01_课程课件」，仓库资料目录见 `sources/drive-catalog.md`。

| 序号 | 课件文件名 | PDF 页数 | 对应站点章节 | Google Drive 预览链接 |
| :---: | :--- | :---: | :--- | :--- |
| 00 | `00_课程导引与摸底思考.pdf` | 50 | [第 1 章](./ch01-foundations) | [《00_课程导引与摸底思考》PDF p.1–50](https://drive.google.com/file/d/1Gw97W2ptjWA0MZ4nWW8au_O4Ie03emGN/view) |
| 01 | `01_第1章_新能源电力系统基本概念.pdf` | 56 | [第 1 章](./ch01-foundations) | [《01_第1章_新能源电力系统基本概念》PDF p.1–56](https://drive.google.com/file/d/1P_Uoar-Q_HzcdHFOnwJXM_Vlv6m7JdU_/view) |
| 02 | `02_工程数据与净负荷.pdf` | 16 | [第 2 章](./ch02-net-load-and-forecasting) | [《02_工程数据与净负荷》PDF p.1–16](https://drive.google.com/file/d/18WDUXQTeJaV7_kXlYdzjVc4Cl_gfYObB/view) |
| 03 | `03_负荷预测.pdf` | 39 | [第 2 章](./ch02-net-load-and-forecasting) | [《03_负荷预测》PDF p.1–39](https://drive.google.com/file/d/1JMH5HYP3CZRL5Hf6rqui-Sa7eSdKRd06/view) |
| 04 | `04_电力系统经济学原理.pdf` | 102 | [第 3 章](./ch03-economics) | [《04_电力系统经济学原理》PDF p.1–102](https://drive.google.com/file/d/1dL7ddNDJTMWwPb1yl7k6lz_WGiiCgyYE/view) |
| 05 | `05_电力电量平衡.pdf` | 70 | [第 4 章](./ch04-power-energy-balance) | [《05_电力电量平衡》PDF p.1–70](https://drive.google.com/file/d/1aTYmAUzOMaUG_Gst6OboYCZ9RYBdGujc/view) |
| 06 | `06_单母线电源扩建规划.pdf` | 60 | [第 5 章](./ch05-single-bus-gep) | [《06_单母线电源扩建规划》PDF p.1–60](https://drive.google.com/file/d/1A6hSPcAkUfhiKJj_oPulOXp6T1USOGFY/view) |
| 07 | `07_多母线发电扩展规划.pdf` | 72 | [第 6 章](./ch06-multi-bus-gep) | [《07_多母线发电扩展规划》PDF p.1–72](https://drive.google.com/file/d/11qx4f0Hhqv-OlkqhNwvgLT8dK4zOIbBp/view) |
| 08 | `08_经济调度与最优潮流.pdf` | 27 | [第 7 章](./ch07-ed-and-opf) | [《08_经济调度与最优潮流》PDF p.1–27](https://drive.google.com/file/d/1CS4cXgyqeyBPYH1iXMchL6JpH0j-Ntb7/view) |
| 09 | `09_新能源不确定性运行.pdf` | 85 | [第 7 章](./ch07-ed-and-opf) · [第 8 章](./ch08-uncertainty-operation) | [《09_新能源不确定性运行》PDF p.1–85](https://drive.google.com/file/d/1nxiKJWttmLi7-Guu_wXSkSWGSDmwU4ES/view) |
| 10 | `10_电压与无功电力技术导则_动态补偿与西葡大停电.pdf` | 38 | [第 9 章](./ch09-voltage-reactive-control) | [《电压与无功电力技术导则》PDF p.1–38](https://drive.google.com/file/d/1jUj8B6GEAF0CfCYIvo5SwRcI8ENMX0BF/view) |
