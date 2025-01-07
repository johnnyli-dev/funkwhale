<script setup lang="ts">
import { watchEffect, computed, onMounted, nextTick } from 'vue'

import { generateTrackCreditStringFromQueue } from '~/utils/utils'
import { type QueueTrack } from '~/composables/audio/queue'
import { color } from '~/composables/color';

import Sidebar from '~/ui/components/Sidebar.vue'
import ShortcutsModal from '~/ui/modals/Shortcuts.vue'
import LanguagesModal from '~/ui/modals/Languages.vue'
import UploadModal from '~/ui/modals/Upload.vue';
import ChannelUploadModal from '~/components/channels/UploadModal.vue'
import PlaylistModal from '~/components/playlists/PlaylistModal.vue'
import FilterModal from '~/components/moderation/FilterModal.vue'
import ReportModal from '~/components/moderation/ReportModal.vue'
import ServiceMessages from '~/components/ServiceMessages.vue'
import AudioPlayer from '~/components/audio/Player.vue'
import Queue from '~/components/Queue.vue'

import { useQueue } from '~/composables/audio/queue'
import { useStore } from '~/store'

import useLogger from '~/composables/useLogger'

import { useStyleTag, useIntervalFn } from '@vueuse/core'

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

// Fake content
onMounted(async () => {
  await nextTick()
  document.getElementById('fake-app')?.remove()
})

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

</script>

<template>
  <div class="funkwhale responsive">
    <Sidebar/>
    <RouterView v-bind="color({}, ['default', 'solid'])()" />
    <LanguagesModal />
    <ShortcutsModal />
    <UploadModal />
    <PlaylistModal v-if="store.state.auth.authenticated" />
    <FilterModal v-if="store.state.auth.authenticated" />
    <ReportModal />
  </div>
  <ServicesMessages />
  <Transition name="queue">
    <queue v-show="store.state.ui.queueFocused" />
  </Transition>
  <AudioPlayer />
</template>

<style>
html, body {
  font-size: 16px;

}

</style>

<style scoped lang="scss">
.responsive {
  display: grid !important;
  grid-template-columns: 100%;
  grid-template-rows: min-content;
  min-height: 100vh;

  @media screen and (min-width: 1024px) {
    grid-template-columns: 300px 5fr;
    grid-template-rows: 100%;
  }
}
</style>
<style>
  /* Disable scrolling when a modal or other overlay has set the 'intert' attribute: */
  body:has(#app[inert="true"]) {
    overflow:hidden;
  }
</style>
