<script setup lang="ts">
import Button from '../Button.vue'

interface Props {
  isSquare?: boolean
  isGhost?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  isSquare: false,
  isGhost: false
})
</script>

<template>
  <Button
    icon="bi-three-dots-vertical"
    v-bind="$attrs"
    :class="['options-button', {'is-ghost': isGhost}]"
    :secondary="!isGhost"
    :ghost="isGhost"
    :round="!isSquare"
  />
</template>

<style lang="scss">
@import './options.scss'
</style>
