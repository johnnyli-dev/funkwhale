<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'
import { useRoute } from 'vue-router'

import Layout from '~/components/ui/Layout.vue'
import Tabs from '~/components/ui/Tabs.vue'
import Tab from '~/components/ui/Tab.vue'

const { t } = useI18n()
const labels = computed(() => ({
  title: t('views.admin.library.Base.title'),
  secondaryMenu: t('views.admin.library.Base.menu.secondary')
}))

const route = useRoute()
</script>

<template>
  <Layout
    v-title="labels.title"
    main
    stack
    class="page-admin-library"
  >
    <Tabs>
      <Tab
        :title="t('views.admin.library.Base.link.edits')"
        :to="{name: 'manage.library.edits'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.channels')"
        :to="{name: 'manage.channels'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.artists')"
        :to="{name: 'manage.library.artists'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.albums')"
        :to="{name: 'manage.library.albums'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.tracks')"
        :to="{name: 'manage.library.tracks'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.libraries')"
        :to="{name: 'manage.library.libraries'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.uploads')"
        :to="{name: 'manage.library.uploads'}"
      />
      <Tab
        :title="t('views.admin.library.Base.link.tags')"
        :to="{name: 'manage.library.tags'}"
      />
    </Tabs>
    <router-view :key="route.fullPath" />
  </Layout>
</template>
