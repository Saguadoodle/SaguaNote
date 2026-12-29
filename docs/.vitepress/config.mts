import { tableNoWrapPlugin } from './tableNoWrapPlugin'
import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vitepress'
import {
  engineeringLinks,
  englishLinks,
  mobileNavItems,
  readingLinks,
  templateLinks
} from './siteNav'

const base = process.env.VITEPRESS_BASE || '/'

const eeParentGroup = {
  text: '上级领域',
  items: [{ text: '← 电气工程 · 学科总览', link: '/ee/' }]
}

const englishParentGroup = {
  text: '上级领域',
  items: [{ text: '← 英语学习 · 板块总览', link: '/english/' }]
}

export default defineConfig({
  lang: 'zh-CN',
  title: 'SaguaNote',
  description: '个人多领域学习知识库 · 电气工程、英语学习与读书笔记',
  base,
  lastUpdated: true,
  cleanUrls: true,
  // Bound peak build memory while indexing and rendering the long vocabulary pages.
  buildConcurrency: 8,

  vite: {
    resolve: {
      alias: [
        {
          find: /^.*\/VPNavBarTitle\.vue$/,
          replacement: fileURLToPath(new URL('./theme/BrandMenu.vue', import.meta.url))
        },
        {
          find: /^.*\/VPNavBarMenu\.vue$/,
          replacement: fileURLToPath(new URL('./theme/EmptyNavBarMenu.vue', import.meta.url))
        }
      ]
    }
  },

  markdown: {
    config(md) {
      md.use(tableNoWrapPlugin)
    },
    math: true,
    lineNumbers: false
  },

  themeConfig: {
    siteTitle: 'SaguaNote',
    nav: mobileNavItems,

    sidebar: {
      '/ee/': [
        {
          text: '电气工程',
          items: engineeringLinks.map(({ text, link }) => ({ text, link }))
        }
      ],
      '/ee/digital-electronics/': [
        eeParentGroup,
        {
          text: '数字电子技术',
          items: [
            { text: '课程概览', link: '/ee/digital-electronics/' },
            { text: '期末公式速查表', link: '/ee/digital-electronics/exam-cheatsheet' },
            { text: '题型拆解', link: '/ee/digital-electronics/problem-patterns' },
            { text: '样卷解析', link: '/ee/digital-electronics/exam-papers' },
            { text: '实验接线', link: '/ee/digital-electronics/labs' }
          ]
        },
        {
          text: '章节精要（第 1–9 章）',
          items: [
            { text: '第1章 数字逻辑概论', link: '/ee/digital-electronics/ch01-logic-intro' },
            { text: '第2章 逻辑代数与卡诺图', link: '/ee/digital-electronics/ch02-boolean-algebra' },
            { text: '第3章 逻辑门电路', link: '/ee/digital-electronics/ch03-logic-gates' },
            { text: '第4章 组合逻辑电路', link: '/ee/digital-electronics/ch04-combinational-logic' },
            { text: '第5章 锁存器和触发器', link: '/ee/digital-electronics/ch05-latches-flipflops' },
            { text: '第6章 时序逻辑电路', link: '/ee/digital-electronics/ch06-sequential-logic' },
            { text: '第7章 半导体存储器', link: '/ee/digital-electronics/ch07-memory' },
            { text: '第8章 555 定时器与脉冲电路', link: '/ee/digital-electronics/ch08-555-timer' },
            { text: '第9章 DAC 与 ADC', link: '/ee/digital-electronics/ch09-dac-adc' }
          ]
        }
      ],
      '/ee/electric-machinery/': [
        eeParentGroup,
        {
          text: '电机学',
          items: [
            { text: '课程概览', link: '/ee/electric-machinery/' },
            { text: '期末核心公式与对比总表', link: '/ee/electric-machinery/exam-cheatsheet' },
            { text: '模拟试题解析', link: '/ee/electric-machinery/exercises-and-exams' },
            { text: '实验接线与要点', link: '/ee/electric-machinery/labs' }
          ]
        },
        {
          text: '章节精要（第 1–6 章）',
          items: [
            { text: '第 1 章 绪论与磁路基础', link: '/ee/electric-machinery/ch01-intro' },
            { text: '第 2 章 变压器', link: '/ee/electric-machinery/ch02-transformer' },
            { text: '第 3 章 交流绕组的电动势与磁动势', link: '/ee/electric-machinery/ch03-ac-windings' },
            { text: '第 4 章 同步电机', link: '/ee/electric-machinery/ch04-synchronous-machines' },
            { text: '第 5 章 异步电机', link: '/ee/electric-machinery/ch05-asynchronous-machines' },
            { text: '第 6 章 直流电机', link: '/ee/electric-machinery/ch06-dc-machines' }
          ]
        }
      ],
      '/ee/power-system-analysis/': [
        eeParentGroup,
        {
          text: '电力系统分析',
          items: [
            { text: '课程概览', link: '/ee/power-system-analysis/' },
            { text: '期末核心公式与潮流速查', link: '/ee/power-system-analysis/exam-cheatsheet' },
            { text: 'ETAP 仿真与潮流实验笔记', link: '/ee/power-system-analysis/etap-labs' }
          ]
        },
        {
          text: '章节精要（第 1–6 章）',
          items: [
            { text: '第 1 章 电力系统基本概念', link: '/ee/power-system-analysis/ch01-basic-concepts' },
            { text: '第 2 章 电力系统等值电路', link: '/ee/power-system-analysis/ch02-equivalent-circuits' },
            { text: '第 3 章 简单电力系统潮流计算', link: '/ee/power-system-analysis/ch03-simple-power-flow' },
            { text: '第 4 章 复杂电力系统潮流分布计算', link: '/ee/power-system-analysis/ch04-complex-power-flow' },
            { text: '第 5 章 电力系统频率的特性与调整', link: '/ee/power-system-analysis/ch05-frequency-control' },
            { text: '第 6 章 电力系统无功功率平衡与电压调整', link: '/ee/power-system-analysis/ch06-voltage-control' }
          ]
        }
      ],
      '/ee/power-electronics/': [
        eeParentGroup,
        {
          text: '电力电子技术',
          items: [
            { text: '课程概览', link: '/ee/power-electronics/' },
            { text: '期末核心公式与波形速查表', link: '/ee/power-electronics/exam-cheatsheet' },
            { text: '期末题型复习与样卷精讲', link: '/ee/power-electronics/exam-review' }
          ]
        },
        {
          text: '章节精要（第 0–5 章）',
          items: [
            { text: '第 0 章 绪论', link: '/ee/power-electronics/ch00-intro' },
            { text: '第 1 章 电力电子器件', link: '/ee/power-electronics/ch01-devices' },
            { text: '第 2 章 交流–直流（AC–DC）变换', link: '/ee/power-electronics/ch02-rectifiers' },
            { text: '第 3 章 直流–交流（DC–AC）变换', link: '/ee/power-electronics/ch03-inverters' },
            { text: '第 4 章 直流–直流（DC–DC）变换', link: '/ee/power-electronics/ch04-choppers' },
            { text: '第 5 章 交流–交流变换', link: '/ee/power-electronics/ch05-ac-ac' }
          ]
        }
      ],
      '/ee/renewable-planning/': [
        eeParentGroup,
        {
          text: '新能源电力系统规划与运行',
          items: [
            { text: '课程概览', link: '/ee/renewable-planning/' },
            { text: '期末复习总纲', link: '/ee/renewable-planning/final-review-outline' },
            { text: '期末核心公式与模型速查表', link: '/ee/renewable-planning/exam-cheatsheet' }
          ]
        },
        {
          text: '章节精要（第 1–9 章）',
          items: [
            { text: '第 1 章 课程导引与新能源电力系统基本概念', link: '/ee/renewable-planning/ch01-foundations' },
            { text: '第 2 章 工程数据、净负荷与功率预测', link: '/ee/renewable-planning/ch02-net-load-and-forecasting' },
            { text: '第 3 章 电力系统经济学基本原理', link: '/ee/renewable-planning/ch03-economics' },
            { text: '第 4 章 电力电量平衡与新能源消纳', link: '/ee/renewable-planning/ch04-power-energy-balance' },
            { text: '第 5 章 单母线电源扩建规划', link: '/ee/renewable-planning/ch05-single-bus-gep' },
            { text: '第 6 章 多母线发电扩展规划', link: '/ee/renewable-planning/ch06-multi-bus-gep' },
            { text: '第 7 章 经济调度与最优潮流', link: '/ee/renewable-planning/ch07-ed-and-opf' },
            { text: '第 8 章 新能源并网与不确定性运行', link: '/ee/renewable-planning/ch08-uncertainty-operation' },
            { text: '第 9 章 电压与无功控制', link: '/ee/renewable-planning/ch09-voltage-reactive-control' }
          ]
        }
      ],
      '/ee/power-system-computing/': [
        eeParentGroup,
        {
          text: '电力系统分析的计算机基础',
          items: [
            { text: '课程概览', link: '/ee/power-system-computing/' },
            { text: '期末复习总纲', link: '/ee/power-system-computing/final-review-outline' },
            { text: '期末复习课脉络与综合自测', link: '/ee/power-system-computing/review-lecture-notes' },
            { text: '期末核心公式与算法速查表', link: '/ee/power-system-computing/exam-cheatsheet' }
          ]
        },
        {
          text: '章节精要（第 1–6 章）',
          items: [
            { text: '第 1 章 电力网络的数学模型及求解方法', link: '/ee/power-system-computing/ch01-network-models' },
            { text: '第 2 章 电力系统潮流计算', link: '/ee/power-system-computing/ch02-power-flow' },
            { text: '第 3 章 电力系统故障分析的计算机算法', link: '/ee/power-system-computing/ch03-fault-analysis' },
            { text: '第 4 章 发电机组和负荷的数学模型', link: '/ee/power-system-computing/ch04-generator-load-models' },
            { text: '第 5 章 电力系统暂态稳定计算', link: '/ee/power-system-computing/ch05-transient-stability' },
            { text: '第 6 章 电力系统小干扰稳定分析', link: '/ee/power-system-computing/ch06-small-signal-stability' }
          ]
        }
      ],
      '/ee/electromagnetics/': [
        eeParentGroup,
        {
          text: '工程电磁场',
          items: [
            { text: '课程概览', link: '/ee/electromagnetics/' },
            { text: '期末核心公式与定理速查表', link: '/ee/electromagnetics/exam-cheatsheet' },
            { text: '期末总复习与典型习题精解', link: '/ee/electromagnetics/exercises-and-review' }
          ]
        },
        {
          text: '章节精要（第 -1–4 章）',
          items: [
            { text: '第 -1 章 高等数学基础', link: '/ee/electromagnetics/ch-1-calculus-foundation' },
            { text: '第 0 章 绪论与矢量分析', link: '/ee/electromagnetics/ch00-vector-analysis' },
            { text: '第 1 章 静电场', link: '/ee/electromagnetics/ch01-electrostatics' },
            { text: '第 2 章 恒定电场', link: '/ee/electromagnetics/ch02-steady-electric-field' },
            { text: '第 3 章 恒定磁场', link: '/ee/electromagnetics/ch03-magnetostatics' },
            { text: '第 4 章 时变电磁场', link: '/ee/electromagnetics/ch04-time-varying-fields' }
          ]
        }
      ],
      '/english/': [
        {
          text: '英语学习',
          items: englishLinks.map(({ text, link }) => ({ text, link }))
        }
      ],
      '/english/ielts/': [
        englishParentGroup,
        {
          text: '雅思 IELTS',
          items: [
            { text: '备考总览', link: '/english/ielts/' },
            { text: '剑桥真题 C01–C21 索引', link: '/english/ielts/cambridge-index' }
          ]
        },
        {
          text: '四科精研与笔记',
          items: [
            { text: '听力', link: '/english/ielts/listening' },
            { text: '阅读', link: '/english/ielts/reading' },
            { text: '写作', link: '/english/ielts/writing' },
            { text: '口语', link: '/english/ielts/speaking' },
            { text: '个人口语 Part 2 事件类笔记', link: '/english/ielts/speaking-part2-notes' }
          ]
        },
        {
          text: '专项词库与自测',
          items: [
            { text: '听力词库', link: '/english/ielts/vocab-listening' },
            { text: '阅读冲刺词库', link: '/english/ielts/vocab-reading-sprint' },
            { text: '阅读 C13–16 词库', link: '/english/ielts/vocab-reading-c13-16' },
            { text: '阅读 C17–20 词库', link: '/english/ielts/vocab-reading-c17-20' },
            { text: '写作冲刺词库', link: '/english/ielts/vocab-writing' }
          ]
        }
      ],
      '/english/gre/': [
        englishParentGroup,
        {
          text: 'GRE',
          items: [
            { text: '科目概览', link: '/english/gre/' },
            { text: '语文推理', link: '/english/gre/verbal' },
            { text: '数量推理', link: '/english/gre/quantitative' },
            { text: '分析性写作', link: '/english/gre/analytical-writing' }
          ]
        },
        {
          text: '考纲词库与自测',
          items: [
            { text: '高频必背核心词库', link: '/english/gre/vocab-core-high' },
            { text: '核心主干词库', link: '/english/gre/vocab-core-essential' },
            { text: '国际进阶拓展词库', link: '/english/gre/vocab-advanced-intl' },
            { text: '考纲通用学术词库', link: '/english/gre/vocab-syllabus-academic' },
            { text: '考纲高难生僻词库', link: '/english/gre/vocab-syllabus-rare' },
            { text: '句子等价同义词群与词根', link: '/english/gre/vocab-se-synonyms' }
          ]
        }
      ],
      '/reading/': [
        {
          text: '读书笔记',
          items: readingLinks.map(({ text, link }) => ({ text, link }))
        }
      ],
      '/templates/': [
        {
          text: '编写模板',
          items: templateLinks.map(({ text, link }) => ({ text, link }))
        }
      ]
    },

    outline: {
      level: [2, 3],
      label: '本页目录'
    },

    search: {
      provider: 'local',
      options: {
        _render(source, env, md) {
          // Index each generated GRE headword once, under its List or letter anchor.
          // The full definitions and dictation prompts still render in the page.
          if (env.relativePath.startsWith('english/gre/') &&
              source.includes('<!-- Generated by scripts/build_gre_vocab.py -->')) {
            source = source
              .replace(/^<details>[^]*?^<\/details>$/gm, '')
              .replace(/^\| ([a-z][a-z .-]*) \|.*$/gm, '$1')
              .replace(/^\|.*$/gm, '')
          }
          const html = md.render(source, env)
          return env.frontmatter?.search === false ? '' : html
        },
        miniSearch: {
          options: {
            tokenize(text) {
              // 中文使用相邻字索引，英文与器件型号保留完整词。
              return (text.match(/\p{Script=Han}+|[A-Za-z0-9_]+/gu) ?? []).flatMap((word) => {
                const chars = Array.from(word)
                return /^\p{Script=Han}{2}/u.test(word)
                  ? chars.slice(0, -1).map((char, index) => char + chars[index + 1])
                  : [word]
              })
            }
          },
          searchOptions: { combineWith: 'AND' }
        },
        translations: {
          button: {
            buttonText: '搜索知识点 / 公式',
            buttonAriaLabel: '搜索知识点'
          },
          modal: {
            noResultsText: '未找到相关知识点',
            resetButtonTitle: '清空查询',
            footer: {
              selectText: '选择',
              navigateText: '切换',
              closeText: '关闭'
            }
          }
        }
      }
    },

    docFooter: {
      prev: false,
      next: false
    },

    lastUpdated: {
      text: '最后更新于'
    },

    returnToTopLabel: '回到顶部',
    sidebarMenuLabel: '板块目录',
    darkModeSwitchLabel: '主题切换'
  }
})
