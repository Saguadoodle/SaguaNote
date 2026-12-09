import { defineConfig } from 'vitepress'

const base = process.env.VITEPRESS_BASE || '/'

const engineeringLinks = [
  { text: '学科总览', link: '/ee/' },
  { text: '数字电子技术', link: '/ee/digital-electronics/' },
  { text: '电机学', link: '/ee/electric-machinery/' },
  { text: '电力系统分析', link: '/ee/power-system-analysis/' },
  { text: '其他专业课', link: '/ee/others/' }
]

const englishLinks = [
  { text: '板块总览', link: '/english/' },
  { text: '雅思 IELTS', link: '/english/ielts/' },
  { text: 'GRE', link: '/english/gre/' }
]

const templateLinks = [
  { text: '章节精要模板', link: '/templates/chapter-note-template' },
  { text: '期末速查表模板', link: '/templates/exam-cheatsheet-template' },
  { text: '错题与实验记录模板', link: '/templates/problem-lab-template' },
  { text: '英语专项学习笔记模板', link: '/templates/english-study-template' }
]

export default defineConfig({
  lang: 'zh-CN',
  title: 'SaguaNote',
  description: '个人多领域学习知识库 · 电气工程与英语学习',
  base,
  lastUpdated: true,
  cleanUrls: true,

  markdown: {
    math: true,
    lineNumbers: false
  },

  themeConfig: {
    siteTitle: 'SaguaNote',
    nav: [
      { text: '总览', link: '/' },
      {
        text: '电气工程',
        items: engineeringLinks
      },
      {
        text: '英语学习',
        items: englishLinks
      },
      {
        text: '编写模板',
        items: templateLinks
      }
    ],

    sidebar: {
      '/ee/': [{ text: '电气工程', items: engineeringLinks }],
      '/ee/digital-electronics/': [
        {
          text: '数字电子技术',
          items: [
            engineeringLinks[0],
            { text: '课程概览', link: '/ee/digital-electronics/' },
            { text: '期末公式速查表', link: '/ee/digital-electronics/exam-cheatsheet' },
            { text: '样卷解析与实验接线', link: '/ee/digital-electronics/exercises-and-exams' }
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
            { text: '第7章 半导体存储器（待授课后补充）', link: '/ee/digital-electronics/ch07-memory' },
            { text: '第8章 555 定时器与脉冲电路（待授课后补充）', link: '/ee/digital-electronics/ch08-555-timer' },
            { text: '第9章 DAC 与 ADC（待授课后补充）', link: '/ee/digital-electronics/ch09-dac-adc' }
          ]
        }
      ],
      '/ee/electric-machinery/': [
        {
          text: '电机学',
          items: [
            engineeringLinks[0],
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
        {
          text: '电力系统分析',
          items: [
            engineeringLinks[0],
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
      '/ee/others/': [
        {
          text: '扩展专业课（预留）',
          items: [
            engineeringLinks[0],
            { text: '学科列表与教材索引', link: '/ee/others/' }
          ]
        }
      ],
      '/english/': [{ text: '英语学习', items: englishLinks }],
      '/english/ielts/': [
        {
          text: '雅思 IELTS',
          items: [
            englishLinks[0],
            englishLinks[1],
            { text: '听力', link: '/english/ielts/listening' },
            { text: '阅读', link: '/english/ielts/reading' },
            { text: '写作', link: '/english/ielts/writing' },
            { text: '口语', link: '/english/ielts/speaking' }
          ]
        }
      ],
      '/english/gre/': [
        {
          text: 'GRE',
          items: [
            englishLinks[0],
            englishLinks[2],
            { text: '语文推理', link: '/english/gre/verbal' },
            { text: '数量推理', link: '/english/gre/quantitative' },
            { text: '分析性写作', link: '/english/gre/analytical-writing' }
          ]
        }
      ],
      '/templates/': [{ text: '编写模板', items: templateLinks }]
    },

    outline: {
      level: [2, 3],
      label: '本页目录'
    },

    search: {
      provider: 'local',
      options: {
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
      prev: '上一节',
      next: '下一节'
    },

    lastUpdated: {
      text: '最后更新于'
    },

    returnToTopLabel: '回到顶部',
    sidebarMenuLabel: '板块目录',
    darkModeSwitchLabel: '主题切换'
  }
})
