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
import Spacer from '~/components/ui/Spacer.vue'
import Heading from '~/components/ui/Header.vue'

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
  <Layout
    stack
  >
    <Heading
      align-left
      page-heading
      :columns-per-item="4"
      :h1="t('views.auth.ProfileBase.link.overview')"
      no-items
    >
      <template #action>
        <radio-button
          v-if="recentActivity > 0 && typeof object?.preferred_username === 'string' && typeof object?.full_username === 'string'"
          class="right floated"
          type="account"
          :object-id="{ username: object?.preferred_username, fullUsername: object?.full_username }"
          :client-only="true"
        />
      </template>
    </Heading>

    <track-widget
      :url="'history/listenings/'"
      :filters="{ scope: `actor:${object?.full_username}`, ordering: '-creation_date', ...qualityFilters}"
      :websocket-handlers="['Listen']"
      :title="t('components.library.Home.header.recentlyListened')"
      @count="recentActivity = $event"
    />
    <Spacer :size="64" />
    <track-widget
      :url="'favorites/tracks/'"
      :filters="{scope: `actor:${object?.full_username}`, ordering: '-creation_date'}"
      :title="t('components.library.Home.header.recentlyFavorited')"
    />
    <Spacer />
    <playlist-widget
      :url="'playlists/'"
      :filters="{scope: `actor:${object?.full_username}`, playable: true, ordering: '-modification_date'}"
      :title="t('views.auth.ProfileActivity.header.playlists')"
    />
    <Spacer />
    <album-widget
      :filters="{scope: `actor:${object?.full_username}`, playable: true, ordering: '-creation_date', ...qualityFilters}"
      :title="t('components.library.Home.header.recentlyAdded')"
    />
  </Layout>
</template>
