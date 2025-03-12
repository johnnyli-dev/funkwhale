<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { computed } from 'vue'

import Layout from '~/components/ui/Layout.vue'
import Tabs from '~/components/ui/Tabs.vue'
import Tab from '~/components/ui/Tab.vue'

const { t } = useI18n()

const labels = computed(() => ({
  manageUsers: t('views.admin.users.Base.title'),
  secondaryMenu: t('views.admin.users.Base.menu.secondary')
}))
</script>

<template>
  <Layout
    v-title="labels.manageUsers"
    main
    stack
  >
    <Tabs>
      <Tab
        :title="t('views.admin.users.Base.link.users')"
        :to="{name: 'manage.users.users.list'}"
      />

      <Tab
        :title="t('views.admin.users.Base.link.invitations')"
        :to="{name: 'manage.users.invitations.list'}"
      />
    </Tabs>
    <router-view :key="$route.fullPath" />
  </Layout>
</template>
