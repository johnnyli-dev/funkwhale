<script setup lang="ts">
import { useFocusTrap } from '@vueuse/integrations/useFocusTrap'
import { computed, onBeforeUnmount, ref, watchEffect } from 'vue'
import { useVModel } from '@vueuse/core'
import { useStore } from '~/store'
import Modal from '~/components/ui/Modal.vue'

interface Events {
  (e: 'update:show', show: boolean): void
  (e: 'approved'): void
  (e: 'deny'): void
  (e: 'show'): void
  (e: 'hide'): void
}

interface Props {
  show: boolean
  fullscreen?: boolean
  scrolling?: boolean
  additionalClasses?: string[]
}

const emit = defineEmits<Events>()
const props = withDefaults(defineProps<Props>(), {
  fullscreen: true,
  scrolling: false,
  additionalClasses: () => []
})
const store = useStore()
const classes = computed(() => [
  ...props.additionalClasses,
  {
    scrolling: props.scrolling,
    'overlay fullscreen': props.fullscreen && ['phone', 'tablet'].includes(store.getters['ui/windowSize'])
  }
])
</script>

<template>
  <!-- TODO: Replace this file with `components/ui/Modal` -->
  <!-- <Modal
    :model-value="show"
    @update:model-value="(value) => emit('update:show', value)"
    :class="classes"
    @approve="emit('approved')"
    @deny="emit('deny')"
    @show="emit('show')"
    @hide="emit('hide')"

  >
    <slot />
  </Modal> -->
</template>
