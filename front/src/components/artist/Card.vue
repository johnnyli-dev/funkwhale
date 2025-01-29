<script setup lang="ts">
import { useRouter } from 'vue-router'
import { computed, ref } from 'vue'
import { useStore } from '~/store'
import { useI18n } from 'vue-i18n'

import PlayButton from '~/components/audio/PlayButton.vue'
import Card from '~/components/ui/Card.vue'
import Spacer from '~/components/ui/Spacer.vue'

import type { Artist, Cover, Track } from '~/types'

const play = defineEmit<[artist: Artist]>()

const albums = ref([] as Album[])
const tracks = ref([] as Track[])

interface Props {
  artist: Artist;
}

const { t } = useI18n()

const props = defineProps<Props>()

const { artist } = props

let navigate = () => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = () =>
    router.push({ name: 'library.artists.detail', params: { id: artist.id } })
}

const store = useStore()


const cover =  computed(() => {
  const artistCover: Cover | undefined = artist.cover

  const albumCover: Cover | undefined = artist.albums
    .find(album => album.cover?.urls.medium_square_crop)?.cover

  const trackCover: Cover | undefined =
    tracks.value?.find(
      track => track.cover
    )
    ?.cover

  const fallback : Cover = {
      uuid: '',
      urls: {
          original: `${import.meta.env.BASE_URL}embed-default-cover.jpeg`,
          medium_square_crop: `${import.meta.env.BASE_URL}embed-default-cover.jpeg`,
          large_square_crop: `${import.meta.env.BASE_URL}embed-default-cover.jpeg`
      }
  }

  return artistCover
  || albumCover
  || trackCover
  || fallback
})

</script>

<template>
  <Card
    :title="artist.name"
    class="artist-card"
    :tags="artist.tags"
    :to="{name: 'library.artists.detail', params: {id: artist.id}}"
    small
  >
    <template #topright>
      <PlayButton
        icon-only
        :is-playable="artist.is_playable"
        :artist="artist"
      />
    </template>

    <template #image>
      <img
        v-lazy="cover.urls.medium_square_crop"
        :alt="artist.name"
        class="channel-image"
      />
    </template>

    <template #footer>
      <span v-if="artist.content_category === 'music'">
        {{ t('components.audio.artist.Card.meta.tracks', artist.tracks_count) }}
      </span>
      <span v-else>
        {{ t('components.audio.artist.Card.meta.episodes', artist.tracks_count) }}
      </span>
      <Spacer style="flex-grow: 1" />
      <PlayButton
        id="playmenu"
        :dropdown-only="true"
        :is-playable="artist.is_playable"
        :artist="artist"
        discrete
      />
    </template>

  </Card>
</template>

<style lang="scss" scoped>
.channel-image {
  border-radius: 50%;
  width: 168px;
  height: 168px;
  margin: 16px;
}

.play-button {
  top: 16px;
  right: 16px;
}
</style>
