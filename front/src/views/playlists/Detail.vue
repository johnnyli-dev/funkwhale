<script setup lang="ts">
import type { PlaylistTrack, Playlist, Library } from '~/types'

import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'
import { ref, computed } from 'vue'
import { useStore } from '~/store'
import { momentFormat } from '~/utils/filters'

import axios from 'axios'

import defaultCover from '~/assets/audio/default-cover.png'
import ActorLink from '~/components/common/ActorLink.vue'
import PlaylistEditor from '~/components/playlists/Editor.vue'
import EmbedWizard from '~/components/audio/EmbedWizard.vue'
import HumanDate from '~/components/common/HumanDate.vue'
import TrackTable from '~/components/audio/track/Table.vue'
import PlayButton from '~/components/audio/PlayButton.vue'
import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Loader from '~/components/ui/Loader.vue'
import Button from '~/components/ui/Button.vue'
import Modal from '~/components/ui/Modal.vue'

import PlaylistDropdown from '~/components/playlists/PlaylistDropdown.vue'

import useErrorHandler from '~/composables/useErrorHandler'

interface Events {
  (e: 'libraries-loaded', libraries: Library[]): void
}

interface Props {
  id: number
  defaultEdit?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  defaultEdit: false
})

const store = useStore()
const router = useRouter()

const edit = ref(props.defaultEdit)
const playlist = ref<Playlist | null>(null)
const playlistTracks = ref<PlaylistTrack[]>([])

const showEmbedModal = ref(false)

const tracks = computed(() => playlistTracks.value.map(({ track }, index) => ({ ...track, position: index + 1 })))

const { t } = useI18n()
const labels = computed(() => ({
  playlist: t('views.playlists.Detail.title')
}))

const isLoading = ref(false)
const fetchData = async () => {
  isLoading.value = true

  try {
    const [playlistResponse, tracksResponse] = await Promise.all([
      axios.get(`playlists/${props.id}/`),
      axios.get(`playlists/${props.id}/tracks/`)
    ])

    playlist.value = playlistResponse.data
    playlistTracks.value = tracksResponse.data.results
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}

fetchData()

const images = computed(() => {
  const urls = playlist.value?.album_covers.slice(0, 4).map(url => store.getters['instance/absoluteUrl'](url)) || []

  while (urls.length < 4) {
    urls.push(defaultCover)
  }

  return urls
})

const bgcolors = ref([
  '#f2efef',
  '#eee9e9',
  '#ddd9d9',
  '#cfcaca',
  '#b3afaf',
  '#908888',
  '#605656',
  '#4d4547',
  '#292525',
  '#403a3b',
  '#322f2f'
]);

function shuffleArray(array: string[]): string[] {
  return [...array].sort(() => Math.random() - 0.5);
}

const randomizedColors = computed(() => shuffleArray(bgcolors.value));

const updatedTitle = computed(() => {
  const date = momentFormat(new Date(playlist.modification_date ?? '1970-01-01'))
  return t('components.audio.ChannelCard.title', { date })
})

const deletePlaylist = async () => {
  try {
    await axios.delete(`playlists/${props.id}/`)
    store.dispatch('playlists/fetchOwn')
    return router.push({ path: '/library' })
  } catch (error) {
    useErrorHandler(error as Error)
  }
}
</script>

<template>
  <Layout stack main>
    <Loader
      v-if="isLoading"
      v-title="labels.playlist"
    />
    <Layout flex
      v-if="!isLoading && playlist"
      v-title="playlist.name"
    >
      <div class="playlist-grid">
        <img
          v-for="(url, idx) in images"
          :key="idx"
          v-lazy="url"
          :alt="playlist.name"
          :style="{ backgroundColor: randomizedColors[idx % randomizedColors.length] }"
        />
      </div>
      <Layout stack style="flex: 1; gap: 8px;">
        <h1>{{ playlist.name }}</h1>
        <div class="meta">
          {{ playlist.tracks_count }}
          {{ t('views.playlists.Detail.header.tracks') }}
          <i class="bi bi-dot" />
          <Duration :seconds="playlist.duration" />
        </div>
        <div class="meta">
        <!-- TODO: Translations -->
          by
          <ActorLink
            :actor="playlist.actor"
            :avatar="false"
            :discrete="true"
          />
          <i class="bi bi-dot" />
          updated
          <HumanDate
            :date="playlist.modification_date"
          />
        </div>
        <Layout flex class="header-buttons">
          <PlayButton
            split
            class="vibrant"
            :is-playable="playlist.is_playable"
            :tracks="tracks"
          >
            {{ t('views.playlists.Detail.button.playAll') }}
          </PlayButton>
          <Button
            v-if="playlist.tracks_count > 1"
            primary
            icon="bi-shuffle"
            :aria-label="t('components.audio.Player.label.shuffleQueue')"
            @click.prevent.stop="shuffle()"
          >
            {{ t('components.audio.Player.label.shuffleQueue') }}
          </Button>
          <Button
            v-if="store.state.auth.profile && playlist.actor.full_username === store.state.auth.fullUsername"
            secondary
            @click="edit = !edit"
            icon="bi-pencil"
          >
            <template v-if="edit">
              {{ t('views.playlists.Detail.button.stopEdit') }}
            </template>
            <template v-else>
              {{ t('views.playlists.Detail.button.edit') }}
            </template>
          </Button>
          <DangerousButton
            v-if="store.state.auth.profile && playlist.actor.full_username === store.state.auth.fullUsername"
            :action="deletePlaylist"
          >
            {{ t('views.playlists.Detail.button.delete') }}
            <template #alert>
              <Alert red>
                <p>
                  {{ t('views.playlists.Detail.modal.delete.content.warning') }}
                </p>
              </Alert>
            </template>
            <template #actions>
              <Button @click="showDeleteModal = false">
              {{ t('views.playlists.Detail.button.cancel') }}
              </Button>
              <Button
                destructive
                @click="deletePlaylist"
              >
                {{ t('views.playlists.Detail.button.confirm') }}
              </Button>
            </template>
          </DangerousButton>
          <Spacer h grow />
          <playlist-dropdown
            :playlist="playlist"
            @import="fetchData"
          />
        </Layout>
      </Layout>
      <Modal
        v-if="playlist.privacy_level === 'everyone' && playlist.is_playable"
        v-model="showEmbedModal"
        title="t('views.playlists.Detail.modal.embed.header')"
      >
        <div class="scrolling content">
          <div class="description">
            <embed-wizard
              :id="playlist.id"
              type="playlist"
            />
          </div>
        </div>
        <template #actions>
          <Button variant="outline">
            {{ t('views.playlists.Detail.button.cancel') }}
          </Button>
        </template>
      </Modal>
    </Layout>

    <Layout stack>
      <template v-if="edit">
        <playlist-editor
          v-model:playlist="playlist"
          v-model:playlist-tracks="playlistTracks"
        />
      </template>
      <template v-else-if="tracks.length > 0">
        <track-table
          :display-position="true"
          :tracks="tracks"
          :unique="false"
        />
      </template>
      <Alert blue
        v-else
      >
        <i class="bi bi-music-note-list" />
        {{ t('views.playlists.Detail.empty.noTracks') }}
        <Button
          icon="bi-pencil"
          @click="edit = !edit"
        >
          {{ t('views.playlists.Detail.button.edit') }}
        </Button>
      </Alert>
      <library-widget
        :url="'playlists/' + playlist?.id + '/libraries/'"
        @loaded="emit('libraries-loaded', $event)"
      >
        {{ t('components.library.AlbumDetail.description.libraries') }}
      </library-widget>
    </Layout>
  </Layout>
</template>

<style lang="scss" scoped>

.playlist-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  grid-template-rows: repeat(2, 1fr);
  gap: 2px;
  width: 300px;
  height: 300px;
}

.playlist-grid img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.playlist-meta {
  display: flex;
  align-items: center;
}

.playlist-action {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  padding: 0 8px;
}
</style>
