<script setup lang="ts">
import type { Track, ArtistCredit, Album, Playlist, Library, Channel, Actor } from '~/types'
import type { PlayOptionsProps } from '~/composables/audio/usePlayOptions'

import { computed, ref } from 'vue'

import usePlayOptions from '~/composables/audio/usePlayOptions'

import TrackFavoriteIcon from '~/components/favorites/TrackFavoriteIcon.vue'
import PlayIndicator from '~/components/audio/track/PlayIndicator.vue'
import PlayButton from '~/components/audio/PlayButton.vue'
import { usePlayer } from '~/composables/audio/player'
import { useQueue } from '~/composables/audio/queue'
import { useStore } from '~/store'


const store = useStore()

interface Props extends PlayOptionsProps {
  track: Track
  index: number

  showAlbum?: boolean
  showArt?: boolean
  showArtist?: boolean
  showDuration?: boolean
  showPosition?: boolean
  displayActions?: boolean

  // TODO(wvffle): Remove after https://github.com/vuejs/core/pull/4512 is merged
  tracks: Track[]
  isPlayable?: boolean
  artistCredit?: ArtistCredit[] | null
  album?: Album | null
  playlist?: Playlist | null
  library?: Library | null
  channel?: Channel | null
  account?: Actor | null
}

const props = withDefaults(defineProps<Props>(), {
  showAlbum: true,
  showArt: true,
  showArtist: true,
  showDuration: true,
  showPosition: false,
  displayActions: true,

  artistCredit: null,
  album: null,
  playlist: null,
  library: null,
  channel: null,
  account: null
})

const { activateTrack } = usePlayOptions(props)
const { isPlaying, loading } = usePlayer()
const { currentTrack } = useQueue()

const active = computed(() => props.track.id === currentTrack.value?.id && props.track.position === currentTrack.value?.position)
const hover = ref(false)
</script>

<template>
  <div
    :class="[{ active }, 'track-row row', $style.row]"
    @dblclick="activateTrack(track, index)"
    @mousemove="hover = true"
    @mouseout="hover = false"
    style="display: contents;"
  >
    <!-- 1. column: Play button or track position -->

    <div
      class="one wide column"
      role="button"
      @click.prevent.exact="activateTrack(track, index)"
    >
      <play-indicator
        v-if="
          !loading &&
            isPlaying &&
            active &&
            !hover
        "
      />
      <button
        v-else-if="
          !isPlaying &&
            active &&
            !hover
        "
        class="ui really tiny basic icon button play-button paused"
      >
        <i class="bi bi-play-fill" />
      </button>
      <button
        v-else-if="
          isPlaying &&
            active &&
            hover
        "
        class="ui really tiny basic icon button play-button"
      >
        <i class="bi bi-pause-fill" />
      </button>
      <button
        v-else-if="hover"
        class="ui really tiny basic icon button play-button"
      >
        <i class="bi bi-play-fill" />
      </button>
      <span
        v-else-if="showPosition"
        class="track-position"
      >
        {{ `${track.position}`.padStart(2, '0') }}
      </span>
    </div>

    <!-- 2. column: Cover art or nothing -->

    <div
      class="image column"
      role="button"
      @click.prevent.exact="activateTrack(track, index)"
    >
      <img
        v-if="showArt && track.cover?.urls.original"
        v-lazy="store.getters['instance/absoluteUrl'](track.cover.urls.medium_square_crop)"
        alt=""
        class="ui artist-track mini image"
      >
      <img
        v-else-if="showArt && track.album?.cover?.urls.original"
        v-lazy="store.getters['instance/absoluteUrl'](track.album.cover.urls.medium_square_crop)"
        alt=""
        class="ui artist-track mini image"
      >
      <img
        v-else-if="showArt && track.artist_credit?.length && track.artist_credit[0].artist.attachment_cover?.urls.original"
        v-lazy="store.getters['instance/absoluteUrl'](track.artist_credit[0].artist.attachment_cover.urls.medium_square_crop) "
        alt=""
        class="ui artist-track mini image"
      >
      <img
        v-else-if="showArt"
        alt=""
        class="ui artist-track mini image"
        src="../../../assets/audio/default-cover.png"
      >
    </div>

    <!-- third column: title ! -->
      <div
        tabindex="0"
        class="content ellipsis column"
      >
        <a
          @click="activateTrack(track, index)"
        >
          {{ track.title }}
        </a>
      </div>

      <!-- 4. column: album link -->

      <div
        class="content ellipsis column"
      >
        <router-link
          v-if="showAlbum"
          :to="{ name: 'library.albums.detail', params: { id: track.album?.id } }"
        >
          {{ track.album?.title }}
        </router-link>
      </div>

      <!-- 5. column: artist link -->
      <div
        class="content ellipsis column"
      >
        <template
          v-if="showArtist"
          v-for="ac in track.artist_credit"
          :key="ac.artist.id"
        >
          <router-link
            class="artist link"
            :to="{
              name: 'library.artists.detail',
              params: { id: ac.artist?.id },
            }"
          >
            {{ ac.credit }}
          </router-link>
          <span>{{ ac.joinphrase }}</span>
        </template>
      </div>


      <!-- 6. column: favorite icon -->
      <div
        class="meta column"
      >
        <track-favorite-icon
          v-if="store.state.auth.authenticated"
          ghost
          :track="track"
        />
      </div>

    <!-- 7. column: duration -->
    <div
      class="meta column"
    >
      <human-duration
        v-if="showDuration && track.uploads[0] && track.uploads[0].duration"
        :duration="track.uploads[0].duration"
      />
    </div>

    <!-- 8. column: play button dropdown menu -->
    <div
      v-if="displayActions"
      class="meta column"
    >
      <PlayButton
        :dropdown-only="true"
        :is-playable="track.is_playable"
        :track="track"
      />
    </div>
  </div>
</template>

<style module>
  .row > :has(> :is(a, span)) {
    line-height: 46px;
  }
  .row > div {
    /* total height 64px, according to designs on penpot */
    margin-bottom: 8px;
    height: 48px;
  }
</style>
