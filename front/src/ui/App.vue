<script setup lang="ts">
import { onMounted, nextTick } from 'vue'
import { color } from '~/composables/color';

import Sidebar from '~/ui/components/Sidebar.vue'
import ShortcutsModal from './modals/Shortcuts.vue'
import LanguagesModal from './modals/Languages.vue'
import UploadModal from './modals/Upload.vue';

// Fake content
onMounted(async () => {
  await nextTick()
  document.getElementById('fake-app')?.remove()
})

</script>

<template>
  <div class="funkwhale responsive">
    <Sidebar/>
    <RouterView v-bind="color({}, ['default', 'solid'])()" />
    <LanguagesModal />
    <ShortcutsModal />
    <UploadModal />
  </div>
</template>

<style scoped lang="scss">
.responsive {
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
