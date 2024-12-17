<script setup lang="ts">
import { computed } from 'vue'
import { type RouterLinkProps, RouterLink } from 'vue-router'
import { type ColorProps, type VariantProps, propsToColor } from '~/composables/colors';

const { to, icon, round, ...colorProps } = defineProps<{
    icon?: string;
    round?: boolean;
  } & ColorProps & VariantProps & RouterLinkProps>()

const isExternalLink = computed(() => {
  return typeof to === 'string' && to.startsWith('http')
})

const isIconOnly = computed(() => !!icon)
const isSimple = Object.keys(colorProps).length === 0
</script>

<template>
  <a v-if="isExternalLink"
    v-bind="propsToColor({ ...colorProps, interactive: true })"
    :class="[
      $style.link,
      round && $style['is-round'],
      isIconOnly && $style['is-icon-only'],
      isSimple && $style['force-underline'],
      $style.external
    ]"
    :href="to.toString()"
    target="_blank"
  >
    <i v-if="icon" :class="['bi', icon]" />
    <span>
      <slot />
    </span>
  </a>
  <RouterLink v-else
    :to="to"
    v-bind="propsToColor({ ...colorProps, interactive: true })"
    :class="[
      $style.link,
      round && $style['is-round'],
      isIconOnly && $style['is-icon-only'],
      isSimple && $style['force-underline']
    ]"
  >
    <i v-if="icon" :class="['bi', icon]" />
    <span>
      <slot />
    </span>
  </RouterLink>
</template>

<style module lang="scss">
  .link {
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
    transition:background-color .3s, border-color .2s;

    i {
      font-size:1.4em;
    }

    i:global(.bi) + span:not(:empty) {
      margin-left: 1ch;
    }

    &:not(:hover, .force-underline) {
      text-decoration:none;
      background-color:transparent;
      border-color:transparent;
    }

    &.is-round {
      border-radius: 100vh;
    }
  }
</style>
