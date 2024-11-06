<script setup lang="ts">
import { useRouter } from 'vue-router'

import type { Artist } from '~/types'

const play = defineEmit<[artist: Artist]>()

interface Props {
  artist: Artist;
}

const props = defineProps<Props>()

const { artist } = props

let navigate = () => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = () =>
    router.push({ name: 'library.artists.detail', params: { id: artist.id } })
}
const image = artist.cover
  ? artist.cover.urls.original
  : `${import.meta.env.BASE_URL}embed-default-cover.jpeg`
</script>

<template>
  <span style="position:absolute; font-size:.7em">/front/src/components/artist/Card.vue</span>
  <fw-card
    :title="artist.name"
    :image="image"
    :tags="artist.tags"
    @click="navigate"
    class="artist-card"
  >
    <fw-play-button @play="play(artist)" />

    <template #footer>
      {{ $t("components.audio.artist.Card.meta.tracks", artist.tracks_count) }}
      <fw-options-button />
    </template>
  </fw-card>
</template>

<style scoped>
.funkwhale {
  &.card.artist-card {
    --fw-border-radius: 12px;
    --fw-card-width: 208px;
    --fw-card-image-width: calc(var(--fw-card-width) - 16px);
    --fw-card-padding: 16px;

    > .card-image {
      border-radius: 50% !important;
      width: var(--fw-card-image-width);
      margin: calc(-1 * var(--fw-card-padding) + 8px) calc(-1 * var(--fw-card-padding) + 8px) 0;
    }

    .play-button {
      top: calc(var(--fw-card-width) - 44px - 8px) !important;
    }

    > .card-title {
      font-size: 1rem;
      text-align: left !important;
    }

    > .card-content {
      padding-top: 6px !important;
      text-align: left !important;
    }
  }
}
</style>
