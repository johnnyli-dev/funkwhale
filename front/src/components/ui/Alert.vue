<script setup lang="ts">
import { type PastelProps, color } from '~/composables/color'

export type Props = PastelProps

const props = defineProps<Props>()
</script>

<template>
  <div
    class="funkwhale is-colored solid alert"
    v-bind="color(props)()"
  >
    <slot />

    <div v-if="$slots.actions" class="actions">
      <slot name="actions" />
    </div>
  </div>
</template>

<style lang="scss">
@import './alert.scss'
</style>
