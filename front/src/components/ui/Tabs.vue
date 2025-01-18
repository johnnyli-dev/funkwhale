<script setup lang="ts">
import { TABS_INJECTION_KEY } from '~/injection-keys'
import { provide, reactive, ref, watch } from 'vue'

import Button from "~/components/ui/Button.vue";

const currentTab = ref()
const tabs = reactive([] as string[])
const icons = reactive([] as string[])

provide(TABS_INJECTION_KEY, {
  currentTab,
  tabs,
  icons
})

watch(() => tabs.length, (to, from) => {
  if (from === 0) {
    currentTab.value = tabs[0]
  }
})
</script>

<template>
  <div class="funkwhale tabs">
    <div class="tabs-header">
      <Button
        v-for="(tab, index) in tabs" :key="tab" :class="{ 'is-active': currentTab === tab }"
        ghost
        @click="currentTab = tab"
        @keydown.left="currentTab = tabs[(tabs.findIndex(t => t === currentTab) - 1 + tabs.length) % tabs.length]"
        @keydown.right="currentTab = tabs[(tabs.findIndex(t => t === currentTab) + 1) % tabs.length]" class="tabs-item">
        <div class="is-spacing">{{ tab }}</div>
        <label v-if="icons[index]" class="is-icon">{{ icons[index] }}</label>
        <label>{{ tab }}</label>
      </Button>

      <div class="tabs-right">
        <slot name="tabs-right" />
      </div>
    </div>

    <slot />
  </div>
</template>

<style lang="scss">
@import './tabs.scss'
</style>
