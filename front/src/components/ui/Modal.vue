<script setup lang="ts">
import { type ColorProps, type DefaultProps, propsToColor } from '~/composables/colors';
import { watchEffect } from 'vue';
import onKeyboardShortcut from '~/composables/onKeyboardShortcut';

import Button from '~/components/ui/Button.vue'
import Spacer from '~/components/ui/layout/Spacer.vue'

const { title, overPopover = false, ...colorProps } = defineProps<{
  title:string,
  overPopover?:true
} & (ColorProps | DefaultProps) >()
const isOpen = defineModel<boolean>({ default:false })

watchEffect(() =>
  isOpen.value ?
    document.querySelector('#app')?.setAttribute('inert', 'true') : document.querySelector('#app')?.removeAttribute('inert')
  )

onKeyboardShortcut('escape', () => isOpen.value = false)

// TODO:
// When overflowing content: Add inset shadow to indicate scrollability
// - [ ] Add aria role to inform screenreaders
</script>

<template>
  <Teleport to="body">
    <Transition mode="out-in">
      <div v-if="isOpen"
        @click.exact.stop="isOpen = false"
        class="funkwhale overlay"
      >
        <div @click.stop
          class="funkwhale modal raised"
          :class="[$slots.alert && 'has-alert', overPopover && 'over-popover']"
          v-bind="propsToColor(colorProps)"
        >
          <h2>
            {{ title }}
            <Button icon="bi-x-lg" ghost @click="isOpen = false" />
          </h2>

          <div class="modal-content">
            <Transition>
              <div v-if="$slots.alert" class="alert-container">
                <div>
                  <slot name="alert" />
                </div>
              </div>
            </Transition>

            <slot />
          </div>
          <div v-if="$slots.actions" class="modal-actions">
            <slot name="actions" />
          </div>
          <Spacer :size="64" v-else />
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style lang="scss">
@import './modal.scss'
</style>
