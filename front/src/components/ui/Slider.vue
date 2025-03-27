<script setup lang="ts" generic="T extends string">
import { ref, computed, onMounted } from 'vue'

import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Markdown from '~/components/ui/Markdown.vue'

const props = defineProps<{
  label?: string,
  options: Record<T, string>,
  autofocus?: true
}>()

const keys = computed(() => Object.keys(props.options) as T[])

const model = defineModel<T>({ required: true })

const index = computed({
  get () {
    return keys.value.indexOf(model.value)
  },
  set (newIndex) {
    model.value = keys.value[newIndex]
  }
})

const input = ref()

onMounted(() => {
  if (props.autofocus) input.value.focus()
})
</script>

<template>
  <Layout
    stack
    no-gap
    :style="`
      --step-size: calc(100% / ${keys.length + 2});
      --slider-width: calc(var(--step-size) * ${keys.length - 1} + 16px);
      --current-step: ${index};
    `"
  >
    <!-- Label -->

    <label
      v-if="$slots['label']"
      :class="$style.label"
    >
      <slot name="label" />
    </label>
    <label
      v-if="label"
      :class="$style.label"
    >
      {{ label }}
    </label>

    <!-- List of options -->

    <Layout
      flex
      no-gap
    >
      <button
        v-for="key in keys"
        :key="key"
        :class="[$style.key, {[$style.current]: key===model}]"
        style="flex-basis:var(--step-size)"
        type="button"
        tabindex="-1"
        @click="() => { model = key; input.focus(); }"
      >
        {{ key }}
      </button>
    </Layout>
    <Spacer size-8 />

    <!-- Slider -->

    <span style="position: relative;">
      <input
        ref="input"
        v-model="index"
        type="range"
        style="width: var(--slider-width);"
        :max="keys.length - 1"
        :autofocus="autofocus || undefined"
      >
      <div :class="$style.range" />
      <div :class="$style.pin" />
    </span>
    <Spacer size-8 />

    <!-- Description of current option -->

    <span style="position: relative;">
      <span style="display: inline-flex; margin-right: -100%; width: 100%; visibility: hidden;">
        <span
          v-for="key in keys"
          :key="key"
          :class="$style.description"
          :style="`margin-right: -20%; --current-step: 0; color: magenta;`"
        ><Markdown :md="options[key]" /></span>
      </span>
      <span
        style="position: absolute;"
        :class="$style.description"
      ><Markdown :md="options[model]" /></span>
    </span>
  </Layout>
</template>

<style module lang="scss">
  .label {
    margin-top: -18px;
    padding-bottom: 8px;
    font-size: 14px;
    font-weight: 600;
  }
  .key {
    all: unset;
    opacity: .7;
    &.current {
        opacity: 1;
    }
  }
  .description {
    font-size: 12px;
    font-weight: 600;
    width: 11rem;
    overflow: visible;
    transition: margin .2s;
    --inset: calc(var(--step-size) * var(--current-step));
    margin-left: var(--inset);
    margin-right: calc(0px - var(--inset));
    p {
      margin: 0;
      line-height: 1.5em;
    }
  }
  // Fake slider
  .range {
    width: calc(var(--step-size) * var(--current-step));
    position: absolute;
    top: 11px;
    transition: all .1s;
    pointer-events: none;
    background-color: var(--fw-primary);
  }
  input:focus~.range {
    // focused style
  }
  .pin {
    border-radius: 8px;
    width: 16px;
    height: 16px;
    left: calc(var(--step-size) * var(--current-step) + 2px);
    border: 2px solid var(--fw-primary);
    background-color: var(--fw-primary);
    position: absolute;
    top: 2px;
    transition: all .1s;
    pointer-events: none;
  }
  input:focus~.pin {
    background-color: var(--focus-ring-color);
    outline: 2px solid currentcolor;
  }

</style>
