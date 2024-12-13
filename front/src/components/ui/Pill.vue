<script setup lang="ts">
import { useColorOrPastel, type ColorProps, type PastelProps } from '~/composables/colors'

const props = defineProps<ColorProps | PastelProps>()
const color = useColorOrPastel(() => props.color, 'secondary')
const emit = defineEmits<{
  click: [event: MouseEvent]
}>()
const handleClick = (event: MouseEvent) => {
  emit('click', event)
}
</script>

<template>
  <button
    type="button"
    class="funkwhale is-colored pill"
    :class="[color]"
    @click.stop="handleClick"
  >
    <div v-if="!!$slots.image" class="pill-image">
      <slot name="image" />
    </div>
    <div class="pill-content">
      <slot name="pill-content" />
    </div>
  </button>
</template>

<style lang="scss">
@import './pill.scss';
</style>
