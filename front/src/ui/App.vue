<script setup lang="ts">
import { onMounted, nextTick } from 'vue'
import { color } from '~/composables/colors.ts';

import Sidebar from '~/ui/components/Sidebar.vue'
import ShortcutsModal from './modals/Shortcuts.vue'
import LanguagesModal from './modals/Languages.vue'

// Fake content
onMounted(async () => {
  await nextTick()
  document.getElementById('fake-app')?.remove()
})

</script>

<template>
  <div class="funkwhale grid">
    <Sidebar/>
    <main v-bind="color('default solid')">
      <RouterView />
    </main>
    <LanguagesModal />
    <ShortcutsModal />
  </div>
</template>

<style scoped lang="scss">
.grid {
  display: grid !important;
  grid-template-columns: 100%;
  grid-template-rows: min-content;
  min-height: 100vh;

  @media screen and (min-width: 1024px) {
    grid-template-columns: 300px 5fr;
    grid-template-rows: 100%;
  }
}
</style>
<style>
  body:has(#app[inert="true"]) {
    overflow:hidden;
  }
</style>
