<script setup lang="ts">
const value = defineModel<boolean>('modelValue', { required: true })
</script>

<template>
  <fw-popover-item
    @click="value = !value"
    class="checkbox"
  >
    <i :class="['bi', value ? 'bi-check-square' : 'bi-square']" />
    <slot />

    <template #after>
      <slot name="after" />
    </template>
  </fw-popover-item>
</template>
