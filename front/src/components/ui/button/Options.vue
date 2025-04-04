<script setup lang="ts">
import Button from '../Button.vue'

defineProps<{
  isSquare?: boolean
  isGhost?: boolean
}>()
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
