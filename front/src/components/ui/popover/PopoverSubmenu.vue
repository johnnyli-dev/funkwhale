<script setup lang="ts">
import FwPopover from '../Popover.vue'
import { inject, ref, watchEffect } from 'vue'
import { POPOVER_CONTEXT_INJECTION_KEY } from '~/injection-keys';

const context = inject(POPOVER_CONTEXT_INJECTION_KEY, {
  items: ref(0),
  hoveredItem: ref(-2)
})

const open = ref(false)
const id = ref(-1)
watchEffect(() => {
  open.value = context.hoveredItem.value === id.value
})
</script>

<template>
  <fw-popover v-model:open="open" positioning="horizontal">
    <fw-popover-item
      @click="open = !open"
      @internal:id="id = $event"
      :vui-parent-popover-context="context"
      class="submenu"
    >
      <slot />

      <template #after>
        <slot name="after">
          <i class="bi bi-chevron-right" />
        </slot>
      </template>
    </fw-popover-item>

    <template #items>
      <slot name="items" />
    </template>
  </fw-popover>
</template>
