<script setup lang="ts">
import type { Actor } from '~/types'

import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'

import PlaylistWidget from '~/components/playlists/Widget.vue'
import TrackWidget from '~/components/audio/track/Widget.vue'
import AlbumWidget from '~/components/album/Widget.vue'
import RadioButton from '~/components/radios/Button.vue'
import Layout from '~/components/ui/Layout.vue'

interface Props {
  object?: Actor
}

defineProps<Props>()

const recentActivity = ref(0)

const store = useStore()
const qualityFilters = computed(() => store.getters['instance/qualityFilters'])

const { t } = useI18n()
</script>

<template>
  <Layout stack>
    <radio-button
      v-if="recentActivity > 0"
      class="right floated"
      type="account"
      :object?-id="{username: object?.preferred_username, fullUsername: object?.full_username}"
      :client-only="true"
    />
    <track-widget
      :url="'history/listenings/'"
      :filters="{ scope: `actor:${object?.full_username}`, ordering: '-creation_date', ...qualityFilters}"
      :websocket-handlers="['Listen']"
      @count="recentActivity = $event"
    >
      <template #title>
        {{ t('components.library.Home.header.recentlyListened') }}
      </template>
    </track-widget>

    <track-widget
      :url="'favorites/tracks/'"
      :filters="{scope: 'actor:${object?.full_username}', ordering: '-creation_date'}"
    >
      <template #title>
        {{ t('components.library.Home.header.recentlyFavorited') }}
      </template>
    </track-widget>

    <playlist-widget
      :url="'playlists/'"
      :filters="{scope: `actor:${object?.full_username}`, playable: true, ordering: '-modification_date'}"
    >
      <template #title>
        {{ t('views.auth.ProfileActivity.header.playlists') }}
      </template>
    </playlist-widget>

    <album-widget :filters="{scope: `actor:${object?.full_username}`, playable: true, ordering: '-creation_date', ...qualityFilters}">
      <template #title>
        {{ t('components.library.Home.header.recentlyAdded') }}
      </template>
    </album-widget>
  </Layout>
</template>
