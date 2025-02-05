<script setup lang="ts">
const props = defineProps<{
  [H in `h${'1' | '2' | '3' | '4' | '5' | '6' | '7'}`]? : string
} & {[S in 'page-heading' | 'section-heading' | 'subsection-heading' | 'caption' | 'title' | 'radio' | 'secondary' ]? : true}>()

const [level, title] = Object.entries(props).find(([key, value]) => value && key.startsWith('h')) || ['h1', '']
const size = Object.entries(props).find(([key, value]) => value && key!==level)?.[0] || 'section-heading'
</script>

<template>
  <component :is="level" :class="size" style="margin: 0; padding: 0; vertical-align: baseline;">
    {{ title }}
    <slot />
  </component>
</template>

<style scoped>
  /* Page heading */
  .pageHeading { font-size: 36px; font-weight: 900; letter-spacing: -1px; }

  /* Section heading, Modal heading [DEFAULT] */
  .sectionHeading { font-size: 20px; font-weight: 700; letter-spacing: -.5px; }

  /* Form subsection */
  .subsectionHeading {font-size: 16px; font-weight: 600; letter-spacing: 0; }

  /* input caption */
  .caption {font-size: 14px; font-weight: 600; letter-spacing: .25px; }

  /* Tab title, Channel title, Card title, Activity title */
  .title { font-size: 16px; font-weight: 700; line-height: 18px; }

  /* Primary radio title */
  .radio { font-size: 28px; font-weight: 900; letter-spacing: -.5px; }

  /* Secondary radio title */
  .secondary { font-size: 28px; font-weight: 300; letter-spacing: -.5px; }
</style>
