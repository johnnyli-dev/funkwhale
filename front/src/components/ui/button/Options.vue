<script setup lang="ts">
import Button from '../Button.vue'

interface Props {
  isSquare?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  isSquare: false
})
</script>

<template>
  <Button
    icon="bi-three-dots-vertical"
    class="options-button"
    secondary
    :round="!isSquare"
  />
</template>

<style lang="scss">
@import './options.scss'
</style>
