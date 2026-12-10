import type { DefaultTheme } from 'vitepress'

export interface SiteNavLink {
  text: string
  link: string
  hint?: string
}

export interface SiteNavGroup {
  id: 'ee' | 'english' | 'reading' | 'templates'
  text: string
  link?: string
  subtitle: string
  items: SiteNavLink[]
}

export const engineeringLinks: SiteNavLink[] = [
  { text: '学科总览', link: '/ee/', hint: '课程体系与索引' },
  { text: '数字电子技术', link: '/ee/digital-electronics/', hint: '第 1–9 章与速查' },
  { text: '电机学', link: '/ee/electric-machinery/', hint: '变压器与旋转电机' },
  { text: '电力系统分析', link: '/ee/power-system-analysis/', hint: '潮流、调频与调压' },
  { text: '电力电子技术', link: '/ee/power-electronics/', hint: '整流、逆变与斩波' },
  { text: '新能源电力系统规划与运行', link: '/ee/renewable-planning/', hint: '净负荷、规划与运行' },
  { text: '电力系统分析的计算机基础', link: '/ee/power-system-computing/', hint: '网络建模、故障与稳定计算' },
  { text: '工程电磁场', link: '/ee/electromagnetics/', hint: '矢量分析、静/恒定场与麦克斯韦方程' }
]

export const englishLinks: SiteNavLink[] = [
  { text: '板块总览', link: '/english/', hint: '备考结构与复盘' },
  { text: '雅思 IELTS', link: '/english/ielts/', hint: '听、读、写、说专项' },
  { text: 'GRE', link: '/english/gre/', hint: 'Verbal、Quant 与 AW' }
]

export const readingLinks: SiteNavLink[] = [
  { text: '板块总览', link: '/reading/', hint: '书目摘录与随笔' }
]

export const templateLinks: SiteNavLink[] = [
  { text: '章节精要模板', link: '/templates/chapter-note-template' },
  { text: '期末速查表模板', link: '/templates/exam-cheatsheet-template' },
  { text: '错题与实验记录模板', link: '/templates/problem-lab-template' },
  { text: '英语专项学习笔记模板', link: '/templates/english-study-template' }
]

export const brandMenuGroups: SiteNavGroup[] = [
  {
    id: 'ee',
    text: '电气工程',
    link: '/ee/',
    subtitle: '专业核心课程',
    items: engineeringLinks
  },
  {
    id: 'english',
    text: '英语学习',
    link: '/english/',
    subtitle: '学术考试备考',
    items: englishLinks
  },
  {
    id: 'reading',
    text: '读书笔记',
    link: '/reading/',
    subtitle: '精读与思考',
    items: readingLinks
  },
  {
    id: 'templates',
    text: '编写模板',
    subtitle: '笔记与高亮范式',
    items: templateLinks
  }
]

/**
 * 供 VitePress 移动端抽屉（VPNavScreen）消费的完整导航结构。
 * 桌面端顶栏已通过 EmptyNavBarMenu 隐藏平铺文字导航，统一收敛至左上角 BrandMenu。
 */
export const mobileNavItems: DefaultTheme.NavItem[] = [
  { text: '总览', link: '/' },
  {
    text: '电气工程',
    items: engineeringLinks.map(({ text, link }) => ({ text, link }))
  },
  {
    text: '英语学习',
    items: englishLinks.map(({ text, link }) => ({ text, link }))
  },
  { text: '读书笔记', link: '/reading/' },
  {
    text: '编写模板',
    items: templateLinks.map(({ text, link }) => ({ text, link }))
  }
]

/**
 * 面包屑路径映射（独立于 themeConfig.nav，避免顶栏精简影响路径导航）。
 * 仅映射真实存在 index.md 的目录路由，避免生成失效链接。
 */
export const breadcrumbDirectoryMap: Record<string, string> = {
  '/ee/': '电气工程',
  '/ee/digital-electronics/': '数字电子技术',
  '/ee/electric-machinery/': '电机学',
  '/ee/power-system-analysis/': '电力系统分析',
  '/ee/power-electronics/': '电力电子技术',
  '/ee/renewable-planning/': '新能源电力系统规划与运行',
  '/ee/power-system-computing/': '电力系统分析的计算机基础',
  '/ee/electromagnetics/': '工程电磁场',
  '/english/': '英语学习',
  '/english/ielts/': '雅思 IELTS',
  '/english/gre/': 'GRE',
  '/reading/': '读书笔记'
}
