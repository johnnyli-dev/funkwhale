<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { ref, computed } from 'vue'
import { useStore } from '~/store'
import { useRoute } from 'vue-router'

import axios from 'axios'

import ChannelsWidget from '~/components/audio/ChannelsWidget.vue'
import PlaylistWidget from '~/components/playlists/Widget.vue'
import TrackWidget from '~/components/audio/track/Widget.vue'
import AlbumWidget from '~/components/album/Widget.vue'
import Header from '~/components/ui/Header.vue'
import Layout from '~/components/ui/Layout.vue'
import Section from '~/components/ui/Section.vue'

import useErrorHandler from '~/composables/useErrorHandler'
import useLogger from '~/composables/useLogger'

interface Props {
  scope?: string
}

withDefaults(defineProps<Props>(), {
  scope: 'all'
})

const store = useStore()
const route = useRoute()
const qualityFilters = computed(() => store.getters['instance/qualityFilters'])

const artists = ref([])

const logger = useLogger()

const { t } = useI18n()
const labels = computed(() => ({
  title: t('components.library.Home.title')
}))

const isLoading = ref(false)
const fetchData = async () => {
  isLoading.value = true
  const measureLoading = logger.time('Loading latest artists')

  const params = {
    ordering: '-creation_date',
    playable: true
  }

  try {
    const response = await axios.get('artists/', { params })
    artists.value = response.data.results
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
  measureLoading()
}

fetchData()
</script>

<template>
  <Layout main stack
    :key="route?.name ?? undefined"
    v-title="labels.title"
  >
  <Header :h1="t('components.Sidebar.header.explore')" />
  <playlist-widget
    :url="'playlists/'"
    :filters="{scope: scope, playable: true, ordering: '-modification_date'}"
  >
    <template #title>
      {{ t('components.library.Home.header.playlists') }}
    </template>
  </playlist-widget>

  <channels-widget
    v-if="scope === 'all'"
    :show-modification-date="true"
    :limit="12"
    :filters="{ordering: '-creation_date', external: 'true'}"
  >
    <template #title>
      {{ t('components.library.Home.header.newChannels') }}
    </template>
  </channels-widget>

  <track-widget
    :url="'history/listenings/'"
    :filters="{ scope, ordering: '-creation_date', ...qualityFilters}"
    :websocket-handlers="['Listen']"
  >
    <template #title>
      {{ t('components.library.Home.header.recentlyListened') }}
    </template>
  </track-widget>

  <track-widget
    :url="'favorites/tracks/'"
    :filters="{scope: scope, ordering: '-creation_date'}"
  >
    <template #title>
      {{ t('components.library.Home.header.recentlyFavorited') }}
    </template>
  </track-widget>

  <album-widget :filters="{scope: scope, playable: true, ordering: '-creation_date', ...qualityFilters}">
    <template #title>
      {{ t('components.library.Home.header.recentlyAdded') }}
    </template>
  </album-widget>
  </Layout>
</template>
