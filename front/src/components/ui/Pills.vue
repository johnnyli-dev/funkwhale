<script setup lang="ts">
import { ref, watchEffect, computed } from 'vue'

import { color } from '~/composables/color';

import Pill from './Pill.vue'
import Layout from './Layout.vue';

const props = defineProps<{
  icon?: string,
  placeholder?: string,
  label?: string,

  autofocus?: boolean,
}>();

const model = defineModel<{
  current: string[],
  others?: string[],
  custom?: string[],
}>({ required: true });

const whenInteractive = (then:() => void) => {
  if(!model.value.others) return; then();
}

const editingValue = ref('      ');

const isCustom = (value:string) =>
  model.value.current.includes(value)

const selectedLabel = ref("+");

whenInteractive(()=>
  watchEffect(() => {
    if (!model.value.others) return
    const newLabel = selectedLabel.value;
    selectedLabel.value = '+'
    if (!newLabel || newLabel==='+') return;
    if (!model.value.current.includes(newLabel) ){
      model.value.current.push(newLabel);
      model.value.others = model.value.others.filter(value=>value!==newLabel)
    }
  })
)
const pillClicked = (value: string) =>
  model.value.custom?.includes(value) ? edit(value) : unselect(value)

const unselect = (value: string) =>
  whenInteractive(() => model.value =
    {...model.value,
      current : model.value.current.filter(v=>v!==value),
      others : [value, ...(model.value.others || [])]
    }
  )

const edit = (value: string) =>
  whenInteractive(()=> editingValue.value = value)

</script>

<template>
	<Layout stack no-gap label :class="$style.pills" for="dropdown">

    <!-- Label -->
    <span v-if="$slots['label']" :class="$style.label">
      <slot name="label" />
    </span>
    <span v-if="props.label" :class="$style.label">
      {{ props.label }}
    </span>

    <!-- List of Pills -->

    <Layout flex gap-8
      v-bind="color({}, ['solid', 'default', 'secondary'])()"
      :class="$style.list"
    >

      <!-- Add predefined or previously unselected pill -->

      <select
        v-if="model.others"
        name="dropdown"
        v-model="selectedLabel"
        :class="$style.dropdown"
        @change="e => e.target.value='+'"
      >
        <option value="+"></option>
        <option v-for="value in model.others" :value="value">
          {{ value }}
        </option>
      </select>

      <!-- Static pills -->

      <Pill outline raised
        v-if="!model.others"
        v-for="value in model.current"
        :class="$style.pill"
      >
        <span>{{ value }}</span>
      </Pill>

      <!-- Dynamic pills -->

      <template v-for="value in model.current">
        <Pill outline raised no-underline
          v-if="value !== editingValue"
          @click="pillClicked(value)"
          :class="$style.pill"
        >
          <span :class="$style['pill-content']">{{ value }}</span>
          {{ isCustom(value) ? '   ×' : ''}}
        </Pill>
        <Pill outline raised no-underline
          v-else
          v-model="editingValue"
          @click="pillClicked(value)"
          :class="$style.pill"
        />
      </template>

      <!-- Add custom pill -->

      <Pill outline raised no-underline
        v-if="model.custom"
        :class="$style.pill"
        v-model="editingValue"
        style="margin-right: 40px; height:32px;"
        >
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

      padding:4px;
      border-radius: 24px;

      min-height: 48px;
      min-width: 160px;

      >:is(:hover, :focus-visible) .pill-content {
        text-decoration: line-through !important;
      }
      > .pill {
        margin: 4px;
        padding: 2px;
      }
      >.dropdown{
        position: absolute;
        inset: 0;

        border-radius: 15px;
        padding: 2px 11.25px;
        text-align: right;
        background: transparent;
        appearance: auto;
        margin-right: 12px;

        // From vitepress default, needed for app
        border: 0;
        color: inherit;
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
