<script setup lang="ts">
import type { ImportStatus } from '~/types'

import { compileTokens } from '~/utils/search'
import { humanSize } from '~/utils/filters'
import { computed, ref } from 'vue'

import useErrorHandler from '~/composables/useErrorHandler'

import axios from 'axios'
import { useI18n } from 'vue-i18n'

import DangerousButton from '~/components/common/DangerousButton.vue'

import Alert from '~/components/ui/Alert.vue'
import Section from '~/components/ui/Section.vue'
import Layout from '~/components/ui/Layout.vue'
import Link from '~/components/ui/Link.vue'
import Spacer from '~/components/ui/Spacer.vue'

const { t } = useI18n()

const quotaStatus = ref()
const progress = computed(() => !quotaStatus.value
  ? 0
  : Math.min(quotaStatus.value.current * 100 / quotaStatus.value.max, 100)
)

const isLoading = ref(false)
const fetchData = async () => {
  isLoading.value = true

  try {
    const response = await axios.get('users/me/')
    quotaStatus.value = response.data.quota_status
  } catch (error) {
    useErrorHandler(error as Error)
  }

  isLoading.value = false
}

fetchData()

const purge = async (status: ImportStatus) => {
  try {
    await axios.post('uploads/action/', {
      action: 'delete',
      objects: 'all',
      filters: { import_status: status }
    })

    fetchData()
  } catch (error) {
    useErrorHandler(error as Error)
  }
}

const purgeSkippedFiles = () => purge('skipped')
const purgePendingFiles = () => purge('pending')
const purgeErroredFiles = () => purge('errored')
</script>

<template>
  <Section
    :h3="t('views.content.libraries.Quota.header.currentUsage')"
  >
    <div
      v-if="isLoading"
      :class="['ui', {'active': isLoading}, 'inverted', 'dimmer']"
    >
      <div class="ui text loader">
        {{ t('views.content.libraries.Quota.loading.currentUsage') }}
      </div>
    </div>
    <Alert
      data-percent="progress"
      :green="progress < 60"
      :yellow="progress >= 60 && progress < 96"
      :red="progress >= 95"
    >
      <div
        class="bar"
        :style="{width: `${progress}%`}"
      >
        <div class="progress">
          {{ t('views.content.libraries.Quota.label.percentUsed', {progress: progress}) }}
        </div>
      </div>
      <div
        v-if="quotaStatus"
        class="label"
      >
        {{ t('views.content.libraries.Quota.label.currentUsage', {max: humanSize(quotaStatus.max * 1000 * 1000), currentAmount: humanSize(quotaStatus.current * 1000 * 1000)}) }}
      </div>
    </Alert>
    <Layout
      v-if="quotaStatus"
      flex
    >
      <Alert
        v-if="quotaStatus.pending > 0"
        yellow
      >
        <div class="statistic">
          <div class="value">
            {{ humanSize(quotaStatus.pending * 1000 * 1000) }}
          </div>
          <div class="label">
            {{ t('views.content.libraries.Quota.label.pending') }}
          </div>
        </div>
        <Spacer />
        <Layout flex>
          <Link
            primary
            solid
            low-height
            :to="{name: 'content.libraries.files', query: {q: compileTokens([{field: 'status', value: 'pending'}])}}"
          >
            {{ t('views.content.libraries.Quota.link.viewFiles') }}
          </Link>

          <dangerous-button
            low-height
            :action="purgePendingFiles"
            :title="t('views.content.libraries.Quota.modal.purgePending.header')"
          >
            {{ t('views.content.libraries.Quota.button.purge') }}
            <template #modal-content>
              {{ t('views.content.libraries.Quota.modal.purgePending.content.description') }}
            </template>
            <template #modal-confirm>
              {{ t('views.content.libraries.Quota.button.purge') }}
            </template>
          </dangerous-button>
        </Layout>
      </Alert>
      <Alert
        v-if="quotaStatus.skipped > 0"
        yellow
      >
        <div class="ui tiny statistic">
          <div class="value">
            {{ humanSize(quotaStatus.skipped * 1000 * 1000) }}
          </div>
          <div class="label">
            {{ t('views.content.libraries.Quota.label.skipped') }}
          </div>
        </div>
        <Spacer />
        <Layout flex>
          <Link
            primary
            solid
            low-height
            :to="{name: 'content.libraries.files', query: {q: compileTokens([{field: 'status', value: 'skipped'}])}}"
          >
            {{ t('views.content.libraries.Quota.link.viewFiles') }}
          </Link>
          <dangerous-button
            low-height
            :action="purgeSkippedFiles"
            :title="t('views.content.libraries.Quota.modal.purgeSkipped.header')"
          >
            {{ t('views.content.libraries.Quota.button.purge') }}
            <template #modal-content>
              {{ t('views.content.libraries.Quota.modal.purgeSkipped.content.description') }}
            </template>
            <template #modal-confirm>
              {{ t('views.content.libraries.Quota.button.purge') }}
            </template>
          </dangerous-button>
        </Layout>
      </Alert>
      <Alert
        v-if="quotaStatus.errored > 0"
        red
      >
        <div class="ui tiny danger statistic">
          <div class="value">
            {{ humanSize(quotaStatus.errored * 1000 * 1000) }}
          </div>
          <div class="label">
            {{ t('views.content.libraries.Quota.label.errored') }}
          </div>
        </div>
        <Spacer />
        <Layout flex>
          <Link
            primary
            solid
            low-height
            :to="{name: 'content.libraries.files', query: {q: compileTokens([{field: 'status', value: 'errored'}])}}"
          >
            {{ t('views.content.libraries.Quota.link.viewFiles') }}
          </Link>
          <dangerous-button
            low-height
            :action="purgeErroredFiles"
            :title="t('views.content.libraries.Quota.modal.purgeErrored.header')"
          >
            {{ t('views.content.libraries.Quota.button.purge') }}
            <template #modal-content>
              {{ t('views.content.libraries.Quota.modal.purgeErrored.content.description') }}
            </template>
            <template #modal-confirm>
              {{ t('views.content.libraries.Quota.button.purge') }}
            </template>
          </dangerous-button>
        </Layout>
      </Alert>
    </Layout>
  </Section>
</template>
