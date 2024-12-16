<script setup lang="ts">
import { ref, computed, useSlots, onMounted } from 'vue'
import { type ColorProps, type VariantProps, propsToColor } from '~/composables/colors';

import Loader from '~/components/ui/Loader.vue'

type Props = {
  width?: 'standard' | 'auto' | 'full'
  alignText?: 'left' | 'center' | 'right'

  isActive?: boolean
  isLoading?: boolean

  shadow?: boolean
  round?: boolean
  icon?: string

  onClick?: (...args: any[]) => void | Promise<void>

  autofocus? : boolean
  ariaPressed? : true
} & ColorProps & VariantProps

const props = defineProps<Props>()

const slots = useSlots()
const isIconOnly = computed(() => !!props.icon && !slots.default)

const internalLoader = ref(false)
const isLoading = computed(() => props.isLoading || internalLoader.value)

const button = ref()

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
    v-bind="propsToColor({...props, interactive:true})"
    class="funkwhale is-colored button"
    :class="[
      'is-' + (width ?? 'standard'),
      'is-aligned-' + (alignText ?? 'center'),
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

    position: relative;
    display: inline-flex;
    align-items: center;
    white-space: nowrap;

    font-family: $font-main;
    font-weight: 900;
    font-size: 0.875em;

    line-height: 1em;

    padding: 0.642857142857em 0.714em 0.714em 0.714em;
    &.is-icon-only {
      padding: 0.675em 0.714em 0.678em 0.714em;
    }

    border-radius: var(--fw-border-radius);
    margin: 0 0.5ch;

    transform: translateX(var(--fw-translate-x)) translateY(var(--fw-translate-y)) scale(var(--fw-scale));
    transition: all .2s ease;


    &.is-aligned-center {
      justify-content: center;
    }

    &.is-aligned-left {
      justify-content: flex-start;
    }

    &.is-aligned-right {
      justify-content: flex-end;
    }

    &.is-shadow {
      box-shadow: 0px 2px 4px 0px rgba(0, 0, 0, 0.2);
    }

    &:not(.is-icon-only):not(.is-auto) {
      min-width: 8.5rem;
    }

    &.is-full {
      display: block;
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

    @include dark-theme {
      &.ghost {
        &:not(:active):not(.is-active):not(:hover):not(.is-hovered) {
          background-color: transparent !important;
          border-color: transparent !important;
        }
        &.is-hovered,
        &:hover,
        &.is-active,
        &:active {
          background-color: var(--fw-gray-800) !important;
          border-color: var(--fw-gray-800) !important;
          color: var(--fw-text-color) !important;
        }
      }
    }

    @include light-theme {
      &.is-hovered,
      &:hover,
      &.is-active,
      &:active {
        background-color: var(--fw-gray-800) !important;
        border-color: var(--fw-gray-800) !important;
        color: var(--fw-bg-color) !important;
      }
    }

    i.bi {
      font-size: 1.2rem;
    }

    i.bi + span:not(:empty) {
      margin-left: 1ch;
    }
  }
}

</style>
