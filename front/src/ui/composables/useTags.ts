import { computed, ref } from 'vue'
import { useStore } from '~/store'

/**
 * Load and cache all tags
 *
 * @param current
 */
export const useTags = <T> (current = ref<string[]>([])) => {
  const store = useStore()

  const tags = computed(() => store.state.ui.tags)
}

// alternative ways to generate tags
