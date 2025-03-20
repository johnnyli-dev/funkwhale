<script setup lang="ts">
import type { paths, components } from '~/generated/types.ts'
import type { RadioConfig } from '~/store/radios'
import axios from 'axios'
import { ref, watch, computed } from 'vue'
import { refDebounced } from '@vueuse/core'
import { trim, uniqBy } from 'lodash-es'

import useErrorHandler from '~/composables/useErrorHandler'
import { useI18n } from 'vue-i18n'
import { useModal } from '~/ui/composables/useModal.ts'

import ArtistCard from '~/components/artist/Card.vue'
import PlaylistCard from '~/components/playlists/Card.vue'
import TrackTable from '~/components/audio/track/Table.vue'
import AlbumCard from '~/components/album/Card.vue'
import RadioCard from '~/components/radios/Card.vue'
import RadioButton from '~/components/radios/Button.vue'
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

const { isOpen, value: query } = useModal(
  'search', {
    on: () => '',
    isOn: (value) => value !== undefined && value !== ''
})

const startRadio = () => {
  // TODO: Start the radio
}

// TODO:
// - Limit search results to 4
// - Add Link to specific search pages in each section where it applies
// - Read out the count from `result` (instead of the max. 4 visible results)

/*

- Categories (an Array of all categories) <- static configuration
  |
  | filter according to search query
  v
- Available Categories (also an Array of category configs)
  |
  | make sure that `open sections` is a
  | subset of available category types
  |
* Open Sections (a Set of category types)    <- user can expand/collapse sections
  |                                          <- new results can also open a category:
  |                                             if all were closed or none had results
  v
- Open Categories (this value is just computed, based on open sections)

*/

const page = ref<number>(1)
const paginateBy = ref<number>(4)

// Search

const queryDebounced = refDebounced(query, 500)
const trimmedQuery = computed(() => trim(trim(queryDebounced.value), '@'))
const isFetch = computed(() => ((trimmedQuery.value.startsWith('http://') || trimmedQuery.value.startsWith('https://')) || trimmedQuery.value.includes('@')) && !isRss.value)
const isRss = computed(() => trimmedQuery.value.includes('.rss') || trimmedQuery.value.includes('.xml'))

const isLoading = ref(false)

// Filter

type Category = 'artists' | 'albums' | 'tracks' | 'playlists' | 'tags' | 'radios' | 'podcasts' | 'series' | 'rss' | 'federation'

type Results = {
  artists: paths['/api/v2/search']['get']['responses']['200']['content']['application/json']['artists'],
  albums: paths['/api/v2/search']['get']['responses']['200']['content']['application/json']['albums'],
  tracks: paths['/api/v2/search']['get']['responses']['200']['content']['application/json']['tracks'],
  tags: paths['/api/v2/search']['get']['responses']['200']['content']['application/json']['tags'],
  playlists: Response['playlists']['results'],
  radios: Response['radios']['results'],
  podcasts: Response['podcasts']['results'],
  series: Response['series']['results'],
  rss: paths['/api/v2/channels/rss-subscribe/']['post']['responses']['200']['content']['application/json'],
  federation: paths['/api/v2/federation/fetches/']['post']['responses']['201']['content']['application/json']
}

type Response = {
  playlists: paths['/api/v2/playlists/']['get']['responses']['200']['content']['application/json'],
  radios: paths['/api/v2/radios/radios/']['get']['responses']['200']['content']['application/json'],
  podcasts: paths['/api/v2/artists/']['get']['responses']['200']['content']['application/json'],
  series: paths['/api/v2/albums/']['get']['responses']['200']['content']['application/json'],
}

const results = ref<Partial<Results>>()

const categories = computed(() => [
  {
    type: 'artists',
    label: t('views.Search.label.artists'),
    more: '/library/artists',
    endpoint: '/search',
    params: {
      contentCategory: 'music',
      includeChannels: 'true'
    }
  },
  {
    type: 'albums',
    label: t('views.Search.label.albums'),
    more: '/library/albums',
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
    more: '/library/playlists/',
    endpoint: '/TODO'
  },
  {
    type: 'radios',
    label: t('views.Search.label.radios'),
    more: '/library/radios',
    endpoint: '/radios/radios/'
  },
  {
    type: 'podcasts',
    label: t('views.Search.label.podcasts'),
    more: '/library/podcasts',
    endpoint: '/artists/',
    params: {
      contentCategory: 'podcast',
      includeChannels: 'true'
    }
  },
  {
    type: 'series',
    label: t('views.Search.label.series'),
    endpoint: '/albums/',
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
  more?: string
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
        : type!=='federation' && type!=='rss'
))

// Whenever available categories change, if there is exactly one, open it
watch(availableCategories, () => {
  if (availableCategories.value.length === 1)
    openSections.value = new Set(availableCategories.value.map(category => category.type))
})

/**
 * Get the results for a given category
 * @param category The category to get the results for
 * @returns The results for the given category
 */
const resultsPerCategory = <C extends Category>(category: { type: C }) =>
  results.value?.[category.type] || []

const isCategoryQueried = <C extends Category>(category: { type: C }) =>
  results.value?.[category.type] ? true : false

// Display

const openCategories = computed(() =>
  categories.value.filter(({ type }) => openSections.value.has(type))
)

// Sections can be manually or automatically toggled

const openSections = ref<Set<Category>>(new Set())

/**
 * If no results are in currently expanded categories but some collapsed have results, show those
*/
watch(results, () => {
  if (openCategories.value.some(category => resultsPerCategory(category).length > 0)) return

  const categoriesWithResults
    = availableCategories.value.filter(category => resultsPerCategory(category).length > 0)

  if (categoriesWithResults.length === 0) return

  openSections.value = new Set(categoriesWithResults.map(({ type }) => type))
})

// Search

const search = async () => {

  // Close if query is empty
  if (trimmedQuery.value.length < 1) {
    isOpen.value = false
    return
  }

  const params = new URLSearchParams({
    q: queryDebounced.value,
    page: page.value.toString(),
    page_size: paginateBy.value.toString(),
    ...(openCategories.value && 'params' in openCategories.value && openCategories.value.params
      ? openCategories.value.params
      : {}
    )
  })

  // Only query category that are open / available. Omit duplicate queries (`uniqBy`).
  const categories
    = uniqBy(
      openCategories.value.length > 0
        ? openCategories.value
        : availableCategories.value,
      (category => category.endpoint + ('params' in category && JSON.stringify(category.params)))
    )

  isLoading.value = true

  for (const category of categories) {
    try {
      if (category.endpoint === '/search') {
        console.log("SEARCHING BEGIN")
        const response = await axios.get<components['schemas']['SearchResult']>(
          category.endpoint,
          { params }
        )
        console.log("STORING BEGIN")
        console.log("Response:", response.data)
        console.log("STORING BEGIN")
        console.log(results.value)
        results.value = {
          ...results.value,
          ...response.data
        }
        console.log("STORING END")
        console.log(results.value)
      } else {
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

  }
  isLoading.value = false
}

// Configure the radio

const radioConfig = computed<RadioConfig | null>(() =>
  resultsPerCategory({ type: 'tags' }).length > 0
    ? ({
        type: 'tag',
        names: resultsPerCategory({ type: 'tags' }).map(({ name }) => name)
      })
    : resultsPerCategory({ type: 'playlists' }).length > 0
      ? ({
          type: 'playlist',
          ids: resultsPerCategory({ type: 'playlists' }).map(({ id }) => id.toString())
        })
      : resultsPerCategory({ type: 'artists' }).length > 0
        ? ({
            type: 'artist',
            ids: resultsPerCategory({ type: 'artists' }).map(({ id }) => id.toString())
          })
        : null
)

// Start the search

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
        raised
        :autofocus="openCategories.length===0"
        icon="bi-search"
      />
      <!-- <Button
        v-bind="{[results? 'primary' : 'disabled']: true}"
        min-width
        @click="startRadio"
      >
        {{ t('components.audio.podcast.Modal.button.startRadio') }}
      </Button> -->
      <RadioButton
        v-if="radioConfig"
        class="ui right floated medium button"
        type="custom_multiple"
        :radio-config="radioConfig"
      />
    </template>
    <Spacer />

    <Loader
      v-if="isLoading"
    />

    <template
      v-for="category in availableCategories"
      :key="category.type"
    >
      <Section
        align-left
        no-items
        :h3="`${
          !isCategoryQueried(category)
            ? '...'
            : resultsPerCategory(category).length > 0
              ? `${resultsPerCategory(category).length} `
              : ''
        }${category.label}`"
        :v-bind="
          openSections.has(category.type)
            ? ({ collapse: () => openSections.delete(category.type) })
            : ({ expand: () => openSections.add(category.type) })
        "
      >
        <EmptyState
          v-if="resultsPerCategory(category).length === 0"
          style="grid-column: 1 / -1"
          :refresh="true"
          @refresh="search"
        />
        <Link
          v-else-if="'more' in category"
          secondary
          style="grid-column: -1"
          :to="category.more"
        >
          {{ t('components.Home.link.viewMore') }}
        </Link>

        <!-- Categories that have one list-style item -->

        <TrackTable
          v-if="category.type === 'tracks'"
          style="grid-column: 1 / -1"
          :tracks="resultsPerCategory(category)"
        />
        <TagsList
          v-else-if="category.type === 'tags'"
          style="grid-column: 1 / -1"
          :truncate-size="200"
          :limit="paginateBy"
          :tags="(resultsPerCategory(category)).map(t => t.name)"
        />

        <!-- Categories that show individual cards -->
        <template
          v-for="(_, index) in (resultsPerCategory(category))"
          :key="category.type + index"
        >
          <ArtistCard
            v-if="(category.type === 'artists' || category.type === 'podcasts')"
            :artist="resultsPerCategory(category)[index]"
          />

          <!-- <AlbumCard
            v-else-if="category.type === 'albums' || category.type === 'series'"
            :album="resultsPerCategory(category)[index]"
          /> -->

          <!-- <PlaylistCard
            v-else-if="category.type === 'playlists'"
            :playlist="resultsPerCategory(category)[index]"
          />

          <RadioCard
            v-else-if="category.type === 'radios'"
            type="custom"
            :custom-radio="resultsPerCategory(category)[index]"
          /> -->
        </template>

        <!-- If response has "url": "webfinger://node1@node1.funkwhale.test" -> Link to go directly to the federation page -->

        <span v-if="category.type === 'rss' && resultsPerCategory(category).length > 0">
          <Alert>If the following link does not work, wait a few seconds and try again</Alert>
          <Link
            v-for="channel in resultsPerCategory(category)"
            :key="channel.artist.fid"
            :to="channel.artist.fid"
            autofocus
          >
            {{ channel.artist.name }}
          </Link>
        </span>

        <span v-else-if="category.type === 'federation'">
          TODO: {{ resultsPerCategory(category) }}
        </span>
      </Section>
    </template>
  </Modal>
</template>
