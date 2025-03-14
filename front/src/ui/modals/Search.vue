<script setup lang="ts">
import { type components } from '~/generated/types.ts'
import axios from 'axios'
import { ref, watch, computed } from 'vue'
import { refDebounced } from '@vueuse/core'
import { trim } from 'lodash-es'

import useErrorHandler from '~/composables/useErrorHandler'
import { useI18n } from 'vue-i18n'
import { useModal } from '~/ui/composables/useModal.ts'

import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Input from '~/components/ui/Input.vue'
import Section from '~/components/ui/Section.vue'
import ArtistCard from '~/components/artist/Card.vue'

const { t } = useI18n()

const { isOpen, value: query } = useModal('search', { on: () => '', isOn: (value) => value !== undefined && value !== '' })

const startRadio = () => {
  // TODO: Start the radio
}

// Pagination

// Note: In funkwhale v1, the page is stored as a parameter in the Url. This may make sense if we get 100+ search results.
// I wonder if anyone would comb through 100 results though instead of fine-tuning the filter to condense the list, but there may be a case where it's useful.
// -> TODO: Implement pagination in the search results

const page = ref<number>(1)
const paginateBy = ref<number>(100)

// Search

const queryDebounced = refDebounced(query, 500)
const trimmedQuery = computed(() => trim(trim(queryDebounced.value), '@'))
const isUri = computed(() => trimmedQuery.value.startsWith('http://') || trimmedQuery.value.startsWith('https://') || trimmedQuery.value.includes('@'))

const isLoading = ref(false)
const results = ref<null | components['schemas']['SearchResult']>(null)

// Filter

type Category = 'artists' | 'albums' | 'tracks' | 'playlists' | 'tags' | 'radios' | 'podcasts' | 'series' | 'rss' | 'federation'

const categories = computed(() => [
  {
    type: 'artists',
    label: t('views.Search.label.artists'),
    endpoint: '/search',
    params: {
      contentCategory: 'music',
      includeChannels: 'true'
    }
  },
  {
    type: 'albums',
    label: t('views.Search.label.albums'),
    endpoint: '/search',
    params: {
      includeChannels: 'true',
      contentCategory: 'music'
    }
  },
  {
    type: 'tracks',
    label: t('views.Search.label.tracks'),
    endpoint: '/search'
  },
  {
    type: 'playlists',
    label: t('views.Search.label.playlists'),
    endpoint: '/TODO'
  },
  {
    type: 'radios',
    label: t('views.Search.label.radios'),
    endpoint: '/radios/radios'
  },
  {
    type: 'tags',
    label: t('views.Search.label.tags'),
    endpoint: '/search'
  },
  {
    type: 'podcasts',
    label: t('views.Search.label.podcasts'),
    endpoint: '/artists',
    params: {
      contentCategory: 'podcast',
      includeChannels: 'true'
    }
  },
  {
    type: 'series',
    label: t('views.Search.label.series'),
    endpoint: '/albums',
    params: {
      contentCategory: 'podcast',
      includeChannels: 'true'
    }
  },
  {
    type: 'rss',
    label: t('views.Search.label.rss'),
    endpoint: '/channels/rss-subscribe/',
    params: {
      object: trimmedQuery.value
    }
  },
  {
    type: 'federation',
    label: t('views.Search.label.fetches'),
    endpoint: '/federation/fetches/',
    params: {
      object: trimmedQuery.value
    }
  }
] as const satisfies {
  type: Category
  label: string
  params?: {
    [key: string]: string
  }
  endpoint: `/${string}`
}[])

// Limit the available categories based on the search query
const federatedCategories: Category[] = ['federation', 'rss']

const availableCategories = computed(() =>
  categories.value.filter(({ type }) =>
    isUri.value
      ? federatedCategories.includes(type)
      : !federatedCategories.includes(type)
))

const currentCategory = computed(() => categories.value.find(({ type }) => type === openSection.value.at(0)))

// Display

// Parse the category to match a field in the SearchResults type
type ExpectedCategory = keyof components['schemas']['SearchResult']
const expectedCategories: ExpectedCategory[] = ['artists', 'albums', 'tracks', 'tags'] satisfies Category[]
const parseCategoryExpected = (category: Category | undefined): ExpectedCategory | undefined =>
  expectedCategories.find(expected => category === expected)

// If currently open section has no items, or no section is open, then switch to the first section with any results:
watch(results, () => {
  if (!results.value || results.value === null) return;

  const noOpenSection = openSection.value.length === 0

  const currentSectionExpected = parseCategoryExpected(openSection.value.at(0))

  const currentImplementedSectionIsEmpty = () => currentSectionExpected && results.value?.[currentSectionExpected].length === 0

  if (noOpenSection || currentImplementedSectionIsEmpty()) {
    const firstCategoryWithResults = categories.value.find(({ type }) => {
      const categoryExpectedInResults = parseCategoryExpected(type)
      return categoryExpectedInResults && results.value?.[categoryExpectedInResults].length && results.value?.[categoryExpectedInResults].length > 0
    })
    if (firstCategoryWithResults)
      openSection.value.unshift(firstCategoryWithResults.type)
  }
})

// Show one section at a time (Accordion behaviour; clicking an open section navigates to the previous section)

const openSection = ref<Category[]>([])

const toggle = (id: Category): void => {
  if (id === openSection.value.at(0)) {
    openSection.value.shift()
  } else {
    openSection.value.unshift(id)
  }
}

const search = async () => {

// Close if query is empty
if (trimmedQuery.value.length < 1) {
  isOpen.value = false
  return
}

// If query has the shape of an Uri, search the federation
// Else, use the user database endpoint to search

const params = new URLSearchParams({
  q: queryDebounced.value,
  page: page.value.toString(),
  page_size: paginateBy.value.toString(),
  ...(currentCategory.value && 'params' in currentCategory.value && currentCategory.value.params
    ? currentCategory.value.params
    : {}
  )
})

isLoading.value = true

try {
  const response = await axios.get<components['schemas']['SearchResult']>(
    currentCategory.value?.endpoint || availableCategories.value[0].endpoint,
    { params }
  )
  results.value = response.data
} catch (error) {
  useErrorHandler(error as Error)
  results.value = null
}

isLoading.value = false
}

watch(queryDebounced, search, { immediate: true })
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
      v-for="category in availableCategories"
      :key="category.type"
    >
      <Section
        :action="{ text: category.label, onClick: () => { toggle(category.type) } }"
        tiny-items
        align-left
      >
        <!-- If the category is expected to yield results, display the results in Cards or Activities -->
        <template
          v-for="(result, index) in (results && parseCategoryExpected(category.type) ? results[category.type as ExpectedCategory] : [])"
          :key="category.type+index"
        >
          {{ result }}

          <ArtistCard
            v-if="category.type === 'artists'"
            :artist="result"
          />

          <!-- TODO: Implement all the other cards here -->
        </template>

        <!-- TODO: Implement unexpected results here (federated/uri results etc.) -->

        <!-- If response has "url": "webfinger://node1@node1.funkwhale.test" -> Link to go directly to the federation page -->
      </Section>
      <Spacer />
    </template>
  </Modal>
</template>
