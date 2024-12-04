<script setup lang="ts">
import Button from '../Button.vue'

const play = defineEmits()
</script>

<template>
  <Button @click="play()" icon="bi-play-fill" class="play-button" shadow round />
</template>

<style lang="scss">
@import './play.scss';
</style>
