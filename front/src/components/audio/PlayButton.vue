<script setup lang="ts">
import type { Track, Artist, Album, Playlist, Library, Channel, Actor } from '~/types'
import type { PlayOptionsProps } from '~/composables/audio/usePlayOptions'

import { computed, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import usePlayOptions from '~/composables/audio/usePlayOptions'
import useReport from '~/composables/moderation/useReport'
import { useStore } from '~/store'
import { useRouter, useRoute } from 'vue-router'
import { color } from '~/composables/color.ts'

import Button from '~/components/ui/Button.vue'
import OptionsButton from '~/components/ui/button/Options.vue'
import Popover from '~/components/ui/Popover.vue'
import PopoverItem from '~/components/ui/popover/PopoverItem.vue'


interface Props extends PlayOptionsProps {
  split?: boolean
  dropdownIconClasses?: string[]
  playIconClass?: string
  buttonClasses?: string[]
  discrete?: boolean
  dropdownOnly?: boolean
  iconOnly?: boolean
  playing?: boolean
  paused?: boolean

  // TODO(wvffle): Remove after https://github.com/vuejs/core/pull/4512 is merged
  isPlayable?: boolean
  tracks?: Track[]
  track?: Track | null
  artist?: Artist | null
  album?: Album | null
  playlist?: Playlist | null
  library?: Library | null
  channel?: Channel | null
  account?: Actor | null
}

const props = withDefaults(defineProps<Props>(), {
  split: false,
  tracks: () => [],
  track: null,
  artist: null,
  playlist: null,
  album: null,
  library: null,
  channel: null,
  account: null,
  dropdownIconClasses: () => ['bi-caret-down-fill'],
  playIconClass: () => 'bi bi-play-fill',
  buttonClasses: () => ['button'],
  discrete: () => false,
  dropdownOnly: () => false,
  iconOnly: () => false,
  isPlayable: () => false,
  playing: () => false,
  paused: () => false
})

const {
  playable,
  filterableArtist,
  filterArtist,
  enqueue,
  enqueueNext,
  replacePlay,
  isLoading
} = usePlayOptions(props)

const { report, getReportableObjects } = useReport()

const { t } = useI18n()
const store = useStore()
const router = useRouter()
const route = useRoute()

const labels = computed(() => ({
  playNow: t('components.audio.PlayButton.button.playNow'),
  addToQueue: t('components.audio.PlayButton.button.addToQueue'),
  playNext: t('components.audio.PlayButton.button.playNext'),
  startRadio: t('components.audio.PlayButton.button.startRadio'),
  report: t('components.audio.PlayButton.button.report'),
  addToPlaylist: t('components.audio.PlayButton.button.addToPlaylist'),
  hideArtist: t('components.audio.PlayButton.button.hideArtist'),
  replacePlay: props.track
    ? t('components.audio.PlayButton.button.playTrack')
    : props.album
      ? t('components.audio.PlayButton.button.playAlbum')
      : props.artist
        ? t('components.audio.PlayButton.button.playArtist')
        : props.playlist
          ? t('components.audio.PlayButton.button.playPlaylist')
          : t('components.audio.PlayButton.button.playTracks')
}))

const title = computed(() => {
  if (playable.value) {
    return t('components.audio.PlayButton.title.more')
  }

  if (props.track) {
    return t('components.audio.PlayButton.title.unavailable')
  }

  return ''
})

const isOpen = ref(false)
</script>

<template>
  <Popover
    v-if="split || (!discrete && !iconOnly && dropdownOnly)"
    v-model:open="isOpen"
  >
    <OptionsButton
      v-if="dropdownOnly"
      @click="isOpen = !isOpen"
      ghost
    />
    <Button
      v-else
      v-bind="{
        disabled: !playable,
        primary: playable,
        split: true,
        splitIcon: 'bi-caret-down-fill',
        splitTitle: title
      }"
      :aria-label="labels.replacePlay"
      :class="[...buttonClasses]"
      :isloading="isLoading"
      :dropdownOnly="dropdownOnly"
      @click.stop.prevent="replacePlay()"
      @split-click="isOpen = !isOpen"
    >
      <template #main>
        <i
          v-if="playing"
          class="bi bi-pause-fill"
        />
        <i
          v-else
          :class="[playIconClass, 'icon']"
        />
        <template v-if="!discrete && !iconOnly">&nbsp;<slot>{{ t('components.audio.PlayButton.button.discretePlay') }}</slot></template>
      </template>
    </Button>

    <template #items>
      <PopoverItem
        :disabled="!playable"
        :title="labels.addToQueue"
        @click.stop.prevent="enqueue"
      >
        <i class="bi bi-plus" />{{ labels.addToQueue }}
      </PopoverItem>

      <PopoverItem
        class="item basic"
        :disabled="!playable"
        :title="labels.playNext"
        @click.stop.prevent="enqueueNext()"
      >
        <i class="bi bi-skip-forward-fill" />{{ labels.playNext }}
      </PopoverItem>

      <PopoverItem
        class="item basic"
        :disabled="!playable"
        :title="labels.playNow"
        @click.stop.prevent="enqueueNext(true)"
      >
        <i class="bi bi-play-fill" />{{ labels.playNow }}
      </PopoverItem>

      <PopoverItem
        v-if="track"
        class="item basic"
        :disabled="!playable"
        :title="labels.startRadio"
        @click.stop.prevent="store.dispatch('radios/start', {type: 'similar', objectId: track?.id})"
      >
        <i class="bi bi-broadcast" />{{ labels.startRadio }}
      </PopoverItem>

      <PopoverItem
        v-if="track"
        class="item basic"
        :disabled="!playable"
        @click.stop="store.commit('playlists/chooseTrack', track)"
      >
        <i class="bi bi-list" />
        {{ labels.addToPlaylist }}
      </PopoverItem>

      <PopoverItem
        v-if="track && route.name !== 'library.tracks.detail'"
        class="item basic"
        @click.stop.prevent="router.push(`/library/tracks/${track?.id}/`)"
      >
        <i class="bi bi-info-circle" />
        <span v-if="track.artist_credit?.some(ac => ac.artist.content_category === 'podcast')">
          {{ t('components.audio.PlayButton.button.episodeDetails') }}
        </span>
        <span v-else>
          {{ t('components.audio.PlayButton.button.trackDetails') }}
        </span>
      </PopoverItem>

      <hr>

      <PopoverItem
        v-if="filterableArtist"
        class="item basic"
        :disabled="!filterableArtist"
        :title="labels.hideArtist"
        @click.stop.prevent="filterArtist"
      >
        <i class="bi bi-eye-slash" />
        {{ labels.hideArtist }}
      </PopoverItem>

      <PopoverItem
        v-for="obj in getReportableObjects({track, album, artist, playlist, account, channel})"
        :key="obj.target.type + obj.target.id"
        class="item basic"
        @click.stop.prevent="report(obj)"
      >
        <i class="bi bi-share" /> {{ obj.label }}
      </PopoverItem>
    </template>
  </Popover>
  <Button
    v-else
    v-bind="{
      disabled: !playable,
      primary: playable,
    }"
    :aria-label="labels.replacePlay"
    :class="[...buttonClasses]"
    :isloading="isLoading"
    :tiny="iconOnly && discrete"
    :icon="!playing ? playIconClass : 'bi-pause-fill'"
    :round="iconOnly"
    :secondary="iconOnly && !discrete"
    :ghost="discrete"
    @click.stop.prevent="replacePlay()"
  >
    <template v-if="!discrete && !iconOnly">
      <span>
        {{ t('components.audio.PlayButton.button.discretePlay') }}
      </span>
    </template>
  </Button>
</template>

<style lang="scss" scoped>
.funkwhale.split-button {
  &.button {
    gap: 0px;
    padding: 0px;
  }
}
</style>
