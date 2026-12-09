---
task_id: 2026-12-10-upgrade-to-saguanote-multi-domain
title: 升级更名为 SaguaNote 并重构为多领域个人学习知识库（电气工程 + 英语学习）
status: APPROVED
owner: user
branch: main
updated_at: 2026-12-10
---

# 升级更名为 SaguaNote 并重构为多领域个人学习知识库（电气工程 + 英语学习）

## 1. 背景与目标（Goal）
- **要解决什么问题**：
  - 项目原定位为单一的电气工程专业课站点（`SaguaVolt`），但实际将作为长期管理全部个人学习笔记与资料的统一知识库，需更名为 **`SaguaNote`**，并在信息架构上从单学科升级为可扩展的多领域体系（当前先设立「电气工程」与「英语学习（雅思 / GRE）」两个均等的一级领域板块）。
- **本次目标**：
  1. 将仓库内全部项目标识（`package.json`、站点配置、工作流、文档与规则）从 `SaguaVolt` 完整更名为 `SaguaNote`（本地目录已提前重命名为 `~/Documents/GitHub/SaguaNote`）；
  2. 将现有电气工程各专业课归入统一的 `/ee/` 一级领域下，完整保留已有数字电子技术第 1~6 章「章节精要」、原图、Drive 出处链接、作业解析、电机学与电力系统分析内容，且各学科地位保持均等；
  3. 新增「英语学习」（`/english/`）一级领域板块，建立规范的「雅思（IELTS）」与「GRE」子目录框架及配套学习模板；
  4. 同步修复上一轮 Review 的两项细微排版问题（移除 `siteTitle` 前导空格；优化打印 PDF 中短首列表格不发生竖排折行）；
  5. 完成本地 `npm run docs:build`（含 `VITEPRESS_BASE=/SaguaNote/` 模拟 GitHub Pages 路径）及 PDF 导出端到端校验。
- **非目标（Non-Goals）**：
  - 本次不填充具体雅思或 GRE 真题/词汇长文内容，仅建立清晰、学术、可直接扩展的目录框架、备考结构总览与专用笔记模板；
  - 不改动已完成的数字电子技术第 1~6 章正文内容与 48 张图片（仅同步更新必要的站内链接路径）；
  - 未经用户明确授权不执行 `git push`。

## 2. 验收标准（Acceptance Criteria）
> 每条必须客观、可核查。
- [x] AC-1: 项目核心配置与文档（`package.json`、`docs/.vitepress/config.mts`、`.github/workflows/deploy.yml`、`README.md`、`AGENTS.md`、`docs/index.md`、`sources/drive-catalog.md`、`scripts/split_pdf.py`）已全面更名为 `SaguaNote`（历史计划文件 `plans/2026-12-10-saguavolt-refactor-and-de-ch1-6.md` 作为历史记录保持不动）；`docs/.vitepress/config.mts` 中 `siteTitle` 为 `'SaguaNote'`，无多余前导空格。
- [x] AC-2: 电气工程全部课程已完整迁移至 `docs/ee/`（`docs/ee/index.md`、`docs/ee/digital-electronics/`、`docs/ee/electric-machinery/`、`docs/ee/power-system-analysis/`、`docs/ee/others/`），旧顶层课程目录已清理，且全站所有站内链接（导航栏、侧边栏、正文内链）均指向新的 `/ee/...` 路径，零死链。
- [x] AC-3: 新增 `docs/english/` 英语学习一级领域板块，包含：
  - `docs/english/index.md`（英语学习总览，IELTS 与 GRE 地位均等）
  - `docs/english/ielts/`（`index.md`、`listening.md`、`reading.md`、`writing.md`、`speaking.md`）
  - `docs/english/gre/`（`index.md`、`verbal.md`、`quantitative.md`、`analytical-writing.md`）
  - `docs/templates/english-study-template.md`（英语专项学习笔记模板）
- [x] AC-4: 首页 `docs/index.md` 与顶栏导航 `nav` 按一级领域（**电气工程**、**英语学习**）均等展示，全站延续严谨学术语言风格与零装饰性 emoji 规范。
- [x] AC-5: `docs/.vitepress/theme/custom.css` 已优化打印样式中表格短首列（如 2~4 字表头/首列）排版，避免导出 PDF 时出现逐字竖排折行。
- [x] AC-6: 本地分别运行 `npm run docs:build` 与 `VITEPRESS_BASE=/SaguaNote/ npm run docs:build` 均退出 0、无死链、所有图片引用有效；抽检导出 `/ee/digital-electronics/ch04-combinational-logic` 与 `/english/` 的 PDF 到 `exports/` 确认排版正常；`git status -uall` 确认 `sources/raw/`、`sources/chapters/`、`exports/` 仍被 `.gitignore` 严格忽略。

## 3. 实施步骤（Execution Plan）
> 按依赖顺序拆分为原子步骤，每步写清目标文件、改动要点和验证方式。

- [x] **Step 1: 全仓标识更名为 `SaguaNote` 与规则文档升级**
  - **涉及文件**：
    - `package.json`（更新 `name` 为 `saguanote` 与 `description`）
    - `.github/workflows/deploy.yml`（更新 workflow 名称为 `Deploy SaguaNote to GitHub Pages`）
    - `README.md`、`AGENTS.md`、`sources/drive-catalog.md`、`scripts/split_pdf.py`（描述文本）
  - **改动要点**：
    1. 将定位升级为“个人多领域学习知识库（当前包含电气工程专业课与英语学习）”；
    2. 在 `AGENTS.md` 中补充多领域目录约定（`docs/ee/` 电气工程、`docs/english/` 英语学习及未来扩展域规则），保留所有既有的学术语言、去 emoji、版权隔离、原图裁剪与 Drive 出处链接规范。
  - **验证方式**：`rg -n "SaguaVolt|saguavolt" --glob '!plans/2026-12-10-saguavolt-*' --glob '!package-lock.json'` 无残留。

- [x] **Step 2: 将电气工程目录迁移至 `docs/ee/` 并更新全站内链**
  - **涉及文件**：
    - `docs/ee/index.md`（新增：电气工程领域总览，平权列出各专业课与扩展课入口）
    - `docs/ee/digital-electronics/`（从 `docs/digital-electronics/` 迁入）
    - `docs/ee/electric-machinery/`（从 `docs/electric-machinery/` 迁入）
    - `docs/ee/power-system-analysis/`（从 `docs/power-system-analysis/` 迁入）
    - `docs/ee/others/`（从 `docs/others/` 迁入）
  - **改动要点**：
    1. 完整移动四个课程目录至 `docs/ee/`，删除旧顶层目录；
    2. 保留 `docs/public/images/digital-electronics/` 现有图片路径不动（保证 48 张图引用零破坏）；
    3. 扫描并更新迁移文件中的所有绝对站内链接（如 `/digital-electronics/` → `/ee/digital-electronics/`，`/electric-machinery/` → `/ee/electric-machinery/`，`/power-system-analysis/` → `/ee/power-system-analysis/`，`/others/` → `/ee/others/`）。
  - **验证方式**：`rg -n "\]\(/(digital-electronics|electric-machinery|power-system-analysis|others)" docs/` 无旧路径残留。

- [x] **Step 3: 搭建「英语学习」（雅思 IELTS / GRE）板块与专项模板**
  - **涉及文件**：
    - `docs/english/index.md`
    - `docs/english/ielts/index.md`、`listening.md`、`reading.md`、`writing.md`、`speaking.md`
    - `docs/english/gre/index.md`、`verbal.md`、`quantitative.md`、`analytical-writing.md`
    - `docs/templates/english-study-template.md`
  - **改动要点**：
    1. 采用严谨、简洁、学术化的手册风格（0 装饰性 emoji），梳理雅思四科（Listening / Reading / Writing / Speaking）与 GRE 三科（Verbal / Quantitative / Analytical Writing）的标准考察维度、题型框架、评分重点与后续笔记归档结构；
    2. 编写 `docs/templates/english-study-template.md`，覆盖核心学术词汇/同义替换、长难句结构剖析、写作论证框架与错题复盘的标准 Markdown 结构。
  - **验证方式**：检查所有新增 `.md` 文件语法与内部链接完整，无装饰性 emoji。

- [x] **Step 4: 更新首页、VitePress 多领域导航/侧边栏与打印样式优化**
  - **涉及文件**：
    - `docs/index.md`
    - `docs/.vitepress/config.mts`
    - `docs/.vitepress/theme/custom.css`
  - **改动要点**：
    1. `docs/index.md` 更新为 `SaguaNote` 多领域首页，按「电气工程」「英语学习」两大核心板块及「编写模板」清晰展示，无偏颇排序；
    2. `docs/.vitepress/config.mts`：
       - `title: 'SaguaNote'`、`siteTitle: 'SaguaNote'`（无前导空格）、更新 `description`；
       - `nav` 设为：`总览`、`电气工程`（下拉：学科总览、数字电子技术、电机学、电力系统分析、其他专业课）、`英语学习`（下拉：板块总览、雅思 IELTS、GRE）、`编写模板`（含新增的英语专项模板）；
       - `sidebar` 按 `/ee/`、`/ee/digital-electronics/`、`/ee/electric-machinery/`、`/ee/power-system-analysis/`、`/ee/others/`、`/english/`、`/english/ielts/`、`/english/gre/`、`/templates/` 精细配置，确保进入任一板块都有清晰侧边栏且可便捷返回领域总览；
       - 保留现有中文相邻字 + 英文整词的 `miniSearch` 分词配置。
    3. `docs/.vitepress/theme/custom.css`：在 `@media print` 下为表格表头和短首列增加合理最小宽度/防单字竖排折行控制（如 `th { white-space: nowrap; }` 或首列 `min-width: 4.5em` 且在长列保持正常自动换行），修复上一轮 Review 中「任务」竖排折行问题。
  - **验证方式**：检查 `config.mts` 全部路由与实际文件一一对应。

- [x] **Step 5: 本地双路径构建、链接审计与 PDF 导出端到端校验**
  - **涉及文件**：
    - `exports/`（仅本地校验产物，已 `.gitignore`）
  - **改动要点**：
    1. 运行 `npm run docs:build` 与 `VITEPRESS_BASE=/SaguaNote/ npm run docs:build`；
    2. 核查生成静态产物中的所有站内链接、图片引用、Drive 链接无损坏；
    3. 运行 `./scripts/export_pdf.sh /ee/digital-electronics/ch04-combinational-logic exports/SaguaNote-数电第04章-校验.pdf` 与 `./scripts/export_pdf.sh /english/ exports/SaguaNote-英语学习总览-校验.pdf`，验证 PDF 排版与第 4 章表格首列无竖排折行；
    4. 检查 `git status -uall` 确认 `.gitignore` 合规且未误提交大 PDF。
  - **验证方式**：两次构建退出 0，PDF 成功生成并通过渲染核对，`rg` 确认无禁用词、无装饰性 emoji、无旧路径残留。

## 4. 约束与边界（Constraints & Guardrails）
- **禁止修改**：
  - 不得修改历史计划文件 `plans/2026-12-10-saguavolt-refactor-and-de-ch1-6.md`；
  - 不得将 `sources/raw/`、`sources/chapters/` 或 `exports/` 提交至 Git；
  - 不得破坏现有 48 张数电图片的正常展示与 65 处 Google Drive 出处链接。
- **技术与规范要求**：
  - 严格延续学术化表达与零装饰性 emoji 规范；
  - 保留 `deploy.yml` 中使用 `${{ github.event.repository.name }}` 动态设置 `VITEPRESS_BASE` 的机制，确保未来推至 `SaguaNote` 仓库即可自动部署。
- **工作流与 Git 规则**：
  - 严格先在本地完成测试验证，未经用户明确授权不得执行 `git push`。

## 5. 待确认问题（Open Questions）
> 已由用户明确规划并全权授权执行，无未决问题（2026-12-10）。

---

## 6. 执行记录（Execution Log — 由 `codex` 填写）
> 每次执行或返工追加一轮记录，不覆盖历史。

### Run 1（2026-12-10）

- 更名并更新定位：修改 `package.json`、`package-lock.json`、`.github/workflows/deploy.yml`、`README.md`、`AGENTS.md`、`sources/drive-catalog.md`、`scripts/split_pdf.py`。同步更新锁文件的两个包名字段，依赖版本未变。部署仍按 GitHub 仓库名设置 `VITEPRESS_BASE`。
- 课程迁移：迁入 `docs/ee/` 的四个课程目录共 19 篇文档，并新增 `docs/ee/index.md`。本地基线对比确认原课程文件仅变更必要的站内路由，48 张图片及历史计划的 SHA-256 均一致。`scripts/export_pdf.sh` 同步更新用法中的路由，并去掉成功提示中的装饰性字符。
- 英语学习与站点布局：新增 `docs/english/` 的 10 篇页面和 `docs/templates/english-study-template.md`。雅思部分以 Academic 为范围，GRE 部分以 General Test 为范围，考试结构与评分引用各自主办方说明。更新 `docs/index.md`、`docs/.vitepress/config.mts` 和 `docs/.vitepress/theme/custom.css`。35 个导航路由均存在对应源文件，保留原搜索分词，打印时首列最小宽度为 `4.5em`。
- 构建：`npm run docs:build` 和 `VITEPRESS_BASE=/SaguaNote/ npm run docs:build` 均退出 0，无死链或构建错误。两者均出现 Rollup 的部分分块超过 500 kB 提示。审计完子路径产物后再次运行根路径构建，以匹配导出脚本的静态服务路径。
- 产物审计：对两套构建产物运行本地临时 HTML 审计脚本（`python3 /tmp/saguanote-20261210-audit.py /` 与 `python3 /tmp/saguanote-20261210-audit.py /SaguaNote/`），各扫描 36 个 HTML 页并解析 1,341 个本地引用（含锚点与静态资源），覆盖全部 48 张原图。65 处 Drive 链接按页面与迁移前逐条比对，URL、顺序及受限预览格式均一致；Drive 文件的远端访问权限未重新验证。
- PDF：首次在受限环境运行下列两条命令时，Chrome 以 `Abort trap: 6` 退出，两条命令分别返回 134。经本地权限审核后使用原有 Chrome 打印参数重跑，两条均退出 0。用 macOS PDFKit / Core Graphics 将两份 PDF 的 8 页全部渲染并逐页核查；第 4 章共 7 页，英语学习总览共 1 页。第 4 章首表的「任务」「分析」「设计」各占单行，长列正常换行。
  - `./scripts/export_pdf.sh /ee/digital-electronics/ch04-combinational-logic exports/SaguaNote-数电第04章-校验.pdf`
  - `./scripts/export_pdf.sh /english/ exports/SaguaNote-英语学习总览-校验.pdf`
- 其他检查：`bash -n scripts/export_pdf.sh`、`python3 -m py_compile scripts/split_pdf.py` 均通过。按步骤原样运行旧品牌检索时，当前计划因保留背景、验收条件和检索命令本身而命中；排除计划记录后，含隐藏配置在内的现行项目文件无旧品牌、旧页面路由或装饰性 emoji。第 1、2、7 节和历史计划保留原文。
- 交接：`git status -uall` 与 `git check-ignore -v` 确认 `sources/raw/`、`sources/chapters/`、`exports/` 均被忽略，`git ls-files` 在这三个目录中无条目。当前 Git 仓库尚无提交，改动在本地工作树，未暂存、提交或推送。评审时可复核两个部署路径及 `exports/` 的两份抽检 PDF。

---

## 7. 审查记录（Review Log — 由 `agy` 填写）
> 每次审查追加一轮记录，问题按严重级别编号，便于 `codex` 逐项修复。

### Review Round 1（2026-12-10）
- **审查结论**：`APPROVED`
- **核对摘要**：
  - 独立扫描全仓 35 篇 Markdown 与配置/脚本文件，排除历史计划后无 `SaguaVolt/saguavolt` 残留，无禁用非学术词，无装饰性 emoji；`siteTitle` 为 `'SaguaNote'` 无前导空格（AC-1、AC-4 达成）。
  - 确认 4 个旧顶层课程目录均已迁至 `docs/ee/` 且无旧路径链接残留；48 张图片与 65 处 Google Drive 预览链接全部保留且无缺失（AC-2 达成）。
  - 抽读 `docs/english/index.md`、`ielts/index.md`、`gre/index.md` 及 `docs/templates/english-study-template.md`，IELTS（Academic）与 GRE（General Test）结构清晰、附官方评分参考链接、风格学术克制（AC-3 达成）。
  - 视觉核查 `exports/SaguaNote-数电第04章-校验.pdf`（7 页）与 `exports/SaguaNote-英语学习总览-校验.pdf`（1 页），第 4 章首表「任务」「分析」「设计」均保持单行无竖排折行，图片、公式与图注清晰完整（AC-5 达成）。
  - 独立复跑根路径 `npm run docs:build` 与子路径 `VITEPRESS_BASE=/SaguaNote/ npm run docs:build` 均退出 0；`git status -uall` 确认 `sources/raw/`、`sources/chapters/`、`exports/` 均未进入 Git 追踪（AC-6 达成）。
- **问题清单**：无 `[Blocker]`、无 `[Suggestion]`。
