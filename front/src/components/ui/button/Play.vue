<script setup lang="ts">
import { FwButton } from '~/components'

const play = defineEmit()
</script>

<template>
  <fw-button @click="play()" icon="bi-play-fill" class="play-button" shadow round />
</template>

<style lang="scss">
@import './style.scss';
</style>
