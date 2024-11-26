<script setup lang="ts">
import { FwOptionsButton, FwPlayButton } from '~/components'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { computed } from 'vue'

import type { Track, User } from '~/types/models'

const { t } = useI18n()

const play = defineEmit<[track: Track]>()

const track = defineProp<Track>('track', { required: true })
const user = defineProp<User>('user', { required: true })

const profileParams = computed(() => {
  const [username, domain] = user.value.full_username.split('@')
  return { username, domain }
})

let navigate = (to: 'track' | 'artist' | 'user') => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = (to: 'track' | 'artist' | 'user') => to === 'track'
    ? router.push({ name: 'library.tracks.detail', params: { id: track.value.id } })
    : to === 'artist'
      ? router.push({ name: 'library.artists.detail', params: { id: track.value.artist.id } })
      : router.push({ name: 'profile.full', params: profileParams.value })
}
</script>

<template>
	<div
    class="funkwhale activity"
    @click="navigate('track')"
  >
    <div class="activity-image">
      <img :src="track.cover.urls.original" />
      <fw-play-button
        @play="play(track)"
        :round="false"
        :shadow="false"
      />
    </div>
    <div class="activity-content">
      <div class="track-title">{{ track.name }}</div>
      <a
        @click.stop="navigate('artist')"
        class="funkwhale link artist"
      >
        {{ track.artist.name }}
      </a>
      <a
        @click.stop="navigate('user')"
        class="funkwhale link user"
      >
        {{ t('vui.by-user', { username: user.username}) }}
      </a>
    </div>
    <div>
      <fw-options-button />
    </div>
  </div>
</template>

<style lang="scss">
@import './style.scss'
</style>
