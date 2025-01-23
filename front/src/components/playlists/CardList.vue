<script setup lang="ts">
import type { Playlist } from '~/types'

import PlaylistsCard from '~/components/playlists/Card.vue'
import Layout from '~/components/ui/Layout.vue'

interface Props {
  playlists: Playlist[]
}

defineProps<Props>()
</script>

<template>
  <Layout grid v-if="playlists.length > 0">
    <PlaylistsCard
      v-for="playlist in playlists"
      :key="playlist.id"
      :playlist="playlist"
    />
  </Layout>
</template>
