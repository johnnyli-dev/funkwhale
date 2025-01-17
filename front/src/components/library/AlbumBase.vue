<script setup lang="ts">
import type { Track, Album, Artist, Library, ArtistCredit } from '~/types'

import { momentFormat } from '~/utils/filters'
import { computed, reactive, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRouter, useRoute } from 'vue-router'
import { sum } from 'lodash-es'
import { useStore } from '~/store'

import axios from 'axios'

import ArtistCreditLabel from '~/components/audio/ArtistCreditLabel.vue'
import PlayButton from '~/components/audio/PlayButton.vue'
import TagsList from '~/components/tags/List.vue'
import AlbumDropdown from './AlbumDropdown.vue'
import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Loader from '~/components/ui/Loader.vue'
import Section from '~/components/ui/Section.vue'

import useErrorHandler from '~/composables/useErrorHandler'
import useLogger from '~/composables/useLogger'

interface Events {
  (e: 'deleted'): void
}

interface Props {
  id: number
}

const store = useStore()

const emit = defineEmits<Events>()
const props = defineProps<Props>()

const object = ref<Album | null>(null)
const artist = ref<Artist | null>(null)
const artistCredit = ref([] as ArtistCredit[])
const libraries = ref([] as Library[])
const paginateBy = ref(50)

const totalTracks = computed(() => object.value?.tracks_count ?? 0)
const isChannel = computed(() => {
  return artistCredit.value.some(ac => ac.artist.channel)
})
const isAlbum = computed(() => {
  return artistCredit.value.some(ac => ac.artist.content_category === 'music')
})
const isSerie = computed(() => {
  return artistCredit.value.some(ac => ac.artist.content_category === 'podcast')
})

const totalDuration = computed(() => sum((object.value?.tracks ?? []).map(track => track.uploads[0]?.duration ?? 0)))
const publicLibraries = computed(() => libraries.value?.filter(library => library.privacy_level === 'everyone') ?? [])

const logger = useLogger()

const { t } = useI18n()
const labels = computed(() => ({
  title: t('components.library.AlbumBase.title')
}))

const isLoading = ref(false)
const fetchData = async () => {
  isLoading.value = true

  const albumResponse = await axios.get(`albums/${props.id}/`, { params: { refresh: 'true' } })

  artistCredit.value = albumResponse.data.artist_credit

  const artistResponse = await axios.get(`artists/${albumResponse.data.artist_credit[0].artist.id}/`)

  artist.value = artistResponse.data
  if (artist.value?.channel) {
    artist.value.channel.artist = artist.value
  }

  object.value = albumResponse.data
  if (object.value) {
    object.value.tracks = []
  }

  fetchTracks()
  isLoading.value = false
}

const tracks = reactive([] as Track[])
watch(tracks, (tracks) => {
  if (object.value) {
    object.value.tracks = tracks
  }
})

const isLoadingTracks = ref(false)
const fetchTracks = async () => {
  if (isLoadingTracks.value) return
  isLoadingTracks.value = true
  tracks.length = 0
  let url = 'tracks/'
  try {
    while (url) {
      const response = await axios.get(url, {
        params: {
          ordering: 'disc_number,position',
          album: props.id,
          page_size: paginateBy.value,
          include_channels: true
        }
      })

      url = response.data.next
      tracks.push(...response.data.results)
    }
  } catch (error) {
    logger.error(error)
  } finally {
    isLoadingTracks.value = false
  }
}

watch(() => props.id, fetchData, { immediate: true })

const router = useRouter()
const route = useRoute()

const remove = async () => {
  isLoading.value = true
  try {
    await axios.delete(`albums/${object.value?.id}`)
    emit('deleted')
    router.push({ name: 'library.artists.detail', params: { id: artist.value?.id } })
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}
</script>

<template>
  <Layout stack main>
    <Loader
      v-if="isLoading"
      v-title="labels.title"
    />
    <template v-if="object">
      <!-- Image -->
      <Layout flex>
        <img
          v-if="object.cover && object.cover.urls.original"
          v-lazy="store.getters['instance/absoluteUrl'](object.cover.urls.medium_square_crop)"
          alt=""
          class="channel-image"
        >
        <img
          v-else-if="object.artist_credit && object.artist_credit[0] && object.artist_credit[0].artist.cover"
          alt=""
          class="channel-image"
          :src="object.artist_credit[0].artist.cover.urls.medium_square_crop"
          />
        <img
          v-else
          alt=""
          class="channel-image"
          src="../../assets/audio/default-cover.png"
        >
        <!-- ({target}) => target -->
        <!-- Header (TODO: Put into Header component) -->
        <Section no-items :h1="object.title" style="margin-top: 58px">
          <Layout stack style="grid-column: 1 / -1">
            <artist-credit-label
              v-if="artistCredit"
              :artist-credit="artistCredit"
            />
            <!-- Metadata: -->
            <div>
              <!-- EP -->
                · 
              <!-- 2022 -->
                · 
               <!-- 7 tracks -->
            </div>
            <Layout flex>
              <!-- Pause -->
               <!-- Shuffle -->
                <Spacer h grow />
                <!-- Herzchen -->
                 <!-- Button mit Pfeilchen -->
                  <!-- OptionsButton / -->
            </Layout>
          </Layout>
        </Section>
      </Layout>

      <Layout flex>
        <!-- Toolbar: -->
         <!-- Organize in playlist -->
          <!-- <Options... -->
           <Spacer h grow />
           <!-- 1 selected -->
      </Layout>

      <!-- hier die einzelnen Tracks -->





      <!-- Reference: -->
      <section class="segment channel-serie">
        <Layout flex gap-64 style="align-content: stretch;">
          <div style="flex: 2;">
            <div
              v-if="isSerie"
              class="padded basic segment"
            >
              <div
                v-if="isSerie"
                class="ui two column grid"
              >
                <div class="column">
                  <div class="large two-images">
                    <img
                      v-if="object.cover && object.cover.urls.original"
                      v-lazy="store.getters['instance/absoluteUrl'](object.cover.urls.medium_square_crop)"
                      alt=""
                      class="channel-image"
                    >
                    <img
                      v-else
                      alt=""
                      class="channel-image"
                      src="../../assets/audio/default-cover.png"
                    >
                    <img
                      v-if="object.cover && object.cover.urls.original"
                      v-lazy="store.getters['instance/absoluteUrl'](object.cover.urls.medium_square_crop)"
                      alt=""
                      class="channel-image"
                    >
                    <img
                      v-else
                      alt=""
                      class="channel-image"
                      src="../../assets/audio/default-cover.png"
                    >
                  </div>
                </div>
                <div class="ui column right aligned">
                  <TagsList
                    v-if="object.tags && object.tags.length > 0"
                    :tags="object.tags"
                  />
                  <div class="ui small hidden divider" />
                  <human-duration
                    v-if="totalDuration > 0"
                    :duration="totalDuration"
                  />
                  <template v-if="totalTracks > 0">
                    <div class="ui hidden very small divider" />
                    <span v-if="isSerie">
                      {{ t('components.library.AlbumBase.meta.episodes', totalTracks) }}
                    </span>
                    <span v-else>
                      {{ t('components.library.AlbumBase.meta.tracks', totalTracks) }}
                    </span>
                  </template>
                  <PlayButton
                    class="vibrant"
                    :tracks="object.tracks"
                    :is-playable="object.is_playable"
                  />
                  <div class="ui hidden horizontal divider" />
                  <album-dropdown
                    :object="object"
                    :public-libraries="publicLibraries"
                    :is-loading="isLoading"
                    :is-album="isAlbum"
                    :is-serie="isSerie"
                    :is-channel="isChannel"
                    :artist-credit="artistCredit"
                    @remove="remove"
                  />
                </div>
              </div>
              <header>
                <h2
                  class="ui header"
                  :title="object.title"
                >
                  {{ object.title }}
                </h2>
                <artist-credit-label
                  v-if="artistCredit"
                  :artist-credit="artistCredit"
                />
              </header>
            </div>
            <div
              v-else
              class="ui center aligned text padded basic segment"
            >
              <img
                v-if="object.cover && object.cover.urls.original"
                v-lazy="store.getters['instance/absoluteUrl'](object.cover.urls.medium_square_crop)"
                alt=""
                class="channel-image"
              >
              <img
                v-else
                alt=""
                class="channel-image"
                src="../../assets/audio/default-cover.png"
              >
              <div class="ui hidden divider" />
              <header>
                <h2
                  class="ui header"
                  :title="object.title"
                >
                  {{ object.title }}
                </h2>
                <artist-credit-label
                  v-if="artistCredit"
                  :artist-credit="artistCredit"
                />
              </header>
              <Spacer :size="16"/>
              <div
                v-if="object.release_date || (totalTracks > 0)"
                class="ui small hidden divider"
              />
              <template v-if="object.release_date">
                {{ momentFormat(new Date(object.release_date ?? '1970-01-01'), 'Y') }}
                <span class="middle middledot symbol" />
              </template>
              <template v-if="totalTracks > 0">
                <span v-if="isSerie">
                  {{ t('components.library.AlbumBase.meta.episodes', totalTracks) }}
                </span>
                <span v-else>
                  {{ t('components.library.AlbumBase.meta.tracks', totalTracks) }}
                </span>
                <span class="middle middledot symbol" />
              </template>
              <human-duration
                v-if="totalDuration > 0"
                :duration="totalDuration"
              />
              <div class="ui small hidden divider" />
              <play-button
                class="vibrant"
                :album="object"
                :is-playable="object.is_playable"
              />
              <div class="ui horizontal hidden divider" />
              <album-dropdown
                :object="object"
                :public-libraries="publicLibraries"
                :is-loading="isLoading"
                :is-album="isAlbum"
                :is-serie="isSerie"
                :is-channel="isChannel"
                :artist-credit="artistCredit"
                @remove="remove"
              />
              <div v-if="(object.tags && object.tags.length > 0) || object.description || store.state.auth.authenticated && object.is_local">
                <div class="ui small hidden divider" />
                <div class="ui divider" />
                <div class="ui small hidden divider" />
                <template v-if="object.tags && object.tags.length > 0">
                  <TagsList :tags="object.tags" />
                  <div class="ui small hidden divider" />
                </template>
                <rendered-description
                  v-if="object.description"
                  :content="object.description"
                  :can-update="false"
                />
                <router-link
                  v-else-if="store.state.auth.authenticated && object.is_local"
                  :to="{name: 'library.albums.edit', params: {id: object.id }}"
                >
                  <i class="pencil icon" />
                  {{ t('components.library.AlbumBase.link.addDescription') }}
                </router-link>
              </div>
            </div>
            <template v-if="isSerie">
              <div class="ui hidden divider" />
              <rendered-description
                v-if="object.description"
                :content="object.description"
                :can-update="false"
              />
              <router-link
                v-else-if="store.state.auth.authenticated && object.is_local"
                :to="{name: 'library.albums.edit', params: {id: object.id }}"
              >
                <i class="pencil icon" />
                {{ t('components.library.AlbumBase.link.addDescription') }}
              </router-link>
            </template>
          </div>
          <div style="flex 1;">
            <router-view
              v-if="object"
              :key="route.fullPath"
              :paginate-by="paginateBy"
              :total-tracks="totalTracks"
              :is-serie="isSerie"
              :artist-credit="artistCredit"
              :object="object"
              :is-loading-tracks="isLoadingTracks"
              object-type="album"
              @libraries-loaded="libraries = $event"
            />
          </div>
        </Layout>
      </section>
    </template>
  </Layout>
</template>
