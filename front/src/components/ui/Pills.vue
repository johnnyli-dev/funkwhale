<script setup lang="ts">
import { computed, ref, watch, watchEffect } from 'vue'

import { color } from '~/composables/color';

import Pill from './Pill.vue'
import Layout from './Layout.vue';
import Spacer from './layout/Spacer.vue';

const props = defineProps<{
  icon?: string,
  placeholder?: string,
  label?: string,
  customOptions?: true,

  autofocus?: boolean,
}>();

const customOptions = ref<string[]>([]);

const model = defineModel<{
  current : string[],
  others?: string[]
}>({required:true})

const whenInteractive = (then:() => void) => {
  if(!model.value.others) return; then();
}

const selectedLabel = ref("+");
whenInteractive(()=>
  watchEffect(() => {
    if (!model.value.others) return
    const newLabel = selectedLabel.value;
    console.log("newLabel", newLabel);
    selectedLabel.value = '+'
    if (!newLabel || newLabel==='+') return;
    if (!model.value.current.includes(newLabel) ){
      model.value.current.push(newLabel);
      model.value.others = model.value.others.filter(value=>value!==newLabel)
    }
  })
)
const deselectPill = (value:string) =>
  whenInteractive(()=>
    model.value =
      {...model.value,
        current : model.value.current.filter(v=>v!==value),
        others : [value, ...(model.value.others || [])]
      }
    )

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
      style="padding:4px; border-radius: 18px;"
      v-bind="color({}, ['solid', 'default', 'raised'])()"
      :class="$style.list"
    >
      <Pill solid v-for="value in model.current" v-if="!model.others">
        <span>{{ value }}</span>
      </Pill>
      <Pill solid no-underline @click="deselectPill(value)" v-for="value in model.current" v-if="model.others">
        <span :class="$style['pill-content']">{{ value }}</span>   ×
      </Pill>

      <Spacer h grow />

      <!-- Add more pills -->

      <select v-if="model.others"
        name="dropdown"
        v-model="selectedLabel"
        :class="$style.dropdown"
        @change="e => e.target.value='+'"
      >
        <option value="+">+</option>
        <option v-for="value in model.others" :value="value">
          {{ value }}
        </option>
      </select>
    </Layout>
  </Layout>
</template>

<style module>
  .pills {
    >.label {
      margin-top: -18px;
      padding-bottom: 8px;
      font-size:14px;
      font-weight:600;
    }
    >.list{
      >:is(:hover, :focus-visible) .pill-content {
        text-decoration: line-through !important;
      }
      >.dropdown{
        border-radius: 15px;
        padding: 2px 11.25px;
        width:30px;
      }
      >.dropdown:focus-visible {
        outline: 3px solid var(--fw-secondary);
        outline-offset: 2px;
      }
    }

  }
</style>
