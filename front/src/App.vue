<script setup lang="ts">
// import LegacyLayout from '~/LegacyLayout.vue'
// TODO: see below (isUIv2)
import UiApp from '~/ui/App.vue'

import { watchEffect, computed, onMounted, nextTick } from 'vue'

import { generateTrackCreditStringFromQueue } from '~/utils/utils'

import LegacyLayout from '~/LegacyLayout.vue'
import UiApp from '~/ui/App.vue'

import type { QueueTrack } from '~/composables/audio/queue'

import ChannelUploadModal from '~/components/channels/UploadModal.vue'
import PlaylistModal from '~/components/playlists/PlaylistModal.vue'
import FilterModal from '~/components/moderation/FilterModal.vue'
import ReportModal from '~/components/moderation/ReportModal.vue'
import ServiceMessages from '~/components/ServiceMessages.vue'
import AudioPlayer from '~/components/audio/Player.vue'
import Sidebar from '~/components/Sidebar.vue'
import Queue from '~/components/Queue.vue'


import { useQueue } from '~/composables/audio/queue'
import { useStore } from '~/store'

import useLogger from '~/composables/useLogger'

import { useLocalStorage, useStyleTag, useIntervalFn } from '@vueuse/core'
import { useRoute } from 'vue-router'

const route = useRoute()

const logger = useLogger()
logger.debug('App setup()')

const store = useStore()

// Tracks
const { currentTrack } = useQueue()
const getTrackInformationText = (track: QueueTrack | undefined) => {
  if (!track) {
    return null
  }

  return `♫ ${track.title} – ${generateTrackCreditStringFromQueue(track)} ♫`
}

// Update title
const initialTitle = document.title
watchEffect(() => {
  const parts = [
    getTrackInformationText(currentTrack.value),
    store.state.ui.pageTitle,
    initialTitle || 'Funkwhale'
  ]

  document.title = parts.filter(i => i).join(' – ')
})

// Styles
useStyleTag(computed(() => store.state.instance.settings.ui.custom_css.value))

// Fake content
onMounted(async () => {
  await nextTick()
  document.getElementById('fake-content')?.classList.add('loaded')
})

// Time ago
useIntervalFn(() => {
  // used to redraw ago dates every minute
  store.commit('ui/computeLastDate')
}, 1000 * 60)

// Fetch user data on startup
// NOTE: We're not checking if we're authenticated in the store,
//       because we want to learn if we are authenticated at all
store.dispatch('auth/fetchUser')

// TODO:
// Research...
// - "What is the use case for this toggle?"
// - "Is Local Storage (persistence on a specific browser
//    on a specific machine) the right place?"
const isUIv2 = useLocalStorage('ui-v2', true)
</script>

<template>
  <!-- here, we display custom stylesheets, if any -->
  <link
    v-for="url in customStylesheets"
    :key="url"
    rel="stylesheet"
    property="stylesheet"
    :href="url"
  >
  <UiApp/>
  <div
    :key="store.state.instance.instanceUrl"
    :class="{
      'has-bottom-player': tracks.length > 0,
      'queue-focused': store.state.ui.queueFocused
    }"
  >
    <service-messages />
    <transition name="queue">
      <queue v-show="store.state.ui.queueFocused" />
    </transition>
    <audio-player />
    <playlist-modal v-if="store.state.auth.authenticated" />
    <channel-upload-modal v-if="store.state.auth.authenticated" />
    <filter-modal v-if="store.state.auth.authenticated" />
    <report-modal />
  </div>
</template>

<style>
html, body {
  font-size: 16px;
}
</style>
