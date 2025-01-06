<script setup lang="ts">
import { inject, ref } from 'vue'
import { type RouterLinkProps, RouterLink } from 'vue-router'
import { POPOVER_CONTEXT_INJECTION_KEY, type PopoverContext } from '~/injection-keys'

const emit = defineEmits<{'internal:id': [value: number]}>()

const { parentPopoverContext, to } = defineProps<{
  parentPopoverContext?: PopoverContext;
  to?:RouterLinkProps['to'];
}>()
const { items, hoveredItem } = parentPopoverContext ?? inject(POPOVER_CONTEXT_INJECTION_KEY, {
  items: ref(0),
  hoveredItem: ref(-2)
})

const id = items.value++
emit('internal:id', id)
</script>

<template>
  <a v-if="to && typeof to === 'string' && to.startsWith('http')"
    :href="to.toString()"
    class="popover-item"
    target="_blank"
  >
    <slot />

    <div class="after" />
    <slot name="after" />
  </a>
  <RouterLink v-else-if="to"
    :to="to"
    class="popover-item"
    @mouseover="hoveredItem = id"
  >
    <slot />

    <div class="after" />
    <slot name="after" />
  </RouterLink>
  <button v-else
    @mouseover="hoveredItem = id"
    class="popover-item ghost"
  >
    <slot />

    <div class="after">
      <slot name="after" />
    </div>
  </button>
</template>

<style scoped>
  div { color:var(--fw-text-color); }
</style>
