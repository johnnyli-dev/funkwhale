<script setup lang="ts">
import { get } from 'lodash-es'
import AlbumWidget from '~/components/album/Widget.vue'
import ChannelsWidget from '~/components/audio/ChannelsWidget.vue'
import LoginForm from '~/components/auth/LoginForm.vue'
import SignupForm from '~/components/auth/SignupForm.vue'
import useMarkdown from '~/composables/useMarkdown'
import useLogger from '~/composables/useLogger'
import { humanSize } from '~/utils/filters'
import { useStore } from '~/store'
import { computed } from 'vue'
import { whenever } from '@vueuse/core'
import { useI18n } from 'vue-i18n'
import { useRouter } from 'vue-router'

import Section from '~/components/ui/Section.vue'
import Layout from '~/components/ui/Layout.vue'
import Heading from '~/components/ui/Heading.vue'
import Link from '~/components/ui/Link.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Card from '~/components/ui/Card.vue'
import SanitizedHtml from '~/components/ui/SanitizedHtml.vue'

const { t } = useI18n()
const labels = computed(() => ({
  title: t('components.Home.title')
}))

const store = useStore()
const logger = useLogger()
const nodeinfo = computed(() => store.state.instance.nodeinfo)

const podName = computed(() => get(nodeinfo.value, 'metadata.nodeName') || 'Funkwhale')
const banner = computed(() => get(nodeinfo.value, 'metadata.banner'))
const shortDescription = computed(() => get(nodeinfo.value, 'metadata.shortDescription'))
const longDescription = useMarkdown(() => get(nodeinfo.value, 'metadata.longDescription', ''))
const rules = computed(() => get(nodeinfo.value, 'metadata.rules'))
const contactEmail = computed(() => get(nodeinfo.value, 'metadata.contactEmail'))
const anonymousCanListen = computed(() => get(nodeinfo.value, 'metadata.library.anonymousCanListen'))
const openRegistrations = computed(() => get(nodeinfo.value, 'openRegistrations'))
const defaultUploadQuota = computed(() => get(nodeinfo.value, 'metadata.defaultUploadQuota'))

const stats = computed(() => {
  const users = get(nodeinfo.value, 'usage.users.activeMonth', 0)
  const hours = get(nodeinfo.value, 'metadata.library.music.hours', 0)
  if (users === null) {
    return null
  }
  return { users, hours }
})

const headerStyle = computed(() => {
  if (!banner.value) {
    return ''
  }
  return {
    backgroundImage: `url(${store.getters['instance/absoluteUrl'](banner.value)})`
  }
})

const router = useRouter()
whenever(() => store.state.auth.authenticated, () => {
  logger.log('Authenticated, redirecting to /library…')
  router.push('/library')
})
</script>

<template>
  <Layout
    v-title="labels.title"
    main
    page
    stack
    class="main page-home"
  >
    <Section
      :class="['home-hero', 'head', {'with-background': banner}]"
      :h1="t('components.Home.header.welcome', { podName: podName })"
      page-heading
      :style="headerStyle"
    >
      <template v-if="shortDescription">
        <Spacer
          v-if="shortDescription"
          size="8"
        />
        <Heading
          :h2="shortDescription"
          section-heading
        />
      </template>
    </Section>

    <Section>
      <Layout
        flex
        gap-32
      >
        <Card
          v-if="stats"
          title="Statistics"
          grow
          class="stats"
        >
          <Layout
            flex
            gap-32
          >
            <Layout
              stack
              no-gap
            >
              <Heading
                :h2="t('components.Home.header.about')"
                section-heading
              />
              <template v-if="!longDescription">
                <p>{{ t('components.Home.placeholder.noDescription') }}</p>
              </template>
              <template v-else>
                <SanitizedHtml :html="longDescription" />
                <Spacer size="8" />
                <Layout stack>
                  <Link
                    v-if="longDescription"
                    :to="{ name: 'about' }"
                    icon="arrow-right"
                  >
                    {{ t('components.Home.link.learnMore') }}
                  </Link>
                  <Link
                    v-if="rules"
                    :to="{ name: 'about', hash: '#rules' }"
                    icon="bi bi-book-fill"
                  >
                    {{ t('components.Home.link.rules') }}
                  </Link>
                </Layout>
              </template>
            </Layout>
            <Layout
              stack
              no-gap
            >
              <p>
                <i class="bi bi-people-fill" />
                {{ t('components.Home.stat.activeUsers', stats.users) }}
              </p>
              <p>
                <i class="bi bi-music-note-beamed" />
                {{ t('components.Home.stat.hoursOfMusic', stats.hours) }}
              </p>
              <template v-if="contactEmail">
                <Heading :h3="t('components.Home.header.contact')" />
                <i class="bi bi-at" />
                <a :href="`mailto:${contactEmail}`">{{ contactEmail }}</a>
              </template>
            </Layout>
          </Layout>
        </Card>
      </Layout>
      <Spacer grow />
      <img
        src="../assets/network.png"
        alt=""
      >
    </Section>
    <Spacer size="32" />
    <Section>
      <Layout
        grid="auto / repeat(4, 1fr)"
      >
        <Layout
          stack
          no-gap
        >
          <Heading
            :h3="t('components.Home.header.aboutFunkwhale')"
            section-heading
          />
          <p>{{ t('components.Home.description.funkwhale.paragraph1') }}</p>
          <p>{{ t('components.Home.description.funkwhale.paragraph2') }}</p>
          <Link
            to="https://funkwhale.audio"
            target="_blank"
            icon="bi bi-box-arrow-up-right"
          >
            {{ t('components.Home.link.funkwhale') }}
          </Link>
        </Layout>

        <Layout
          stack
          no-gap
        >
          <Heading
            :h3="t('components.Home.header.login')"
            section-heading
          />
          <LoginForm
            button-classes="success"
            :show-signup="false"
          />
        </Layout>

        <Layout
          stack
          no-gap
        >
          <Heading
            :h3="t('components.Home.header.signup')"
            section-heading
          />
          <template v-if="openRegistrations">
            <p>{{ t('components.Home.description.signup') }}</p>
            <p v-if="defaultUploadQuota">
              {{ t('components.Home.description.quota', { quota: humanSize(defaultUploadQuota * 1000 * 1000) }) }}
            </p>
            <SignupForm
              button-classes="success"
              :show-login="false"
            />
          </template>
          <template v-else>
            <p>{{ t('components.Home.help.registrationsClosed') }}</p>
            <Link
              to="https://funkwhale.audio/#get-started"
              target="_blank"
              icon="bi bi-box-arrow-up-right"
            >
              {{ t('components.Home.link.findOtherPod') }}
            </Link>
          </template>
        </Layout>

        <Layout
          stack
          no-gap
        >
          <Heading
            :h3="t('components.Home.header.links')"
            section-heading
          />
          <Link
            v-if="anonymousCanListen"
            to="/library"
            icon="bi bi-headphones"
          >
            {{ t('components.Home.link.publicContent.label') }}
          </Link>
          <p>{{ t('components.Home.link.publicContent.description') }}</p>
          <Link
            to="https://funkwhale.audio/apps"
            target="_blank"
            icon="bi bi-phone-fill"
          >
            {{ t('components.Home.link.mobileApps.label') }}
          </Link>
          <p>{{ t('components.Home.link.mobileApps.description') }}</p>
          <Link
            to="https://docs.funkwhale.audio/users/index.html"
            target="_blank"
            icon="bi bi-book-fill"
          >
            {{ t('components.Home.link.userGuides.label') }}
          </Link>
          <p>{{ t('components.Home.link.userGuides.description') }}</p>
        </Layout>
      </Layout>
    </Section>

    <Section v-if="anonymousCanListen">
      <AlbumWidget
        :filters="{ playable: true, ordering: '-creation_date' }"
        :limit="10"
      >
        <template #title>
          {{ t('components.Home.header.newAlbums') }}
        </template>
        <Link to="/library">
          {{ t('components.Home.link.viewMore') }}
        </Link>
      </AlbumWidget>
      <Spacer size="16" />
      <Heading
        :h3="t('components.Home.header.newChannels')"
        section-heading
      />
      <ChannelsWidget
        :show-modification-date="true"
        :limit="10"
        :filters="{ ordering: '-creation_date', external: 'false' }"
      />
    </Section>

    <Section
      v-if="anonymousCanListen"
    >
      <AlbumWidget
        :filters="{ playable: true, ordering: '-creation_date' }"
        :limit="10"
      >
        <template #title>
          {{ t('components.Home.header.newAlbums') }}
        </template>
        <Link
          to="/library"
        >
          {{ t('components.Home.link.viewMore') }}
        </Link>
      </AlbumWidget>
      <Spacer size="16" />
      <Heading
        :h3="t('components.Home.header.newChannels')"
        section-heading
      />
      <ChannelsWidget
        :show-modification-date="true"
        :limit="10"
        :filters="{ ordering: '-creation_date', external: 'false' }"
      />
    </Section>
  </Layout>
</template>

<style lang="scss" scoped>
.home-hero {
  padding: 8em 3em;
  background: -webkit-linear-gradient(left, #28587d, #4082b4);
  background: linear-gradient(90deg, #28587d, #4082b4);
}

.stats {
  padding: 24px;
}
</style>
