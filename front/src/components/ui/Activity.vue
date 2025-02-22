<script setup lang="ts">
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { computed } from 'vue'

import { type Track, type User } from '~/types'

import OptionsButton from '~/components/ui/button/Options.vue'
import PlayButton from '~/components/ui/button/Play.vue'

const { t } = useI18n()

const emit = defineEmits<{ play: [track: Track] }>()

const { track, user } = defineProps<{ track: Track, user: User }>()

const artist_credit = track.artist_credit || []
const firstArtist = artist_credit.length > 0 ? artist_credit[0].artist : null

const profileParams = computed(() => {
  const [username, domain] = user.full_username.split('@')
  return { username, domain }
})
</script>

<template>
  <div
    class="funkwhale activity"
    @click="navigate('track')"
  >
    <div class="activity-image">
      <img :src="track.cover?.urls.original">
      <PlayButton
        :round="false"
        :shadow="false"
        @play="emit('play', track)"
      />
    </div>
    <div class="activity-content">
      <div class="track-title">
        {{ track.title }}
      </div>
      <a
        class="funkwhale link artist"
        @click.stop="navigate('artist')"
      >
        {{ firstArtist?.name /* TODO: Multi-Artist! */ }}
      </a>
      <a
        class="funkwhale link user"
        @click.stop="navigate('user')"
      >
        {{ t('vui.by-user', { username: user.username }) }}
      </a>
    </div>
    <div>
      <OptionsButton />
    </div>
  </div>
</template>

<style lang="scss">
@import './activity.scss'
</style>
