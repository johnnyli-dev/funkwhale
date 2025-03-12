<script setup lang="ts">
import { ref, watch, nextTick, computed } from 'vue'
import { type ColorProps, type PastelProps, type VariantProps, type RaisedProps, color } from '~/composables/color'

import Layout from './Layout.vue'
import Button from './Button.vue'
import Input from './Input.vue'
import Popover from './Popover.vue'
import PopoverItem from './popover/PopoverItem.vue'

/* Event */

const emit = defineEmits<{
  changed: []
}>()

/* Model */

const props = defineProps<{
  noUnderline?:true
} & (PastelProps | ColorProps)
  & VariantProps
  & RaisedProps
>()

type Item = { type: 'custom' | 'preset', label: string }

const model = defineModel<{
  current: Item,
  others: Item[]
}>()

const isEditing = ref<boolean>(false)

let previousValue: Item | undefined

let previouslyFocusedElement: Element | null

watch(isEditing, (isTrue, wasTrue) => {
  if (!model.value) return
  // Cache the previous value, in case the user cancels later
  if (isTrue && !wasTrue) {
    previousValue = { ...model.value.current }
    if (model.value.current.type === 'preset') {
      model.value.others.push({...model.value.current})
      model.value.current.type = 'custom'
    }
  // Shift focus between the input and the previously focused element
    previouslyFocusedElement = document.activeElement
  } else if (wasTrue && !isTrue) {
    nextTick(() => (previouslyFocusedElement as HTMLElement)?.focus())

    const matchInOthers
      = model.value?.others.find(({ label })=>label === model.value?.current.label.trim())

    if (matchInOthers) {
      model.value.current = { ...matchInOthers }
    }
    model.value.others = model.value.others.filter(({ label }) => label !== model.value?.current.label)

    emit('changed')
  }
})


/* Update */

const clicked = () => {
  if (!model.value) return
  if (!isEditing.value) {
    isEditing.value = true
  }
}

const pressedKey = (e: KeyboardEvent) => {
  if (!model.value) return

  // confirm or cancel
  switch (e.key) {
    case "Enter":
    case "Tab":
    case "ArrowLeft":
    case "ArrowRight":
    case "Space":
    case ",":
    case " ":
      confirmed(); break;
    case "Escape":
      canceled(); break;
  }
}

const canceled = () => {
  if (!previousValue || !model.value) return

  const matchInOthers
    = model.value?.others.find(({ label })=>label === model.value?.current.label.trim())

  // Reset current label
  model.value.current
    = matchInOthers
    || {...previousValue}

  // Close dropdown
  isEditing.value = false
}

const confirmed = () => {
  if (!previousValue || !model.value) return;

  const matchInOthers
    = model.value?.others.find(({ label })=>label === model.value?.current.label.trim())

  // Use the best match; otherwise the current input, sanitized
  model.value.current
    = matchInOthers
      || match.value
      || { ...model.value.current,
        label : model.value.current.label.replace(',', '').replace(' ', '').trim()
      }

  // Close dropdown
  isEditing.value = false
}

const sortedOthers = computed(()=>
  model.value
    ? model.value.others.map((item) =>
      item.label.toLowerCase().includes(model.value?.current.label.toLowerCase() || '')
        ? [item.label.length - (model.value?.current.label.length || 0), item] as const
        : [99, item] as const
    )
    .sort(([deltaA, a], [deltaB, b]) =>
      deltaA - deltaB
    )
    .map(([delta, item], index) =>
      index===0 && delta < 99 && model.value && model.value.current.label.length>0 &&  model.value.current.label !== previousValue?.label
        ? [-1, item] as const /* It's a match */
        : [delta, item] as const /* It's not a match */
      )
    : []
)

const match = computed(()=>
  sortedOthers.value.at(0)?.[0] === -1
    ? sortedOthers.value.at(0)?.[1]
    : undefined
)

const other = computed(() => (option: Item) => (
  {
    item: {
      onClick: () => {
        if (!model.value) return;
        model.value = {
          current: { ...option, type: 'custom' },
          others: [...(
              model.value.current.label.trim() === '' || model.value.others.find(({ label })=>label === model.value?.current.label.trim())
                ? []
                : [{ ...model.value.current }]
            ), ...model.value.others.filter(
              ({ label, type }) => label !== option.label || type === 'preset'
            )]
        }
        isEditing.value = false
      },
      isMatch: match.value?.label === option.label,
      isSame: option.label === model.value?.current.label
    },
    action: option.type === 'custom'
      ? {
        title: 'Delete custom',
        icon: 'bi-trash',
        onClick: () => {
          if (!model.value) return;
          model.value = {
            ...model.value,
            others: model.value.others.filter(({ label }) => label !== option.label)
          }
        }
      }
    : undefined
  } as const
))

const current = computed(() => (
  !model.value
    ? undefined
    : model.value.current.label === '' && previousValue?.label !== ''
      ? {
        attributes: {
          title: `Reset to ${previousValue?.label || model.value.current}`,
          icon: 'bi-arrow-counterclockwise'
        },
        onClick: () => {
          if (!model.value) return;
          model.value = {
            ...model.value,
            current: previousValue || model.value.current
          }
        }
      } as const
    : model.value.current.label === previousValue?.label && model.value.current.type==='custom' && !model.value?.others.find(({ label })=>label === model.value?.current.label.trim()) && model.value.current.label !== ''
      ? {
        attributes: {
          title: `Delete ${model.value.current.label}`,
          icon: 'bi-trash',
          destructive: true
        },
        onClick: () => {
          if (!model.value) return;
          model.value.current.label = ''
          isEditing.value = false
        }
      } as const
      : model.value.current.label !== match.value?.label && model.value.current.type === 'custom' && model.value.current.label.trim() !== '' && !model.value?.others.find(({ label })=>label === model.value?.current.label.trim())
      ? {
        attributes: {
          title: `Add ${model.value.current.label}`,
          icon: 'bi-plus',
          'aria-pressed': !match.value,
          primary: true
        },
        onClick: () => {
          if (!model.value
            || model.value.others.find(({ label })=>label === model.value?.current.label.trim())
          ) return
          model.value.others.push({...model.value.current})
        }
      } as const
      : undefined
    ))

</script>

<template>
  <button
    :class="['funkwhale', $style.pill, props.noUnderline && $style['no-underline']]"
    type="button"
    @click="clicked"
  >
    <Layout
      flex
      no-wrap
      gap-4
      :class="$style.container"
      v-bind="color(props, ['solid', 'interactive', 'secondary'])()"
    >
      <!-- Image -->
      <div
        v-if="!!$slots.image"
        :class="$style['pill-image']"
      >
        <slot name="image" />
      </div>

      <!-- Preset content -->
      <div :class="$style['pill-content']">
        <slot />
        {{ model?.current?.label }} &ZeroWidthSpace;
        <Popover
          v-if="model"
          v-model="isEditing"
        >
          <div />
          <template #items>
            <!-- Current item -->

            <PopoverItem>
              <Input
                v-model="model.current.label"
                autofocus
                low-height
                :class="$style.input"
                @keydown.enter.stop.prevent="pressedKey"
                @keydown="pressedKey"
              />
              <template #after>
                <Button
                  v-if="current"
                  ghost
                  v-bind="current?.attributes"
                  square-small
                  style="border-radius: 4px;"
                  :class="$style['input-delete-button']"
                  @click.stop.prevent="current?.onClick"
                />
              </template>
            </PopoverItem>
            <hr>

            <!-- Other items, Sorted by matchingness -->

            <PopoverItem
              v-for="[, option] in sortedOthers"
              :key="option.label"
              :aria-pressed="other(option).item.isMatch || other(option).item.isSame || undefined"
              @click.stop.prevent="other(option).item.onClick"
            >
              <span :class="other(option).item.isMatch && $style.match">
                {{ option.label }}
              </span>
              <template #after>
                <Button
                  v-if="other(option).action"
                  round
                  ghost
                  square-small
                  destructive
                  :title="other(option).action?.title"
                  :icon="other(option).action?.icon"
                  @click.stop.prevent="other(option).action?.onClick"
                />
              </template>
            </PopoverItem>

            <hr>

            <PopoverItem
              @click.stop.prevent="canceled"
            >
              Cancel
            </PopoverItem>
          </template>
        </Popover>
      </div>

      <!-- Action -->
      <label
        v-if="!!$slots.action"
        :class="$style['pill-action']"
      >
        <slot name="action" />
      </label>
    </Layout>
  </button>
</template>

<style module lang="scss">
  .pill {
    position: relative;
    display: block;
    appearance: none;
    background: transparent;
    outline: transparent;

    font-size: 12px;
    line-height: 16px;

    border-radius: 100vh;

    // Negative margins for increased interactive area; visual correction for rounded shape
    margin: -5px -7px;
    padding: 5px;

    border-radius: 100vh;

    width: fit-content;

    > .container {

      border-radius: inherit;

      > .pill-content {
        // 1px border
        padding: 4px 9px;
        white-space: nowrap;
        min-width: 56px;
        border-radius: inherit;

        //Works as anchor point for popup
        position: relative;

        &input {
          min-width: 44px; flex-basis: 44px;
        }

        &:focus-visible, &:focus {
          outline: 1px solid var(--focus-ring-color);
          outline-offset: 2px;
        }

        &:has(+.pill-action) {
          margin-right: -26px;
          padding-right: 26px;
        }
      }

      > .pill-image {
        position: relative;
        border-radius: inherit;
        overflow: hidden;
        height: 26px;
        aspect-ratio: 1;
        align-content: center;

        > * {
          height: 100%;
          width: 100%;
        }

        > i.bi {
          font-size: 18px;
        }

        > img {
          object-fit: cover;
        }
      }

      > .pill-action {
        position: relative;
        width: 44px;
        height: 44px;
        padding: 9px;
        margin: -9px;
        aspect-ratio: 1;
        border-radius: inherit;
        overflow: hidden;
        align-content: center;
        flex-shrink:0;

        > * {
          height: 100% !important;
          width: 100% !important;
          padding: 0 !important;
        }
      }

    }

    &:hover:not(.no-underline) {
      text-decoration: underline;
    }

    &[disabled] {
      font-weight: normal;
      cursor: default;
    }

    &.is-focused,
    &:focus {
      box-shadow: none !important;
    }
  }
  .input {
    // Position the input label within a 40px high popover item
    margin: -4px -16px;
    position: relative;
    top: -4px;
    &:has(+* .input-delete-button:hover) input{
      background: var(--background-color);
      color: var(--disabled-color) !important;
    }
  }
</style>
