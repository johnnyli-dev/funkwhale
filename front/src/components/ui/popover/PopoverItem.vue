<script setup lang="ts">
import { inject, ref } from 'vue'
import { POPOVER_CONTEXT_INJECTION_KEY, type PopoverContext } from '~/injection-keys'

const emit = defineEmits<{'internal:id': [value: number]}>()

const { parentPopoverContext } = defineProps<{ parentPopoverContext?: PopoverContext }>()
const { items, hoveredItem } = parentPopoverContext ?? inject(POPOVER_CONTEXT_INJECTION_KEY, {
  items: ref(0),
  hoveredItem: ref(-2)
})

const id = items.value++
emit('internal:id', id)
</script>

<template>
  <div
    @mouseover="hoveredItem = id"
    class="popover-item"
    >
    <slot />

    <div class="after" />
    <slot name="after" />
  </div>
</template>

<style scoped>
  div { color:var(--fw-text-color); }
</style>
