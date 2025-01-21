<script setup lang="ts">
import { computed } from 'vue'
import Link from '~/components/ui/Link.vue'
import Layout from '~/components/ui/Layout.vue'

interface Props {
  label?: string
  value?: string | number
  link?: {
    name: string
    params: Record<string, string | number>
  }
  truncate?: number
  isFirst?: boolean
  isLast?: boolean
  pointer?: boolean
  customContent?: boolean
  columns?: number
}

const props = withDefaults(defineProps<Props>(), {
  truncate: 0,
  isFirst: false,
  isLast: false,
  link: () => undefined,
  pointer: false,
  customContent: false,
  label: '',
  value: '',
  columns: 1
})

const displayValue = computed(() => {
  const val = String(props.value)
  return props.truncate && val.length > props.truncate
    ? val.slice(0, props.truncate) + '...'
    : val
})
</script>

<template>
  <Layout
    v-for="columnIndex in columns"
    :key="columnIndex"
    stack
    style="flex: 1;"
    class="activity-column"
  >
    <div
      class="funkwhale activity"
      :class="{
        'first-item': isFirst,
        'last-item': isLast,
        'with-pointer': pointer
      }"
    >
      <div class="activity-content">
        <!-- Default content -->
        <template v-if="!customContent">
          <div class="detail-row">
            <div
              v-if="label"
              class="detail-label"
            >
              {{ label }}
            </div>
            <div class="detail-value">
              <template v-if="link">
                <Link
                  :to="link"
                  force-underline
                >
                  {{ displayValue }}
                </Link>
              </template>
              <template v-else>
                {{ displayValue }}
              </template>
            </div>
          </div>
        </template>

        <!-- Custom content slot -->
        <slot
          v-else
          :columnIndex="columnIndex - 1"
        />
      </div>
    </div>
  </Layout>
</template>

<style lang="scss">
@import './activity.scss'
</style>
