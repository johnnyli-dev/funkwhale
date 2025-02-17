<script setup lang="ts">
import type { Channel } from '~/types'

import { useI18n } from 'vue-i18n'
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'

import axios from 'axios'

import ChannelsWidget from '~/components/audio/ChannelsWidget.vue'
import RemoteSearchForm from '~/components/RemoteSearchForm.vue'
import ChannelForm from '~/components/audio/ChannelForm.vue'
import Layout from '~/components/ui/Layout.vue'
import Header from '~/components/ui/Header.vue'
import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Spacer from '~/components/ui/Spacer.vue'

import useErrorHandler from '~/composables/useErrorHandler'

interface Props {
  defaultQuery?: string
}

const props = withDefaults(defineProps<Props>(), {
  defaultQuery: ''
})

const query = ref(props.defaultQuery)
const widgetKey = ref(new Date().toLocaleString())

const { t } = useI18n()
const labels = computed(() => ({
  searchPlaceholder: t('views.channels.SubscriptionsList.placeholder.search')
}))

const router = useRouter()

const step = ref(1)
const submittable = ref(false)
const category = ref('podcast')
const modalContent = ref()
const createForm = ref()
const previousPage = ref()
const nextPage = ref()
const channels = ref([] as Channel[])
const count = ref(0)
const isLoading = ref(false)
const fetchData = async () => {
  isLoading.value = true

  try {
    const response = await axios.get('channels/', { params: { q: query.value } })
    previousPage.value = response.data.previous
    nextPage.value = response.data.next
    channels.value.push(...response.data.results)
    count.value = response.data.count
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}
fetchData()

const reloadWidget = () => (widgetKey.value = new Date().toLocaleString())
const showSubscribeModal = ref(false)
const showCreateModal = ref(false)
</script>

<template>
  <Layout stack main
  >
    <Header
      :h1="t('views.channels.SubscriptionsList.title')"
      :action="{
        text: t('views.channels.SubscriptionsList.link.addNew'),
        onClick: ()=> showSubscribeModal = true
      }"
      icon="bi-plus"
      primary
    />
    <Modal
      v-model="showSubscribeModal"
      :title="t('views.channels.SubscriptionsList.modal.subscription.header')"
      class="tiny"
    >
      <div
        ref="modalContent"
        class="scrolling content"
      >
        <remote-search-form
          initial-type="both"
          :show-submit="false"
          :standalone="false"
          :redirect="true"
          @subscribed="showSubscribeModal = false; reloadWidget()"
        />
      </div>
      <template #actions>
        <Button
          secondary
          @click="showSubscribeModal = false"
        >
          {{ t('views.channels.SubscriptionsList.button.cancel') }}
        </Button>
        <Button
          form="remote-search"
          type="submit"
          icon="bi-bookmark-check-fill"
          primary
        >
          {{ t('views.channels.SubscriptionsList.button.subscribe') }}
        </Button>
      </template>
    </Modal>

    <inline-search-bar
      v-model="query"
      :placeholder="labels.searchPlaceholder"
      @search="reloadWidget"
    />
    <channels-widget
      :key="widgetKey"
      :limit="50"
      :show-modification-date="true"
      :filters="{q: query, subscribed: 'true'}"
    />
<!-- TODO: Translations -->
    <Header
      :h1="t('views.auth.ProfileOverview.header.channels')"
      :action="{
        text: t('views.channels.SubscriptionsList.link.addNew'),
        onClick: ()=> showCreateModal = true
      }"
      icon="bi-plus"
      primary
    />
    <inline-search-bar
      v-model="query"
      :placeholder="labels.searchPlaceholder"
      @search="reloadWidget"
    />
    <channels-widget
      :show-modification-date="true"
      :limit="12"
      :filters="{ordering: '-creation_date'}"
    >
    </channels-widget>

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
      <channel-form
        ref="createForm"
        :object="null"
        :step="step"
        @loading="isLoading = $event"
        @submittable="submittable = $event"
        @category="category = $event"
        @errored="modalContent.scrollTop = 0"
        @created="router.push({name: 'channels.detail', params: {id: $event.actor.preferred_username}})"
      />
      <template #actions>
        <Button secondary
          autofocus
          @click="showCreateModal = false"
        >
          {{ t('views.auth.ProfileOverview.button.cancel') }}
        </Button>
        <Spacer grow />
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
          :disabled="!submittable && !isLoading"
          :isLoading="isLoading"
          @click.prevent.stop="createForm.submit"
        >
          {{ t('views.auth.ProfileOverview.button.createChannel') }}
        </Button>
      </template>
    </Modal>
  </Layout>
</template>
