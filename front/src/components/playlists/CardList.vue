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
  <Layout
    v-if="playlists.length > 0"
    grid
  >
    <PlaylistsCard
      v-for="playlist in playlists"
      :key="playlist.id"
      :playlist="playlist"
    />
  </Layout>
</template>
