<script setup lang="ts">
import type { Playlist } from '~/types'

import { ref, reactive, watch } from 'vue'
import { useStore } from '~/store'
import { useI18n } from 'vue-i18n'


import axios from 'axios'

import useErrorHandler from '~/composables/useErrorHandler'

import PlaylistCard from '~/components/playlists/Card.vue'
import Button from '~/components/ui/Button.vue'
import Layout from '~/components/ui/Layout.vue'
import Alert from '~/components/ui/Alert.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Loader from '~/components/ui/Loader.vue'

interface Props {
  filters: Record<string, unknown>
  url: string
}

const { t } = useI18n()

const props = defineProps<Props>()

const store = useStore()

const objects = reactive([] as Playlist[])
const isLoading = ref(false)
const nextPage = ref('')
const fetchData = async (url = props.url) => {
  isLoading.value = true

  try {
    const params = {
      ...props.filters,
      page_size: props.filters.limit ?? 3
    }

    const response = await axios.get(url, { params })
    nextPage.value = response.data.next
    objects.push(...response.data.results)
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}

watch(
  () => store.state.moderation.lastUpdate,
  () => fetchData(),
  { immediate: true }
)
</script>

<template>
  <div class="playlist-widget">
    <h2 v-if="!!$slots.title">
      <slot name="title" />
    </h2>

    <Loader v-if="isLoading"/>

    <Layout
      v-else-if="objects.length > 0"
      flex
      gap-16
    >
      <PlaylistCard
        v-for="playlist in objects"
        :key="playlist.id"
        :playlist="playlist"
      />
    </Layout>

    <Alert
      v-else
      blue
      align-items="center"
    >
      <h4>
        <i class="bi bi-search" />
        {{ t('components.playlists.Widget.placeholder.noPlaylists') }}
      </h4>
      <Spacer />
      <Button
        v-if="store.state.auth.authenticated"
        icon="bi-music-note-list"
        primary
        align-self="center"
        @click="store.commit('playlists/chooseTrack', null)"
      >
        {{ t('components.playlists.Widget.button.create') }}
      </Button>
    </Alert>

    <template v-if="nextPage">
      <Spacer />
      <Button
        v-if="nextPage"
        primary
        @click="fetchData(nextPage)"
      >
        {{ t('components.playlists.Widget.button.more') }}
      </Button>
    </template>
  </div>
</template>
