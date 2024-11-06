<script setup lang="ts">
import type { Album } from '~/types'

interface Props {
  album: Album
}

defineProps<Props>()

</script>

<template>
  front/src/components/audio/album/Card.vue
  <fw-album-card :album="album" />
</template>
