<script setup lang="ts">
import { type ColorProps, type PastelProps, type VariantProps, type RaisedProps, color } from '~/composables/color'

const emit = defineEmits<{
  click: [event: MouseEvent]
}>()
const handleClick = (event: MouseEvent) => {
  emit('click', event)
}
const props = defineProps<{ noUnderline?:true } & (PastelProps | ColorProps) & VariantProps & RaisedProps>()
const model = defineModel<string>()
</script>

<template>
  <component
    class="funkwhale pill"
    :class="props.noUnderline && 'no-underline'"
    :is="model ? 'label' : 'button'"
    v-bind="color(props, ['interactive', 'secondary'])()"
    @click.stop="handleClick"
  >
    <div v-if="!!$slots.image" class="pill-image">
      <slot name="image" />
    </div>
    <input v-if="model" class="pill-content" v-model="model" style="border-radius:16px; min-width: max-content; width:min-content;" />
    <div class="pill-content" v-if="!!$slots.default">
      <slot />
    </div>
  </component>
</template>

<style lang="scss">
@import './pill.scss';
label.funkwhale.pill.pill {
  height: 28px;
  >input {
    // Note that <Input>s can't be styled with `min-width` or `width` directly.
    width: 120px;
  }
}
</style>
