<script setup lang="ts">
import { FwCard, FwPlayButton, FwOptionsButton } from '~/components'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'

import type { Album } from '~/types/models'

const { t } = useI18n()

const play = defineEmit<[album: Album]>()
const album = defineProp<Album>('album', { required: true })

let navigate = (to: 'artist' | 'album') => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = (to: 'artist' | 'album') => to === 'album'
    ? router.push({ name: 'library.albums.detail', params: { id: album.value.id } })
    : router.push({ name: 'library.artists.detail', params: { id: album.value.artist.id } })
}
</script>

<template>
  <fw-card
    :title="album.name"
    :image="album.cover.urls.original"
    @click="navigate('album')"
    class="album-card"
  >
    <fw-play-button @play="play(album)" />

    <a
    v-for="ac in album.artistCredit"
    :key="ac.artist.id"
    @click.stop="navigate('artist')"
    class="funkwhale link"
  >
    {{ ac.credit ?? t('components.Queue.meta.unknownArtist') }}
    <!-- {{ ac.joinphrase }} -->
    </a>

    <template #footer>
      {{ t('vui.tracks', album.tracks.length) }}
      <fw-options-button />
    </template>
  </fw-card>
</template>

<style lang="scss">
@import './style.scss'
</style>
