<script setup lang="ts">
import type { Album, ArtistCredit, Library } from '~/types'

import { computed, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'

import { getDomain } from '~/utils'

import useReport from '~/composables/moderation/useReport'

import EmbedWizard from '~/components/audio/EmbedWizard.vue'
import SemanticModal from '~/components/semantic/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Popover from '~/components/ui/Popover.vue'
import PopoverItem from '~/components/ui/popover/PopoverItem.vue'
import DangerousButton from '~/components/common/DangerousButton.vue'

interface Events {
  (e: 'remove'): void
}

interface Props {
  isLoading: boolean
  artistCredit: ArtistCredit[]
  object: Album
  publicLibraries: Library[]
  isAlbum: boolean
  isChannel: boolean
  isSerie: boolean
}

const store = useStore()
const emit = defineEmits<Events>()
const props = defineProps<Props>()
const { report, getReportableObjects } = useReport()

const showEmbedModal = ref(false)

const domain = computed(() => getDomain(props.object.fid))

const { t } = useI18n()
const labels = computed(() => ({
  more: t('components.library.AlbumDropdown.button.more')
}))

const isEmbedable = computed(() => (props.isChannel && props.artistCredit[0].artist?.channel?.actor) || props.publicLibraries.length)
const musicbrainzUrl = computed(() => props.object?.mbid ? `https://musicbrainz.org/release/${props.object.mbid}` : null)
const discogsUrl = computed(() => `https://discogs.com/search/?type=release&title=${encodeURI(props.object?.title)}&artist=${encodeURI(props.object?.artist_credit[0].artist.name)}`)

const remove = () => emit('remove')

const open = ref(false)
</script>

<template>
  <span>

    <semantic-modal
      v-if="isEmbedable"
      v-model:show="showEmbedModal"
    >
      <h4 class="header">
        {{ t('components.library.AlbumDropdown.modal.embed.header') }}
      </h4>
      <div class="scrolling content">
        <div class="description">
          <embed-wizard
            :id="object.id"
            type="album"
          />

        </div>
      </div>
      <div class="actions">
        <Button
          color="secondary"
          variant="outline"
          @click="showEmbedModal = false"
        >
          {{ t('components.library.AlbumDropdown.button.cancel') }}
        </Button>
      </div>
    </semantic-modal>
    <Popover v-model:open="open">
      <template #default="{ toggleOpen }">
        <Button
          variant="ghost"
          color="secondary"
          round
          icon="bi-three-dots-vertical"
          :title="labels.more"
          @click="toggleOpen()"
        />
      </template>

      <template #items>
        <PopoverItem
          v-if="domain != store.getters['instance/domain']"
          :href="object.fid"
          target="_blank"
        >
          <i class="bi bi-box-arrow-up-right" />
          {{ t('components.library.AlbumDropdown.link.domain') }}
        </PopoverItem>

        <PopoverItem
          v-if="isEmbedable"
          @click="showEmbedModal = !showEmbedModal"
        >
          <i class="bi bi-code" />
          {{ t('components.library.AlbumDropdown.button.embed') }}
        </PopoverItem>

        <PopoverItem
          v-if="isAlbum && musicbrainzUrl"
          :href="musicbrainzUrl"
          target="_blank"
          rel="noreferrer noopener"
        >
          <i class="bi bi-box-arrow-up-right" />
          {{ t('components.library.AlbumDropdown.link.musicbrainz') }}
        </PopoverItem>

        <PopoverItem
          v-if="!isChannel && isAlbum"
          :href="discogsUrl"
          target="_blank"
          rel="noreferrer noopener"
        >
          <i class="bi bi-box-arrow-up-right" />
          {{ t('components.library.AlbumDropdown.link.discogs') }}
        </PopoverItem>

        <PopoverItem
          v-if="object.is_local"
          :to="{name: 'library.albums.edit', params: {id: object.id }}"
        >
          <i class="bi bi-pencil" />
          {{ t('components.library.AlbumDropdown.button.edit') }}
        </PopoverItem>

        <PopoverItem
          v-if="artistCredit[0] && store.state.auth.authenticated && artistCredit[0].artist.channel && artistCredit[0].artist.attributed_to?.full_username === store.state.auth.fullUsername"
        >
          <DangerousButton
            :is-loading="isLoading"
            @confirm="remove()"
          >
            <i class="bi bi-trash" />
            {{ t('components.library.AlbumDropdown.button.delete') }}
          </DangerousButton>
        </PopoverItem>

        <hr>

        <PopoverItem
          v-for="obj in getReportableObjects({album: object, channel: artistCredit[0]?.artist.channel})"
          :key="obj.target.type + obj.target.id"
          @click="report(obj)"
        >
          <i class="bi bi-flag" />
          {{ obj.label }}
        </PopoverItem>

        <hr>

        <PopoverItem
          v-if="store.state.auth.availablePermissions['library']"
          :to="{name: 'manage.library.albums.detail', params: {id: object.id}}"
        >
          <i class="bi bi-wrench" />
          {{ t('components.library.AlbumDropdown.link.moderation') }}
        </PopoverItem>

        <PopoverItem
          v-if="store.state.auth.profile && store.state.auth.profile?.is_superuser"
          :href="store.getters['instance/absoluteUrl'](`/api/admin/music/album/${object.id}`)"
          target="_blank"
          rel="noopener noreferrer"
        >
          <i class="bi bi-wrench" />
          {{ t('components.library.AlbumDropdown.link.django') }}
        </PopoverItem>
      </template>
    </Popover>
  </span>
</template>
