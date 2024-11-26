<script setup lang="ts">
const container = defineProp('container', { default: true })
</script>

<template>
  <div v-if="container" class="funkwhale loader-container">
    <div class="funkwhale loader">
      <div class="loader" />
    </div>
  </div>

  <div v-else class="funkwhale loader">
    <div class="loader" />
  </div>
</template>

<style lang="scss">
@import './style.scss'
</style>
