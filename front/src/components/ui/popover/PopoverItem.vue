<script setup lang="ts">
import { inject, ref } from 'vue'
import { POPOVER_CONTEXT_INJECTION_KEY, type PopoverContext } from '~/injection-keys'

const setId = defineEmit<[value: number]>('internal:id')

const parentPopoverContext = defineProp<PopoverContext>('vuiParentPopoverContext')
const { items, hoveredItem } = parentPopoverContext.value ?? inject(POPOVER_CONTEXT_INJECTION_KEY, {
  items: ref(0),
  hoveredItem: ref(-2)
})

const id = items.value++
setId(id)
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
