<script setup lang="ts">
import { type components } from '~/generated/types.ts'
import axios from 'axios'
import { ref, watch } from 'vue'
import { refDebounced } from '@vueuse/core'

import useErrorHandler from '~/composables/useErrorHandler'
import { useI18n } from 'vue-i18n'
import { useModal } from '~/ui/composables/useModal.ts'
import onKeyboardShortcut from '~/composables/onKeyboardShortcut'

import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Input from '~/components/ui/Input.vue'

const { t } = useI18n()

const { isOpen, toggle, value: query } = useModal('search', { on: () => '', isOn: (value) => value !== undefined && value !== '' })
onKeyboardShortcut('u', () => toggle())

const startRadio = () => {
  // TODO: Start the radio
  console.log('start radio')
}

const queryDebounced = refDebounced(query, 500)

const isLoading = ref(false)
const results = ref<null | components['schemas']['SearchResult']>(null)

const search = async () => {
  if (queryDebounced.value.length < 1) {
    isOpen.value = false
    return
  }

  isLoading.value = true

  const params = {
    query: queryDebounced.value
  }

  try {
    const response = await axios.get<components['schemas']['SearchResult']>('search/', { params })
    results.value = response.data
  } catch (error) {
    useErrorHandler(error as Error)
    results.value = null
  }

  isLoading.value = false
}
watch(queryDebounced, search, { immediate: true })
</script>

<template>
  <Modal
    v-model="isOpen"
    over-popover
    title=""
  >
    <template #topleft>
      <Input
        v-model="query"
        ghost
        autofocus
        icon="bi-search"
      />
    </template>
    <Layout flex>
      <Spacer grow />
      <Button @click="startRadio()">
        {{ t('components.audio.podcast.Modal.button.startRadio') }}
      </Button>
    </Layout>
  </Modal>
</template>

<style module>
  .description {
    font-size: 0.875em;
  }
</style>
