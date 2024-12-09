<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'

import PlayButton from '~/components/ui/button/Play.vue'
import OptionsButton from '~/components/ui/button/Options.vue'
import Card from '~/components/ui/Card.vue'
import TagsList from '~/components/tags/List.vue'

import type { Album } from '~/types'

const play = defineEmit<[album: Album]>()

interface Props {
  album: Album;
}

const { t } = useI18n()

const props = defineProps<Props>()

const { album } = props

let navigate = (to: 'artist' | 'album') => {}

const artist_credit = album.artist_credit || []
const firstArtist = artist_credit.length > 0 ? artist_credit[0].artist : null

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = (to: 'artist' | 'album') => to === 'album'
    ? router.push({ name: 'library.albums.detail', params: { id: album.id } })
    : router.push({ name: 'library.artists.detail', params: { id: firstArtist?.id } })
}
</script>

<template>
  <Card
    :title="album.title"
    :image="album.cover?.urls.original"
    class="album-card"
  >
    <PlayButton @play="play(album)" />

    <a
      v-for="ac in album.artist_credit"
      :key="ac.artist.id"
      class="funkwhale link"
      @click.stop="navigate('artist')"
    >
      {{ ac.credit ?? t('components.Queue.meta.unknownArtist') }}
      {{ ac.joinphrase }}
    </a>

    <TagsList
      label-classes="tiny"
      :truncate-size="20"
      :limit="2"
      :show-more="false"
      :tags="album.tags"
    />

    <router-link
      class="discrete link"
      :to="{name: 'library.albums.detail', params: {id: album.id}}"
    >
      Go to album
    </router-link>

    <template #footer>
      {{ t('components.audio.album.Card.meta.tracks', album.tracks?.length || 0) }}
      <OptionsButton />
    </template>
  </Card>
</template>

<style scoped>
.funkwhale {
  &.card.album-card {
    --fw-border-radius: 12px;
    --Card-width: 208px;
    --Card-image-width: var(--Card-width);
    --Card-padding: 16px;

    > .card-image {
      border-radius: 0 !important;
      width: var(--Card-image-width);
      margin: calc(-1 * var(--Card-padding)) calc(-1 * var(--Card-padding)) 0;
    }

    > .card-title {
      font-size: 1rem;
      text-align: left !important;
      padding-top: 16px !important;
    }

    > .card-content {
      padding-top: 0 !important;
      text-align: left !important;
    }
  }
}
</style>
