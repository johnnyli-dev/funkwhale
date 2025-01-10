<script setup lang="ts">
import type { RouterLinkProps } from 'vue-router'
import { useAttrs } from 'vue'

import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Button from '~/components/ui/Button.vue'
import Link from '~/components/ui/Link.vue'
import Heading from '~/components/ui/Heading.vue'

const props = defineProps<{
  [M in 'no-items' | 'tiny-items' | 'small-items' | 'medium-items']?: true }
  & { alignLeft?: boolean;}
  & { [H in 'h1' | 'h2' | 'h3']?: string }
  & { action?: { text: string } & (RouterLinkProps | { onClick: (...args: any[]) => void | Promise<void> }) }>()

const [headingLevel, title] =
  props.h1 ? ['h1', props.h1] as const
    : props.h2 ? ['h2', props.h2] as const
      : ['h3', props.h3] as const

const numberOfColumnsPerItem =
  'noItems' in props && props.noItems ? 1 : 'tinyItems' in props && props.tinyItems ? 2 : 'smallItems' in props && props['smallItems'] ? 3 : 4

const { style, ...fallthroughProps } = useAttrs()

const headerGrid =
  `auto / repeat(auto-fit, calc(46px * ${numberOfColumnsPerItem} + 32px * ${numberOfColumnsPerItem - 1}))`
</script>

<template>
  <section style="flex-grow: 1;">
    <Layout header :grid="headerGrid"
     :style="`${'alignLeft' in props && props.alignLeft  ? 'justify-content: start' : ''};
     margin-top: -64px;`"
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
        <Heading h1 v-if="headingLevel==='h1'" pageHeading style="align-self: baseline; padding:0  0 24px 0; margin:0;">
          {{ title }}
        </Heading>
        <Heading h2 v-if="headingLevel==='h2'" sectionHeading style="align-self: baseline; padding:0  0 24px 0; margin:0;">
          {{ title }}
        </Heading>
        <Heading h3 v-if="headingLevel==='h3'" sectionHeading style="align-self: baseline; padding:0  0 24px 0; margin:0;">
          {{ title }}
        </Heading>
        <Spacer grow />
        <!-- Action! You can either specify `to` or `onClick`. -->
        <Button v-if="props.action && 'onClick' in props.action"
          ghost thin-font min-content align-self="baseline"
          :style="`margin-right: ${('primary' in props || 'secondary' in props || 'destructive' in props) ? '0px' : '-16px'}`"
          :onClick="props.action.onClick"
          v-bind="fallthroughProps"
          >
          {{ props.action.text }}
        </Button>
        <Link v-if="props.action && 'to' in props.action"
          ghost force-underline thinFont align-self="baseline"
          :style="`margin-right: ${('primary' in props || 'secondary' in props || 'destructive' in props) ? '0px' : '-16px'}`"
          :to="props.action.to"
          v-bind="fallthroughProps"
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
