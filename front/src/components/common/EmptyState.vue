<script setup lang="ts">
import { useI18n } from 'vue-i18n'

import Button from '~/components/ui/Button.vue'

interface Events {
  (e: 'refresh'): void
}

interface Props {
  refresh?: boolean
}

const { t } = useI18n()

const emit = defineEmits<Events>()
withDefaults(defineProps<Props>(), {
  refresh: false
})
</script>

<template>
  <div class="ui small placeholder segment component-placeholder component-empty-state">
    <h4 class="ui header">
      <div class="content">
        <slot name="title">
          <i class="search icon" />
          {{ t('components.common.EmptyState.header.noResults') }}
        </slot>
      </div>
    </h4>
    <div class="inline center aligned text">
      <slot />
      <Button
        v-if="refresh"
        @click="emit('refresh')"
      >
        {{ t('components.common.EmptyState.button.refresh') }}
      </Button>
    </div>
  </div>
</template>
