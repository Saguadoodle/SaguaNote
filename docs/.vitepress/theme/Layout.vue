<script setup lang="ts">
import { computed, nextTick, provide, watch } from 'vue'
import { useData, withBase, type DefaultTheme as Theme } from 'vitepress'
import DefaultTheme from 'vitepress/theme'

const { frontmatter, isDark, page, theme } = useData<Theme.Config>()
const { Layout } = DefaultTheme

const breadcrumbs = computed(() => {
  const parts = page.value.relativePath.split('/')
  const links = (theme.value.nav ?? []).flatMap((item) =>
    'items' in item && item.items ? item.items : [item]
  )
  const depth = parts.at(-1) === 'index.md' ? -2 : -1
  return parts.slice(0, depth).flatMap((_, index) => {
    const path = `/${parts.slice(0, index + 1).join('/')}/`
    const link = links.find((item) => 'link' in item && item.link === path)
    return link && 'link' in link ? [{ text: link.text, link: link.link }] : []
  })
})

function allowMotion() {
  return window.matchMedia('screen and (prefers-reduced-motion: no-preference)').matches
}

let appearanceTransition: ViewTransition | undefined
provide('toggle-appearance', () => {
  const toggle = () => { isDark.value = !isDark.value }
  if (!allowMotion() || !document.startViewTransition) {
    toggle()
    return
  }

  appearanceTransition?.skipTransition()
  appearanceTransition = document.startViewTransition(async () => {
    toggle()
    await nextTick()
  })
})

let pageAnimation: Animation | undefined
watch(() => page.value.relativePath, () => {
  pageAnimation?.cancel()
  if (!allowMotion()) return

  pageAnimation = document.querySelector('.VPContent')?.animate(
    [
      { opacity: 0.55, transform: 'translateY(5px)' },
      { opacity: 1, transform: 'translateY(0)' }
    ],
    { duration: 240, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' }
  )
}, { flush: 'post' })
</script>

<template>
  <Layout>
    <template #home-hero-actions-after>
      <div v-if="page.relativePath === 'index.md' && frontmatter.features?.length" class="forest-hero-actions">
        <a
          v-for="(feature, index) in frontmatter.features"
          :key="feature.link"
          :href="withBase(feature.link)"
          :class="['forest-button', index === 0 ? 'brand' : 'alt']"
        >{{ feature.title }}</a>
      </div>
    </template>

    <template #doc-before>
      <nav v-if="breadcrumbs.length" aria-label="页面路径" class="forest-breadcrumb">
        <ol>
          <li v-for="item in breadcrumbs" :key="item.link">
            <a :href="withBase(item.link)">{{ item.text }}</a>
          </li>
          <li aria-current="page">{{ page.title }}</li>
        </ol>
      </nav>
    </template>
  </Layout>
</template>
