<script setup lang="ts">
import { type ColorProps, type PastelProps, propsToColor } from '~/composables/colors';

const emit = defineEmits<{
  click: [event: MouseEvent]
}>()
const handleClick = (event: MouseEvent) => {
  emit('click', event)
}
const props = defineProps<PastelProps | ColorProps>()
</script>

<template>
  <button
    type="button"
    class="funkwhale is-colored pill"
    v-bind="propsToColor({...props, interactive:true})"
    @click.stop="handleClick"
  >
    <div v-if="!!$slots.image" class="pill-image">
      <slot name="image" />
    </div>
    <div class="pill-content">
      <slot />
    </div>
  </button>
</template>

<style lang="scss">
@import './pill.scss';
</style>
