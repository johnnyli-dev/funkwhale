<script setup lang="ts">
import type { Library } from '~/types'

import { ref, reactive, onMounted, watch } from 'vue'
import { useStore } from '~/store'
import { useI18n } from 'vue-i18n'

import axios from 'axios'

import LibraryCard from '~/views/content/remote/Card.vue'
import Button from '~/components/ui/Button.vue'
import Layout from '~/components/ui/Layout.vue'
import Loader from '~/components/ui/Loader.vue'
import Spacer from '~/components/ui/Spacer.vue'

import useErrorHandler from '~/composables/useErrorHandler'

interface Events {
  (e: 'loaded', libraries: Library[]): void
}

interface Props {
  url: string
}

const { t } = useI18n()
const store = useStore()

const emit = defineEmits<Events>()
const props = defineProps<Props>()

const nextPage = ref()
const libraries = reactive([] as Library[])
const isLoading = ref(false)
const fetchData = async (url = props.url) => {
  isLoading.value = true

  try {
    const response = await axios.get(url, {
      params: {
        page_size: 3
      }
    })

    nextPage.value = response.data.next
    libraries.push(...response.data.results)
    emit('loaded', libraries)
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}

onMounted(() => {
  fetchData()
})

watch(() => props.url, () => {
  fetchData()
})
</script>

<template>
  <div class="wrapper">
    <h3
      v-if="!!$slots.title"
      class="ui header"
    >
      <slot name="title" />
    </h3>
    <p
      v-if="!isLoading && libraries.length > 0"
      class="ui subtitle"
    >
      <slot />
    </p>
    <p
      v-if="!isLoading && libraries.length === 0"
      class="ui subtitle"
    >
      {{ t('components.federation.LibraryWidget.empty.noMatch') }}
    </p>
    <div class="ui hidden divider" />
    <Layout flex>
      <Loader v-if="isLoading" />
      <library-card
        v-for="library in libraries"
        :key="library.uuid"
        :display-scan="false"
        :display-follow="store.state.auth.authenticated && library.actor.full_username != store.state.auth.fullUsername"
        :initial-library="library"
        :display-copy-fid="true"
      />
    </Layout>
    <template v-if="nextPage">
      <Spacer />
      <Button
        v-if="nextPage"
        primary
        @click="fetchData(nextPage)"
      >
        {{ t('components.federation.LibraryWidget.button.showMore') }}
      </Button>
    </template>
  </div>
</template>
