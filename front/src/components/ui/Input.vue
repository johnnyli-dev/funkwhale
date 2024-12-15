<script setup lang="ts">
import { ref } from 'vue'

const { icon, placeholder } = defineProps<{ icon?: string, placeholder?:string }>()

const model = defineModel<string|number>()

const input = ref()

// TODO(A11y): Add `inputmode="numeric" pattern="[0-9]*"` to input if model type is number:
// https://technology.blog.gov.uk/2020/02/24/why-the-gov-uk-design-system-team-changed-the-input-type-for-numbers/
</script>

<template>
	<label
    :class="{ 'has-icon': !!icon }"
    class="funkwhale input"
  >
    <div v-if="icon" class="prefix">
      <i :class="['bi', icon]" />
    </div>
    <input
      v-bind="$attrs"
      v-model="model"
      ref="input"
      :placeholder="placeholder"
      @click.stop
    />
    <div v-if="$slots['input-right']" class="input-right">
      <slot name="input-right" />
    </div>
  </label>
</template>

<style lang="scss">
@import './input.scss';

input[type=number]::-webkit-inner-spin-button {
    opacity: 1;
}
</style>
