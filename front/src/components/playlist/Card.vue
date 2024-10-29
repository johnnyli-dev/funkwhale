<script setup lang="ts">
import { FwCard, FwPlayButton, FwOptionsButton } from '~/components'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { computed } from 'vue'

import type { Playlist } from '~/types/models'

const { t } = useI18n()

const play = defineEmit<[playlist: Playlist]>()
const playlist = defineProp<Playlist>('playlist', { required: true })

const covers = computed(() => playlist.value.album_covers
  .filter((src, index, array) => array.indexOf(src) === index)
  .slice(0, 4)
)

const profileParams = computed(() => {
  const [username, domain] = playlist.value.user.full_username.split('@')
  return { username, domain }
})

let navigate = (to: 'playlist' | 'user') => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = (to: 'playlist' | 'user') => to === 'playlist'
    ? router.push({ name: 'library.playlists.detail', params: { id: playlist.value.id } })
    : router.push({ name: 'profile.full', params: profileParams.value })
}
</script>

<template>
  <fw-card
    :title="playlist.name"
    @click="navigate('playlist')"
    class="playlist-card"
  >
    <template #image>
      <img
        v-for="src in covers"
        :key="src"
        :src="src"
      />
      <div
        v-for="i in Math.max(0, 4 - covers.length)"
        :key="i"
      />
    </template>

    <fw-play-button @play="play(playlist)" />

    <a
      @click.stop="navigate('user')"
      class="funkwhale link"
    >
      {{ t('vui.by-user', playlist.user) }}
    </a>

    <template #footer>
      {{ t('vui.tracks', playlist.tracks_count) }}
      <fw-options-button />
    </template>
  </fw-card>
</template>

<style lang="scss">
@import './style.scss'
</style>
