<script setup lang="ts">
import type { Track, Library } from '~/types'

import { humanSize, momentFormat, truncate } from '~/utils/filters'
import { computed, ref, watchEffect } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'

import time from '~/utils/time'
import axios from 'axios'

import LibraryWidget from '~/components/federation/LibraryWidget.vue'
import PlaylistWidget from '~/components/playlists/Widget.vue'
import TagsList from '~/components/tags/List.vue'
import Activity from '~/components/ui/Activity.vue'
import Layout from '~/components/ui/Layout.vue'

import useErrorHandler from '~/composables/useErrorHandler'

interface Events {
  (e: 'libraries-loaded', libraries: Library[]): void
}

interface Props {
  track: Track
}

const store = useStore()
const { t } = useI18n()

const emit = defineEmits<Events>()
const props = defineProps<Props>()

const musicbrainzUrl = computed(() => props.track.mbid
  ? `https://musicbrainz.org/recording/${props.track.mbid}`
  : null
)

const upload = computed(() => props.track.uploads?.[0] ?? null)

const license = ref()
const fetchLicense = async (licenseId: string) => {
  license.value = undefined

  try {
    const response = await axios.get(`licenses/${licenseId}`)
    license.value = response.data
  } catch (error) {
    useErrorHandler(error as Error)
  }
}

watchEffect(() => {
  if (props.track.license) {
    // @ts-expect-error For some reason, track.license is id instead of License here
    fetchLicense(props.track.license)
  }
})
</script>

<template>
  <Layout stack v-if="track">
    <template v-if="track.tags && track.tags.length > 0">
      <TagsList :tags="track.tags" />
    </template>

    <Layout flex style="gap: 24px;">
      <Layout stack style="flex: 1; gap: 0;">
        <h2>Release Details</h2>
        <Activity
          :label="t('components.library.TrackDetail.table.release.artist')"
          :value="track.artist_credit.map(ac => ac.credit).join(', ')"
          :link="track.artist_credit.length > 0
            ? {
                name: 'library.artists.detail',
                params: { id: track.artist_credit[0].artist.id }
              }
            : undefined"
          :is-first="true"
        />
        <Activity
          :label="track.album?.artist_credit?.[0].artist.content_category === 'music'
            ? t('components.library.TrackDetail.table.release.album')
            : t('components.library.TrackDetail.table.release.series')"
          :value="track.album?.title || t('components.library.TrackDetail.notApplicable')"
          :link="track.album
            ? {
                name: 'library.albums.detail',
                params: { id: track.album.id }
              }
            : undefined"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.release.year')"
          :value="track.album?.release_date
            ? momentFormat(new Date(track.album.release_date), 'Y')
            : t('components.library.TrackDetail.notApplicable')"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.release.copyright')"
          :value="track.copyright || t('components.library.TrackDetail.notApplicable')"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.release.license')"
          :value="license?.name || t('components.library.TrackDetail.notApplicable')"
          :is-last="true"
        />
      </Layout>

      <Layout stack style="flex: 1; gap: 0;">
        <h2>Track Details</h2>
        <Activity
          :label="t('components.library.TrackDetail.table.track.duration')"
          :value="upload?.duration ? time.parse(upload.duration) : t('components.library.TrackDetail.notApplicable')"
          :is-first="true"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.track.size')"
          :value="upload?.size ? humanSize(upload.size) : t('components.library.TrackDetail.notApplicable')"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.track.codec')"
          :value="upload?.extension || t('components.library.TrackDetail.notApplicable')"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.track.bitrate.label')"
          :value="upload?.bitrate
            ? t('components.library.TrackDetail.table.track.bitrate.value', {bitrate: humanSize(upload.bitrate)})
            : t('components.library.TrackDetail.notApplicable')"
        />
        <Activity
          :label="t('components.library.TrackDetail.table.track.downloads')"
          :value="track.downloads_count"
          :is-last="true"
        />
      </Layout>
    </Layout>

    <h2>{{ t('components.library.TrackDetail.header.playlists') }}</h2>
    <playlist-widget
      :url="'playlists/'"
      :filters="{track: track.id, playable: true, ordering: '-modification_date'}"
    />

    <h2>{{ t('components.library.TrackDetail.header.library') }}</h2>
    <library-widget
      :url="`tracks/${track.id}/libraries/`"
      @loaded="emit('libraries-loaded', $event)"
    >
      {{ t('components.library.TrackDetail.description.library') }}
    </library-widget>
  </Layout>
</template>

<style scoped>
.channel-image {
  width: 300px;
  height: 300px;
  border: none;
}
</style>
