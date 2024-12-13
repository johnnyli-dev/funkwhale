<script setup lang="ts">
import { ref } from 'vue'
import { computed } from 'vue'
import { useStore } from '~/store'
import Modal from '~/components/ui/Modal.vue'

interface Props {
  fullscreen?: boolean
  scrolling?: boolean
  additionalClasses?: string[]
}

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

const isOpen = ref(false)

</script>

<template>
  (Semantic Modal)
</template>
