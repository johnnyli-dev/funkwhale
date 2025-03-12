<script setup lang="ts">
import { ref, computed, watch } from 'vue'

import { color } from '~/composables/color'

import Pill from './Pill.vue'
import Layout from './Layout.vue'

const props = defineProps<{
  icon?: string,
  placeholder?: string,
  label?: string,
}>()

const model = defineModel<{
  currents: Item[],
  others?: Item[],
}>({ required: true })

type Item = { type: 'custom' | 'preset', label: string }

// Manually trigger rerendering
const componentKey = ref(0)
const forceRerender = () => componentKey.value++

const isStatic = computed(() =>
  !model.value.others
)

const emptyItem = {
  label: '', type: 'custom'
} as const

const pills = computed({

  get: () => {
    console.log("OTHERS", model.value.others)
    return [...model.value.currents, { ...emptyItem }].map(
    (item) => ({ current: { ...item }, others: model.value.others ? model.value.others.map(item => ({ ...item })) : [] })
  )
  },
  set: (pills) => {
    console.log("SETTING PILLS", pills)
    model.value.currents = pills
      .filter(({ current }) => current.label !== '')
      .map(({ current }) => ({ ...current }))
  }
})

const changed = (index: number, pill: (typeof pills.value)[number]) => {
  /*reduce<U>(
    callbackfn: (previousValue: U, currentValue: Item, currentIndex: number, array: Item[]) => U,
    initialValue: U): U */

  console.log("NEW: #", index, "=", pills.value[index].current)
  console.log("OLD: #", index, "=", pill.current)
  // model.value.currents.push({ ...emptyItem })
  // console.log(model.value.currents.length)

  model.value.currents[index] = { ...pills.value[index].current }
  model.value.others = { ...pills.value[index].others }

  forceRerender()
}

// Add empty current item if none is inside
watch( model, () => {
  console.log("MODEL CHANGED", model.value)
})

// Remove duplicates on each CONFIRM

// const unique = (list:Item[]) =>
//   list.reduce((acc, a) => ([a, ...acc]), [])
</script>

<template>
  <Layout
    stack
    no-gap
    label
    :class="$style.pills"
    for="dropdown"
  >
    <!-- Label -->
    <span
      v-if="$slots['label']"
      :class="$style.label"
    >
      <slot name="label" />
    </span>
    <span
      v-if="props.label"
      :class="$style.label"
    >
      {{ props.label }}
      <div>PILLS       {{ pills.map(({ current })=>current.label) }}</div>
      <div>MODEL {{ model.currents.map(({ label })=>label) }}</div>
    </span>

    <!-- List of Pills -->

    <Layout
      flex
      gap-4
      v-bind="color({}, ['solid', 'default', 'secondary'])()"
      :class="$style.list"
    >
      <Pill
        v-for="(pill, index) in pills"
        :key="index*1000+componentKey"
        v-model="pills[index]"
        outline
        no-underline
        :class="[$style.pill, $style[isStatic ? 'static' : pill.current.label === '' ? 'empty' : pill.current.type === 'custom' ? 'custom' : 'preset']]"
        @changed="() => { console.log('CCCCCC', index); changed(index, pill) }"
      >
        <span
          v-if="isStatic"
          :class="$style['pill-content']"
        >{{ pill.current.label }}</span>
        {{ `${index} ${componentKey}` }}
      </Pill>
    </Layout>
  </Layout>
</template>

<style module lang="scss">
  .pills {
    >.label {
      margin-top: -18px;
      padding-bottom: 8px;
      font-size: 14px;
      font-weight: 600;
    }
    >.list {
      position: relative;

      // Compensation for round shapes -> https://en.wikipedia.org/wiki/Overshoot_(typography)
      margin: 0 -4px;

      // padding: 4px;
      border-radius: 22px;

      gap: 8px;
      padding: 2px;

      .empty {
        flex-grow: 1;
      }
    }
    &:hover:has(select)>.list {
      box-shadow: inset 0 0 0 4px var(--border-color)
    }
    :has(>select:focus) {
      box-shadow: inset 0 0 0 4px var(--focus-ring-color)
    }
  }
</style>
