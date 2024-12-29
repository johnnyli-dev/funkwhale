<script setup lang="ts">
import { ref, computed, useSlots, onMounted } from 'vue'

import { type ColorProps, type VariantProps, type DefaultProps, type RaisedProps, color } from '~/composables/colors';
import { type WidthProps, width } from '~/composables/widths'

import Loader from '~/components/ui/Loader.vue'

const props = defineProps<{
  alignText?: 'left' | 'center' | 'right'
  alignSelf?: 'start' | 'center' | 'end' | 'baseline'
  thin?: true

  isActive?: boolean
  isLoading?: boolean

  shadow?: boolean
  round?: boolean
  icon?: string

  onClick?: (...args: any[]) => void | Promise<void>

  autofocus? : boolean
  ariaPressed? : true
} & (ColorProps | DefaultProps)
  & VariantProps
  & RaisedProps
  & WidthProps>()

const slots = useSlots()
const isIconOnly = computed(() => !!props.icon && !slots.default)

const internalLoader = ref(false)
const isLoading = computed(() => props.isLoading || internalLoader.value)

const fontWeight = props.thin ? 400 : 900

const button = ref()

const attributes = computed(() => ({
  ...color(props, ['interactive']),
  ...width(props, [isIconOnly.value ? 'minContent' : 'buttonWidth'])
}))

const click = async (...args: any[]) => {
  internalLoader.value = true

  try {
    await props.onClick?.(...args)
  } finally {
    internalLoader.value = false
  }
}
onMounted(() => {
  if (props.autofocus) button.value.focus();
})
</script>

<template>
  <button ref="button"
    :aria-pressed="props.ariaPressed"
    v-bind="attributes"
    class="funkwhale button"
    :class="[
      'is-text-aligned-' + (alignText ?? 'center'),
      'is-self-aligned-' + (alignSelf ?? 'center'),
      {
        'is-active': isActive,
        'is-loading': isLoading,
        'is-icon-only': isIconOnly,
        'has-icon': !!icon,
        'is-round': round,
        'is-shadow': shadow
      }
    ]" @click="click"
  >
    <i v-if="icon" :class="['bi', icon]" />

    <span>
      <slot />
    </span>

    <Loader v-if="isLoading" :container="false" />
  </button>
</template>

<style lang="scss">
.funkwhale {
  &.button {
    --padding: 10px;

    position: relative;
    display: inline-flex;
    align-items: center;
    white-space: nowrap;

    font-family: $font-main;
    font-weight: v-bind(fontWeight);
    font-size: 14px;

    line-height: 1em;

    // Padding

    padding: 9px var(--padding) 11px var(--padding);
    &.is-icon-only {
      padding: 10px;
    }

    // Margin

    &+.button {
      margin-left: 8px;
    }

    border-radius: var(--fw-border-radius);

    transform: translateX(var(--fw-translate-x)) translateY(var(--fw-translate-y)) scale(var(--fw-scale));
    transition: all .2s ease;

    &.is-text-aligned-center {
      justify-content: center
    }

    &.is-text-aligned-left {
      justify-content: flex-start
    }

    &.is-text-aligned-right {
      justify-content: flex-end;
    }

    &.is-shadow {
      box-shadow: 0px 2px 4px 0px rgba(0, 0, 0, 0.2);
    }

    align-self: start;

    &.is-self-aligned-start {
      align-self: flex-start;
    }

    &.is-self-aligned-center {
      align-self: center;
    }

    &.is-self-aligned-end {
      align-self: flex-end;
    }

    &.is-self-aligned-baseline {
      align-self: baseline;
    }

    &.is-full {
      align-self: stretch;
    }

    &.is-round {
      border-radius: 100vh;
    }

    &[disabled] {
      font-weight: normal;
      pointer-events: none;
    }

    &.is-loading {
      @extend :active;

      > span {
        opacity: 0;
      }
    }

    i.bi {
      font-size: 18px;
      margin: -2px 0;
      &.large {
        font-size: 32px;
        margin: -8px 0;
      }
    }

    i.bi + span:not(:empty) {
      margin-left: 10px;
    }

    &.is-icon-only i.bi {
      margin: -2px;
      &.large {
        margin: -8px;
      }
    }
  }
}

</style>
