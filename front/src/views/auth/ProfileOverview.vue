<script setup lang="ts">
import type { Actor } from '~/types'

import LibraryWidget from '~/components/federation/LibraryWidget.vue'
import ChannelsWidget from '~/components/audio/ChannelsWidget.vue'
import ChannelForm from '~/components/audio/ChannelForm.vue'
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'
import { useRouter } from 'vue-router'

import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'

interface Events {
  (e: 'updated', value: Actor): void
}

interface Props {
  object: Actor | null
}

const store = useStore()
const { t } = useI18n()
const router = useRouter()

const emit = defineEmits<Events>()
defineProps<Props>()

const step = ref(1)
const showCreateModal = ref(false)
const loading = ref(false)
const submittable = ref(false)
const category = ref('podcast')

const modalContent = ref()
const createForm = ref()
</script>

<template>
  <section>
    <div v-if="store.getters['ui/layoutVersion'] === 'small'">
      <rendered-description
        :content="object?.summary"
        :field-name="'summary'"
        :update-url="`users/${store.state.auth.username}/`"
        :can-update="store.state.auth.authenticated && object?.full_username === store.state.auth.fullUsername"
        @updated="emit('updated', $event)"
      />
      <div class="ui hidden divider" />
    </div>
    <div>
      <h2 class="ui with-actions header">
        {{ t('views.auth.ProfileOverview.header.channels') }}
        <div
          v-if="store.state.auth.authenticated && object?.full_username === store.state.auth.fullUsername"
          class="actions"
        >
          <a
            href=""
            @click.stop.prevent="showCreateModal = true"
          >
            <i class="bi bi-plus" />
            {{ t('views.auth.ProfileOverview.link.addNew') }}
          </a>
        </div>
      </h2>
      <channels-widget :filters="{scope: `actor:${object?.full_username}`}" />
      <h2 class="ui with-actions header">
        {{ t('views.auth.ProfileOverview.header.libraries') }}
        <div
          v-if="store.state.auth.authenticated && object?.full_username === store.state.auth.fullUsername"
          class="actions"
        >
          <router-link :to="{name: 'content.libraries.index'}">
            <i class="bi bi-plus" />
            {{ t('views.auth.ProfileOverview.link.addNew') }}
          </router-link>
        </div>
      </h2>
      <library-widget :url="`federation/actors/${object?.full_username}/libraries/`">
        <template #title>
          {{ t('views.auth.ProfileOverview.header.sharedLibraries') }}
        </template>
      </library-widget>
    </div>

    <Modal v-model="showCreateModal"
      :title="t(`views.auth.ProfileOverview.modal.createChannel.${
        step === 1 ?
          'header' :
        category === 'podcast' ?
          'podcast.header'
        :
          'artist.header'
      }`)"
    >
      <div
        ref="modalContent"
        class="scrolling content"
      >
        <channel-form
          ref="createForm"
          :object="null"
          :step="step"
          @loading="loading = $event"
          @submittable="submittable = $event"
          @category="category = $event"
          @errored="modalContent.scrollTop = 0"
          @created="router.push({name: 'channels.detail', params: {id: $event.actor.preferred_username}})"
        />
        <div class="ui hidden divider" />
      </div>
      <template #actions>
        <Button destructive
          v-if="step === 1"
          autofocus
        >
          {{ t('views.auth.ProfileOverview.button.cancel') }}
        </Button>
        <Button secondary
          v-if="step > 1"
          @click.stop.prevent="step -= 1"
        >
          {{ t('views.auth.ProfileOverview.button.previous') }}
        </Button>
        <Button primary
          v-if="step === 1"
          @click.stop.prevent="step += 1"
        >
          {{ t('views.auth.ProfileOverview.button.next') }}
        </Button>
        <Button primary
          v-if="step === 2"
          type="submit"
          :disabled="!submittable && !loading"
          :isLoading="loading"
          @click.prevent.stop="createForm.submit"
        >
          {{ t('views.auth.ProfileOverview.button.createChannel') }}
        </Button>
      </template>
    </Modal>
  </section>
</template>
