<script setup lang="ts">
import type { Playlist } from '~/types'

import PlayButton from '~/components/audio/PlayButton.vue'
import defaultCover from '~/assets/audio/default-cover.png'
import { computed } from 'vue'
import { useStore } from '~/store'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import Card from '~/components/ui/Card.vue'
import ActorLink from '~/components/common/ActorLink.vue'

interface Props {
  playlist: Playlist
}

const props = defineProps<Props>()
const store = useStore()
const router = useRouter()
const { t } = useI18n()

const images = computed(() => {
  const urls = props.playlist.album_covers.slice(0, 4).map(url => store.getters['instance/absoluteUrl'](url))

  while (urls.length < 4) {
    urls.push(defaultCover)
  }

  return urls
})

const goToPlaylist = () => {
  router.push({name: 'library.playlists.detail', params: {id: props.playlist.id}})
}
</script>

<template>
  <Card
    :title="playlist.name"
    :to="{ name: 'library.playlists.detail', params: { id: playlist.id } }"
  >
    <template #image>
      <div class="playlist-grid">
        <img
          v-for="(url, idx) in images"
          :key="idx"
          v-lazy="url"
          alt=""
        />
      </div>
    </template>

    <template #topright>
      <PlayButton
        iconOnly
        :is-playable="playlist.is_playable"
        :playlist="playlist"
      />
    </template>

    <template #default>
      <div class="playlist-meta">
        <ActorLink
          :actor="playlist.actor"
          :avatar="false"
        />
      </div>
    </template>

    <template #action>
      <div class="playlist-action">
        <span>{{ t('components.playlists.Card.meta.tracks', playlist.tracks_count) }}</span>
        <PlayButton
          dropdown-only
          :is-playable="playlist.is_playable"
          :playlist="playlist"
        />
      </div>
    </template>
  </Card>
</template>

<style scoped>
.playlist-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  grid-template-rows: repeat(2, 1fr);
  gap: 2px;
}

.playlist-grid img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.playlist-meta {
  display: flex;
  align-items: center;
}

.playlist-action {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  padding: 0 8px;
}
</style>
