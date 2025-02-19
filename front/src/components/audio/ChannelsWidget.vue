<script setup lang="ts">
import type { BackendError, BackendResponse, Channel } from '~/types'

import { ref, onMounted, watch, reactive } from 'vue'
import { clone } from 'lodash-es'

import axios from 'axios'

import usePage from '~/composables/navigation/usePage'

import ChannelCard from '~/components/audio/ChannelCard.vue'
import Loader from '~/components/ui/Loader.vue'
import Section from '~/components/ui/Section.vue'
import Pagination from '~/components/ui/Pagination.vue'

interface Events {
  (e: 'fetched', channels: BackendResponse<Channel>): void
}

interface Props {
  filters: object
  limit?: number,
  title?: string,
}

const emit = defineEmits<Events>()
const props = withDefaults(defineProps<Props>(), {
  limit: 5,
})

const channels = reactive([] as Channel[])
const errors = ref([] as string[])
const nextPage = ref()
const page = usePage()
const count = ref(0)

const isLoading = ref(false)

const fetchData = async (url = 'channels/') => {
  isLoading.value = true

  const params = {
    ...clone(props.filters),
    page: page.value,
    page_size: props.limit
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

watch([() => props.filters, page],
  () => fetchData(),
  { deep: true }
)
</script>

<template>
  <Section
    align-left
    small-items
    :h2="title"
  >
    <Loader v-if="isLoading" style="grid-column: 1 / -1;" />
    <template
      v-if="!isLoading && channels.length === 0"
    >
      <empty-state
        :refresh="true"
        @refresh="fetchData('channels/')"
        style="grid-column: 1 / -1;"
      />
    </template>
    <channel-card
      v-for="object in channels"
      :key="object.uuid"
      :object="object"
    />
    <Pagination
      v-if="channels && count > limit"
      v-model:page="page"
      :pages="Math.ceil((count || 0) / limit)"
      style="grid-column: 1 / -1;"
    />
  </Section>
</template>
