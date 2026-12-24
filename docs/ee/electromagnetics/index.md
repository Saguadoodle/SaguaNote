# 工程电磁场

> 以第 0–4 章授课课件为主线，以杨尔滨、杨欢红、刘蓉晖《工程电磁场基础与应用（第 2 版）》补充推导。期末题型与复习顺序参考习题课和 2023 总复习。[教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 8–10 页（教材目录）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=8) · [《2023 电磁场总复习》 · 总复习](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) · [《工程电磁场课程教学习题课》 · 习题课](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view)

工程电磁场从场的局部关系和边界条件出发，计算导体、介质中的电位、电流和磁通，并由场得到电容、电导、电感、受力与功率。可先用第 -1 章夯实多重积分基础，再用第 0 章统一坐标和方向约定，再按静电、稳恒传导、稳恒磁场、时变耦合的次序学习。期末复习可先做计算题，再用速查表核对公式的适用条件和参考方向。

## 章节与资料索引

| 页面 | 学习内容 | 对应资料 |
| --- | --- | --- |
| [第 -1 章 高等数学基础](./ch-1-calculus-foundation) | 多重积分、环量与通量 | [课件《绪论与矢量分析》 · PDF 第 9–15 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=9) |
| [第 0 章 绪论与矢量分析](./ch00-vector-analysis) | 坐标微元、场的微分算子与积分定理 | [课件《绪论与矢量分析》 · PDF 第 8–45 页](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view#page=8) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 284–292 页（附录一，印刷页 274–282）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=284) |
| [第 1 章 静电场](./ch01-electrostatics) | 高斯面、介质界面、镜像、电轴、电容和力 | [课件《静电场（一）》 · PDF 第 3–79 页](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view#page=3) · [课件《静电场（二）》 · PDF 第 1–54 页](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view#page=1) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 11–83 页（第 1 章，印刷页 1–73）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=11) |
| [第 2 章 恒定电场](./ch02-steady-electric-field) | 连续性、静电比拟、漏电导及接地 | [课件《恒定电场》 · PDF 第 3–26 页](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view#page=3) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 84–111 页（第 2 章，印刷页 74–101）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=84) |
| [第 3 章 恒定磁场](./ch03-magnetostatics) | 安培环路、磁化与磁位、磁场镜像、电感与力 | [课件《恒定磁场》 · PDF 第 3–72 页](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view#page=3) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 112–159 页（第 3 章，印刷页 102–149）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=112) |
| [第 4 章 时变电磁场](./ch04-time-varying-fields) | 感应与全电流、麦克斯韦方程、功率守恒和波动 | [课件《时变电磁场》 · PDF 第 2–37 页](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view#page=2) · [教材《工程电磁场基础与应用（第 2 版）》 · PDF 第 160–191 页（第 4 章，印刷页 150–181）](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=160) |
| [期末核心公式与定理速查表](./exam-cheatsheet) | 坐标算子、四类场、几何公式和符号检查 | [《2023 电磁场总复习》 · 四部分复习提纲](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) |
| [期末总复习与典型习题精解](./exercises-and-review) | 四条复习主线与 14 道分步题 | [《工程电磁场课程教学习题课》 · 各章例题](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view) · [《2023 电磁场总复习》 · 四部分复习提纲](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) |

## Google Drive 资料

各链接指向 Google Drive 受限预览。课件页码按 PDF 自第一页起计，投影片页脚仅保留为原图标记。高清教材正文的 PDF 页码等于印刷页码加 10。课内顺序以授课课件为准，教材和 PPT 用于补充相应内容。

| 分类 | 文件 | 范围 |
| --- | --- | --- |
| 01 课程课件 | [00_第0章_绪论与矢量分析.pdf](https://drive.google.com/file/d/19z8QMl65_UrP7e-Sh5pz1xWimR0PhCyQ/view) | 45 页 |
| 01 课程课件 | [01-1_第1章_静电场_真空介质与边界条件.pdf](https://drive.google.com/file/d/1-0Y9QZqEck82qhRpZWPDhTrbQ8mDPoyK/view) | 79 页 |
| 01 课程课件 | [01-2_第1章_静电场_镜像法电容与能量力.pdf](https://drive.google.com/file/d/1dI3VEfCjzcFRUYF29Z_ekv5XEXmBet-1/view) | 66 页 |
| 01 课程课件 | [02_第2章_恒定电场.pdf](https://drive.google.com/file/d/11D7bnPnVoSM6lzCb3m11NcXloDuMyEmI/view) | 29 页 |
| 01 课程课件 | [03_第3章_恒定磁场.pdf](https://drive.google.com/file/d/12HI-9-2sFf28i7iUD-Pwzt8Dgwj9hyOd/view) | 81 页 |
| 01 课程课件 | [04_第4章_时变电磁场.pdf](https://drive.google.com/file/d/1I6XBHFcZAyPTFRS11lm3R2_IhzSuiC90/view) | 48 页 |
| 02 参考教材 | [教材_工程电磁场基础与应用_第2版_高清版_杨尔滨杨欢红.pdf](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view) | 313 页，正文引用采用此版本 |
| 02 参考教材 | [教材_工程电磁场基础与应用_杨欢红.pdf](https://drive.google.com/file/d/1uCdREPbBM1TEnJ21DdLL41WDw2KsjbMb/view) | 313 页，原存档版 |
| 03 作业与题库 | [01_工程电磁场课程教学习题课.ppt](https://drive.google.com/file/d/1oSqJivkKcnB2byF-xq6qpOUUIR434m4m/view) | 杨尔滨习题课，按原章节和例题号定位 |
| 03 作业与题库 | [02_2023电磁场总复习.ppt](https://drive.google.com/file/d/1WeAYTJEux5ljKMoS3iuYronI2gy0FDEz/view) | 四部分期末总复习，按专题定位 |

## 本地教材切分

在仓库根目录运行。示例先核对 PDF 页数和书签，然后将第 4 章（印刷页 150–181，含章末习题）切到本地资料目录。若 PDF 没有嵌入书签，可用[教材目录的 PDF 第 9 页](https://drive.google.com/file/d/1SNMBct_nbO_ksySrOmdNw1TVIj0bzEZw/view#page=9)核对起止页。

~~~sh
python3 scripts/split_pdf.py toc sources/raw/electromagnetics/textbook_new.pdf
python3 scripts/split_pdf.py slice sources/raw/electromagnetics/textbook_new.pdf \
  --start 160 --end 191 --out sources/chapters/electromagnetics/ch04.pdf
~~~
