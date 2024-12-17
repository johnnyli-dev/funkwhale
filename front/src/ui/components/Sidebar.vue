<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useUploadsStore } from '../stores/upload'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'
import { color } from '~/composables/colors'

import Input from '~/components/ui/Input.vue'
import Link from '~/components/ui/Link.vue'
import ActorAvatar from '~/components/common/ActorAvatar.vue'
import UserMenu from './UserMenu.vue'
import Button from '~/components/ui/Button.vue'
import Layout from '~/components/ui/Layout.vue'
import Spacer from '~/components/ui/layout/Spacer.vue'

const { openShortcutsModal } = defineProps<{ openShortcutsModal: ()=> void }>()

const searchQuery = ref('')

// Hide the fake app when the real one is loaded
onMounted(() => {
  document.getElementById('fake-app')?.remove()
})

const { t } = useI18n()

const store = useStore()
const uploads = useUploadsStore()
</script>

<template>
  <aside :class="[$style.sidebar, $style['sticky-content']]" v-bind="color('default solid raised')">
    <header :class="$style['header-wrapper']">
      <Link to="/" :class="$style['logo']">
        <img
          src="../../assets/logo/logo.svg"
          alt="Logo"
          width="40px"
          height="40px"
        >
      </Link>

      <nav :class="$style['quick-actions']">

        <Link to="/manage/settings">
          <Button round icon="bi-wrench" ghost secondary>
          </Button>
        </Link>

        <Link to="/upload">
          <Button round icon="bi-upload" class="is-icon-only" ghost secondary>
            <Transition>
              <div
                v-if="uploads.currentIndex < uploads.queue.length"
                :class="$style['upload-progress']"
              >
                <div :class="[$style.progress, $style.fake]" />
                <div
                  :class="$style.progress"
                  :style="{ maxWidth: `${uploads.progress}%` }"
                />
              </div>
            </Transition>
          </Button>
        </Link>

        <UserMenu :showShortcutsModal="openShortcutsModal" />

      </nav>
    </header>
    <Layout no-gap stack :class="$style['button-list']">
      <div :class="$style.search">
        <Input
          v-model="searchQuery"
          type="search"
          icon="bi-search"
          :placeholder="t('components.audio.SearchBar.placeholder.search')"
        />
      </div>
      <nav style="display:contents;">
      <Link to="/library"
          ghost
          secondary
          icon="bi-compass"
        >
          {{ t('components.Sidebar.header.explore') }}
      </Link>

      <Link to="/library/artists"
          ghost
          secondary
          icon="bi-person"
        >
          {{ t('components.Sidebar.link.artists') }}
      </Link>

      <Link to="/library/albums"
          ghost
          secondary
          icon="bi-disc"
        >
          {{ t('components.Sidebar.link.albums') }}
      </Link>

      <Link to="/library/playlists"
          ghost
          secondary
          icon="bi-music-note-list"
        >
          {{ t('components.Sidebar.link.playlists') }}
      </Link>
      <Link to="/library/radios"
          ghost
          secondary
          icon="bi-boombox-fill"
        >
          {{ t('components.Sidebar.link.radios') }}
      </Link>
      <Link to="/library/podcasts"
          ghost
          secondary
          icon="bi-mic"
        >
          {{ t('components.Sidebar.link.podcasts') }}
      </Link>
      <Link to="/"
          ghost
          secondary
          icon="bi-heart"
        >
          {{ t('components.Sidebar.link.favorites') }}
      </Link>
    </nav>
    <Spacer />
    <h3>{{ t('components.Sidebar.link.channels') }}</h3>
    <Spacer grow />
    <nav>
      <Link inline to="/about">
        {{ t('components.Sidebar.link.about') }}
      </Link>
      <Link inline to="/privacy">
        Privacy
      </Link>
      <Link inline to="/legal">
        Legal
      </Link>
    </nav>
    </Layout>
  </aside>
</template>

<style module lang="scss">

.sidebar {
  height: 100%;
  display:flex;
  flex-direction:column;

  &.sticky-content {
    position: sticky;
    height: 100%;
    max-height: 100vh;
    overflow: auto;
    top: 0;

    > .header-wrapper {
      display: flex;

      .logo {
        height: 40px;
        width: 40px;
        margin: 20px;
      }
    }

    .quick-actions {
      display: flex;
      align-self: end;
      margin: 20px;
      align-items: center;
      font-size: 1.3rem;

      .popover-container {
        display: flex;
      }

      button.active {
        box-shadow: inset 0 0 0 2px var(--fw-blue-500);
        position: relative;
        overflow: hidden;

        :deep(svg + span) {
          margin-left: 0 !important;
        }
      }

      .upload-progress {
        background: var(--fw-blue-500);
        position: absolute;
        left: 0;
        bottom: 2px;
        width: 100%;
        padding: 2px;

        &.v-enter-active,
        &.v-leave-active {
          transition: transform 0.2s ease, opacity 0.2s ease;
        }

        &.v-leave-to,
        &.v-enter-from {
          transform: translateY(0.5rem);
          opacity: 0;
        }

        > .progress {
          height: 0.25rem;
          width: 100%;
          transition: max-width 0.1s ease;
          background: var(--fw-gray-100);
          border-radius: 100vh;
          position: relative;

          &.fake {
            background: var(--fw-blue-700);
          }

          &:not(.fake) {
            position: absolute;
            inset: 2px;
          }
        }
      }
      .avatar,
      .logo {
        height: 30px;
        display: block;
      }

      .avatar {
        aspect-ratio: 1;
        background: var(--fw-beige-100);
        border-radius: 100%;

        text-decoration: none !important;
        color: var(--fw-gray-700);

        > img,
        > i {
          width: 100%;
          height: 100%;

          display: flex;
          justify-content: center;
          align-items: center;
          margin: 0 !important;
          border-radius: 100vh;
        }
      }
    }

    .search {
      padding: 0 4px;
      margin-bottom: 40px;

      input {
        height: 50px;

        &:focus {
          border-color: var(--fw-gray-100);
        }

      }
    }

    > h3 {
      margin: 0;
      padding: 0 32px 8px;
      font-size: 14px;
      line-height: 1.2;
    }
    .button-list {
      padding: 0 16px 32px;
    }
  }
}
</style>
