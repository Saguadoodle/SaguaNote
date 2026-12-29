---
pageClass: course-material
---

# 《新能源电力系统规划与运行》期末复习总纲

链接：[课程概览](./) · [期末速查表](./exam-cheatsheet)

## 总览：核心考点画像与题型预判

- **考试边界**：老师在 32:50 与 37:05 明确强调——<mark>考的我都讲了，没讲的基本不会考，范围非常窄</mark>；<span class="hl-warn">不要等到补考（补考内容均未讲）</span>。
- **考查题型**：44:39 学生确认“选择、填空、计算、简答？”，老师回复：<mark>都在我刚刚说的里面</mark>。

| 模块 | 重点内容框架 | 预计题型 | 必拿分 / 高频易错点 |
|---|---|---|---|
| **1. 无功规划与导则** | 静态→$N-1$→动态五步逻辑；GB/T 40427—2021 偏差、配变初选与动态设备 | 选择、填空、简答 | <mark>35 kV 看正负偏差绝对值之和 ≤ 10%</mark>；<mark>10 kV 配变 20%–40%</mark>；五步逻辑写全 |
| **2. 电力电量平衡** | 控制月、工作容量、热/冷备用、备用按作用分类、确定性备用裕度 | 选择、多选、简答 | 区分**按状态分**（热/冷）与**按作用分**（负荷/检修/事故，<span class="hl-warn">不含无功备用</span>）；看雨课堂题即可 |
| **3. 经济学原理** | $P/F/A$ 复利六式互换；净现值 NPV 比选；等年值法 NEUAC | 计算、填空、选择 | <span class="hl-warn">不同寿命禁用最小公倍数法</span>，用<mark>等年值法</mark>；<span class="hl-warn">必加运行费、必减残值</span> |
| **4. 电源扩建规划** | GEP 总成本最小与备用约束；直流潮流性质；LDC；ENS 与 EENS | 选择、填空、简答、小计算 | <mark>直流潮流相角同加常数→潮流不变</mark>；LDC 横轴为<span class="hl-term">持续时间</span>、无时序性；可靠性<mark>只看 ENS/EENS</mark> |
| **5. 经济调度** | 经济调度与等微增率；p.5 填空代入；三机组含约束五步大题 | 填空 + **必考计算大题** | 填空<span class="hl-warn">警惕 kg→t 除以 1000</span>；大题按<mark>目标→约束→等微增率→校核/重算→总耗量</mark>五步作答 |
| **6. 新能源与净负荷** | 净负荷、鸭子曲线、反调峰、储能/需求响应、系统约束校核 | **开放性案例分析** | 围绕“午间鸭腹→傍晚鸭脖爬坡→反调峰→储能/DR→约束校核”成体系作答 |

> **已排除不考范围（跳过省时）**：① 多母线 Garver 复杂过载与 GA 算法（30:17 明言难的不考）；② 可靠性 FOR/LOLP 概率表计算（32:20 明言只看 ENS/EENS）；③ 《ch10 新能源不确定运行》整章；④ OPF / LMP 节点电价 / SCOPF；⑤ 12-29 欧洲调研与课后招生/AI 分享。

---

## 模块一：无功规划与电压/无功电力技术导则（GB/T 40427—2021）

链接：[章节精要](./ch09-voltage-reactive-control)

> **一眼抓框架**：两条主线——① **12-29《无功规划》五步闭环逻辑**（ACLF 电压判断 → 静态补偿 → $N-1$ 交流校核 → 动态补偿）；② **12-22 导则核心限值与设备选型**（35 kV 偏差、10 kV 配变初选、调相机/SVG/SVC 边界及全部随堂题）。

### 1.1 核心考点精要

- **一、无功规划（RPP）五步工程逻辑**（12-29 重点，易考简答）

  $$
  \text{DCLF 规划结果} \to \text{ACLF 校核} \to \text{电压性能评价} \to \text{静态补偿配置} \to N-1\text{ 交流校核与动态补偿}
  $$

  - **为什么必须做无功规划**：前期网络规划用直流潮流（DCLF）默认电压 $1.0\text{ p.u.}$，<span class="hl-warn">DCLF 不能替代交流电压校核</span>。
  - **静态无功规划（常态优化）**：先判断正常工况电压是否合格（PQ 节点一般 <mark>$0.95\sim 1.05\text{ p.u.}$</mark>），配置<span class="hl-term">并联电容器</span>（发容性无功升压）、<span class="hl-term">并联电抗器</span>（吸感性无功降压），改善电压分布、降低网损。
  - **$N-1$ 校核与动态补偿（故障安全）**：静态补偿后再做<span class="hl-term">交流 $N-1$ 校核</span>，检验<mark>电压稳定性</mark>及<mark>交流 $N-1$ 能否收敛</mark>；若不收敛或失稳，则配置<span class="hl-term">同步调相机、SVC、SVG（STATCOM）/RPC</span> 提供快速动态支撑。
  - **关键辨析**：<span class="hl-warn">当前电压合格（$1.0\text{ p.u.}$）≠ 稳定裕度充足</span>（须结合 $P\text{-}V / Q\text{-}V$ 曲线距“鼻点”的距离判断）；静/动配合才能兼顾常态经济性与故障安全性。
- **二、GB/T 40427—2021 电压允许偏差与配变初选**（必背数值！）
  - **35 kV 及以上用户**：<mark>正、负偏差的绝对值之和不超过标称电压的 10%</mark>（<span class="hl-warn">不是代数和！</span>例：$+6\%$ 与 $-5\%$ 绝对值之和 $=11\%>10\%$ 不合格；上偏差 $+6\%$ 则下偏差须在 $-4\%$ 内）。
  - **20 kV 及以下三相**：<mark>$\pm 7\%$</mark>（10 kV 为 $9.30\sim 10.70\text{ kV}$）；**220 V 单相**：<mark>$+7\%\sim -10\%$</mark>（$198.0\sim 235.4\text{ V}$）；**1000 kV 特高压**：正常上限 $+10\%$。
  - **10 kV 配变补偿初选**：按配变容量的 <mark>20%–40%</mark> 初选（1000 kVA 配变 → <mark>200–400 kvar</mark>）。
- **三、无功补偿设备选型与动态能力边界**
  - **常规与换流站**：低谷过电压 → <span class="hl-term">投入并联电抗器</span>吸感性无功；换流站容性补偿<span class="hl-term">优先研究交流滤波器</span>（<span class="hl-warn">基波无功必须计入平衡</span>），不足用并联电容器补足，感性用可投切高/低压电抗器。
  - **三类动态设备核心差异**：
    - **同步调相机**：<mark>唯一能同时提供旋转惯量与初始短路电流</mark>的常规无功设备，弱网支撑最强。
    - **SVG（STATCOM）**：电流受限，跌落至 $u$ 时<mark>按一次方降额 $Q_{\max}=u\cdot Q_N$</mark>（100 Mvar 在 $0.7\text{ p.u.}$ 剩 **70 Mvar**，$0.8\text{ p.u.}$ 剩 **80 Mvar**）。
    - **SVC**：阻抗型，跌落至 $u$ 时<mark>按平方降额 $Q_{\max}=u^2\cdot Q_N$</mark>（100 Mvar 在 $0.7\text{ p.u.}$ 仅剩 **49 Mvar**，$0.8\text{ p.u.}$ 剩 **64 Mvar**）。

### 1.2 对应重点 PPT 截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_wugong_p03.jpg" alt="《无功规划》p.03">
<figcaption>图 1-1：《无功规划》（12-29）p.03 — DCLF vs ACLF 与 RPP 作用</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_wugong_p11.jpg" alt="《无功规划》p.11">
<figcaption>图 1-2：《无功规划》（12-29）p.11 — 静态与动态无功资源对比</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_wugong_p14.jpg" alt="《无功规划》p.14">
<figcaption>图 1-3：《无功规划》（12-29）p.14 — N-1 校核暴露不收敛与失稳</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_wugong_p23.jpg" alt="《无功规划》p.23">
<figcaption>图 1-4：《无功规划》（12-29）p.23 — 本章小结五步逻辑（录屏 14:01 停留）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_gbt40427_p05.png" alt="导则 p.05">
<figcaption>图 1-5：《GB/T 40427—2021》p.05 — 各电压等级允许偏差总表</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_gbt40427_p08.png" alt="导则 p.08">
<figcaption>图 1-6：《GB/T 40427—2021》p.08 — 10 kV 配变 20%–40% 初选</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_gbt40427_p09.png" alt="导则 p.09">
<figcaption>图 1-7：《GB/T 40427—2021》p.09 — 各类无功补偿设备选用场景</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_gbt40427_p10.png" alt="导则 p.10">
<figcaption>图 1-8：《GB/T 40427—2021》p.10 — 换流站滤波与无功补偿配置</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_gbt40427_p15.png" alt="导则 p.15">
<figcaption>图 1-9：《GB/T 40427—2021》p.15 — 调相机 / SVG / SVC 能力边界</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m1_gbt40427_p16.png" alt="导则 p.16">
<figcaption>图 1-10：《GB/T 40427—2021》p.16 — 电压跌落至 0.7 p.u. 无功算例</figcaption>
</figure>
</div>

### 1.3 雨课堂相关随堂习题与精解

#### 题 1-1 · 12-22 雨课堂单选（老师点名原题） 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_P01_gbt_p29.jpg" alt="题 1-1 · 12-22 雨课堂单选（老师点名原题）">
</figure>

35 kV 及以上供电电压要求<mark>正、负偏差绝对值之和 ≤ 10%</mark>。本题 $|+6\%|+|-5\%|=11\%>10\%$，<span class="hl-warn">判定不合格</span>。

#### 题 1-2 · 12-22 雨课堂单选（老师点名原题） 〔答案：C〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_P02_gbt_p30.jpg" alt="题 1-2 · 12-22 雨课堂单选（老师点名原题）">
</figure>

10 kV 配变补偿按配变容量 <mark>20%–40%</mark> 初选：$1000\times 20\%=200\text{ kvar}$，$1000\times 40\%=400\text{ kvar}$，选 **200~400 kvar**。

#### 题 1-3 · 12-22 雨课堂单选 〔答案：A〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_P03_gbt_p31.jpg" alt="题 1-3 · 12-22 雨课堂单选">
</figure>

低谷线路充电无功富余、母线电压偏高，应<mark>投入并联电抗器</mark>吸收多余容性无功，直接压低电压。

#### 题 1-4 · 12-22 雨课堂多选 〔答案：A、C、D〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_P04_gbt_p32.jpg" alt="题 1-4 · 12-22 雨课堂多选">
</figure>

换流站容性优先研究交流滤波器，且<span class="hl-warn">必须计入其基波无功</span>（故 B 错）；不足由并联电容器补足，感性选用可投切高/低压并联电抗器。

#### 题 1-5 · 12-22 雨课堂单选 〔答案：D〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_P05_gbt_p33.jpg" alt="题 1-5 · 12-22 雨课堂单选">
</figure>

<mark>同步调相机</mark>是空载运行的同步电机，能同时提供<span class="hl-term">机械旋转惯量</span>与<span class="hl-term">初始短路电流</span>；电容、SVC、普通跟网型 SVG 均不具备。

#### 题 1-6 · 12-22 导则课件 p.34 自测单选 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_gbt40427_ex_p34.png" alt="题 1-6 · 12-22 导则课件 p.34 自测单选">
</figure>

电压跌落至 $u=0.8\text{ p.u.}$：SVG 线性降额 $=100\times 0.8=\mathbf{80\text{ Mvar}}$；SVC 平方降额 $=100\times 0.8^2=\mathbf{64\text{ Mvar}}$。

#### 题 1-7 · 12-22 导则课件 p.35 自测多选 〔答案：A、C、D〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_gbt40427_ex_p35.png" alt="题 1-7 · 12-22 导则课件 p.35 自测多选">
</figure>

新能源场站升压变与直供 10 kV 配网降压变宜选有载调压，分接范围经计算确定；330 kV 及以上并非“禁止”有载调压，而是须经技术经济论证（B 错）。

#### 题 1-8 · 12-29《无功规划》p.09 内嵌单选 〔答案：B（错误）〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_E12_wugong_p09.jpg" alt="题 1-8 · 12-29《无功规划》p.09 内嵌单选">
</figure>

<span class="hl-warn">当前电压 $1.0\text{ p.u.}$ 不代表稳定裕度充足</span>，仍须通过 $P\text{-}V / Q\text{-}V$ 曲线检验距离崩溃“鼻点”的裕度。

#### 题 1-9 · 12-29《无功规划》p.12 内嵌单选 〔答案：C〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_E13_wugong_p12.jpg" alt="题 1-9 · 12-29《无功规划》p.12 内嵌单选">
</figure>

$N-1$ 故障后母线电压迅速跌落有失稳风险，须由 <mark>SVC 或动态无功补偿器（RPC）</mark>提供毫秒级快速支撑（电容器响应慢且出力按 $V^2$ 下降）。

#### 题 1-10 · 12-29《无功规划》p.21 内嵌简答（重点逻辑） 〔参考要点〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m1_ykt_E14_wugong_p21.jpg" alt="题 1-10 · 12-29《无功规划》p.21 内嵌简答（重点逻辑）">
</figure>

1. **正常电压曲线**：<span class="hl-term">静态资源</span>（电容/电抗）足以改善常态电压分布、降低网损；
2. **$N-1$ 故障安全**：故障后可能潮流不收敛或电压骤降，必须靠<span class="hl-term">动态资源</span>（调相机/SVC/SVG/RPC）快速支撑防失稳；
3. **投资成本**：动态设备造价远高于静态，二者结合才能<mark>兼顾安全稳定与总成本最优</mark>。

---

## 模块二：电力电量平衡

链接：[章节精要](./ch04-power-energy-balance)

> **一眼抓框架**：概念题为主（老师明言<mark>看雨课堂题即可，无需细抠冗长 PPT</mark>）——牢记**控制月**、**工作容量**、**热/冷备用**、**备用按作用三分类**及**确定性备用裕度准则**。

### 2.1 核心考点精要

- **控制月**：<mark>对系统电力平衡起决定作用的月份</mark>（一年中电力最紧张的月份，一般代表月为 12 月，也可能有 2 个）。选取重点考虑四因素：<span class="hl-term">月最大负荷、水电枯水保证出力、可用机组容量、外来电与联络线支援能力</span>。
- **容量组成**：**工作容量** = <mark>承担系统正常负荷的容量</mark>；**备用容量** = 为应对<span class="hl-term">负荷波动、机组故障和检修需求</span>而预留的容量（必需容量 = 工作容量 + 备用容量）。
- **备用容量两大分类（极高频考题！）**：
  - **按设备所处状态分类**：<span class="hl-term">热备用（旋转备用）</span>设备正在运转（水电空载、火电带部分负荷），<mark>响应速度最快</mark>；<span class="hl-term">冷备用</span>为完好停运设备，用于计划检修、事故停运及日负荷额外增长补充。
  - **按作用分类（共三类）**：<mark>负荷备用</mark>（2%–5%）、<mark>事故备用</mark>（5%–10% 且不小于最大单机）、<mark>检修备用</mark>（8%–15%）；<span class="hl-warn">多选题切勿错选“无功备用”！</span>
- **确定性方法（备用裕度准则）**：以运行经验为基础，按<span class="hl-term">系统内最大机组容量</span>或<span class="hl-term">系统高峰负荷的一定比例</span>确定备用容量（装机备用法、运行备用法、电网 $N-1$ 规则）。
- **两个概念辨析**：“电量够 ≠ 电力够”（电量是积分，电力平衡要求每一高峰瞬时功率足够）；**调峰**管小时/日尺度的供需“量”，**调频**管秒/分尺度的频率“稳”。

### 2.2 对应重点 PPT 截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m2_peb_p09.png" alt="电力电量平衡 p.09">
<figcaption>图 2-1：《电力电量平衡》p.09 — 电力平衡代表年、月与控制月</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m2_peb_p20.png" alt="电力电量平衡 p.20">
<figcaption>图 2-2：《电力电量平衡》p.20 — 装机、工作与备用容量组成</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m2_peb_p22.png" alt="电力电量平衡 p.22">
<figcaption>图 2-3：《电力电量平衡》p.22 — 热备用与冷备用（录屏 22:57 停留）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m2_peb_p23.png" alt="电力电量平衡 p.23">
<figcaption>图 2-4：《电力电量平衡》p.23 — 备用容量按作用三分类</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m2_peb_p30.png" alt="电力电量平衡 p.30">
<figcaption>图 2-5：《电力电量平衡》p.30 — 确定性备用裕度准则（录屏 23:11 停留）</figcaption>
</figure>
</div>

### 2.3 雨课堂相关随堂习题与精解

#### 题 2-1 · 10-20 雨课堂单选（录屏 22:29 停留原题） 〔答案：C〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P15_peb_p10.jpg" alt="题 2-1 · 10-20 雨课堂单选（录屏 22:29 停留原题）">
</figure>

控制月即<mark>对系统电力平衡起决定作用的月份</mark>，不是电量最大或新能源出力最大的月份。

#### 题 2-2 · 10-20 雨课堂多选 〔答案：A、B、C、D〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P16_peb_p12.jpg" alt="题 2-2 · 10-20 雨课堂多选">
</figure>

四项全选：月最大负荷、水电枯水期保证出力、可用机组容量、外来电与联络线支援能力共同决定电力平衡最紧张月份。

#### 题 2-3 · 10-20 雨课堂单选 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P17_peb_p24.jpg" alt="题 2-3 · 10-20 雨课堂单选">
</figure>

备用容量核心作用是<mark>应对负荷波动、机组故障和检修需求</mark>，保障电网供电可靠性。

#### 题 2-4 · 10-20 雨课堂单选 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P18_peb_p25.jpg" alt="题 2-4 · 10-20 雨课堂单选">
</figure>

<mark>热备用（旋转备用）</mark>处于并网运转状态，负荷突变或频率跌落时能最快投入出力。

#### 题 2-5 · 10-20 雨课堂多选（高频易错！） 〔答案：A、B、C〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P19_peb_p26.jpg" alt="题 2-5 · 10-20 雨课堂多选（高频易错！）">
</figure>

按作用分为<mark>负荷备用、检修备用、事故备用</mark>三类；<span class="hl-warn">不包含 D 无功备用</span>。

#### 题 2-6 · 10-20 雨课堂单选 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P20_peb_p27.jpg" alt="题 2-6 · 10-20 雨课堂单选">
</figure>

工作容量是指<mark>承担系统正常负荷的容量</mark>（不含备用容量与停运容量）。

#### 题 2-7 · 课件 p.28 内嵌主观题 〔答案：不对〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_E21_peb_p28.jpg" alt="题 2-7 · 课件 p.28 内嵌主观题">
</figure>

**不对。** 电量是功率对时间的积分，电力平衡要求<mark>每一时刻瞬时可用功率</mark>均覆盖负荷与备用；全年总电量够，但在晚高峰或枯水/无风光控制月仍可能因瞬时功率不足而缺电。

#### 题 2-8 · 10-20 雨课堂主观题 〔参考要点〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P21_peb_p38.jpg" alt="题 2-8 · 10-20 雨课堂主观题">
</figure>

**调峰**：小时/日尺度应对负荷大峰谷差与新能源反调峰，靠启停、深度调峰、抽蓄、需求响应保供需“**量**”；**调频**：秒/分尺度应对高频微波动，靠一/二次调频（AGC）保频率 $50\text{ Hz}$“**稳**”。

#### 题 2-9 · 10-27 雨课堂单选（旋转备用校核） 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P11_peb_p60.jpg" alt="题 2-9 · 10-27 雨课堂单选（旋转备用校核）">
</figure>

核电 $1000+$ 火电最低 $(1500+1000)+$ 风电 $2500=6000\text{ MW}$ 恰好平衡，无需弃风；在线火电向上旋转备用余量 $(3000-1500)+(2500-1000)=3000\text{ MW}\ge 600\text{ MW}$。

#### 题 2-10 · 10-27 雨课堂单选（低谷消纳计算） 〔答案：D〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m2_ykt_P12_peb_p61.jpg" alt="题 2-10 · 10-27 雨课堂单选（低谷消纳计算）">
</figure>

原向下缺口 $=3500+2500-5000=1000\text{ MW}$；抽蓄 $800+$ 火电灵改 $400=1200\text{ MW}$，全额消纳后还余 <mark>200 MW 向下调节裕度</mark>。

---

## 模块三：电力系统规划经济学原理

链接：[章节精要](./ch03-economics)

> **一眼抓框架**：三大计算必拿分——① **$P、F、A$ 六大复利互换公式**；② **净现值（NPV）计算与两方案比选**；③ **不同寿命含残值方案的等年值法（NEUAC）**（<span class="hl-warn">禁用最小公倍数、必加运行费、必减残值</span>）。

### 3.1 核心考点精要

- **一、资金时间价值三量六大换算公式**（现值 $P$ 在第 1 年初，将来值 $F$ 在第 $n$ 年末，等年值 $A$ 在第 $1\sim n$ 年末，复利/贴现率 $i$）：

| 换算方向 | 符号 | 计算公式 | 名称与高频用途 |
|---|---|---|---|
| **$P \to F$** | $(F/P, i, n)$ | $F = P(1+i)^n$ | 一次支付本利和（<mark>老师重点点名</mark>） |
| **$F \to P$** | $(P/F, i, n)$ | $P = F/(1+i)^n$ | 一次支付贴现系数 |
| **$A \to F$** | $(F/A, i, n)$ | $F = A\dfrac{(1+i)^n-1}{i}$ | 等年值本利和系数 |
| **$F \to A$** | $(A/F, i, n)$ | $A = F\dfrac{i}{(1+i)^n-1}$ | 偿还基金系数（<mark>残值折年必用</mark>） |
| **$A \to P$** | $(P/A, i, n)$ | $P = A\dfrac{(1+i)^n-1}{i(1+i)^n}$ | 等年值现值系数 |
| **$P \to A$** | $(A/P, i, n)$ | $A = P\dfrac{i(1+i)^n}{(1+i)^n-1}$ | 资金回收系数（<mark>投资折年必用</mark>） |

> 速记验算：恒等式 <mark>$(A/P, i, n) = (A/F, i, n) + i$</mark>，考场可瞬间核对系数！

- **二、净现值法（NPV）**
  - **公式**：$\text{NPV} = \text{BPV（总效益现值）} - \text{CPV（总费用现值）} = \big[B(P/A,i,n)+S(P/F,i,n)\big] - \big[K_0 + C_{\text{O\&M}}(P/A,i,n)\big]$。
  - **判据**：单方案 <mark>$\text{NPV}>0$ 可取、$\text{NPV}<0$ 不可取</mark>；贴现率 $i$ 升高会压低 NPV（例 5：$i=10\%$ 时 $+948.5\text{ 万}$ 可取，$i=13\%$ 时 $-394.83\text{ 万}$ 不可取）；同寿命两方案比选取 **NPV 更大者**。
- **三、年费用法 / 等年值法（NEUAC，老师 3 次叮嘱！）**
  - **公式**：$\text{NEUAC} = \text{等效年成本} - \text{等效年收益}$；仅比成本时：<mark>$AC = P(A/P, i, n) + C_{\text{运行}} - S(A/F, i, n)$</mark>。
  - **三条铁律**：① <span class="hl-warn">不同寿命方案禁止用最小公倍数法则（易错）</span>，一律用<mark>等年值法</mark>；② <span class="hl-warn">必须加上年运行费用</span>；③ <span class="hl-warn">必须减去残值折算年值 $S(A/F, i, n)$</span>；④ 判据：**$AC$ 越小越经济**。

### 3.2 对应重点 PPT 截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p11.png" alt="经济学 p.11">
<figcaption>图 3-1：《经济学原理》p.11 — 现值求将来值（录屏 23:52 停留）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p22.png" alt="经济学 p.22">
<figcaption>图 3-2：《经济学原理》p.22 — 六大资金等值换算系数总表</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p25.png" alt="经济学 p.25">
<figcaption>图 3-3：《经济学原理》p.25 — 净现值法（NPV/NPW）判据</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p28.png" alt="经济学 p.28">
<figcaption>

图 3-4：《经济学原理》p.28 — 例 5 净现值计算（$i=10\%$，录屏 24:25）

</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p29.png" alt="经济学 p.29">
<figcaption>

图 3-5：《经济学原理》p.29 — 贴现率 $13\%$ 转负（录屏 24:42）

</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p38.png" alt="经济学 p.38">
<figcaption>图 3-6：《经济学原理》p.38 — 年费用法 NEUAC（录屏 25:15）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m3_econ_p39.png" alt="经济学 p.39">
<figcaption>图 3-7：《经济学原理》p.39 — 例 3 等年值法含残值比较（录屏 25:55）</figcaption>
</figure>
</div>

### 3.3 雨课堂相关随堂习题与精解

#### 题 3-1 · 09-29 雨课堂主观题（已知 A 求 F） 〔答案：31.87 亿元〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m3_ykt_P23_econ_p15.jpg" alt="题 3-1 · 09-29 雨课堂主观题（已知 A 求 F）">
</figure>

已知 $A=2\text{ 亿/年}$，$n=10$，$i=10\%$：

$$
F = A(F/A, 10\%, 10) = 2\times\frac{1.1^{10}-1}{0.1} = 2\times 15.9374 = \mathbf{31.87\text{ 亿元}}
$$

#### 题 3-2 · 09-29 雨课堂主观题（已知 F 求 A） 〔答案：243.93 元〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m3_ykt_P24_econ_p17.jpg" alt="题 3-2 · 09-29 雨课堂主观题（已知 F 求 A）">
</figure>

已知 $F=10000\text{ 元}$，$n=20$，$i=7\%$：

$$
A = F(A/F, 7\%, 20) = 10000\times\frac{0.07}{1.07^{20}-1} = \mathbf{243.93\text{ 元/年}}
$$

#### 题 3-3 · 09-29 雨课堂主观题（录屏 24:05 停留原题！） 〔答案：12.29 亿元〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m3_ykt_P25_econ_p19.jpg" alt="题 3-3 · 09-29 雨课堂主观题（录屏 24:05 停留原题！）">
</figure>

已知 $A=2\text{ 亿/年}$，$n=10$，$i=10\%$，求最大容许投资现值 $P$：

$$
P = A(P/A, 10\%, 10) = 2\times\frac{1.1^{10}-1}{0.1\times 1.1^{10}} = 2\times 6.1446 = \mathbf{12.29\text{ 亿元}}
$$

#### 题 3-4 · 09-29 雨课堂主观题（已知 P 求 A） 〔答案：1018.52 元〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m3_ykt_P26_econ_p21.jpg" alt="题 3-4 · 09-29 雨课堂主观题（已知 P 求 A）">
</figure>

已知 $P=10000\text{ 元}$，$n=20$，$i=8\%$：

$$
A = P(A/P, 8\%, 20) = 10000\times\frac{0.08\times 1.08^{20}}{1.08^{20}-1} = \mathbf{1018.52\text{ 元/年}}
$$

#### 题 3-5 · 09-29 雨课堂主观题（综合换算） 〔答案：约 71 岁〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m3_ykt_P27_econ_p23.jpg" alt="题 3-5 · 09-29 雨课堂主观题（综合换算）">
</figure>

以 60 岁年初为基准（<span class="hl-warn">年初收付须乘 $1.03$</span>）：缴费终值 $F_{60}=12000\frac{1.03^{15}-1}{0.03}\times 1.03=229882.58\text{ 元}$；令领取现值 $24000\frac{1-1.03^{-m}}{0.03}\times 1.03=F_{60}$，解得 $m=11.07\text{ 年}$，至少活到<mark>约 71 岁</mark>划算。

#### 题 3-6 · 课件 p.34 内嵌题（录屏 25:55 例 3 原题！必会） 〔答案：方案 2 更经济〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m3_ykt_E32_econ_p34.jpg" alt="题 3-6 · 课件 p.34 内嵌题（录屏 25:55 例 3 原题！必会）">
</figure>

**不同寿命用等年值法**（$i=6\%$，<span class="hl-warn">含运行费且减残值</span>）：
- **方案 1**：$AC_1 = 3000(A/P,6\%,6)+750$ $= 3000\times 0.20336+750 = \mathbf{1360.09\text{ 元/年}}$（PPT 约 1360.2）；
- **方案 2**：$AC_2 = 5000(A/P,6\%,8)+550$ $-1000(A/F,6\%,8) = \mathbf{1254.14\text{ 元/年}}$（PPT 约 1254，原件 `-000` 漏印 `1`）。
- $AC_2 < AC_1 \implies$ <mark>方案 2 更经济</mark>。

---

## 模块四：电源扩建规划（单母线与多母线 GEP）

链接：[章节精要](./ch05-single-bus-gep)

> **一眼抓框架**：四小块精准拿分——① **GEP 总成本最小化 + 备用裕度约束**；② **直流潮流相角同加常数→潮流不变**；③ **负荷持续曲线（LDC）定义/面积/无时序性及新能源时序校核**；④ **可靠性指标只看 ENS 与 EENS 及损失计算**（多母线难题、LOLP 不考）。

### 4.1 核心考点精要

- **一、GEP 目标函数与备用约束**
  - **核心目标**：在满足负荷与技术约束下使<mark>规划期系统总成本最小化</mark>（$\min C_{\text{total}} = C_{\text{建设}} + C_{\text{运行}}$：建设含投资、残值、燃料储备；运行含燃料、运维 O&M、未供电损失 $C_{\text{ENS}}$）。
  - **备用裕度约束（计算必计入！）**：<mark>$PG_t \ge \left(1 + \frac{\text{Res}_t}{100}\right)PL_t$</mark>（可用总装机 $PG_t =$ 已承诺投运 $+$ 新增 $-$ 退役）。
- **二、直流潮流（DCLF）基本假设与原题级结论**
  - **三大假设**：忽略线路电阻仅保留电抗 $x_{ij}$；电压幅值 $\approx 1.0\text{ p.u.}$；相角差小 $\sin(\theta_i-\theta_j)\approx \theta_i-\theta_j$。线路有功公式：<mark>$P_{ij} = \dfrac{\theta_i - \theta_j}{x_{ij}}$</mark>。
  - **老师 28:50 原题级提问**：**若所有母线相角同时增加相同常数 $c$，各线路有功潮流如何变化？**
    → <mark>各线路有功潮流完全不变</mark>！因 $P_{ij}'=\dfrac{(\theta_i+c)-(\theta_j+c)}{x_{ij}}=\dfrac{\theta_i-\theta_j}{x_{ij}}=P_{ij}$，仅取决于相角差（这也是必须选参考节点设 $\theta_{\text{ref}}=0$ 的原因）。
- **三、负荷持续曲线（LDC）与新能源补充校核**
  - **绘制与坐标**：将全年 8760 小时负荷<mark>从大到小降序排列</mark>；纵轴为<span class="hl-term">负荷大小（MW）</span>，横轴为<mark>负荷持续时间（h）</mark>（<span class="hl-warn">不是 1–12 月时间先后顺序！</span>）。
  - **曲线下面积**：代表<mark>全年总用电量（MWh）</mark>。
  - **特点与新能源局限**：<mark>不具有时序性（丢失先后顺序）</mark>，故高比例新能源下仅靠 LDC 不行（无法反映风光何时大发/无出力、爬坡速率及储能充放电耦合），必须补充<mark>典型日或全年 8760 小时时序生产模拟</mark>校核。
- **四、可靠性指标（老师限定只看两个：ENS 与 EENS！）**
  - **ENS（缺电量）**：某实际状态下未供电量 $\text{ENS} = \max(0,\, P_L - P_{\text{avail}})\cdot \Delta t$。
  - **EENS（期望未供电量）**：对不同停运状态按概率加权的期望未供电量 $\text{EENS} = \sum_t \sum_s p_s \max(0,\, P_{L,t}-P_{G,s,t})\Delta t$。
  - **ENS 经济损失**：<mark>$C_{\text{ENS}} = c_{\text{ENS}} \cdot \text{ENS}$</mark>（例：负荷 1000 MW、可用 900 MW、持续 1 h → $\text{ENS}=100\text{ MWh}$；单价 5000 元/MWh → 损失 **500,000 元**）。

### 4.2 对应重点 PPT 截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_screen_gep_obj.jpg" alt="录屏 GEP目标函数">
<figcaption>图 4-1：录屏 28:15 — GEP 目标函数与备用约束</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_screen_gep_res.jpg" alt="录屏 GEP备用示例">
<figcaption>图 4-2：录屏 28:38 — 最小备用裕度不等式示例</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_ch5_p05.png" alt="单母线 p.05">
<figcaption>图 4-3：《ch5-2》p.05 — 电源扩建规划 GEP 定义与目标</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_ch6_p13.png" alt="多母线 p.13">
<figcaption>

图 4-4：《ch6-4》p.13 — 直流潮流三大假设与 $P_{ij}=(\theta_i-\theta_j)/x_{ij}$

</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_ch5_p20.png" alt="单母线 p.20">
<figcaption>图 4-5：《ch5-2》p.20 — 负荷持续曲线 LDC（录屏 30:35 停留）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_ch5_p54.png" alt="单母线 p.54">
<figcaption>图 4-6：《ch5-2》p.54 — 为何风光储不宜只用 LDC 及补充时序模拟</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_ch5_p32.png" alt="单母线 p.32">
<figcaption>图 4-7：《ch5-2》p.32 — 可靠性指标 ENS 与 EENS 公式</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m4_ch5_p34.png" alt="单母线 p.34">
<figcaption>图 4-8：《ch5-2》p.34 — ENS 算例与经济损失（录屏 32:07 停留）</figcaption>
</figure>
</div>

### 4.3 雨课堂相关随堂习题与精解

#### 题 4-1 · 10-27 雨课堂单选（对应 27:25 原话） 〔答案：B〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m4_ykt_P13_ch5_p06.jpg" alt="题 4-1 · 10-27 雨课堂单选（对应 27:25 原话）">
</figure>

电源扩建规划（GEP）的核心目标即<mark>在满足约束条件下实现系统总成本最小</mark>。（注：雨课堂 `ch5-2` p.33 LOLP 题及 `ch6-4` p.72 GA 题不在本次考试范围内，已按范围排除。）

---

## 模块五：经济调度（Economic Dispatch）

链接：[章节精要](./ch07-ed-and-opf)

> **一眼抓框架**：**必考填空 + 必考计算大题**！掌握① p.5 耗量与微增率直接代入（<span class="hl-warn">kg→t 除以 1000</span>）；② **老师口述的五步计算大题规范**（目标 → 约束 → 等微增率 → 越限校核/固定重算 → 总耗量）。

### 5.1 核心考点精要

- **经济调度与等微增率准则**：满足安全与质量前提下合理分配各机组有功，使系统总燃料消耗最小。二次耗量特性 $F_i(P_i)=a_iP_i^2+b_iP_i+c_i$，耗量微增率（边际成本）<mark>$\lambda_i = \dfrac{\mathrm d F_i}{\mathrm d P_i} = 2a_i P_i + b_i$</mark>。不计网损时，所有未越限机组满足 <mark>$\lambda_1=\lambda_2=\cdots=\lambda_n=\lambda$</mark>。
- **老师 34:50–35:45 口述「计算大题五步满分流程」**：
  1. **写目标函数**：$\min F = \sum_{i=1}^{n}(a_iP_i^2+b_iP_i+c_i)$；
  2. **写约束条件**：功率平衡 $\sum P_i = P_D$ + 各机组上下限 $P_{i,\min}\le P_i\le P_{i,\max}$；
  3. **等微增率初解**：联立 $2a_iP_i+b_i=\lambda$ 与 $\sum P_i=P_D$ 求出 $\lambda$ 及各 $P_i^{(0)}$；
  4. **上下限校核与越限重算**：逐台检查上下限；若某台越限（如 $P_k^{(0)} < P_{k,\min}$），<mark>将其固定于对应边界 $P_{k,\min}$（或 $P_{k,\max}$）</mark>，用剩余负荷对其余机组**重新用等微增率求解并再次校核**；
  5. **求系统最小总耗量**：将最终 $P_i^*$ 代入各 $F_i(P_i^*)$ 求和（<span class="hl-warn">核对单位 kg/h 或 t/h</span>）。

### 5.2 对应重点 PPT 截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m5_ed_p02.png" alt="经济调度 p.02">
<figcaption>图 5-1：《经济调度与最优潮流2》p.02 — 经济调度定义（录屏 34:22）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m5_ed_p06.png" alt="经济调度 p.06">
<figcaption>图 5-2：《经济调度与最优潮流2》p.06 — 标准数学模型（目标+约束）</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m5_ed_p07.png" alt="经济调度 p.07">
<figcaption>图 5-3：《经济调度与最优潮流2》p.07 — 等微增率准则</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m5_ed_p11.png" alt="经济调度 p.11">
<figcaption>

图 5-4：《经济调度与最优潮流2》p.11 — 越限判断 $P_3=53.79<60$（录屏 34:49）

</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m5_ed_p12.png" alt="经济调度 p.12">
<figcaption>

图 5-5：《经济调度与最优潮流2》p.12 — 固定 $P_3=60$ 重算（录屏 35:12）

</figcaption>
</figure>
</div>

### 5.3 雨课堂相关随堂习题与精解

#### 题 5-1 · 12-08 雨课堂填空（录屏 34:35 亲指原题！） 〔答案：24.5；0.061〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m5_ykt_P06_ed_p05.jpg" alt="题 5-1 · 12-08 雨课堂填空（录屏 34:35 亲指原题！）">
</figure>

<span class="hl-warn">高危单位陷阱：式子系数是 kg/h，填空要 t 和 t/MWh，必须除以 1000！</span>
- $F(400)=3300+45\times 400+0.02\times 400^2=24500\text{ kg/h}=\mathbf{24.5\text{ t/h}}$；
- $\mathrm dF/\mathrm dP = 45+0.04\times 400=61\text{ kg/MWh}=\mathbf{0.061\text{ t/MWh}}$。

#### 题 5-2 · 12-08 雨课堂主观大题（录屏 35:27 逐条讲解！） 〔答案：284.62 / 376.92 / 238.46 MW〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m5_ykt_P07_ed_p13.jpg" alt="题 5-2 · 12-08 雨课堂主观大题（录屏 35:27 逐条讲解！）">
</figure>

1. **模型**：$\min F = \sum_{i=1}^3(a_iP_i^2+b_iP_i+c_i)$，约束 $P_1+P_2+P_3=900$ 且 $120\le P_1\le 500,\ 100\le P_2\le 400,\ 80\le P_3\le 350$。
2. **等微增率**：$0.06P_1+40 = 0.04P_2+42 = 0.08P_3+38 = \lambda$，代入和为 $900$ 解得 $\lambda = 3091.67/54.17 = \mathbf{57.08}$，得 <mark>$P_1=284.62,\ P_2=376.92,\ P_3=238.46\text{ MW}$</mark>。
3. **校核**：三台均在上下限内，无需重算（若考题改参数越限，按图 5-4/5-5 固定边界重算）。
4. **总耗量**：$F_{\min}=16314.79+20472.19+12536.09=\mathbf{49323.08}$（若为 kg/h 合 **49.32 t/h**）。

#### 题 5-3 · 课件 p.14 内嵌计算题（两机组练手） 〔答案：188.89 / 111.11 MW〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m5_ykt_E36_ed_p14.jpg" alt="题 5-3 · 课件 p.14 内嵌计算题（两机组练手）">
</figure>

$8+0.02P_1 = 10+0.016P_2 = \lambda$ 且 $P_1+P_2=300$，解得 $\lambda=11.78\text{ 元/MWh}$，$P_1=\mathbf{188.89\text{ MW}}$、$P_2=\mathbf{111.11\text{ MW}}$，均满足 $[50,200]$ 约束。

#### 题 5-4 · 12-08 雨课堂主观简答 〔参考要点〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m5_ykt_P08_ed_p15.jpg" alt="题 5-4 · 12-08 雨课堂主观简答">
</figure>

忽略了<span class="hl-term">网损、线路传输容量（阻塞）、节点电压、机组爬坡/启停及新能源不确定性</span>；可能导致调度方案线路过载/电压越限（不可行）、边际成本偏离真实最优、无法满足新能源波动爬坡需求。

---

## 模块六：新能源特性、净负荷与开放性案例分析

链接：[章节精要](./ch02-net-load-and-forecasting)

> **一眼抓框架**：偏开放性案例分析题——看到含风光+负荷曲线场景，直接按「**净负荷定义 → 鸭子曲线机理 → 反调峰特性 → 储能/需求响应解决手段 → 必校核约束**」五步成段作答！

### 6.1 核心考点精要

- **净负荷（Net Load）**：系统总负荷减去波动性新能源出力，即常规可控电源真正面对的需求：<mark>$P_{\text{net}}(t) = P_{\text{load}}(t) - P_{\text{wind}}(t) - P_{\text{pv}}(t)$</mark>。三大指标：<span class="hl-term">最大净负荷</span>（定装机）、<span class="hl-term">最小净负荷</span>（查弃风弃光）、<span class="hl-term">最大爬坡率</span>（查快速调节）。
- **鸭子曲线（Duck Curve）**：**午间**光伏大发压低净负荷形成“<mark>鸭腹</mark>”（易触及火电最小技术出力引发弃光）；**傍晚**光伏退出叠加上升晚高峰形成陡峭“<mark>鸭脖</mark>”（急剧向上爬坡考验备用与爬坡率）；结果使净负荷<span class="hl-term">峰谷差显著扩大</span>。
- **反调峰特性**：**光伏**白天正调峰、晚高峰无出力（<mark>夜晚反调峰</mark>）；**风电**常呈夜间大发（负荷低谷）、白天偏小（负荷高峰），拉大等效负荷峰谷差并导致夜间弃风。
- **应对与解决手段（核心得分点）**：
  - <span class="hl-term">储能系统</span>（抽蓄、电化学储能）：午间/低谷充电消纳、晚高峰放电顶峰与平抑爬坡；
  - <span class="hl-term">需求响应（DR / DSM）</span>：分时/尖峰电价、工业可中断负荷、空调与电动汽车有序充电，主动“削峰填谷”；
  - <span class="hl-term">电源与电网灵活调节</span>：火电灵活性改造（降最小出力、提爬坡率）、水电/燃气调峰、跨区互联互济。
- **需校核的系统约束**：<mark>逐时功率平衡、机组爬坡率约束、最小技术出力与启停约束、旋转/灵活性备用约束、线路传输极限与电压无功约束</mark>。

### 6.2 对应重点 PPT 截页

<div class="fig-grid-2">
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m6_forecast_p17.png" alt="负荷预测 p.17">
<figcaption>图 6-1：《负荷预测》p.17 — 净负荷概念与物理意义</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m6_forecast_p18.png" alt="负荷预测 p.18">
<figcaption>图 6-2：《负荷预测》p.18 — 净负荷典型特性：鸭子曲线</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m6_netload_p11.png" alt="工程数据 p.11">
<figcaption>图 6-3：《第二课 净负荷》p.11 — 净负荷与向上爬坡算例</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m6_netload_p13.png" alt="工程数据 p.13">
<figcaption>图 6-4：《第二课 净负荷》p.13 — 净负荷三大工程指标</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m6_peb_p44.png" alt="电力电量平衡 p.44">
<figcaption>图 6-5：《电力电量平衡》p.44 — 风电反调峰与等效负荷曲线</figcaption>
</figure>
<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/ppt/m6_peb_p45.png" alt="电力电量平衡 p.45">
<figcaption>图 6-6：《电力电量平衡》p.45 — 光伏对调峰的影响（录屏 23:19）</figcaption>
</figure>
</div>

### 6.3 雨课堂相关随堂习题与精解

#### 题 6-1 · 课件 p.50–51 需求响应互动题 〔案例举例参考〕

<figure class="fig-compact">
<img src="/images/renewable-planning/final-review/yuketang/m6_ykt_E23_peb_p50.jpg" alt="题 6-1 · 课件 p.50–51 需求响应互动题">
</figure>

<span class="hl-term">工业可中断负荷、居民空调、电动汽车有序充电、商业楼宇空调与储能</span>均具显著需求响应潜力，在开放性案例题中可直接举作需求侧削峰填谷手段。

---

## 附：2026-12-29 划重点课程完整纪要（11:34–45:01）

- **课程信息**：新能源电力系统规划与运行（26-27-1Z）｜杨帆｜2026-12-29 11:00–11:45（Y1 教 302），以下完整记录 **11:34–45:01** 全部内容。

1. **开场过渡（11:34–12:15）**：结束前半节欧洲电网规划调研，切入考试重点，决定“从后往前”逐块梳理。
2. **无功规划与 GB/T 40427—2021（12:15–22:09）**：
   - **13:59–15:10（屏幕停留《无功规划》p.23 本章小结）**：先判断电压是否合格 → 做静态无功规划与补偿（常规电容器、电抗器等）→ 必须做 $N-1$ 校核（看电压稳定性、交流 $N-1$ 能否收敛）→ 做动态无功补偿，“整个逻辑要清楚”。
   - **15:10–22:09**：提及前几天用 Codex 整理课件一时找不到 12-22 导则 PPT，转而对照雨课堂强调：**35 kV 用户电压偏差正负绝对值之和 ≤ 10%**（上偏差 $+6\%$ 则下偏差在 $-4\%$ 内）、**10 kV 配变补偿容量 20%–40%**、上节课雨课堂题目务必全部做一遍，掌握无功设备与国标规定及动态无功补偿逻辑；顺带说明本课为新课、每年修改 100 多页 PPT，不建议将课件传给下一届以免误导。
3. **电力电量平衡（22:09–23:25）**：屏幕依次翻至雨课堂“控制月”单选、p.22（热备用/冷备用）、p.30（确定性备用裕度准则）、p.45（光伏对调峰影响）。强调掌握**控制月含义**、**热备用/冷备用**基本概念与备用**按作用分类**，提示“看题即可，无需细抠冗长 PPT”。
4. **经济学原理（23:25–27:05）**：屏幕停留 p.11（$F=P(1+i)^n$）、p.19（已知 $A$ 求 $P$ 雨课堂题）、p.28–29（例 5 净现值及贴现率变化）、p.38（年费用法 NEUAC）、p.39（例 3 含残值比较）。强调**现值/等年值/将来值**复利换算、**净现值**计算与两方案比选；反复强调**不同寿命不要用最小公倍数法（易错），一律用等年值法（等效年成本 − 等效年收益）**，且必加**运行费用**、必减**残值**。
5. **电源扩建规划（27:05–32:50）**：
   - 展示 GEP 目标函数与备用裕度示例：强调在约束下使**系统总成本最小化**，计算务必计入**备用**。
   - **直流潮流（28:40–30:18）**：强调规划常用直流潮流，并追问“**所有母线相角同时增加相同常数，线路有功潮流会怎么样？去算一下！**”翻过 Garver 五节点后明确表态：“**难一点的我都没有去考核大家。**”
   - **负荷持续曲线 LDC（30:35–31:55，停留 p.20）**：掌握绘制方法（8760 从大到小排）、横轴为**持续时间**而非时间顺序、面积代表**全年电量**、**无时序性**，以及新能源下仅靠 LDC 不行、须看 PPT 末尾补充的校核方法。
   - **可靠性指标（31:55–32:50，停留 p.34–35）**：明确限定“就两个，**缺电量（ENS）**和**期望未供电量（EENS）**”。
   - **强边界声明（32:50–33:15）**：“考的我都讲了，没讲的基本不会考！不要再问我，也不要老想着补考！”
6. **经济调度（33:15–35:50）**：屏幕停留 p.2、p.5（填空题）、p.11–12（越限重算例题）、p.13（900 MW 三机组大题）。强调**经济调度**与**等微增率准则**；p.5 填空题直接代入必会；计算大题务必按五步写全：① 目标函数 → ② 约束条件 → ③ 等微增率求解 → ④ 校核是否越限及越限重算 → ⑤ 计算系统最小总耗量。
7. **新能源与净负荷（35:50–37:25）**：打开《负荷与新能源预测》目录，口述**净负荷、鸭子曲线、反调峰特性、解决手段（储能、需求响应等）与需校核约束**，明言偏开放性、结合案例分析；重申“范围已经非常窄，不要等到补考（补考内容都没讲）”。
8. **课后课题组宣讲与 AI 分享（37:25–44:34，非考试内容）**：欢迎报考研究生及选做毕设，介绍三大方向（构网型 SVG 电磁暂态建模、电算协同调峰与市场、南网无人重卡兆瓦级充电站接入配网）；分享使用 WorkBuddy 与 Codex 的体会（以往调度平台前后端外包需百万级成本，如今用 AI 半天即可落地，并举周末本地为孩子做围棋工作台“熊猫教练/竹林棋手”为例），祝大家顺利。
9. **课后学生追问考试题型（44:34–45:01）**：学生问“题型是选择题、填空题、计算题、简答题？”，教师确认：“**都在我刚刚说的里面！**”

<details>
<summary>展开完整版课程时间轴与逐段详细纪要</summary>

## 《新能源电力系统规划与运行》期末划重点完整课程纪要

- **课程名称**：新能源电力系统规划与运行（26-27-1Z）
- **授课教师**：杨帆（上海电力大学电气工程学院）
- **授课时间**：2026-12-29 11:00–11:45（教室：Y1 教 302）
- **纪要覆盖时段**：录播 **11:34 – 45:01**（全长 33 分 27 秒，含全部考前划重点、课后科研方向宣讲、AI 工具分享及下课后学生关于题型的现场追问）
- **核对依据**：录播原声逐段人工听核 + 教师电脑录屏画面逐页比对 + 雨课堂全部 12 次课堂课件与随堂题核验

---

## 一、核心概览（11:34–45:01 时间轴总览）

| 录播时间 | 主题阶段 | 核心内容与屏幕展示 |
|---|---|---|
| **11:34–12:15** | 切换进入划重点环节 | 结束欧洲规划体系调研，说明“来看大家所关心的一些环节”，开始查找并从后往前梳理本学期考试重点。 |
| **12:15–15:25** | **模块一（上）：无功规划基本步骤** | 屏幕停留在《无功规划》第 23 页「本章小结」，强调先电压合格判断 → 静态无功规划（电容器、电抗器）→ 交流 $N-1$ 校核与电压稳定/收敛判断 → 动态无功补偿的完整工程逻辑。 |
| **15:25–22:09** | **模块一（下）：GB/T 40427—2021 电压与无功导则** | 教师因用 Codex 整理课件一时未找到 12-22 导则 PPT，改为对照手机雨课堂逐项提醒：**35 kV 用户电压偏差（正负偏差绝对值之和 ≤10%）**、**10 kV 配变补偿容量范围（20%–40%）**、各类无功设备与标准规定、上节课雨课堂习题必看；同时说明 PPT 每年更新不外传。 |
| **22:09–23:25** | **模块二：电力电量平衡** | 屏幕依次打开《电力电量平衡》雨课堂单选题（控制月）、p.22（热备用/冷备用）、p.30（确定性备用裕度准则）、p.45（光伏对调峰影响）。强调掌握**控制月含义**、**热备用/冷备用**、**备用按作用分类**，且“看题即可，无需细抠冗长 PPT”。 |
| **23:25–27:05** | **模块三：经济学原理** | 屏幕依次停留在《经济学原理》p.11（$F=P(1+i)^n$）、p.19（雨课堂题：已知 $A$ 求 $P$）、p.28–29（例 5 净现值及贴现率变化）、p.38（年费用法 NEUAC）、p.39（例 3 等年值法含残值对比）。强调现值/将来值/等年值三者复利换算、净现值比较、**不同寿命方案不要用最小公倍数法而用等年值法**，且必须计入**运行费用并减去残值**。 |
| **27:05–32:50** | **模块四：电源扩建规划（单母线/多母线 GEP）** | 屏幕打开 GEP 目标函数、备用裕度示例、多母线 Garver 五节点、《单母线》p.20（LDC）、p.34–35（ENS 与 EENS 损失计算）。强调**总成本最小化目标**、**计入备用约束**、**直流潮流性质（所有母线相角同加相同常数时线路有功潮流如何变化）**、**负荷持续曲线 LDC（绘制、横纵坐标、面积意义、无时序性及新能源下补充校核）**、**可靠性指标只看 ENS 与 EENS**；明确多母线难题不考。 |
| **32:50–33:15** | 考试边界强声明 | 明确强调：“**考的我都讲了，我没讲的基本上也是不会考的！不要再问我了！也不要老想着去补考！**” |
| **33:15–35:50** | **模块五：经济调度** | 屏幕依次打开《经济调度与最优潮流2》p.2、p.5（雨课堂填空题）、p.11–12（机组出力越限重算示例）、p.13（900 MW 三机组 10 分主观大题）。强调**等微增率准则**、**填空题直接代入**，并逐条交代计算大题标准五步作答流程。 |
| **35:50–37:25** | **模块六：新能源与净负荷（开放性案例）** | 屏幕打开《负荷与新能源预测》目录，口述**净负荷**、**鸭子曲线**、**反调峰特性**、**解决手段（储能、需求响应等）**及**需校核约束**，提示为偏开放性的案例分析题；再次重申范围已非常窄，切勿等到补考。 |
| **37:25–41:25** | 课后分享（一）：课题组招生与科研方向 | 欢迎报考课题组研究生及选做毕设，介绍三大课题方向：构网型 SVG 电磁暂态电压支撑建模、电算协同（算力用电量化、调峰与市场构建）、南网无人重卡兆瓦级充电站接入配电网。 |
| **41:25–44:34** | 课后分享（二）：AI 编程工具心得 | 分享使用 WorkBuddy、Codex 的亲身体验：以往调度平台前后端开发需外包或花费百万合作，如今用 AI 半天即可独立完成，并举例周末本地开发儿童围棋工作台（“熊猫教练”“竹林棋手”），感慨 AI 能力极强并祝大家顺利。 |
| **44:34–45:01** | 课后学生追问考试题型 | 学生追问：“**题型是选择题、填空题、计算题、简答题？**”教师确认：“**都在我刚刚说的里面！**” |

---

## 二、逐段详细纪要（按录播时间轴完整还原）

### 1. 开场过渡（11:34–12:15）
- 教师结束前半节欧洲新型电力系统规划体系调研，说道：“好，我们来看一下这个大家所关心的一些环节。”
- 教师在电脑上查找课件文件夹，随后提出：“好，我们就从后往前开始吧，好吧？我们这两节课都讲了一些无功的规划。”

### 2. 无功规划与电压/无功技术导则（12:15–22:09）
- **（1）无功规划基本步骤与工程逻辑（13:59–15:10）**
  - 屏幕展示《无功规划》第 23 页「本章小结」（流程图：`DCLF规划结果 → ACLF校核 → 电压性能评价 → 静态补偿配置 → 动态补偿配置`）。
  - 教师讲解：
    1. 第一步，先判断电压是不是合格（交流潮流校核）；
    2. 之后进行**静态无功规划**，做静态补偿，典型常规设备包括**电容器、电抗器**等；
    3. 紧接着必须做 **$N-1$ 校核**，考察其**电压稳定性**以及**交流 $N-1$ 之后能不能收敛**；
    4. 若交流 $N-1$ 不收敛或电压失稳/越限，则需配置**动态无功补偿**。
  - 教师总结：“这个整个逻辑要清楚。”
- **（2）GB/T 40427—2021 导则标准与上节课雨课堂习题（15:10–22:09）**
  - 教师提到上一节课（12-22）讲过的国标内容，如 35 kV 在国标里的电压偏差范围，并强调：“上课的时候有一些例题让大家也做了，而且都非常简单，对吧？那个大家要做一下。”
  - 15:25–19:06 期间教师在电脑文件夹查找该 PPT，坦言“前几天用 Codex 给我重新整理了一下我的教学内容，结果我自己都找不到了，不会真被删了吧”，随后让学生直接看手机雨课堂记录，并自己对照手机回顾：
    - **35 kV 用户电压偏差范围**：按国标，35 kV 用户**正负偏差绝对值之和不超过 10%**（例如上偏差为 $+6\%$ 时，下偏差须在 $-4\%$ 范围内）。
    - **10 kV 配变补偿容量范围**：按导则初选比例为配变容量的 **20%–40%**。
    - **上节课所有随堂题都要看一遍**：“就是这样一节课那几个题，所有的我们的课件题目也不多，也不难，你都把它看一遍。像上节课无功补偿的话，你自己就去看一下雨课堂回顾的这个内容。”
  - **关于课件不外传的插曲说明（20:45–21:40）**：教师解释自己这门新课一共上了三四次，有 100 多个 PPT，每年都会与时俱进地重新备课修改，因此不建议私下传给下一届以免误导。
  - **模块小结（21:40–22:09）**：电压与无功部分抓住两条线——① 把上节课（12-22）雨课堂的题做一做，掌握**哪些无功设备、国标上是怎么规定的**；② 掌握今天（12-29）重点强调的**动态无功补偿与静态→N-1→动态的整个逻辑思路**。

### 3. 电力电量平衡（22:09–23:25）
- 教师打开《ch4-2 课时电力电量平衡》PPT，翻阅并点明重点：
  - **控制月**（22:29 屏幕停留雨课堂单选题「控制月的核心含义」）：强调这是专业术语，必须搞清楚“**控制月**到底含义是什么”。
  - **备用容量基本概念与分类**（22:57 屏幕停留 PPT p.22「按备用设备所处状态分类」）：强调掌握**热备用（旋转备用）、冷备用**的基本概念，以及备用容量**按作用的分类**（负荷备用、检修备用、事故备用）。
  - 23:11 屏幕翻过 p.30「确定备用容量的方法：确定性方法（备用裕度准则）」，23:19 短暂翻至 p.45「光伏对调峰的影响」。
  - **复习策略提示（23:05–23:22）**：“主要是这个。同样，你就去看一下题就可以了，你都不需要说我再去把细节的 PPT——PPT 也很多的——你不需要去那么仔细地再去过一遍。”

### 4. 经济学原理（23:25–27:05）
- 教师打开《经济学原理20260927》PPT，逐页圈定核心计算考点：
  - **资金时间价值三量互换**（23:52 屏幕停留 p.11 $F=P(1+i)^n$；24:05 停留 p.19 雨课堂主观题“年净收益 2 亿、10 年收回、利率 10% 求最大容许投资”）：
    - 强调三个基本值——**现值（$P$）、等年值（$A$）、将来值/未来值（$F$）**，以及三者之间在已知利率（复利）下的换算公式（特别是“已知现值、告诉你复利，怎么求将来值”及三者互算）。
    - 要求“同样，你去把你的这个题目做一做”。
  - **净现值（NPV）计算与方案比较**（24:25 停留 p.28 例 5 水电站 $i=10\%$；24:42 停留 p.29 $i=13\%$ 不可取）：
    - 强调必须会算整个投资的**净现值（NPV）**，以及面对两个方案时如何比较它们的净现值并得出更优方案。
  - **年费用法 / 等年值法与残值处理**（25:15 停留 p.38「(2) 年费用法 NEUAC = 等效年成本 − 等效年收益」；25:55 停留 p.39「例 3 用等年值法对不同寿命两方案比较」）：
    - 强调既有初始投资、又有**运行费用**，最后还有**残值**，计算时要全部等效成等年值：**加上运行费用、最后再减去残值**！
    - 特别叮嘱：“**不同的寿命，不要用最小公倍数的法则**，不要用（那个倍数容易出错），**用等年值的方法：等效年成本减去等效年收益**！”
  - 26:58 教师笑道：“我已经说得很细了，对不对？没有太细了啊，你自己好好看一下。”

### 5. 电源扩建规划（单母线与多母线 GEP）（27:05–32:50）
- **（1）GEP 目标函数与备用约束（27:05–28:40）**
  - 屏幕打开《第五章单母线发电扩展规划》展示「GEP 目标函数」（建设成本+运行成本）与「简单示例」（最小备用裕度不等式 $(1+\frac{\text{Res}_t}{100})PL_t \le PG_t$）。
  - 教师强调：电源扩建规划的主要目标是在一定约束下使**系统总成本最小化**；约束方面除了满足基本负荷需求外，必须考虑**备用**，计算时务必把备用考虑进去。
- **（2）直流潮流（DCLF）基本原理与核心结论（28:40–30:18）**
  - 教师指出：电源规划中通常使用**直流潮流**，要大致清楚直流潮流是怎么回事。
  - **原题级提问（28:50–29:15）**：“像在直流潮流中，<strong>所有的母线如果它的相角同时增加相同常数的话，那你线路的有功潮流会怎么样？</strong>去算一下这个！”
  - 29:32–30:18 教师翻开《ch6-4 多母线发电扩展规划》五节点 Garver 算例后明确表态：“**这个难一点的，我都没有去考核大家。**”
- **（3）负荷持续曲线（LDC）（30:35–31:55）**
  - 屏幕停留在《ch5-2_单母线电源扩建规划_详细授课版》p.20「什么是负荷持续曲线（LDC）？」。
  - 教师逐点点出考点：
    1. 概念与**绘制方法**：将全年 8760 小时负荷**从大到小排序**；
    2. 坐标轴含义：纵坐标是负荷大小，横坐标是**持续时间**（不是按一年 8760 小时的时间先后顺序）；
    3. 特点：**不具有时序性**；
    4. **曲线下面积**的物理意义：代表全年总用电量；
    5. **高比例新能源场景下的局限与补充校核**：仅靠传统 LDC 不行，还需要什么校核方法？（教师提示“在这个 PPT 里我记得最后我们是有讲的”，即典型日/全年 8760 小时时序生产模拟）。
- **（4）可靠性指标（31:55–32:50）**
  - 屏幕停留在《ch5-2》p.34–35「可靠性指标③：ENS 缺电量与 EENS 期望未供电量」及「ENS 经济损失的计算」。
  - 教师明确划定范围：“这里边可靠性的话，就两个，一个是**缺电量（ENS）**，一个是**期望未供电量（EENS）**，对不对？你去把这两个指标大概看一下。”
- **（5）强边界声明（32:50–33:15）**
  - “其他的你不要再问我考不考了！还有你不要老想着要去补考。那我说的非常直接，对不对？其他的你不用问我……**我说了，考的我都讲了，我没讲的，基本上也是不会考的！不要再问我了！**”

### 6. 经济调度（33:15–35:50）
- 教师打开《经济调度与最优潮流2》PPT：
  - **基本概念**（34:22 停留 p.2）：掌握什么是**经济调度**、什么是**等微增率准则**。
  - **填空题直接代入**（34:35 停留 p.5 雨课堂填空题）：指着该题强调“像这个填空题你要会做，这个很简单，你就代进去就行了”。
  - **含出力约束的等微增率计算大题**（34:49 停留 p.11 越限判断、35:12 停留 p.12 固定 $P_3=60$ MW 重算、35:27 & 35:42 停留 p.13 900 MW 三机组主观大题）：
    - 教师专门交代**完整答题规范**：
      1. **第一步**一定要先明确写出**目标函数**的形式；
      2. 明确写出所遵从的**约束条件**（功率平衡 + 机组出力上下限）；
      3. 再说明用**等微增率准则**求解；
      4. 求解后必须**校核**各机组出力是否满足上下限约束，若超过约束范围，按规则固定越限机组出力并对剩余机组重新求解；
      5. 最后计算系统**最小总耗量**（总功耗/总燃料消耗）。

### 7. 新能源特性、净负荷与开放性案例分析（35:50–37:25）
- 教师打开《负荷与新能源预测》目录，口述最后一块偏开放性的考点：
  - 掌握基本概念：**什么是净负荷**、**什么是鸭子曲线**（光伏午间大发、晚间退出叠加负荷形成）、**什么是反调峰特性**；
  - 掌握应对与解决手段：**储能**、**需求响应**等；
  - 掌握需校核的约束有哪些；
  - 考查风格：“这个就稍微开放性一点。你要来讲出这些基本概念，如果给你一个案例，你大概能够清楚——光伏在晚间会怎么样、在午间会怎么样，叠加上负荷后出现鸭子曲线是什么概念、反调峰特性、有什么办法去解决它等等。”
- **划重点总收尾（37:05–37:25）**：“非常具体了，我们考试就我刚刚说的这个内容。你不要等到补考，补考的内容我都没讲！……你就是按照我刚刚说的去把 PPT 好好过一遍，特别是一些题目，范围已经非常非常窄了！”

### 8. 课后课题组宣讲与 AI 工具心得分享（37:25–44:34，非考试内容）
- **（1）课题组研究生招生与毕设方向（37:25–41:25）**
  - 欢迎有意向的同学报考本课题组研究生或联系本科毕业设计。课题组同时开展**电网规划**与**构网型安全稳定**研究：
    1. **构网型 SVG 电磁暂态建模与电压支撑能力量化**：研究毫秒级动态电压支撑能力及其与控制环、开关器件的量化关系；
    2. **电算协同**：针对当前缺乏公开“电—算映射”数据的痛点，课题组在实验室服务器自行部署测试推理与训练阶段的算力用电趋势（暂不含供冷能耗），研究算力与电力协同调峰及未来电算市场机制构建；
    3. **南网无人重卡兆瓦级充电站接入配电网**：结合上海网约车改革与无人驾驶/无人重卡趋势，探讨未来私家车模式变化及兆瓦级重卡充电站接入配电网的规划与运行调度问题。
- **（2）AI 编程工具深度体验分享（41:25–44:34）**
  - 提及近期亲身使用国内 **WorkBuddy** 与国外 **Codex** 等 AI 工具的感受：去年承担上海配网部韧性调度项目需建设前后端接入平台，过去做科研只写算法，做平台需外包软件公司或长期投入上百万元与计算机团队合作；而现在借助语音化 AI 工具，电力专业研究者自己半天即可完成前后端原型。
  - 举例周末为学围棋的六岁孩子本地搭建免费围棋学习工作台，界面友好且由 AI 自动命名为“熊猫教练”“竹林棋手”。教师感慨 AI 发展远超预期，并祝全体同学一切顺利。

### 9. 下课后学生关于题型的追问（44:34–45:01）
- **学生提问（44:39）**：“老师，题型是选择题、填空题、计算题、简答题？”
- **教师回复（44:45）**：“都在我刚刚说的里面！”（印证试卷将综合涵盖上述客观题与主观计算/简答/案例分析题，且全部落在本次所划的六大模块范围内。）

</details>
