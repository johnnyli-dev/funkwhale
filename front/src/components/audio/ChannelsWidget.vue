<script setup lang="ts">
import type { BackendError, BackendResponse, Channel } from '~/types'

import { ref, onMounted, watch, reactive } from 'vue'
import { clone } from 'lodash-es'
import { useI18n } from 'vue-i18n'

import axios from 'axios'

import ChannelCard from '~/components/audio/ChannelCard.vue'
import Layout from '~/components/ui/Layout.vue'
import Loader from '~/components/ui/Loader.vue'
import Button from '~/components/ui/Button.vue'
import Spacer from '../ui/Spacer.vue'

interface Events {
  (e: 'fetched', channels: BackendResponse<Channel>): void
}

interface Props {
  filters: object
  limit?: number
}

const { t } = useI18n()

const emit = defineEmits<Events>()
const props = withDefaults(defineProps<Props>(), {
  limit: 5
})

const channels = reactive([] as Channel[])
const errors = ref([] as string[])
const nextPage = ref()
const count = ref(0)

const isLoading = ref(false)

const fetchData = async (url = 'channels/') => {
  isLoading.value = true

  const params = {
    ...clone(props.filters),
    page_size: props.limit,
    include_channels: true
  }

  try {
    const response = await axios.get(url, { params })
    nextPage.value = response.data.next
    count.value = response.data.count
    channels.splice(0, channels.length, ...response.data.results)
    emit('fetched', response.data)
  } catch (error) {
    errors.value = (error as BackendError).backendErrors
  }

  isLoading.value = false
}

onMounted(() => {
  fetchData()
})

watch(() => props.filters, () => {
  fetchData()
}, { deep: true })
</script>

<template>
  <div class="channel-widget">
    <h2
      v-if="!!$slots.title"
    >
      <slot name="title" />
    </h2>
    <slot />
    <Layout flex>
      <Loader v-if="isLoading" />
      <channel-card
        v-for="object in channels"
        :key="object.uuid"
        :object="object"
      />
    </Layout>
    <template v-if="nextPage">
      <Spacer />
      <Button
        v-if="nextPage"
        @click="fetchData(nextPage)"
      >
        {{ t('components.audio.ChannelsWidget.button.showMore') }}
      </Button>
    </template>
    <template v-if="!isLoading && channels.length === 0">
      <empty-state
        :refresh="true"
        @refresh="fetchData('channels/')"
      />
    </template>
  </div>
</template>
