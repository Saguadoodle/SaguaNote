# 电力系统分析 · 课程概览

> **主教材**：《电力系统分析基础（韦钢）》（146.6 MB，存于 Google Drive & 本地 `sources/raw/`）  
> **关联教材**：《电力系统分析的计算机算法（邱晓燕、刘天琪、黄媛）》（43.9 MB）

## 大教材章节精要的资料查阅

由于主教材体积较大，学到某一章时先用本仓库内置脚本查看目录书签并切出单章小 PDF（不入 Git）：

```bash
# 查看全书目录与页码
python3 scripts/split_pdf.py toc sources/raw/power-system-analysis/电力系统分析基础_韦钢.pdf

# 切出指定章节（示例）
python3 scripts/split_pdf.py slice sources/raw/power-system-analysis/电力系统分析基础_韦钢.pdf \
  --start 15 --end 50 --out sources/chapters/psa-ch01.pdf
```

## 核心知识模块（待按教材目录对齐补全）

| 模块 | 核心内容 | 状态 |
| :--- | :--- | :---: |
| 01 电力系统基本概念与元件等值电路 | 线路 $\Pi$ 型等值、双/三绕组变压器、标幺值归算 | 待整理 |
| 02 简单电力网络潮流计算 | 电压降落、功率损耗、开式网/闭式网手算潮流 | 待整理 |
| 03 复杂电力系统计算机潮流计算 | 节点导纳矩阵 $Y$、PQ/PV/平衡节点、牛顿-拉夫逊法与 PQ 分解法 | 待整理 |
| 04 有功功率平衡与频率调整 | 一次调频、二次调频、频率静态特性 | 待整理 |
| 05 无功功率平衡与电压调整 | 变压器分接头选择、并联补偿与调压措施 | 待整理 |
| 06 电力系统对称与不对称短路 | 对称分量法、正负零序网、边界条件 | 待整理 |
| 07 电力系统稳定性 | 静态稳定、暂态稳定、等面积定则 | 待整理 |

## 专题与实验入口
- [期末核心公式与潮流速查](/ee/power-system-analysis/exam-cheatsheet)
- [ETAP 仿真与潮流实验笔记](/ee/power-system-analysis/etap-labs)
