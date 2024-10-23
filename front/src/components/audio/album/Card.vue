<script setup lang="ts">
import type { Album } from '~/types'

interface Props {
  album: Album
}

defineProps<Props>()

</script>

<template>
  <fw-album-card :album="album" />
</template>
