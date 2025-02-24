<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { type ColorProps, type PastelProps, type VariantProps, type RaisedProps, color } from '~/composables/color'

const input = ref<HTMLInputElement>()
const emit = defineEmits<{
  click: [event: MouseEvent]
}>()
const handleClick = (event: MouseEvent) => {
  emit('click', event)
  if (model.value !== undefined) {
    input.value?.focus()
  }
}
const props = defineProps<{ noUnderline?:true, autofocus? : boolean } &(PastelProps | ColorProps) & VariantProps & RaisedProps>()
const model = defineModel<string>()

onMounted(() => {
  if (props.autofocus) input.value?.focus()
})

const sanitize = () => {
  console.log('SANITIZE')
  model.value = model.value?.replace(',', '')?.trim()
}

const sanitizeAndBlur = () => {
  sanitize()
  input.value?.blur()
  /* and bubble a confirmation event */
}
</script>

<template>
  <component
    :is="model ? 'label' : 'button'"
    class="funkwhale pill"
    :class="props.noUnderline && 'no-underline'"
    :type="model ? undefined : 'button'"
    v-bind="color(props, ['interactive', 'secondary'])()"
    @click.stop="handleClick"
  >
    <div
      v-if="!!$slots.image"
      class="pill-image"
    >
      <slot name="image" />
    </div>
    <!-- TODO: Sanitize text on blur? -->
    <span
      v-if="model !== undefined"
      ref="input"
      contenteditable
      class="pill-content"
      style="flex-grow: 1; text-align: start;"
      @keydown.enter.prevent="sanitizeAndBlur"
      @keyup.space.prevent="sanitizeAndBlur"
      @keyup.,.prevent="sanitizeAndBlur"
      @blur="sanitize"
    >
      {{ model }}
    </span>
    <div
      v-if="!!$slots.default"
      class="pill-content"
    >
      <slot />
    </div>
  </component>
</template>

<style lang="scss">
@import './pill.scss';
label.funkwhale.pill.pill {
  min-width: 40px;
  min-height: 28px;
  white-space: pre;
  cursor: text;
  > span[contenteditable] {
    // Note that <Input>s can't be styled with `min-width` or `width` directly.
    // SOLUTION: Contenteditable. Everything else is a dirty hack.
    border-radius:16px;
    outline: 1px solid transparent;
  }
}
</style>
