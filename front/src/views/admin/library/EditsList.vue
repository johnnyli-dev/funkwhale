<script setup lang="ts">
import { useI18n } from 'vue-i18n'
import { computed } from 'vue'

import EditsCardList from '~/components/manage/library/EditsCardList.vue'

import Header from '~/components/ui/Header.vue'

interface Props {
  defaultQuery?: string
}

withDefaults(defineProps<Props>(), {
  defaultQuery: ''
})

const { t } = useI18n()
const labels = computed(() => ({
  title: t('views.admin.library.EditsList.title')
}))
</script>

<template>
  <Header
    align-left
    no-items
    :h1="t('views.admin.library.EditsList.header.edits')"
  />
  <edits-card-list
    :update-url="true"
    :default-query="defaultQuery"
  />
</template>
