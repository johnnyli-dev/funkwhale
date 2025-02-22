<script setup lang="ts">
import type { Album, Channel } from '~/types'

import axios from 'axios'
import { ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useModal } from '~/ui/composables/useModal.ts'

import Layout from '~/components/ui/Layout.vue'
import Link from '~/components/ui/Link.vue'
import Spacer from '~/components/ui/Spacer.vue'

const { t } = useI18n()

const model = defineModel<{channel: Channel, albumId: Album['id'] | '', albums: Album[]}>({ required: true })

const albums = ref<Album[]>([])

const isLoading = ref(false)

const fetchAlbums = async () => {
  isLoading.value = true
  const response = await axios.get('albums/', {
    params: {
      artist: model.value.channel.artist?.id,
      include_channels: 'true'
    }
  })

  console.log('I found another album with artist', model.value.channel.artist.name, ':', response.data.results)
  albums.value = response.data.results
  isLoading.value = false
}

watch(() => model.value.channel, fetchAlbums, { immediate: true })
watch(albums, (value) => {
  if (value.length === 1) { selectedAlbumId.value = albums.value[0].id }
})
</script>

<template>
  <label for="album-dropdown">
    <span v-if="model.channel.artist?.content_category === 'podcast'">
      {{ t('components.channels.AlbumSelect.label.series') }}
    </span>
    <span v-else>
      {{ t('components.channels.AlbumSelect.label.album') }}
    </span>
  </label>
  <select
    id="album-dropdown"
    v-model="model.albumId"
    class="ui search normal dropdown"
  >
    <option value="">
      {{ t('components.channels.AlbumSelect.option.none') }}
    </option>
    <option
      v-for="album in albums"
      :key="album.id"
      :value="album.id"
    >
      {{ album.title }}
      {{ t('components.channels.AlbumSelect.meta.tracks', album.tracks_count) }}
    </option>
  </select>
  <Layout stack>
    <Spacer :size="4" />
    <Link
      solid
      primary
      icon="bi-plus"
      :to="useModal('album').to"
    >
      Add Album
      <AlbumModal
        v-model="model.channel"
        @created="fetchAlbums"
      />
    </Link>
  </Layout>
</template>
