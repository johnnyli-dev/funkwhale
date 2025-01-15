<script setup lang="ts">
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'

import SemanticModal from '~/components/semantic/Modal.vue'
import Button from '~/components/ui/Button.vue'

interface Events {
  (e: 'confirm'): void
}

interface Props {
  action?: () => void
  disabled?: boolean
  confirmColor?: 'destructive' | 'primary'
}

const { t } = useI18n()

const emit = defineEmits<Events>()
const props = withDefaults(defineProps<Props>(), {
  action: () => undefined,      // -> Button.onClick prop
  disabled: false,              // -> Pure html/css. Just add attribute `disabled` and the button is inert.
  confirmColor: 'destructive'
})

const showModal = ref(false)

const confirm = () => {
  showModal.value = false
  emit('confirm')
  props.action?.()
}
</script>

<template>
  <Button
    destructive
    :class="{ 'is-disabled': disabled }"
    :disabled="disabled"
    @click.prevent.stop="showModal = true"
  >
    <slot />

    <SemanticModal
      v-model:show="showModal"
      :title="t('components.common.DangerousButton.header.confirm')"
      class="small"
    >
      <h4 class="header">
        <slot name="modal-header">
          {{ t('components.common.DangerousButton.header.confirm') }}
        </slot>
      </h4>
      <div class="scrolling content">
        <div class="description">
          <slot name="modal-content" />
        </div>
      </div>
      <template #actions>
        <Button
          secondary
          outline
          @click="showModal = false"
        >
          {{ t('components.common.DangerousButton.button.cancel') }}
        </Button>
        <Button
          :color="confirmColor"
          @click="confirm"
        >
          <slot name="modal-confirm">
            {{ t('components.common.DangerousButton.button.confirm') }}
          </slot>
        </Button>
      </template>
    </SemanticModal>
  </Button>
</template>
