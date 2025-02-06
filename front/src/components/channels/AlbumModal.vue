<script setup lang="ts">
import type { Channel } from '~/types'
import Modal from '~/components/ui/Modal.vue'
import ChannelAlbumForm from '~/components/channels/AlbumForm.vue'

import { watch, ref } from 'vue'
import { useI18n } from 'vue-i18n'

import Button from '~/components/ui/Button.vue'
import Spacer from '~/components/ui/Spacer.vue'

interface Events {
  (e: 'created'): void
}

interface Props {
  channel: Channel
}

const { t } = useI18n()

const emit = defineEmits<Events>()
defineProps<Props>()

const isLoading = ref(false)
const submittable = ref(false)
const show = ref(false)

watch(show, () => {
  isLoading.value = false
  submittable.value = false
})

const albumForm = ref()
defineExpose({
  show
})
</script>

<template>
  <Modal :title="t(channel.artist.content_category === 'podcast' ? 'components.channels.AlbumModal.header.newSeries' : 'components.channels.AlbumModal.header.newAlbum')"
    v-model="show"
    class="small"
    :cancel="t('components.channels.AlbumModal.button.cancel')"
  >
    <div class="scrolling content">
      <channel-album-form
        ref="albumForm"
        :channel="channel"
        @loading="isLoading = $event"
        @submittable="submittable = $event"
        @created="emit('created')"
      />
    </div>
    <template #actions>
      <Spacer h grow />
      <Button
        :is-loading="isLoading"
        :disabled="!submittable"
        @click.stop.prevent="albumForm.submit()"
      >
        {{ t('components.channels.AlbumModal.button.create') }}
      </Button>
    </template>
  </Modal>
</template>
