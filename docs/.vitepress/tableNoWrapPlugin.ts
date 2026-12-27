import type MarkdownIt from 'markdown-it'
import type Token from 'markdown-it/lib/token.mjs'

function visibleWidth(text: string) {
  return Array.from(text).reduce((width, char) =>
    width + (char.codePointAt(0)! < 128 ? 0.58 : 1), 0)
}

function measure(inline: Token) {
  let line = 0
  let max = 0
  for (const part of inline.children ?? []) {
    if (part.type === 'hardbreak' || (part.type === 'html_inline' && /^<br\s*\/?>/i.test(part.content))) {
      max = Math.max(max, line)
      line = 0
    } else if (part.type === 'link_open') {
      if (part.attrGet('href')?.startsWith('#t')) line += 1.5
    } else if (part.type.startsWith('math')) {
      const formula = part.content
        .replace(/\\(?:left|right|mathrm|mathbf|text|frac|dfrac|displaystyle)\b/g, '')
        .replace(/\\[a-zA-Z]+/g, 'x')
        .replace(/[{}_^\s]/g, '')
      line += visibleWidth(formula)
    } else if (part.type !== 'html_inline') {
      line += visibleWidth(part.content)
    }
  }
  return Math.max(max, line)
}

export function tableNoWrapPlugin(md: MarkdownIt) {
  // VitePress hard-codes the opening tag, dropping attributes added by core rules.
  md.renderer.rules.table_open = (tokens, index, options, _env, renderer) => {
    tokens[index].attrSet('tabindex', '0')
    return renderer.renderToken(tokens, index, options)
  }

  md.core.ruler.push('table_no_wrap', ({ tokens }) => {
    const tables: number[] = []
    tokens.forEach((token, index) => {
      if (token.type === 'table_open') tables.push(index)
      if (token.type !== 'table_close') return
      const start = tables.pop()!
      const columns: { cell: Token, width: number }[][] = []
      let column = 0
      for (let i = start; i < index; i++) {
        const cell = tokens[i]
        if (cell.type === 'tr_open') column = 0
        if (cell.type !== 'th_open' && cell.type !== 'td_open') continue
        const entries = columns[column] ??= []
        entries.push({ cell, width: measure(tokens[i + 1]) })
        column++
      }

      // Reserve space for prose and include horizontal padding in the 688px budget.
      let budget = 0
      for (const entries of columns) {
        const max = Math.max(...entries.map(entry => entry.width))
        const compact = max <= 8.5
        const minimum = compact ? max : 10
        for (const { cell, width } of entries) {
          if (compact) cell.attrJoin('class', 'col-nowrap')
          else if (cell.tag === 'th' && width <= 8) cell.attrJoin('class', 'th-nowrap')
          else if (width <= 8) cell.attrJoin('class', 'cell-nowrap')
        }
        budget += minimum + 1.35
      }
      if (budget > 45) tokens[start].attrJoin('class', 'table-wide-scroll')
    })
  })
}
