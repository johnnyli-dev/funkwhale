<script setup lang="ts">
import { useCssModule } from 'vue'

const classes = useCssModule()
</script>

<template>
  <div :class="classes.spacer"> 
  </div>
</template>

<style module>
.spacer {
  --size: var(--size, 32px);
  width: var(--size);
  height: var(--size);
}
</style>
