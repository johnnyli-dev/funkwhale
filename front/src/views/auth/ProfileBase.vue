<script setup lang="ts">
import type { Actor } from '~/types'

import { onBeforeRouteUpdate } from 'vue-router'
import { computed, ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'
import { hashCode, intToRGB } from '~/utils/color'

import UserFollowButton from '~/components/federation/UserFollowButton.vue'
import axios from 'axios'

import useErrorHandler from '~/composables/useErrorHandler'
import useReport from '~/composables/moderation/useReport'
import RenderedDescription from '~/components/common/RenderedDescription.vue'

import Layout from '~/components/ui/Layout.vue'
import Section from '~/components/ui/Section.vue'
import Tabs from '~/components/ui/Tabs.vue'
import Tab from '~/components/ui/Tab.vue'
import LibraryWidget from '~/components/federation/LibraryWidget.vue'
import ChannelsWidget from '~/components/audio/ChannelsWidget.vue'
import AlbumWidget from '~/components/album/Widget.vue'
import TrackWidget from '~/components/audio/track/Widget.vue'
import PlaylistWidget from '~/components/playlists/Widget.vue'

interface Events {
  (e: 'updated', value: Actor): void
}

interface Props {
  username: string
  domain?: string | null
}

const emit = defineEmits<Events>()
const props = withDefaults(defineProps<Props>(), {
  domain: null
})

const { report, getReportableObjects } = useReport()
const store = useStore()

// We are working either with an Actor or null
const object = ref<Actor | null>(null)

const actorColor = computed(() => intToRGB(hashCode(object.value?.full_username)))
const defaultAvatarStyle = computed(() => ({ backgroundColor: `#${actorColor.value}` }))

const displayName = computed(() => object.value?.name ?? object.value?.preferred_username)
const fullUsername = computed(() => props.domain
  ? `${props.username}@${props.domain}`
  : `${props.username}@${store.getters['instance/domain']}`
)

const routerParams = computed(() => props.domain
  ? { username: props.username, domain: props.domain }
  : { username: props.username }
)

const { t } = useI18n()
const labels = computed(() => ({
  usernameProfile: t('views.auth.ProfileBase.title', { username: props.username })
}))

onBeforeRouteUpdate((to) => {
  to.meta.preserveScrollPosition = true
})

const isLoading = ref(false)
const fetchData = async () => {
  object.value = null
  isLoading.value = true

  try {
    const response = await axios.get(`federation/actors/${fullUsername.value}/`)
    object.value = response.data
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}

watch(props, fetchData, { immediate: true })
const recentActivity = ref(0)
</script>

<template>
  <Layout stack main
    v-title="labels.usernameProfile"
  >
    <Layout flex>
      <!-- Profile Picture -->
      <img
      v-if="object?.icon"
        v-lazy="store.getters['instance/absoluteUrl'](object.icon.urls.large_square_crop)"
        alt=""
        class="avatar"
      />
      <span
        v-else
        :style="defaultAvatarStyle"
        class="ui avatar circular label"
      >
        {{ store.state.auth.profile?.full_username?.[0] || "" }}
      </span>
      <!-- TODO: Translate Edit Link -->
      <Section no-items
        :h1="store.state.auth.username"
        :action="{ text:'Edit profile', to:'/settings' }"
        style="margin-top: 58px;"
      >
        <span style="grid-column: 1 / -1">
          {{ object?.full_username }}
          <i class="bi bi-copy" style="margin-left: 8px;"/>
        </span>
        <RenderedDescription
          style="grid-column: 1 / -1"
          :content="object?.summary? {text: object.summary} : null"
          :field-name="'summary'"
          :update-url="`users/${store.state.auth.username}/`"
          :can-update="store.state.auth.authenticated && object?.full_username === store.state.auth.fullUsername"
          @updated="emit('updated', $event)"
        />
        <UserFollowButton
          v-if="store.state.auth.authenticated && object && object.full_username !== store.state.auth.fullUsername"
          :actor="object"
        />
      </Section>
    </Layout>
    <!-- TODO: Make routerlinks work for tabs -->
    <Tabs>
      <Tab :title="t('views.auth.ProfileBase.link.overview')" :to="{name: 'profile.overview', params: routerParams}">
        <h2>{{ t('views.auth.ProfileBase.link.overview') }}</h2>
        <!-- <router-view
          :object="object"
          @updated="fetchData"
        /> -->
      </Tab>

      <Tab :title="t('views.auth.ProfileOverview.header.libraries')">
        <h2 class="ui with-actions header">
          {{ t('views.auth.ProfileOverview.header.libraries') }}
          <div
            v-if="store.state.auth.authenticated && object?.full_username === store.state.auth.fullUsername"
            class="actions"
          >
          </div>
        </h2>
        <library-widget :url="`federation/actors/${object?.full_username}/libraries/`">
          <template #title>
            {{ t('views.auth.ProfileOverview.header.sharedLibraries') }}
          </template>
        </library-widget>
      </Tab>

      <Tab :title="t('views.auth.ProfileOverview.header.channels')">
        <h2 class="ui with-actions header">
          {{ t('views.auth.ProfileOverview.header.channels') }}
          <div
            v-if="store.state.auth.authenticated && object?.full_username === store.state.auth.fullUsername"
            class="actions"
          >
            <a
              href=""
              @click.stop.prevent="showUploadModal = true"
            >
              <i class="bi bi-plus" />
              {{ t('views.auth.ProfileOverview.link.addNew') }}
            </a>
          </div>
        </h2>
        <channels-widget :filters="{scope: `actor:${object?.full_username}`}" />
      </Tab>

      <Tab :title="t('views.auth.ProfileBase.link.activity')" :to="{name: 'profile.activity', params: routerParams}">
        <Layout stack>
          <track-widget
            :url="'history/listenings/'"
            :filters="{ scope: `actor:${object?.full_username}`, ordering: '-creation_date', ...qualityFilters}"
            :websocket-handlers="['Listen']"
            @count="recentActivity = $event"
          >
            <template #title>
              {{ t('components.library.Home.header.recentlyListened') }}
            </template>
          </track-widget>

          <track-widget
            :url="'favorites/tracks/'"
            :filters="{scope: 'actor:${object.full_username}', ordering: '-creation_date'}"
          >
            <template #title>
              {{ t('components.library.Home.header.recentlyFavorited') }}
            </template>
          </track-widget>

          <playlist-widget
            :url="'playlists/'"
            :filters="{scope: `actor:${object.full_username}`, playable: true, ordering: '-modification_date'}"
          >
            <template #title>
              {{ t('views.auth.ProfileActivity.header.playlists') }}
            </template>
          </playlist-widget>

          <album-widget :filters="{scope: `actor:${object?.full_username}`, playable: true, ordering: '-creation_date', ...qualityFilters}">
            <template #title>
              {{ t('components.library.Home.header.recentlyAdded') }}
            </template>
          </album-widget>
        </Layout>
      </Tab>
    </Tabs>
  </Layout>
</template>

<style scoped lang="scss">
  img.avatar {
    width: 176px;
    height: 176px;
    border-radius: 50%;
  }

  span.avatar {
    font-size: 100px;
    font-style: normal;
    font-weight: 800;
    text-align: center;
    align-content: center;
    background-color: var(--fw-gray-500);
    border-radius: 50%;
    width: 176px;
    height: 176px;
  }

  h1 {
    font-size: 48px;
    margin-bottom: 8px;
  }

  a.edit span {
    color: var(--fw-primary);

    &:hover {
      color: var(--color);
    }
  }
</style>
