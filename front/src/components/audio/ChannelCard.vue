<script setup lang="ts">
import type { Channel } from '~/types'

import { momentFormat } from '~/utils/filters'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'
import { computed } from 'vue'
import { useRouter } from 'vue-router'

import moment from 'moment'

import PlayButton from '~/components/audio/PlayButton.vue'
import Card from '~/components/ui/Card.vue'
import Spacer from '~/components/ui/Spacer.vue'

interface Props {
  object: Channel
}

const props = defineProps<Props>()
const store = useStore()
const router = useRouter()

const imageUrl = computed(() => props.object.artist?.cover
  ? store.getters['instance/absoluteUrl'](props.object.artist.cover.urls.large_square_crop)
  : null
)

const urlId = computed(() => props.object.actor?.is_local
  ? props.object.actor.preferred_username
  : props.object.actor
    ? props.object.actor.full_username
    : props.object.uuid
)

const { t } = useI18n()
const updatedTitle = computed(() => {
  const date = momentFormat(new Date(props.object.artist?.modification_date ?? '1970-01-01'))
  return t('components.audio.ChannelCard.title', { date })
})

// TODO (wvffle): Use time ago
const updatedAgo = computed(() => moment(props.object.artist?.modification_date).fromNow())
</script>

<template>
  <Card
    :title="object.artist?.name"
    :image="imageUrl"
    :tags="object.artist?.tags ?? []"
    class="artist-card"
    :to="{name: 'channels.detail', params: {id: urlId}}"
  >
    <template #topright>
      <PlayButton
        icon-only
        :is-playable="object.artist?.is_playable"
        :artist="object.artist"
      />
    </template>

    <template #default>
      <span
        v-if="object.artist?.content_category === 'podcast'"
      >
        <i class="bi bi-music-note-list" />
        {{ t('components.audio.ChannelCard.meta.episodes', object.artist.tracks_count) }}
      </span>
      <span v-else>
      <i class="bi bi-music-note-list" />
        {{ t('components.audio.ChannelCard.meta.tracks', object.artist?.tracks_count ?? 0) }}
      </span>
    </template>

    <template #action>
      <time
        :datetime="object.artist?.modification_date"
        :title="updatedTitle"
      >
        {{ updatedAgo }}
      </time>
      <Spacer h grow />
      <PlayButton
        :dropdown-only="true"
        :is-playable="true"
        :artist="object.artist"
        :channel="object"
        :account="object.attributed_to"
      />
    </template>
  </Card>
</template>

<style lang="scss" scoped>
.play-button {
  position: absolute;
  top: 214px;
  right: 16px;
}
</style>
