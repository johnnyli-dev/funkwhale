<script setup lang="ts">
import { useRouter } from 'vue-router'
import { computed } from 'vue'
import { useStore } from '~/store'
import { useI18n } from 'vue-i18n'

import PlayButton from '~/components/audio/PlayButton.vue'
import TagsList from '~/components/tags/List.vue'
import Card from '~/components/ui/Card.vue'
import Spacer from '~/components/ui/Spacer.vue'

import type { Artist } from '~/types'

const play = defineEmit<[artist: Artist]>()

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

const cover = computed(() => !props.artist.cover?.urls.large_square_crop
  ? props.artist.albums.find(album => !!album.cover?.urls.large_square_crop)?.cover
  : props.artist.cover
)

const store = useStore()
const imageUrl = computed(() => cover.value?.urls.original
  ? store.getters['instance/absoluteUrl'](cover.value.urls.large_square_crop)
  : `${import.meta.env.BASE_URL}embed-default-cover.jpeg`
)
</script>

<template>
  <Card
    :title="artist.name"
    :image="imageUrl"
    class="card artist-card"
    :tags="artist.tags"
    :to="{name: 'library.artists.detail', params: {id: artist.id}}"
  >

    <TagsList
      label-classes="tiny"
      :truncate-size="20"
      :limit="2"
      :show-more="false"
      :tags="artist.tags"
    />

    <template #action>
      <Spacer :size="8" />
      <i class="bi bi-music-note-list" />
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
      />
    </template>

  </Card>
</template>

<style lang="scss">

.funkwhale {
  .card.artist-card {

    > .card-image {
      border-radius: 50%;
      width: 248px;
      margin: 16px;
    }

    .play-button {
      top: calc(var(--fw-card-width) - 44px - 8px) !important;
    }
  }
}
</style>
