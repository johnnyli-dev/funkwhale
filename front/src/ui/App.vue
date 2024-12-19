<script setup lang="ts">
import { onMounted, nextTick, ref, defineAsyncComponent } from 'vue'
import onKeyboardShortcut from '~/composables/onKeyboardShortcut';
import Sidebar from '~/ui/components/Sidebar.vue'
import ShortcutsModal from '~/components/ShortcutsModal.vue'
import { color } from '~/composables/colors.ts';

// Fake content
onMounted(async () => {
  await nextTick()
  document.getElementById('fake-app')?.remove()
})

const isShortcutsModalOpen = ref(false)
onKeyboardShortcut('h', () => isShortcutsModalOpen.value = !isShortcutsModalOpen.value)
</script>

<template>
  <div class="funkwhale grid">
    <Sidebar :openShortcutsModal = "() => isShortcutsModalOpen=true" />
    <main v-bind="color('default solid')">
      <RouterView />
    </main>
    <ShortcutsModal v-model="isShortcutsModalOpen" />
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
