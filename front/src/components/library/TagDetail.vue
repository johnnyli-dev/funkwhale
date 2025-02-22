<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'

import ChannelsWidget from '~/components/audio/ChannelsWidget.vue'
import TrackWidget from '~/components/audio/track/Widget.vue'
import AlbumWidget from '~/components/album/Widget.vue'
import ArtistWidget from '~/components/artist/Widget.vue'
import RadioButton from '~/components/radios/Button.vue'
import Layout from '~/components/ui/Layout.vue'
import Button from '~/components/ui/Button.vue'
import Spacer from '~/components/ui/Spacer.vue'

interface Props {
  id: string
}

const store = useStore()
const { t } = useI18n()

const props = defineProps<Props>()

const labels = computed(() => ({
  title: `#${props.id}`
}))
</script>

<template>
  <Layout
    v-title="labels.title"
    main
    stack
  >
    <h1 class="ui header">
      <span class="funkwhale solid raised secondary pill">
        <span class="pill-content">
          {{ labels.title }}
        </span>
      </span>
    </h1>
    <Layout
      flex
      class="buttons"
    >
      <radio-button
        type="tag"
        :object-id="id"
      />
      <Button
        v-if="store.state.auth.availablePermissions['library']"
        icon="bi-wrench"
        secondary
        :to="{name: 'manage.library.tags.detail', params: {id: id}}"
      >
        {{ t('components.library.TagDetail.link.moderation') }}
      </Button>
    </Layout>

    <div class="ui hidden divider" />
    <div class="ui row">
      <artist-widget
        :key="'artist' + id"
        :controls="false"
        :filters="{playable: true, ordering: '-creation_date', tag: id, include_channels: 'false'}"
      >
        <template #title>
          <router-link :to="{name: 'library.artists.browse', query: {tag: id}}">
            {{ t('components.library.TagDetail.link.artists') }}
          </router-link>
        </template>
      </artist-widget>
      <Spacer />
      <h3 class="ui header">
        {{ t('components.library.TagDetail.header.channels') }}
      </h3>
      <channels-widget
        :key="'channels' + id"
        :show-modification-date="true"
        :limit="12"
        :filters="{tag: id, ordering: '-creation_date'}"
      />
      <Spacer />
      <album-widget
        :key="'album' + id"
        :show-count="true"
        :controls="false"
        :filters="{playable: true, ordering: '-creation_date', tag: id}"
      >
        <template #title>
          <router-link :to="{name: 'library.albums.browse', query: {tag: id}}">
            {{ t('components.library.TagDetail.link.albums') }}
          </router-link>
        </template>
      </album-widget>
      <Spacer />
      <track-widget
        :key="'track' + id"
        :show-count="true"
        :limit="12"
        item-classes="track-item inline"
        :url="'/tracks/'"
        :is-activity="false"
        :filters="{playable: true, ordering: '-creation_date', tag: id}"
      >
        <template #title>
          {{ t('components.library.TagDetail.header.tracks') }}
        </template>
      </track-widget>
    </div>
  </Layout>
</template>

<style lang="scss" scoped>
  h1 > .pill > .pill-content {
    font-size: 48px;
    line-height: 48px;
    padding: 20px 30px;
  }
</style>
