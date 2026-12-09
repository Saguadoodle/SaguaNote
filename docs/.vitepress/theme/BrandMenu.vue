<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
import { useSidebar } from 'vitepress/theme'
import { brandMenuGroups } from '../siteNav'

const { site } = useData()
const route = useRoute()
const { hasSidebar } = useSidebar()

const rootRef = ref<HTMLElement | null>(null)
const toggleBtnRef = ref<HTMLButtonElement | null>(null)
const isOpen = ref(false)

const CLOSE_DELAY_MS = 140
let closeTimer: ReturnType<typeof setTimeout> | undefined

const eeGroup = computed(() => brandMenuGroups.find((g) => g.id === 'ee')!)
const englishGroup = computed(() => brandMenuGroups.find((g) => g.id === 'english')!)
const readingGroup = computed(() => brandMenuGroups.find((g) => g.id === 'reading')!)
const templateGroup = computed(() => brandMenuGroups.find((g) => g.id === 'templates')!)

function clearCloseTimer() {
  if (closeTimer !== undefined) {
    clearTimeout(closeTimer)
    closeTimer = undefined
  }
}

function openNow() {
  clearCloseTimer()
  isOpen.value = true
}

function closeNow() {
  clearCloseTimer()
  isOpen.value = false
}

function scheduleClose() {
  clearCloseTimer()
  closeTimer = setTimeout(() => {
    isOpen.value = false
    closeTimer = undefined
  }, CLOSE_DELAY_MS)
}

function handlePointerEnter(event: PointerEvent) {
  if (event.pointerType === 'mouse') {
    openNow()
  }
}

function handlePointerLeave(event: PointerEvent) {
  if (event.pointerType === 'mouse') {
    scheduleClose()
  }
}

function toggleOpen() {
  clearCloseTimer()
  isOpen.value = !isOpen.value
}

function handleFocusOut(event: FocusEvent) {
  const next = event.relatedTarget as Node | null
  if (!next || !rootRef.value?.contains(next)) {
    closeNow()
  }
}

function handleDocumentPointerDown(event: PointerEvent) {
  if (!isOpen.value) return
  const target = event.target as Node | null
  if (target && rootRef.value && !rootRef.value.contains(target)) {
    closeNow()
  }
}

function handleKeydown(event: KeyboardEvent) {
  if (event.key === 'Escape' && isOpen.value) {
    event.preventDefault()
    closeNow()
    toggleBtnRef.value?.focus()
  }
}

function normalizePath(rawPath: string): string {
  const base = site.value.base || '/'
  let p = rawPath
  if (base !== '/' && p.startsWith(base)) {
    p = `/${p.slice(base.length)}`
  }
  p = p.replace(/index\.html$/, '').replace(/\.html$/, '')
  if (!p.startsWith('/')) p = `/${p}`
  return p
}

const currentPath = computed(() => normalizePath(route.path))

function isLinkActive(targetLink: string): boolean {
  const cur = currentPath.value
  const target = normalizePath(targetLink)
  if (target === '/') {
    return cur === '/'
  }
  // 领域总览路由（如 /ee/、/english/、/reading/）采用精确匹配，避免与下级课程同时激活
  if (target === '/ee/' || target === '/english/' || target === '/reading/') {
    return cur === target || `${cur}/` === target
  }
  if (target.endsWith('/')) {
    return cur === target || `${cur}/` === target || cur.startsWith(target)
  }
  return cur === target
}

watch(() => route.path, closeNow)

onMounted(() => {
  document.addEventListener('pointerdown', handleDocumentPointerDown)
  document.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  clearCloseTimer()
  document.removeEventListener('pointerdown', handleDocumentPointerDown)
  document.removeEventListener('keydown', handleKeydown)
})
</script>

<template>
  <div
    ref="rootRef"
    class="VPNavBarTitle brand-menu"
    :class="{ 'has-sidebar': hasSidebar, 'is-open': isOpen }"
    @pointerenter="handlePointerEnter"
    @pointerleave="handlePointerLeave"
    @focusout="handleFocusOut"
  >
    <div class="brand-trigger-bar">
      <a
        class="brand-home-link"
        :href="withBase('/')"
        aria-label="SaguaNote 首页"
        @click="closeNow"
      >
        <span class="brand-crest" aria-hidden="true">
          <svg
            class="brand-crest-svg"
            viewBox="0 0 40 40"
            width="34"
            height="34"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
          >
            <defs>
              <linearGradient id="sg-crest-gold" x1="4" y1="4" x2="36" y2="36" gradientUnits="userSpaceOnUse">
                <stop offset="0%" stop-color="var(--brand-gold-1)" />
                <stop offset="55%" stop-color="var(--brand-gold-2)" />
                <stop offset="100%" stop-color="var(--brand-gold-3)" />
              </linearGradient>
              <linearGradient id="sg-crest-forest" x1="8" y1="32" x2="32" y2="8" gradientUnits="userSpaceOnUse">
                <stop offset="0%" stop-color="var(--brand-forest-1)" />
                <stop offset="100%" stop-color="var(--brand-forest-2)" />
              </linearGradient>
              <radialGradient id="sg-crest-surface" cx="38%" cy="30%" r="72%">
                <stop offset="0%" stop-color="var(--brand-surface-1)" />
                <stop offset="100%" stop-color="var(--brand-surface-2)" />
              </radialGradient>
            </defs>

            <!-- 学院八角纹章外盾 -->
            <path
              d="M14.2 3.2H25.8L36.8 14.2V25.8L25.8 36.8H14.2L3.2 25.8V14.2L14.2 3.2Z"
              fill="url(#sg-crest-surface)"
              stroke="url(#sg-crest-gold)"
              stroke-width="1.35"
              stroke-linejoin="round"
            />
            <!-- 内层细线环 -->
            <path
              d="M15.4 6.2H24.6L33.8 15.4V24.6L24.6 33.8H15.4L6.2 24.6V15.4L15.4 6.2Z"
              stroke="url(#sg-crest-forest)"
              stroke-opacity="0.42"
              stroke-width="0.8"
              stroke-linejoin="round"
            />

            <!-- 四向星点饰钉 -->
            <circle cx="20" cy="4.7" r="1.05" fill="url(#sg-crest-gold)" />
            <circle cx="20" cy="35.3" r="1.05" fill="url(#sg-crest-gold)" />
            <circle cx="4.7" cy="20" r="1.05" fill="url(#sg-crest-gold)" />
            <circle cx="35.3" cy="20" r="1.05" fill="url(#sg-crest-gold)" />

            <!-- 翻开的精装书页 -->
            <path
              d="M20 28.4C17.4 26.8 13.7 26.4 10.6 27.1V19.6C13.7 18.9 17.4 19.5 20 21.4C22.6 19.5 26.3 18.9 29.4 19.6V27.1C26.3 26.4 22.6 26.8 20 28.4Z"
              stroke="url(#sg-crest-forest)"
              stroke-width="1.45"
              stroke-linecap="round"
              stroke-linejoin="round"
            />
            <path
              d="M20 21.4V28.4"
              stroke="url(#sg-crest-gold)"
              stroke-width="1.25"
              stroke-linecap="round"
            />
            <!-- 书页内细金饰弧 -->
            <path
              d="M13.2 22.1C15 21.9 16.9 22.2 18.2 23.1M26.8 22.1C25 21.9 23.1 22.2 21.8 23.1"
              stroke="url(#sg-crest-gold)"
              stroke-opacity="0.78"
              stroke-width="0.95"
              stroke-linecap="round"
            />

            <!-- 叶脉与微电路节点对称升腾 -->
            <path
              d="M20 19.6V12.8"
              stroke="url(#sg-crest-forest)"
              stroke-width="1.25"
              stroke-linecap="round"
            />
            <path
              d="M20 17.6C18 15.6 15.8 14.9 13.4 15.1M20 17.6C22 15.6 24.2 14.9 26.6 15.1"
              stroke="url(#sg-crest-forest)"
              stroke-width="1.15"
              stroke-linecap="round"
            />
            <circle cx="12.6" cy="15.1" r="1.35" fill="url(#sg-crest-gold)" />
            <circle cx="27.4" cy="15.1" r="1.35" fill="url(#sg-crest-gold)" />

            <!-- 顶端四芒启明星 -->
            <path
              d="M20 7.7L21.05 10.25L23.6 11.3L21.05 12.35L20 14.9L18.95 12.35L16.4 11.3L18.95 10.25L20 7.7Z"
              fill="url(#sg-crest-gold)"
            />
          </svg>
        </span>

        <span class="brand-wordmark">
          <span class="brand-word-primary">Sagua</span><span class="brand-word-accent">Note</span>
        </span>
      </a>

      <button
        ref="toggleBtnRef"
        type="button"
        class="brand-chevron-btn"
        :aria-expanded="isOpen"
        aria-controls="brand-nav-panel"
        aria-label="展开全站导航菜单"
        @click.stop="toggleOpen"
      >
        <svg
          class="brand-chevron-icon"
          viewBox="0 0 16 16"
          width="13"
          height="13"
          fill="none"
          aria-hidden="true"
        >
          <path
            d="M3.75 6.25L8 10.5L12.25 6.25"
            stroke="currentColor"
            stroke-width="1.6"
            stroke-linecap="round"
            stroke-linejoin="round"
          />
        </svg>
      </button>
    </div>

    <Transition name="brand-pop">
      <div v-show="isOpen" class="brand-popover-wrap">
        <nav
          id="brand-nav-panel"
          class="brand-popover"
          aria-label="全站导航"
        >
          <div class="brand-popover-top">
            <a
              class="brand-overview-link"
              :class="{ 'is-active': isLinkActive('/') }"
              :href="withBase('/')"
              @click="closeNow"
            >
              <span class="brand-overview-main">
                <svg
                  class="brand-section-icon"
                  viewBox="0 0 18 18"
                  width="16"
                  height="16"
                  fill="none"
                  aria-hidden="true"
                >
                  <path
                    d="M3 8.25L9 3.25L15 8.25V14.5C15 14.91 14.66 15.25 14.25 15.25H10.75V10.75H7.25V15.25H3.75C3.34 15.25 3 14.91 3 14.5V8.25Z"
                    stroke="currentColor"
                    stroke-width="1.35"
                    stroke-linejoin="round"
                  />
                </svg>
                <span class="brand-overview-text">总览</span>
                <span class="brand-overview-desc">知识库首页 · 三大领域入口</span>
              </span>
              <span class="brand-overview-arrow" aria-hidden="true">→</span>
            </a>
          </div>

          <div class="brand-popover-grid">
            <section class="brand-group brand-group--ee">
              <div class="brand-group-header">
                <a
                  class="brand-group-title"
                  :href="withBase(eeGroup.link!)"
                  @click="closeNow"
                >
                  <span class="brand-group-dot" aria-hidden="true" />
                  <span>{{ eeGroup.text }}</span>
                </a>
                <span class="brand-group-sub">{{ eeGroup.subtitle }}</span>
              </div>
              <ul class="brand-group-list">
                <li v-for="item in eeGroup.items" :key="item.link">
                  <a
                    class="brand-nav-link"
                    :class="{ 'is-active': isLinkActive(item.link) }"
                    :href="withBase(item.link)"
                    @click="closeNow"
                  >
                    <span class="brand-nav-label">{{ item.text }}</span>
                    <span v-if="item.hint" class="brand-nav-hint">{{ item.hint }}</span>
                  </a>
                </li>
              </ul>
            </section>

            <div class="brand-group-col">
              <section class="brand-group brand-group--english">
                <div class="brand-group-header">
                  <a
                    class="brand-group-title"
                    :href="withBase(englishGroup.link!)"
                    @click="closeNow"
                  >
                    <span class="brand-group-dot" aria-hidden="true" />
                    <span>{{ englishGroup.text }}</span>
                  </a>
                  <span class="brand-group-sub">{{ englishGroup.subtitle }}</span>
                </div>
                <ul class="brand-group-list">
                  <li v-for="item in englishGroup.items" :key="item.link">
                    <a
                      class="brand-nav-link"
                      :class="{ 'is-active': isLinkActive(item.link) }"
                      :href="withBase(item.link)"
                      @click="closeNow"
                    >
                      <span class="brand-nav-label">{{ item.text }}</span>
                      <span v-if="item.hint" class="brand-nav-hint">{{ item.hint }}</span>
                    </a>
                  </li>
                </ul>
              </section>

              <section class="brand-group brand-group--reading">
                <div class="brand-group-header">
                  <a
                    class="brand-group-title"
                    :href="withBase(readingGroup.link!)"
                    @click="closeNow"
                  >
                    <span class="brand-group-dot" aria-hidden="true" />
                    <span>{{ readingGroup.text }}</span>
                  </a>
                  <span class="brand-group-sub">{{ readingGroup.subtitle }}</span>
                </div>
                <ul class="brand-group-list">
                  <li v-for="item in readingGroup.items" :key="item.link">
                    <a
                      class="brand-nav-link"
                      :class="{ 'is-active': isLinkActive(item.link) }"
                      :href="withBase(item.link)"
                      @click="closeNow"
                    >
                      <span class="brand-nav-label">{{ item.text }}</span>
                      <span v-if="item.hint" class="brand-nav-hint">{{ item.hint }}</span>
                    </a>
                  </li>
                </ul>
              </section>
            </div>
          </div>

          <section class="brand-popover-footer">
            <div class="brand-footer-head">
              <span class="brand-footer-title">{{ templateGroup.text }}</span>
              <span class="brand-footer-sub">{{ templateGroup.subtitle }}</span>
            </div>
            <ul class="brand-template-list">
              <li v-for="item in templateGroup.items" :key="item.link">
                <a
                  class="brand-template-chip"
                  :class="{ 'is-active': isLinkActive(item.link) }"
                  :href="withBase(item.link)"
                  @click="closeNow"
                >
                  {{ item.text }}
                </a>
              </li>
            </ul>
          </section>
        </nav>
      </div>
    </Transition>
  </div>
</template>
