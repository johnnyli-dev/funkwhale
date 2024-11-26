<script setup lang="ts">
import { TABS_INJECTION_KEY } from '~/injection-keys'
import { whenever } from '@vueuse/core'
import { inject, ref } from 'vue'

const title = defineProp<string>('title', { required: true })
const icon = defineProp<string|undefined>('icon')

const { currentTab, tabs, icons } = inject(TABS_INJECTION_KEY, {
  currentTab: ref(title.value),
  tabs: [],
  icons: [],
})

whenever(() => !tabs.includes(title.value), () => {
  tabs.push(title.value)
  icons.push(icon.value)
}, { immediate: true })
</script>

<template>
	<div v-if="currentTab === title" class="tab-content">
    <slot />
  </div>
</template>
