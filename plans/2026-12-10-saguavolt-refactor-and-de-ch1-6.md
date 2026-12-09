---
task_id: 2026-12-10-saguavolt-refactor-and-de-ch1-6
title: SaguaVolt 学术化规范重构与数字电子技术第 1~6 章「章节精要」建设
status: APPROVED
owner: user
branch: main
updated_at: 2026-12-10
---

# SaguaVolt 学术化规范重构与数字电子技术第 1~6 章「章节精要」建设

## 1. 背景与目标（Goal）
- **要解决什么问题**：
  1. 初版 SaguaVolt 骨架存在非学术化修辞（如“交叉透视”“黄金法则”“秒杀”“首发急件”）、过多 emoji 以及将“数字电子技术”特殊标注为急件的问题，不符合严谨、均等的学科知识库定位；
  2. 数字电子技术第 7~9 章尚未授课，主页中的“重要资料缺口提醒”警示框需移除；
  3. “一轮精学”需更名为**「章节精要」**，且第 1~6 章目前仅为占位骨架，尚未融合课件 PDF、康华光第 7 版教材精华、关键原图截取、原出处超链接引用及作业汇编题目。
- **本次目标**：
  1. 建立严谨、官方、学术化的全站文案与排版规范，所有学科在架构与展示上地位均等，移除装饰性 emoji 与营销式修辞；
  2. 全站统一将“一轮精学”更名为**「章节精要」**，并同步更新导航、模板与 `AGENTS.md`；
  3. 以《数字电子技术》第 1~6 章作为首个完整内容建设范本，融合课件 PDF + 康华光第 7 版教材精华 + `数字电子技术_作业题汇编.pdf` + `组合逻辑电路练习.pdf`，完整涵盖重点概念、重要公式与推导、关键原图高清裁剪插图及可跳转 Google Drive 原文件的出处超链接；
  4. 通过本地 VitePress 构建与 PDF 导出验证，确保网页查阅、全文搜索与 PDF 排版均无异常。
- **非目标（Non-Goals）**：
  - 本次不填充数字电子技术第 7~9 章正文（仅保留章节大纲入口，客观注明待后续授课补充材料）；
  - 本次不展开电机学、电力系统分析的逐章正文编写（仅同步完成语言学术化、均等化与去 emoji 改造）；
  - 未经用户明确授权不执行 `git push`。

## 2. 验收标准（Acceptance Criteria）
> 每条必须客观、可核查。
- [x] AC-1: 全站（`docs/`、`AGENTS.md`、`README.md`、`sources/drive-catalog.md`）无“首发急件”“急件”“P0”“优先进入”“交叉透视”“黄金法则”“秒杀”“必杀”“神器”“明牌”“送分”“攻坚”等非学术化或营销式修辞；导航栏、侧边栏、表格与正文中装饰性 emoji 已全部清理。
- [x] AC-2: 首页与各科入口中，数字电子技术、电机学、电力系统分析地位完全均等；`docs/digital-electronics/index.md` 中关于第 7~9 章的“重要资料缺口提醒”警示框已移除，第 7~9 章仅客观标注“待授课后补充”。
- [x] AC-3: 原“一轮精学”已在侧边栏、首页、模板、各科目录与 `AGENTS.md` 中统一替换为**「章节精要」**。
- [x] AC-4: `docs/digital-electronics/ch01-logic-intro.md` 至 `ch06-sequential-logic.md` 六章正文均已基于对应课件 PDF 与康华光《电子技术基础（数字部分）第 7 版》完整编写，覆盖各章核心概念、全部重要公式及推导、对比表格与典型例题。
- [x] AC-5: 第 1~6 章关键知识点均已配置指向 Google Drive 原文件预览页（`https://drive.google.com/file/d/<FILE_ID>/view`）的超链接引用，并在链接文字中准确标注来源文件与页码/节号（例如 `[参见：第2章课件 p.14](https://drive.google.com/file/d/1HyeYBn5WXgGrfRMBA4IdnRTCcPOJz7IT/view)`）。
- [x] AC-6: 第 1~6 章及样卷解析中的关键原理图、逻辑框图、波形图与电路图均已从课件或教材高清裁剪并保存至 `docs/public/images/digital-electronics/`，页面引用路径全部有效且配有规范图注（注明教材/课件来源与页码）。
- [x] AC-7: `数字电子技术_作业题汇编.pdf` 中对应第 1~6 章的所有作业题均已按章完整归档至各章「本章作业与解析」小节，包含完整题干（含必要原题电路截图）与规范分步解答。
- [x] AC-8: `sources/raw/`、`sources/chapters/` 与 `exports/` 仍被 `.gitignore` 严格忽略，不进入 Git 追踪；本地运行 `npm run docs:build` 零报错、无死链；对至少 2 个含图章节及 `exam-cheatsheet` 运行 `./scripts/export_pdf.sh` 导出 PDF，确认图片、公式、表格排版完整清晰。

## 3. 实施步骤（Execution Plan）
> 按依赖顺序拆分为原子步骤，每步写清目标文件、改动要点和验证方式。

### 参考：数字电子技术 Google Drive 文件 ID 映射（用于出处超链接）
> 对应本地缓存均位于 `sources/raw/digital-electronics/`（已 `.gitignore`，不入库）。

| 本地文件名 | Google Drive 预览链接 |
| :--- | :--- |
| `数字电子技术教学大纲.pdf` | `https://drive.google.com/file/d/1854_WRNDSyCJkVxOqjj1-zddFe31OpQI/view` |
| `电子技术基础_数字部分_第7版.pdf` | `https://drive.google.com/file/d/1EO2OOosN7oFGEaCKpvSTPF8LhVWSCbDb/view` |
| `第1章 数字逻辑概论.pdf` | `https://drive.google.com/file/d/1zgXDcXziFZXV0ykHL7_hOnr4S2iadxSt/view` |
| `第2章 逻辑代数.pdf` | `https://drive.google.com/file/d/1HyeYBn5WXgGrfRMBA4IdnRTCcPOJz7IT/view` |
| `第3章 逻辑门电路.pdf` | `https://drive.google.com/file/d/1LgVEoMeoaQOJdKNGagl8kFU1oQAxfvda/view` |
| `第4章 组合逻辑电路.pdf` | `https://drive.google.com/file/d/179j47nyCgqOfi-kWg9OLD_nDnQpOMzRs/view` |
| `第5章 锁存器和触发器.pdf` | `https://drive.google.com/file/d/11YGgVCZkKEqVUvMJiGVnT2J9yTJXq7TC/view` |
| `第6章 时序逻辑电路.pdf` | `https://drive.google.com/file/d/1UMegxJ05OyWr6BWP3aw363yGWgD9qStu/view` |
| `组合逻辑电路练习.pdf` | `https://drive.google.com/file/d/1SjCpZq1geH3Q9_iFQcGSUiz7cUpx85H6/view` |
| `数字电子技术_作业题汇编.pdf` | `https://drive.google.com/file/d/1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav/view` |
| `2.5学分-数字样卷.pdf` | `https://drive.google.com/file/d/1MxDEuctd6aNg9xHUL2rmQsOGsYAoAk2E/view` |
| `3学分-数字样卷.pdf` | `https://drive.google.com/file/d/1HeZQ51veV8xolgcVkhXxEnkcHutlXW1O/view` |

- [x] **Step 1: 全站学术化重构、均等化与命名统一**
  - **涉及文件**：
    - `AGENTS.md`、`README.md`、`sources/drive-catalog.md`、`sources/raw/drive-ids.json`（补充作业汇编条目）
    - `docs/.vitepress/config.mts`、`docs/index.md`
    - `docs/templates/chapter-note-template.md`、`docs/templates/exam-cheatsheet-template.md`、`docs/templates/problem-lab-template.md`
    - `docs/digital-electronics/index.md`、`docs/digital-electronics/exam-cheatsheet.md`、`docs/digital-electronics/exercises-and-exams.md`
    - `docs/digital-electronics/ch07-memory.md`、`ch08-555-timer.md`、`ch09-dac-adc.md`
    - `docs/electric-machinery/*.md`、`docs/power-system-analysis/*.md`、`docs/others/index.md`
  - **改动要点**：
    1. 将“一轮精学”全站统一更名为**「章节精要」**（如侧边栏写作「章节精要（第1~9章）」）；
    2. 移除“首发急件”“优先进入”“P0”等不均等表述，首页与侧边栏各科平权展示（站点标题改用简洁学术文字 `SaguaVolt`，移除 emoji）；
    3. 删除 `docs/digital-electronics/index.md` 中的 `::: warning 重要资料缺口提醒...:::` 块，第 7~9 章改为客观表述“尚未授课，后续补充课件”；
    4. 清理所有非学术修辞与装饰性 emoji（`🔥`、`⭐`、`📌`、`⚡`、`🔢`、`⚙️`、`🖨️`、`⚠️`、`✅` 等），使全站行文接近正式高校课程讲义与工程技术手册；
    5. 在 `AGENTS.md` 中补充“学术化语言规范”“禁止滥用 emoji”“局部原图高清裁剪与出处标注规范”“Google Drive 原出处超链接规范”及“章节作业汇编归档规范”。
  - **验证方式**：使用 `rg` 检索残留非学术词汇与 emoji；运行 `npm run docs:build` 确认通过。

- [x] **Step 2: 核验本地资料缓存并搭建高清原图裁剪工具**
  - **涉及文件**：
    - `sources/raw/digital-electronics/`（已由 AGY 预先只读下载至本地，不进 Git）
    - `scripts/extract_pdf_figure.py`（新增：基于本机可用 PDF 渲染库如 `pymupdf` / `pypdfium2` / `pdftoppm` + `Pillow` 的指定页码与区域高清截图工具）
  - **改动要点**：
    1. 检查 `sources/raw/digital-electronics/` 下 12 份 PDF 是否全部就绪（含第 1~6 章课件、康华光第 7 版教材、`组合逻辑电路练习.pdf`、`数字电子技术_作业题汇编.pdf`、教学大纲及两份样卷）；
    2. 编写轻量脚本 `scripts/extract_pdf_figure.py`，支持指定 PDF、页码、DPI（建议 200~300）及归一化或像素裁剪框，输出清晰无页眉页脚干扰的 PNG 至 `docs/public/images/digital-electronics/`。
  - **验证方式**：`ls -lh sources/raw/digital-electronics/` 确认 12 份文件完整；试运行 `python3 scripts/extract_pdf_figure.py --help` 及单图裁剪检查清晰度。

- [x] **Step 3: 编写数字电子技术第 1~3 章完整「章节精要」（概念 + 公式 + 原图 + 出处链接 + 作业题）**
  - **涉及文件**：
    - `docs/digital-electronics/ch01-logic-intro.md`
    - `docs/digital-electronics/ch02-boolean-algebra.md`
    - `docs/digital-electronics/ch03-logic-gates.md`
    - `docs/public/images/digital-electronics/ch01/`、`ch02/`、`ch03/`
  - **改动要点**：
    1. **第 1 章（数字逻辑概论）**：数字信号与正负逻辑定义、数制转换（整数与小数）、常用码制（8421/5421/2421 BCD 码、余 3 码、格雷码、可靠性编码）、基本与复合逻辑运算及逻辑函数五种表示方法；
    2. **第 2 章（逻辑代数）**：基本公理与定律、代入/反演/对偶规则、标准与或式与标准或与式（最小项 $m_i$ 与最大项 $M_i$ 性质及转换）、代数法化简、卡诺图法化简（含无关项/约束项）、与非门/或非门等效变换；
    3. **第 3 章（逻辑门电路）**：MOS/CMOS 反相器与基本逻辑门工作原理、电压传输特性与抗干扰参数、TTL 与非门内部结构与外特性（输入/输出特性、扇出系数、传输延迟、功耗）、OC 门线与、三态门（TSL）、门电路实际使用注意事项（多余输入端处理、CMOS 与 TTL 接口）；
    4. 结合对应课件 PDF 与康华光第 7 版教材提炼精华；在关键概念、公式与定理处附带指向 Google Drive 对应 PDF 的出处超链接并标注页码/节号；截取清晰关键原图（逻辑符号、卡诺图示例、CMOS/TTL 电路结构与传输特性曲线等）配规范图注；
    5. 在每章末尾设置「本章作业与解析」，完整整理 `数字电子技术_作业题汇编.pdf` 中对应第 1~3 章的全部作业题（含必要原题图截图）及规范分步解答。
  - **验证方式**：逐章核对课件目录、教材章节与作业汇编题号确保无遗漏；校验图片路径与链接；运行 `npm run docs:build`。

- [x] **Step 4: 编写数字电子技术第 4~6 章完整「章节精要」（概念 + 公式 + 原图 + 出处链接 + 作业题）**
  - **涉及文件**：
    - `docs/digital-electronics/ch04-combinational-logic.md`
    - `docs/digital-electronics/ch05-latches-flipflops.md`
    - `docs/digital-electronics/ch06-sequential-logic.md`
    - `docs/public/images/digital-electronics/ch04/`、`ch05/`、`ch06/`
  - **改动要点**：
    1. **第 4 章（组合逻辑电路）**：组合电路分析与设计标准流程、竞争-冒险机理与消除方法、常用中规模组合集成器件（普通/优先编码器、译码器与 `74LS138`、数据选择器 4 选 1 / 8 选 1 实现逻辑函数与波形分析、数值比较器、算术运算电路与全加器）；整合 `组合逻辑电路练习.pdf` 与作业汇编第 4 章全部题目；
    2. **第 5 章（锁存器和触发器）**：双稳态存储单元原理、与非/或非基本 RS 锁存器（约束条件与不定态机理）、门控 D 锁存器、主从与边沿触发器结构与动作特点、RS/D/JK/T 触发器特性方程/状态转换图/激励表、异步置 1/置 0 端优先级及接法；截取典型内部电路图、逻辑符号与时序波形图；收录第 5 章全部作业题；
    3. **第 6 章（时序逻辑电路）**：Mealy 与 Moore 模型、同步时序逻辑电路分析与设计标准流程（含 JK 触发器同步计数器完整设计及自启动检验）、异步时序逻辑电路分析（时钟沿与反馈关系）、典型中规模时序器件（`74LVC161` 异步清零法与同步置数法构成任意进制、`74HC194` 双向移位寄存器、环形与扭环计数器）；截取芯片框图/功能表与时序图；收录第 6 章全部作业题；
    4. 同样落实 Google Drive 原出处超链接（含页码/节号）、清晰原图裁剪及规范图注。
  - **验证方式**：逐章对照课件与作业汇编核验题目覆盖率；运行 `npm run docs:build` 确认无死链、无缺失图片。

- [x] **Step 5: 补全样卷原图与本地端到端构建 / PDF 导出校验**
  - **涉及文件**：
    - `docs/digital-electronics/exercises-and-exams.md`
    - `docs/public/images/digital-electronics/exams/`
    - `exports/`（本地导出校验，不提交 Git）
  - **改动要点**：
    1. 为 `exercises-and-exams.md` 中收录的样卷题目补充对应原题电路截图（如 4 选 1 数据选择器、SRAM2114+74LS138、555 定时器电路图），并清理非学术措辞与 emoji；
    2. 执行完整本地构建 `npm run docs:build`；
    3. 抽检至少 2 个含图章节（如 `ch04`、`ch06`）与 `exam-cheatsheet` 运行 `./scripts/export_pdf.sh`，核查导出 PDF 中图片、LaTeX 公式、表格、超链接排版正常；
    4. 检查 `git status -uall` 确认无 `sources/raw/`、`sources/chapters/` 与 `exports/` 文件进入 Git 追踪。
  - **验证方式**：`npm run docs:build` 退出码为 0；`./scripts/export_pdf.sh` 成功生成 PDF 且检查无破图或严重溢出；`git status -uall` 校验合规。

## 4. 约束与边界（Constraints & Guardrails）
- **禁止修改**：
  - 不得将 `sources/raw/`、`sources/chapters/` 下的整本教材或原版课件 PDF 提交至 Git；
  - 不得破坏 `.github/workflows/deploy.yml` 中 GitHub Pages 自动构建逻辑。
- **技术与规范要求**：
  - 全站采用严谨、官方、学术化表达，禁用夸张/口语化修辞，禁止滥用 emoji；
  - 所有数学公式采用标准 LaTeX（`$...$` / `$$...$$`），确保 VitePress（MathJax）、VS Code 预览与 Chrome PDF 导出三端兼容；
  - 仓库按**公开（Public）**模式建设：仅收录裁剪后的局部教学原图（统一存放于 `docs/public/images/<course>/`，并注明教材或课件来源与页码），严禁整页照搬或上传原 PDF；
  - 原出处超链接采用 Google Drive 受限预览链接（`https://drive.google.com/file/d/<FILE_ID>/view`）+ 精确页码/节号标注。
- **工作流与 Git 规则**：
  - 严格遵守 `plan (AGY) -> execute (Codex) -> review (AGY)` 协作链路；
  - 严格先在本地完成测试验证，未经用户明确授权不得执行 `git push`。

## 5. 待确认问题（Open Questions）
> 已全部由用户确认并闭环（2026-12-10）。
- [x] **Q1（「一轮精学」更名确认）**：已选定 **选项 B「章节精要」**。
- [x] **Q2（原出处超链接跳转方式确认）**：已选定 **选项 A（Google Drive 原文件受限预览链接 + 精确页码/节号标注）**。
- [x] **Q3（开源网站中截取教材/课件原图的公开范围确认）**：已确认仓库设为**公开（Public）**，局部教学插图均清晰注明教材/课件出处。
- [x] **Q4（Google Drive「作业汇编」文件定位确认）**：已确认文件为 `数字电子技术_作业题汇编.pdf`（1.5 MB，ID: `1Oz8qgiUMIi6VoKVVXRFOalgC4o0owlav`），位于 `数字电子技术` 目录。

---

## 6. 执行记录（Execution Log — 由 `codex` 填写）
> 每次执行或返工追加一轮记录，不覆盖历史。

<!--
### Run 1（YYYY-MM-DD）
- **实际改动文件**：
  - `path/to/fileA`：简述改动
- **相对计划的偏差（如有）**：无 / 说明原因与影响
- **本地验证记录**：
  - 命令：`<cmd>` → 结果：通过（附关键摘要）
- **遗留风险 / 给 Reviewer 的提示**：...
-->

### Run 1（2026-12-10）

**实际改动**

- `docs/index.md`、`docs/.vitepress/config.mts`、各科入口、三个模板、`AGENTS.md`、`README.md` 和 `sources/drive-catalog.md` 统一为学术化文案与同级课程入口。数字电子技术第 7–9 章保留大纲，标注「待授课后补充」。本地 `sources/raw/drive-ids.json` 补齐作业汇编，现有 12 条数字电子技术映射与计划一致。
- 数字电子技术第 1–6 章新增概念、推导、对比表及例题。作业汇编第 1–6 章按原题号归档 25 道题，分章数量为 3、6、2、7、3、4。组合逻辑练习选用 PDF p.4、p.7 和 p.9。样卷页补充 4 选 1 数据选择器、SRAM2114 与 74LS138、两种 555 电路的原图与解析，速查表同步校正术语与符号。
- `scripts/extract_pdf_figure.py` 支持 PDF 页序、DPI、归一化/像素框。`docs/public/images/digital-electronics/` 含 36 张 240 DPI 局部原图和 12 张自绘解题图。课件、作业和样卷使用 PDF 页序，教材用节号，引用纸面页码处另行注明。
- `docs/.vitepress/config.mts` 增加中文相邻字索引，以匹配正文中的连续中文词组，保留器件型号和英文的整词索引。`docs/.vitepress/theme/custom.css` 为 PDF 指定 A4、页边距、图注和表格分页，保持出处链接可点击。PDF 仍通过原 `scripts/export_pdf.sh` 导出。

**来源差异与解题约定**

- 题目范围按作业汇编 PDF p.1–6 核对。第 3、6 章课件末页另外列有题目，第 5 章课件末页列 5.4.4，汇编 p.4 收录的是 5.4.2。此轮以汇编为覆盖基准，保留其题号。
- 题 4.2.10 以投入的发电机额定容量最小为调度判据。题 6.4.2 题干未指定初态，时序图明确取 `000`，同时列出全部八种状态。555 带二极管样卷题采用理想二极管与理想放电开关作近似计算。以上约定已在对应解析中注明。
- Drive 受限预览以本地原件和计划文件核对 ID、页码及节号。在线访问需有原文件权限。

**本地验证**

- `ls -lh sources/raw/digital-electronics/` 与 `pdfinfo` 核对 12 份本地原件，使用 Poppler 和 PDFium 读取页序并对照扫描图。`python3 scripts/extract_pdf_figure.py --help`、归一化裁剪和 `--pixels` 裁剪通过，越界坐标返回参数错误。
- `npm run docs:build` 与 `VITEPRESS_BASE=/SaguaVolt/ npm run docs:build` 均退出 0。两种基础路径各检查 24 个页面、595 个站内导航及页面链接、48 个图片引用和 65 个 Drive 引用。数学页面未发现 MathJax 公式错误。VitePress/Rollup 给出单个构建资源超过 500 kB 的体积提示。
- 读取静态产物的实际 VitePress 搜索索引与客户端分词配置，核验「格雷码」「卡诺图」「噪声容限」「节约电能」「主从结构」「异步清零」「74LVC161」「振荡器」共 8 个查询。另枚举核对逻辑表达式、计数状态表和数值计算。`rg` 对验收词表及装饰性 emoji 的检索无命中。
- 对第 4 章、第 6 章、期末公式速查与样卷解析分别运行 `./scripts/export_pdf.sh`，得到以下 PDF。使用 Poppler 逐页渲染检查 25 页，并用 pypdf 检查 A4 尺寸与 33 处 Drive 链接标注。预览确认图注、公式、表格与链接均完整。
  - `exports/数字电子技术-第04章-校验.pdf`，7 页。
  - `exports/数字电子技术-第06章-校验.pdf`，9 页。
  - `exports/数字电子技术-期末公式速查-校验.pdf`，4 页。
  - `exports/数字电子技术-样卷解析-校验.pdf`，5 页。
- `git status --short -uall`、`git ls-files` 和 `git check-ignore -v` 确认 `sources/raw/`、`sources/chapters/`、`exports/` 都被忽略，三个目录均无追踪条目。执行时仓库尚无初始提交。此次交接保存在本地工作区。

---

## 7. 审查记录（Review Log — 由 `agy` 填写）
> 每次审查追加一轮记录，问题按严重级别编号，便于 `codex` 逐项修复。

### Review Round 1（2026-12-10）
- **审查结论**：`APPROVED`
- **核对摘要**：
  - 全量脚本扫描 `docs/`、`AGENTS.md`、`README.md`、`sources/drive-catalog.md` 与 `docs/.vitepress/config.mts`，禁用非学术词汇与装饰性 emoji 均 0 命中；首页与侧边栏各科均等，「重要资料缺口提醒」已移除，全站统一使用「章节精要」（AC-1 ~ AC-3 达成）。
  - 逐章通读并抽检公式/逻辑推导与 `数字电子技术_作业题汇编.pdf` 原件，第 1~6 章共 25 道作业题全部归档且求解严谨准确；48 张图片（36 张局部原图 + 12 张解题波形/状态图）路径 100% 有效，65 处 Google Drive 预览链接 ID 全部通过白名单校验（AC-4 ~ AC-7 达成）。
  - 独立复跑 `npm run docs:build`（8.18s，0 报错），核验 `git status -uall` 确认 `sources/raw/`、`sources/chapters/`、`exports/` 均未入库，视觉抽查 `exports/数字电子技术-第04章-校验.pdf`（7 页）及关键 PNG 图，公式、图注与表格均清晰完整（AC-8 达成）。
- **问题清单**：
  - [ ] **[Nit] R1-1**（`docs/.vitepress/config.mts:L19`）：`siteTitle: ' SaguaVolt'` 存在多余前导空格，将在下一轮升级更名为 `SaguaNote` 时一并清理。
  - [ ] **[Nit] R1-2**（`docs/.vitepress/theme/custom.css`）：打印 PDF 中部分两字宽首列（如第 4 章表首列「任务」）发生竖排折行，下一轮可在打印样式中为短首列适当优化 `min-width` 或 `word-break`。
