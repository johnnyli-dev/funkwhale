<script setup lang="ts">
import { type components, type paths } from '~/generated/types.ts'
import axios from 'axios'
import { ref, watch, computed } from 'vue'
import { refDebounced } from '@vueuse/core'
import { trim } from 'lodash-es'

import useErrorHandler from '~/composables/useErrorHandler'
import { useI18n } from 'vue-i18n'
import { useModal } from '~/ui/composables/useModal.ts'

import ArtistCard from '~/components/artist/Card.vue'
import PlaylistCard from '~/components/playlists/Card.vue'
import TrackTable from '~/components/audio/track/Table.vue'
import AlbumCard from '~/components/album/Card.vue'
import RadioCard from '~/components/radios/Card.vue'
import TagsList from '~/components/tags/List.vue'

import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Input from '~/components/ui/Input.vue'
import Section from '~/components/ui/Section.vue'
import Link from '~/components/ui/Link.vue'
import Loader from '~/components/ui/Loader.vue'
import Alert from '~/components/ui/Alert.vue'
import EmptyState from '~/components/common/EmptyState.vue'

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
const isFetch = computed(() => ((trimmedQuery.value.startsWith('http://') || trimmedQuery.value.startsWith('https://')) || trimmedQuery.value.includes('@')) && !isRss.value)
const isRss = computed(() => trimmedQuery.value.includes('.rss') || trimmedQuery.value.includes('.xml'))

const isLoading = ref(false)

// Filter

type Category = 'artists' | 'albums' | 'tracks' | 'playlists' | 'tags' | 'radios' | 'podcasts' | 'series' | 'rss' | 'federation'

type Results = {
  artists: components['schemas']['SearchResult']['artists'],
  albums: components['schemas']['SearchResult']['albums'],
  tracks: components['schemas']['SearchResult']['tracks'],
  tags: components['schemas']['SearchResult']['tags'],
  playlists: components['schemas']['Playlist'][],
  radios: components['schemas']['Radio'][],
  podcasts: components['schemas']['Artist'][],
  series: components['schemas']['Album'][],
  rss: components['schemas']['Channel'][],
  federation: components['schemas']['Fetch'][]
}

const results = ref<Partial<Results>>()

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
    type: 'tags',
    label: t('views.Search.label.tags'),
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
    post: true,
    params: {
      url: trimmedQuery.value
    }
  },
  {
    type: 'federation',
    label: t('views.Search.label.fetches'),
    endpoint: '/federation/fetches/',
    post: true,
    params: {
      object: trimmedQuery.value
    }
  }
] as const satisfies {
  type: Category
  label: string
  post?: true
  params?: {
    [key: string]: string
  }
  endpoint: `/${string}`
}[])

// Limit the available categories based on the search query
// Show fetch if the query is a URL; show RSS if the query is an email address; show all other cateories otherwise
const availableCategories = computed(() =>
  categories.value.filter(({ type }) =>
    isFetch.value
      ? type==='federation'
      : isRss.value
        ? type==='rss'
        : !['federation', 'rss'].includes(type)
))

// If there is only one available category, open it immediately
watch(availableCategories, () => {
  if (availableCategories.value.length === 1 && openSectionHistory.value.at(0) !== availableCategories.value[0].type) {
    openSectionHistory.value.unshift(availableCategories.value[0].type)
  }
})

/**
 * Get the results for a given category
 * @param category The category to get the results for
 * @returns The results for the given category
 */
const resultsPerCategory = (category: Category) =>
  results.value?.[category] || []

const isCategoryQueried = (category: Category) =>
  results.value?.[category] ? true : false

// Display
// At most one section is open ('current') at a given moment. It determines which category is 'current'.

const currentCategory = computed(() => categories.value.find(({ type }) => type === openSectionHistory.value.at(0)))

// Parse the category to match a field in the SearchResults type
type SearchResultCategories = keyof components['schemas']['SearchResult']
const searchResultCategories: SearchResultCategories[] = ['artists', 'albums', 'tracks', 'tags'] satisfies Category[]
const parseCategoryExpected = (category: Category | undefined): SearchResultCategories | undefined =>
  searchResultCategories.find(expected => category === expected)

watch(results, () => {
  // Currently open section has some items?
  if ((currentCategory.value && results.value?.[currentCategory.value.type]?.length) || 0 > 0)
    return

  // Any other section has some items?
  const firstCategoryWithResults = categories.value.find(category =>
    (results.value?.[category.type]?.length || 0) > 0
  )

  // Then open it!
  if (firstCategoryWithResults)
      openSectionHistory.value.unshift(firstCategoryWithResults.type)
})

// Showing one section at a time (Accordion behaviour; clicking an open section navigates to the previous section)

const openSectionHistory = ref<Category[]>([])

const toggleSection = (id: Category): void => {
  if (id === openSectionHistory.value.at(0)) {
    openSectionHistory.value.shift()
  } else {
    openSectionHistory.value.unshift(id)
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

  // Query either the user-secelcted category or the first one that is compatible with the query
  const category = currentCategory.value || availableCategories.value[0]

  isLoading.value = true

  try {
    const searchResultCategory = parseCategoryExpected(category.type)

    if (searchResultCategory) {

      const response = await axios.get<components['schemas']['SearchResult']>(
        category.endpoint,
        { params }
      )
      results.value = {
        ...results.value,
        ...response.data
      }
    } else {
      console.log("endpoint", category.endpoint)
      console.log("params", params)
      const response = await axios['post' in category ? 'post' : 'get']<Results[typeof category.type][0]>(
          category.endpoint,
          isRss.value ? ({ url: trimmedQuery.value }) : ({ params })
      )
      results.value = {
        ...results.value,
        [category.type]: response.data
      }
    }

  } catch (error) {
    useErrorHandler(error as Error)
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

    <Loader
      v-if="isLoading"
    />

    <template
      v-for="category in availableCategories"
      :key="category.type"
    >
      <!-- Each section collapses if it is not current -->
      <Section
        align-left
        :action="{
          text: `${
            !isCategoryQueried(category.type)
              ? '...'
              : resultsPerCategory(category.type).length > 0
                ? `${resultsPerCategory(category.type).length} `
                : ''
          }${category.label}`,
          onClick: () => {
            toggleSection(category.type)
          }
        }"
        no-items
        :collapsed="currentCategory?.type !== category.type"
      >
        <EmptyState
          v-if="resultsPerCategory(category.type).length === 0"
          style="grid-column: 1 / -1"
          :refresh="true"
          @refresh="search"
        />

        <!-- Categories that have one list-style item -->

        <TrackTable
          v-if="category.type === 'tracks'"
          style="grid-column: 1 / -1"
          :tracks="resultsPerCategory('tracks') as components['schemas']['SearchResult']['tracks']"
        />
        <TagsList
          v-else-if="category.type === 'tags'"
          style="grid-column: 1 / -1"
          :truncate-size="200"
          :limit="paginateBy"
          :tags="(resultsPerCategory('tags') as components['schemas']['SearchResult']['tags']).map(t => t.name)"
        />

        <!-- Categories that show individual cards -->
        <!-- If the category is expected to yield results, display the results in Cards or Activities -->
        <template
          v-for="(result, index) in (resultsPerCategory(category.type))"
          :key="category.type + index"
        >
          <ArtistCard
            v-if="category.type === 'artists' || category.type === 'podcasts'"
            :artist="result"
          />

          <AlbumCard
            v-else-if="category.type === 'albums' || category.type === 'series'"
            :album="result as components['schemas']['SearchResult']['albums'][0]"
          />

          <PlaylistCard
            v-else-if="category.type === 'playlists'"
            :playlist="result as components['schemas']['Playlist']"
          />

          <RadioCard
            v-else-if="category.type === 'radios'"
            type="custom"
            :custom-radio="result as components['schemas']['Radio']"
          />
        </template>

        <!-- TODO: Implement results from non-`/v2/search` requests (federated/uri results etc.) here -->
        <!-- If response has "url": "webfinger://node1@node1.funkwhale.test" -> Link to go directly to the federation page -->

        <span v-if="category.type === 'rss'">
          <Alert>If the following link does not work, wait a few seconds and try again</Alert>
          <Link
            :to="channel.artist.fid"
            autofocus
          >
            {{ channel.artist.name }}
          </Link>
        </span>

        <span v-else-if="category.type === 'federation'">
          {{ resultsPerCategory(category.type) }}
        </span>
      </Section>
    </template>
  </Modal>
</template>
