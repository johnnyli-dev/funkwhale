<script setup lang="ts">
import { useColorOrPastel, type PastelProps } from '~/composables/colors'

const props = defineProps<PastelProps>()
const color = useColorOrPastel(() => props.color, 'blue')
</script>

<template>
  <div
    class="funkwhale is-colored alert"
    :class="[color]"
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
