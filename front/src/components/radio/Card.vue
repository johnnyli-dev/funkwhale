<script setup lang="ts">
import { usePastel } from '~/composables/colors'
import { FwCard, FwPlayButton } from '~/components'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import type { PastelProps } from '~/types/common-props'
import type { Radio } from '~/types/models'

const { t } = useI18n()

interface Props {
  radio: Radio
  small?: boolean
}

const play = defineEmit<[radio: Radio]>()
const props = defineProps<Props & PastelProps>()

const pastel = usePastel(() => props.color)

let navigate = () => {}

if (import.meta.env.PROD) {
  const router = useRouter()
  navigate = () => router.push({ name: 'library.radios.detail', params: { id: props.radio.id } })
}
</script>

<template>
  <fw-card
    :title="radio.name"
    :class="pastel"
    @click="navigate"
    class="radio-card"
  >
    <template #image>
      <div class="cover-name">
        {{ t('vui.radio') }}
      </div>
    </template>

    <fw-play-button @play="play(props.radio)" />

    <div
      v-if="!small"
      class="radio-description"
    >
      {{ radio.description }}
    </div>
  </fw-card>
</template>

<style lang="scss">
@import './style.scss'
</style>
