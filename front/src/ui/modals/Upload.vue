<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'
import onKeyboardShortcut from '~/composables/onKeyboardShortcut';

import Modal from '~/components/ui/Modal.vue'
import Button from '~/components/ui/Button.vue'
import Input from '~/components/ui/Input.vue'
import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Alert from '~/components/ui/Alert.vue';
import Card from '~/components/ui/Card.vue';
import Pagination from '~/components/ui/Pagination.vue';

import type { Actor, Channel } from '~/types';
import FileUploadWidget from '~/components/library/FileUploadWidget.vue';
import type { VueUploadItem } from 'vue-upload-component';
import ChannelUpload from '~/components/channels/UploadForm.vue';
import LibraryUpload from '~/components/library/FileUpload.vue';

const { t } = useI18n()
const store = useStore()

const modalName = 'upload'

const isOpen = computed({
  get() {
    return store.state.ui.modalsOpen.has(modalName);
  },
  set(value) {
    store.commit('ui/setModal', [modalName, value]);
  }
})

onKeyboardShortcut('u', () => store.commit('ui/toggleModal', modalName))

const dummyActor = (number:number) : Actor => ({
  id: number,
  summary: "actor summary",
  preferred_username: `actor ${number}`,
  full_username: "actor full username",
  is_local: false,
  domain: "domain"
})

const dummyChannel=(number:number) : Channel=>
({
  id : number,
  uuid : 'uuid',
  actor: dummyActor(number),
  attributed_to: dummyActor(number),
  rss_url: "rss url string",
  subscriptions_count: 10,
  downloads_count: 10,
  content_category: 'music'
})

type UploadDestination = 'channel' | 'library' | 'podcast'

type State =
    { uploadDestination? : UploadDestination, page: typeof pages[number], files?: string[] }

// initial state
const state = ref<State>({page : 'selectDestination'});

const pages = ['selectDestination', 'uploadFiles', 'uploadsInProgress'] as const

// Step 1
const destinationSelected = (destination: UploadDestination) =>
   state.value = {...state.value, uploadDestination:destination, page:'uploadFiles' }

// Step 2
const filesSelected = (e: InputEvent)=>{
    state.value = {...state.value, files: [] }
}

const modalTitle = computed(()=>
    ({ 'selectDestination' : 'Upload', 'uploadFiles' : 'Select files for upload', 'uploadsInProgress': 'Uploading...'}
    [state.value.page])
)

// Upload input metadata

const values = reactive({
  channel: null,
  license: null,
  album: null
})



const channels = [0,1,2,3,4].map(dummyChannel)
</script>

<template>
  <Modal overPopover
    :title="modalTitle"
    v-model="isOpen"
  >
  <template #alert v-if="state.page === 'selectDestination'">
    <Alert yellow>
    Before uploading, please ensure your files are tagged properly.
    We recommend using Picard for that purpose.
    </Alert>
  </template>

    <Layout flex style="place-content:center" v-if="state.page === 'selectDestination'">
        <Card small solid secondary title="Music"
            @click="destinationSelected('channel')"
            icon="bi-upload primary solid"
        >
            <template #image>
                <i class="bi bi-music-note-beamed solid primary" :class="$style.icon"></i>
            </template>
                Publish music you make
        </Card>
        <Card small solid secondary title="Podcast"
            @click="destinationSelected('podcast')"
            icon="bi-upload primary solid"
        >
            <template #image>
                <i class="bi bi-mic-fill solid primary" :class="$style.icon"></i>
            </template>
            Publish podcasts you make
        </Card>
        <Card small solid secondary title="Mix & Share"
            @click="destinationSelected('library')"
            icon="bi-upload"
        >
            <template #image>
                <i class="bi bi-headphones solid secondary raised" :class="$style.icon"></i>
            </template>
                Host music you listen to
        </Card>
    </Layout>

    <Layout stack v-if="state.page === 'uploadFiles'">
        UPLOAD FILES
        <!-- <Input
            type="file"
            :accept="['.flac', '.ogg', '.opus', '.mp3', '.aac', '.aif', '.aiff', '.m4a'].join(', ')"
            multiple
            auto-reset
            @input="filesSelected"
        /> -->

        <!-- <UploadForm></UploadForm> -->
        <LibraryUpload v-if="state.uploadDestination==='library'"
         :library="{uuid: 'string'}">
        </LibraryUpload>
        {{ state.files }}

        <ChannelUpload  v-if="state.uploadDestination==='channel'" />
    </Layout>

    <template #actions>
      <Button secondary>
        Cancel
      </Button>
      <Button disabled v-if="state.page === 'selectDestination'">
        Continue in background' : 'Save and close'
      </Button>
      <Button primary v-if="state.page === 'uploadFiles'">
        Continue in background' : 'Save and close'
      </Button>

    </template>
  </Modal>
</template>

<style module>
    .icon {
        font-size:100px;
        padding:28px;
        inset:0;
        display:block;
        text-align: center;
    }
</style>
