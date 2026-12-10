# SaguaNote

SaguaNote 是面向课程学习、考试复习与阅读沉淀的个人知识库，涵盖上海电力大学电气工程及其自动化专业课程、雅思学术类与 GRE General Test 备考资料，以及读书笔记三大一级板块。站点以 VitePress 发布，同一份 Markdown 与 LaTeX 源稿可用于网页查阅、编辑器预览和 PDF 打印。网页支持中文站内搜索、左上角徽标悬停全站导航浮层以及多维度学术重点高亮。

## 内容与建设进度

| 板块 | 当前内容 |
| --- | --- |
| [数字电子技术](docs/ee/digital-electronics/index.md) | 第 1–6 章精要涵盖数字逻辑、逻辑代数与卡诺图、逻辑门、组合逻辑、锁存器与触发器、时序逻辑，共有 25 道章末作业解析。课程配图共 48 张，分布于章节和样卷解析。另有期末公式速查、样卷解析与实验接线记录。第 7–9 章目前提供学习大纲。 |
| [电机学](docs/ee/electric-machinery/index.md) | 已完成绪论、变压器、交流绕组、同步电机、异步电机和直流电机 6 章精要，配有课程资料出处、局部原图、两份模拟卷解析、期末速查及实验接线。 |
| [电力系统分析](docs/ee/power-system-analysis/index.md) | 完成第 1–6 章章节精要，涵盖元件建模、开式与闭式网潮流、计算机潮流、调频及调压，含课件原图、例题解析、期末速查与 ETAP 对照实验。 |
| [电力电子技术](docs/ee/power-electronics/index.md) | 完成第 0–4 章章节精要，涵盖绪论、电力电子器件、可控整流与有源逆变、逆变电路与 PWM、直流斩波电路，配 46 张 240 DPI 原图、多维度重点高亮、典型例题及期末速查表。 |
| [新能源电力系统规划与运行](docs/ee/renewable-planning/index.md) | 完成第 1–8 章章节精要，涵盖基本概念、净负荷与预测、电力经济学、电力电量平衡、单/多母线电源扩建规划、经济调度、最优潮流及不确定性优化运行，配 46 张 240 DPI 原图、多维度重点高亮、典型算例及期末速查表。 |
| [电力系统分析的计算机基础](docs/ee/power-system-computing/index.md) | 第 1–6 章精要、期末复习课脉络与六道综合自测、核心公式与算法速查，配六章教材原图。 |
| [工程电磁场](docs/ee/electromagnetics/index.md) | 第 0–4 章精要、48 张 240 DPI 局部原图、公式与定理速查，以及 14 道期末复习题的分步解析。 |
| [雅思 IELTS](docs/english/ielts/index.md) | 四科备考与复盘、剑桥 C01–C21 真题索引、五份专项词库与折叠自测、写作题目与口语季题索引、个人 Part 2 笔记。 |
| [GRE](docs/english/gre/index.md) | 语文推理、数量推理和分析性写作三项均有题型或任务说明、评分与归档要点。 |
| [读书笔记](docs/reading/index.md) | 一级领域板块，用于归档专业课之外的书籍精读摘录、脉络梳理与延伸思考（待后续补充）。 |

## 仓库结构

| 路径 | 用途 |
| --- | --- |
| `docs/ee/`、`docs/english/`、`docs/reading/` | 电气工程课程笔记、英语备考笔记与读书笔记。 |
| `docs/templates/` | 章节精要（含多维度重点高亮用法示范）、期末速查表、错题与实验记录、英语专项学习笔记模板。 |
| `docs/.vitepress/`、`docs/public/images/` | 站点导航数据源、徽标下拉菜单组件、中文搜索、Everforest 主题与多维度高亮样式及页面配图。 |
| `sources/drive-catalog.md` | 资料目录与整理进度。 |
| `scripts/` | PDF 按章切分、插图裁剪及站点页面导出。 |
| `plans/`、`AGENTS.md`、`CHANGELOG.md` | 变更计划、协作规范和版本记录。 |
| `.github/workflows/deploy.yml` | GitHub Pages 构建及部署工作流。 |

## 本地预览与构建

在仓库根目录运行以下命令。GitHub Actions 使用 Node.js 22，本地可采用相同版本。

```bash
npm ci
npm run docs:dev
```

开发服务支持热更新。构建和预览静态产物可另开终端执行。

```bash
npm run docs:build
npm run docs:preview
```

静态文件生成于 `docs/.vitepress/dist/`。发布前还需验证 GitHub Pages 项目子路径。下列构建使用同一产物目录，后一次会覆盖前一次。

```bash
VITEPRESS_BASE=/SaguaNote/ npm run docs:build
```

## PDF 导出与资料处理

- 浏览器导出时，运行 `npm run docs:dev`，打开目标页面并在打印对话框中选择「另存为 PDF」。打印样式会隐藏导航栏和侧边栏。
- 命令行导出需要 macOS 上默认安装位置的 Google Chrome、Python 3 和 `curl`。先在根路径配置下构建，以便脚本直接从静态产物根目录加载页面与资源。

```bash
npm run docs:build
./scripts/export_pdf.sh /ee/digital-electronics/exam-cheatsheet exports/数字电子技术-期末速查表.pdf
```

使用 `python3 scripts/split_pdf.py --help` 查看书签索引和按 PDF 页序切分的方法。插图裁剪需要 `pypdfium2` 和 `Pillow`，参数见 `python3 scripts/extract_pdf_figure.py --help`。

## 资料优先级与版权

课程笔记优先依据授课课件（PPT/PDF），以指定主教材或课本补充定义、推导与适用条件，再使用作业汇编、题库、样卷、实验指导等辅助材料训练与复核。引用时标注资料名称及 PDF 页序、教材节号、图号或原题号。资料间有差异时，注明相应口径及适用条件。

原始课件与教材保存在受限的 Google Drive 和本地 `sources/raw/`。原件、按章切分的 `sources/chapters/`、本地 Drive 文件 ID 映射和 `exports/` 下的导出文件均应留在本地工作区或受限存储，并由 Git 忽略。站点公开内容限于原创整理和论证所需的局部插图，引用原资料使用受限预览链接，避免转载大段原文或提供原件下载直链。资料范围与协作细则见[资料索引](sources/drive-catalog.md)和[协作规范](AGENTS.md)。

## 版本与发布

| 版本级别 | 判定标准 |
| --- | --- |
| Patch `x.y.Z` | 兼容性修复，例如更正公式笔误、修复失效链接或排版问题。 |
| Minor `x.Y.0` | 向后兼容地增加章节、板块或工具功能。 |
| Major `X.0.0` | 作出不兼容变更，例如替换既有页面路径或修改脚本调用方式，导致旧链接或旧命令失效。 |

每次发布同步更新 `package.json`、`package-lock.json` 和 [CHANGELOG.md](CHANGELOG.md)，并为通过审查的发布提交创建同版本的附注 Git 标签，格式为 `vX.Y.Z`。发布前完成双路径构建与隐私检查，经审查和授权后推送发布提交及标签。

GitHub Actions 工作流监听 `main` 的推送，也可手动触发。工作流使用 `npm ci` 安装依赖，以仓库名设置 VitePress 子路径，并上传静态产物部署至 GitHub Pages。远端仓库的 Pages 构建与部署来源需配置为 GitHub Actions。工作流见[部署配置](.github/workflows/deploy.yml)。
