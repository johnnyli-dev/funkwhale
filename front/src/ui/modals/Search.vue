<script setup lang="ts">
import { type components } from '~/generated/types.ts'
import axios from 'axios'
import { ref, watch, computed } from 'vue'
import { refDebounced } from '@vueuse/core'

import useErrorHandler from '~/composables/useErrorHandler'
import { useI18n } from 'vue-i18n'
import { useModal } from '~/ui/composables/useModal.ts'

import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Input from '~/components/ui/Input.vue'
import Section from '~/components/ui/Section.vue'
import ArtistCard from '~/components/artist/Card.vue'

const { t } = useI18n()

const { isOpen, value: query } = useModal('search', { on: () => '', isOn: (value) => value !== undefined && value !== '' })

const startRadio = () => {
  // TODO: Start the radio
}

// Search

const queryDebounced = refDebounced(query, 500)

const isLoading = ref(false)
const results = ref<null | components['schemas']['SearchResult']>(null)

const search = async () => {

  // If query has the shape of a federated object, search the federation


  // Else, use the user database endpoint to search


  if (queryDebounced.value.length < 1) {
    isOpen.value = false
    return
  }

  isLoading.value = true

  const params = {
    query: queryDebounced.value
  }

  try {
    const response = await axios.get<components['schemas']['SearchResult']>('search/', { params })
    results.value = response.data
  } catch (error) {
    useErrorHandler(error as Error)
    results.value = null
  }

  isLoading.value = false
}

watch(queryDebounced, search, { immediate: true })

// Filter

type QueryType = 'artists' | 'albums' | 'tracks' | 'playlists' | 'tags' | 'radios' | 'podcasts' | 'series' | 'rss'

type SearchType = {
  id: QueryType
  label: string
  includeChannels?: boolean
  contentCategory?: string
  endpoint?: string
}

const types = computed(() => [
  {
    id: 'artists',
    label: t('views.Search.label.artists'),
    includeChannels: true,
    contentCategory: 'music'
  },
  {
    id: 'albums',
    label: t('views.Search.label.albums'),
    includeChannels: true,
    contentCategory: 'music'
  },
  {
    id: 'tracks',
    label: t('views.Search.label.tracks')
  },
  {
    id: 'playlists',
    label: t('views.Search.label.playlists')
  },
  {
    id: 'radios',
    label: t('views.Search.label.radios'),
    endpoint: 'radios/radios'
  },
  {
    id: 'tags',
    label: t('views.Search.label.tags')
  },
  {
    id: 'podcasts',
    label: t('views.Search.label.podcasts'),
    endpoint: '/artists',
    contentCategory: 'podcast',
    includeChannels: true
  },
  {
    id: 'series',
    label: t('views.Search.label.series'),
    endpoint: '/albums',
    includeChannels: true,
    contentCategory: 'podcast'
  }
] as const satisfies SearchType[])

// Display

const implementedType = (id: QueryType | undefined) =>
  id && id !== 'playlists' && id !== 'radios' && id !== 'podcasts' && id !== 'series' && id !== 'rss'
    ? id
    : undefined

watch(results, () => {
  if (!results.value || results.value === null) return;

  // If currently open section has no items, or no section is open, then switch to the first section with any items

  const noOpenSection = openSection.value.length === 0

  const currentImplementedSection = implementedType(openSection.value.at(0))

  const currentImplementedSectionIsEmpty = () => currentImplementedSection && results.value?.[currentImplementedSection].length === 0

  if (noOpenSection || currentImplementedSectionIsEmpty()) {
    const firstTypeWithResults = types.value.find(({ id }) => {
      const idIsImplemented = implementedType(id)
      return idIsImplemented && results.value?.[idIsImplemented].length && results.value?.[idIsImplemented].length > 0
    })
    if (firstTypeWithResults)
      openSection.value.unshift(firstTypeWithResults.id)
  }
})

// Show one section at a time (Accordion behaviour; clicking an open section navigates to the previous section)

const openSection = ref<QueryType[]>([])

const toggle = (id: QueryType): void => {
  if (id === openSection.value.at(0)) {
    openSection.value.shift()
  } else {
    openSection.value.unshift(id)
  }
}

</script>

<template>
  <Modal
    v-model="isOpen"
    over-popover
    title=""
  >
    <template #topleft>
      <Input
        v-model="query"
        ghost
        autofocus
        icon="bi-search"
      />
      <Button
        v-bind="{[results? 'primary' : 'disabled']: true}"
        min-width
        @click="startRadio"
      >
        {{ t('components.audio.podcast.Modal.button.startRadio') }}
      </Button>
    </template>
    <Spacer />
    <template
      v-for="type in types"
      :key="type.id"
    >
      <Section
        :action="{ text: type.label, onClick: () => { toggle(type.id) } }"
        tiny-items
        align-left
      >
        <template
          v-for="(result, index) in (results && type.id !== 'playlists' && type.id !== 'radios' && type.id !== 'podcasts' && type.id !== 'series' ? results[type.id] : [])"
          :key="type.id+index"
        >
          {{ result }}

          <ArtistCard
            v-if="type.id === 'artists'"
            :artist="result"
          />

          <!-- TODO: Implement all the other cards here -->
        </template>
      </Section>
      <Spacer />
    </template>
  </Modal>
</template>
