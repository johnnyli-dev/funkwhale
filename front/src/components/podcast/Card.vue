<script setup lang="ts">
import { FwCard, FwOptionsButton } from '~/components'
import { useTimeAgo } from '@vueuse/core'
import { useRouter } from 'vue-router'
import type { Podcast } from '~/types/models'

const podcast = defineProp<Podcast>('podcast', { required: true })

const timeAgo = useTimeAgo(new Date(podcast.value.artist.modification_date))

let navigate = () => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = () => router.push({ name: 'library.artists.detail', params: { id: podcast.value.artist.id } })
}
</script>

<template>
  <fw-card
    :title="podcast.name"
    :image="podcast.artist.cover.urls.original"
    @click="navigate"
    class="podcast-card"
  >
    <a
      @click.stop="navigate"
      class="funkwhale link"
    >
      {{ podcast.artist.name }}
    </a>

    <template #footer>
      {{ timeAgo }}
      <fw-options-button />
    </template>
  </fw-card>
</template>

<style lang="scss">
@import './style.scss'
</style>
