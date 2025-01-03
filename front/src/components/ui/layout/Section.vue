<script setup lang="ts">
import { computed } from 'vue';
import type { RouterLinkProps } from 'vue-router';

import Card from '~/components/ui/Card.vue'
import Layout from '~/components/ui/Layout.vue'
import Toggle from '~/components/ui/Toggle.vue'
import Spacer from '~/components/ui/layout/Spacer.vue'
import Button from '~/components/ui/Button.vue'
import Link from '~/components/ui/Link.vue'
import Activity from '~/components/ui/Activity.vue'

const props = defineProps<{
  [M in 'tiny-items' | 'small-items' | 'medium-items']?: true }
  & { alignLeft?: boolean;}
  & { [H in 'h1' | 'h2' | 'h3']?: string }
  & { action?: { text: string } & (RouterLinkProps | { onClick: (...args: any[]) => void | Promise<void> }) }>()

const [headingLevel, title] =
  props.h1 ? ['h1', props.h1]
    : props.h2 ? ['h2', props.h2]
      : ['h3', props.h3]

const numberOfColumnsPerItem =
  'tinyItems' in props && props.tinyItems ? 2 : 'smallItems' in props && props['smallItems'] ? 3 : 4

const headerGrid =
  `auto / repeat(auto-fit, calc(46px * ${numberOfColumnsPerItem} + 32px * ${numberOfColumnsPerItem - 1}))`
</script>

<template>
  <section>
    <Layout header :grid="headerGrid"
     :style="'alignLeft' in props && props.alignLeft  ? 'justify-content: start' : ''"
    >

      <!-- The title row's width is a multiple of the expected items' column span -->
      <Layout flex no-gap
        style="grid-column: 1 / -1; align-self: baseline;"
      >
        <!-- Set distance between baseline and previous row -->
        <Spacer v
            :size="64"
            style="align-self: baseline;"
        />
        <!-- Flexible row content -->
        <!-- Note that the `h3` uses its padding to create the 24px bottom gap -->
        <component :is="headingLevel" style="align-self: baseline; padding:0  0 24px 10px; margin:0;">
          {{ title }}
        </component>
        <Spacer grow />
        <!-- Action! You can either specify `to` or `onClick`. -->
        <Button v-if="props.action && 'onClick' in props.action"
          ghost thin auto align-self="baseline"
          style="grid-column:-1;"
          :onClick="props.action.onClick"
        >
          {{ props.action.text }}
        </Button>
        <Link v-if="props.action && 'to' in props.action"
          ghost thin auto align-self="baseline"
          :to="props.action.to"
        >
          {{ props.action.text }}
        </Link>
      </Layout>
    </Layout>
    <Layout main
      style="position:relative;"
     :style="'alignLeft' in props && props.alignLeft  ? 'justify-content: start' : ''"
      grid="auto / repeat(auto-fit, 46px)"
    >
      <slot />
    </Layout>
  </section>
</template>
