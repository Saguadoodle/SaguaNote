<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/readme-banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/readme-banner-light.svg">
    <img alt="SaguaNote · 电气工程、英语学习与读书笔记" src=".github/assets/readme-banner-light.svg" width="960">
  </picture>
</p>

<p align="center">
  <a href="https://saguadoodle.github.io/SaguaNote/"><img alt="GitHub Pages 在线站" src="https://img.shields.io/badge/GitHub%20Pages-在线站-526840?labelColor=37483E&amp;style=flat"></a>
  <a href="CHANGELOG.md"><img alt="版本 v1.16.0" src="https://img.shields.io/badge/Version-v1.16.0-796334?labelColor=37483E&amp;style=flat"></a>
  <a href="https://github.com/Saguadoodle/SaguaNote/actions/workflows/deploy.yml"><img alt="GitHub Actions 部署状态" src="https://github.com/Saguadoodle/SaguaNote/actions/workflows/deploy.yml/badge.svg?branch=main"></a>
  <a href="package.json"><img alt="VitePress 与 MathJax 3" src="https://img.shields.io/badge/VitePress-MathJax%203-416961?labelColor=37483E&amp;style=flat"></a>
  <img alt="知识库规模 103 篇文档与 538 张配图" src="https://img.shields.io/badge/知识库-103%20页%20%2F%20538%20图-6F5A70?labelColor=37483E&amp;style=flat">
</p>

<p align="center">
  <a href="https://saguadoodle.github.io/SaguaNote/">在线阅读</a>
  · <a href="https://saguadoodle.github.io/SaguaNote/ee/">电气工程</a>
  · <a href="https://saguadoodle.github.io/SaguaNote/english/ielts/">雅思 IELTS</a>
  · <a href="https://saguadoodle.github.io/SaguaNote/english/gre/#gre-考纲词库体系">GRE 考纲词库</a>
  · <a href="CHANGELOG.md">更新日志</a>
</p>

SaguaNote 是一座面向课程学习、考试复习与书籍精读的个人知识库，收录上海电力大学电气工程及其自动化专业课程笔记、雅思学术类与 GRE General Test 备考资料，以及读书笔记与编写模板。

## 设计特色

<table aria-label="SaguaNote 设计特色">
  <tbody>
    <tr>
      <td width="50%">
        <strong>同一源稿，三种用法</strong><br>
        Markdown 与 LaTeX 支持网页查阅、编辑器预览和 PDF 打印，公式由 MathJax 3 渲染。
      </td>
      <td width="50%">
        <strong>Everforest 学院视觉</strong><br>
        浅色与深色主题共享八角纹章和语义高亮，7 类功能按键区分章节、引用、自测等阅读操作。
      </td>
    </tr>
    <tr>
      <td>
        <strong>课程资料逐处溯源</strong><br>
        以授课课件、指定教材为依据，局部配图标注出处。538 张配图中，491 张带有 240 DPI 元数据。
      </td>
      <td>
        <strong>中文检索与折叠自测</strong><br>
        可全文搜索知识点与公式，也可从徽标打开全站导航。词库自测折叠答案，便于主动回忆。
      </td>
    </tr>
  </tbody>
</table>

## 界面实景

**站点首页** · 三大领域入口与全站搜索

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/preview-dark.png">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/preview-light.png">
    <img alt="SaguaNote 首页，含搜索与电气工程、英语学习、读书笔记入口" src=".github/assets/preview-light.png" width="960">
  </picture>
</p>

**工程电磁场** · 位移电流、麦克斯韦方程组与课件配图

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/preview-course-dark.png">
    <source media="(prefers-color-scheme: light)" srcset=".github/assets/preview-course-light.png">
    <img alt="工程电磁场第 4 章，包含位移电流公式、安培环路配图和章节目录" src=".github/assets/preview-course-light.png" width="960">
  </picture>
</p>

## 知识地图

### 电气工程

7 门专业课共 73 页、538 张配图。页数含各课程概览，学科总览另计。

| 课程 | 学习内容 | 页数 | 配图 | 入口 |
| --- | --- | ---: | ---: | --- |
| 数字电子技术 | 第 1–9 章精要、存储器、555 定时器、DAC 与 ADC、章末作业、20 类题型拆解、两份样卷逐题精讲与实验接线 | 14 | 173 | [在线](https://saguadoodle.github.io/SaguaNote/ee/digital-electronics/) · [源稿](docs/ee/digital-electronics/index.md) |
| 电机学 | 变压器、交流绕组、旋转电机、模拟卷与实验接线 | 10 | 25 | [在线](https://saguadoodle.github.io/SaguaNote/ee/electric-machinery/) · [源稿](docs/ee/electric-machinery/index.md) |
| 电力系统分析 | 元件建模、网络潮流、调频与调压、ETAP 对照实验 | 9 | 21 | [在线](https://saguadoodle.github.io/SaguaNote/ee/power-system-analysis/) · [源稿](docs/ee/power-system-analysis/index.md) |
| 电力电子技术 | 器件、整流、逆变与 PWM、直流斩波、交流变换与样卷 | 9 | 79 | [在线](https://saguadoodle.github.io/SaguaNote/ee/power-electronics/) · [源稿](docs/ee/power-electronics/index.md) |
| 新能源电力系统规划与运行 | 净负荷预测、电力经济、扩建规划、调度与优化、电压控制 | 12 | 122 | [在线](https://saguadoodle.github.io/SaguaNote/ee/renewable-planning/) · [源稿](docs/ee/renewable-planning/index.md) |
| 电力系统分析的计算机基础 | 网络建模、潮流、故障与稳定计算、综合自测 | 10 | 67 | [在线](https://saguadoodle.github.io/SaguaNote/ee/power-system-computing/) · [源稿](docs/ee/power-system-computing/index.md) |
| 工程电磁场 | 多重积分、矢量分析、静态与恒定场、时变场、公式速查与复习题 | 9 | 51 | [在线](https://saguadoodle.github.io/SaguaNote/ee/electromagnetics/) · [源稿](docs/ee/electromagnetics/index.md) |

### 英语学习

| 专项 | 规模 | 学习内容 |
| --- | --- | --- |
| [雅思 IELTS](docs/english/ielts/index.md) | 12 页 · 7,913 条词汇与短语 · 92 组自测 | 听读写说备考、剑桥真题索引、五份专项词库与口语 Part 2 笔记 |
| [GRE General Test](docs/english/gre/index.md) | 10 页 · 8,367 词 · 104 组词库自测 | 语文、数量与分析性写作，五层考纲词库，以及 [36 组 SE 同义词群与 60 个词根词缀](docs/english/gre/vocab-se-synonyms.md) |

### 读书笔记与编写模板

[读书笔记](docs/reading/index.md)用于归档书籍精读摘录、脉络梳理与延伸思考。

4 套编写模板涵盖[章节精要](docs/templates/chapter-note-template.md)、[期末速查](docs/templates/exam-cheatsheet-template.md)、[错题与实验记录](docs/templates/problem-lab-template.md)和[英语专项学习](docs/templates/english-study-template.md)。

## 本地使用与维护

<details>
<summary>仓库结构</summary>

| 路径 | 用途 |
| --- | --- |
| `docs/ee/`、`docs/english/`、`docs/reading/` | 电气工程课程笔记、英语备考笔记与读书笔记。 |
| `docs/templates/` | 章节精要（含多维度重点高亮用法示范）、期末速查表、错题与实验记录、英语专项学习笔记模板。 |
| `docs/.vitepress/`、`docs/public/images/` | 站点导航数据源、徽标下拉菜单组件、中文搜索、Everforest 主题与多维度高亮样式及页面配图。 |
| `sources/drive-catalog.md` | 资料目录与整理进度。 |
| `scripts/` | PDF 按章切分、插图裁剪及站点页面导出。 |
| `plans/`、`AGENTS.md`、`CHANGELOG.md` | 变更计划、协作规范和版本记录。 |
| `.github/workflows/deploy.yml` | GitHub Pages 构建及部署工作流。 |

```text
SaguaNote/
├── .github/            README 视觉资产与 Pages 部署工作流
├── docs/               站点文档
│   ├── .vitepress/      导航、主题与搜索
│   ├── ee/             电气工程课程
│   ├── english/        雅思与 GRE
│   ├── reading/        读书笔记
│   ├── templates/      编写模板
│   └── public/images/  课程配图
├── sources/            公开资料目录与本地受限缓存
├── scripts/            PDF 与配图处理
├── plans/              变更计划
├── AGENTS.md           协作规范
└── CHANGELOG.md        版本记录
```

</details>

<details>
<summary>本地预览与双路径构建</summary>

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

</details>

<details>
<summary>PDF 导出与资料处理</summary>

- 浏览器导出时，运行 `npm run docs:dev`，打开目标页面并在打印对话框中选择「另存为 PDF」。打印样式会隐藏导航栏和侧边栏。
- 命令行导出需要 macOS 上默认安装位置的 Google Chrome、Python 3 和 `curl`。先在根路径配置下构建，以便脚本直接从静态产物根目录加载页面与资源。

```bash
npm run docs:build
./scripts/export_pdf.sh /ee/digital-electronics/exam-cheatsheet exports/数字电子技术-期末速查表.pdf
```

使用 `python3 scripts/split_pdf.py --help` 查看书签索引和按 PDF 页序切分的方法。插图裁剪需要 `pypdfium2` 和 `Pillow`，参数见 `python3 scripts/extract_pdf_figure.py --help`。

</details>

<details>
<summary>资料优先级与版权</summary>

课程笔记优先依据授课课件（PPT/PDF），以指定主教材或课本补充定义、推导与适用条件，再使用作业汇编、题库、样卷、实验指导等辅助材料训练与复核。引用时标注资料名称及 PDF 页序、教材节号、图号或原题号。资料间有差异时，注明相应口径及适用条件。

原始课件与教材保存在受限的 Google Drive 和本地 `sources/raw/`。原件、按章切分的 `sources/chapters/`、本地 Drive 文件 ID 映射和 `exports/` 下的导出文件均应留在本地工作区或受限存储，并由 Git 忽略。站点公开内容限于原创整理和论证所需的局部插图，引用原资料使用受限预览链接，避免转载大段原文或提供原件下载直链。资料范围与协作细则见[资料索引](sources/drive-catalog.md)和[协作规范](AGENTS.md)。

</details>

<details>
<summary>版本与发布</summary>

| 版本级别 | 判定标准 |
| --- | --- |
| Patch `x.y.Z` | 兼容性修复，例如更正公式笔误、修复失效链接或排版问题。 |
| Minor `x.Y.0` | 向后兼容地增加章节、板块或工具功能。 |
| Major `X.0.0` | 作出不兼容变更，例如替换既有页面路径或修改脚本调用方式，导致旧链接或旧命令失效。 |

每次发布同步更新 `package.json`、`package-lock.json` 和 [CHANGELOG.md](CHANGELOG.md)，并为通过审查的发布提交创建同版本的附注 Git 标签，格式为 `vX.Y.Z`。发布前完成双路径构建与隐私检查，经审查和授权后推送发布提交及标签。

GitHub Actions 工作流监听 `main` 的推送，也可手动触发。工作流使用 `npm ci` 安装依赖，以仓库名设置 VitePress 子路径，并上传静态产物部署至 GitHub Pages。远端仓库的 Pages 构建与部署来源需配置为 GitHub Actions。工作流见[部署配置](.github/workflows/deploy.yml)。

</details>
