<script setup lang="ts">
import type { EditObject, EditObjectType } from '~/composables/moderation/useEditConfigs'
import type { BackendError, License, ReviewState } from '~/types'

import { computed, reactive, ref } from 'vue'
import { isEqual, clone } from 'lodash-es'
import { useI18n } from 'vue-i18n'
import { useStore } from '~/store'

import axios from 'axios'

import AttachmentInput from '~/components/common/AttachmentInput.vue'
import useEditConfigs from '~/composables/moderation/useEditConfigs'
import TagsSelector from '~/components/library/TagsSelector.vue'
import EditList from '~/components/library/EditList.vue'
import EditCard from '~/components/library/EditCard.vue'
import Layout from '~/components/ui/Layout.vue'
import Button from '~/components/ui/Button.vue'
import Link from '~/components/ui/Link.vue'
import Section from '~/components/ui/Section.vue'
import Spacer from '~/components/ui/Spacer.vue'
import Input from '~/components/ui/Input.vue'
import Textarea from "~/components/ui/Textarea.vue"
import Pills from "~/components/ui/Pills.vue"
import Alert from "~/components/ui/Alert.vue"

interface Props {
  objectType: EditObjectType
  object: EditObject
  licenses?: License[]
}

const props = withDefaults(defineProps<Props>(), {
  licenses: () => []
})

const { t } = useI18n()
const configs = useEditConfigs()
const store = useStore()

const config = computed(() => configs[props.objectType])
const currentState = computed(() => config.value.fields.reduce((state: ReviewState, field) => {
  state[field.id] = { value: field.getValue(props.object) }
  return state
}, {}))

const canEdit = computed(() => {
  if (!store.state.auth.authenticated) return false

  const isOwner = props.object.attributed_to
    && store.state.auth.fullUsername === props.object.attributed_to.full_username

  return isOwner || store.state.auth.availablePermissions.library
})

const labels = computed(() => ({
  summaryPlaceholder: t('components.library.EditForm.placeholder.summary')
}))

const mutationsUrl = computed(() => props.objectType === 'track'
  ? `tracks/${props.object.id}/mutations/`
  : props.objectType === 'album'
    ? `albums/${props.object.id}/mutations/`
    : props.objectType === 'artist'
      ? `artists/${props.object.id}/mutations/`
      : ''
)

const mutationPayload = computed(() => {
  const changedFields = config.value.fields.filter(f => {
    return !isEqual(values[f.id], initialValues[f.id])
  })

  if (changedFields.length === 0) {
    return {}
  }

  const data = {
    type: 'update',
    payload: {} as Record<string, unknown>,
    summary: summary.value
  }

  for (const field of changedFields) {
    data.payload[field.id] = values[field.id]
  }

  return data
})

const showPendingReview = ref(true)
const editListFilters = computed(() => showPendingReview.value
  ? { is_approved: 'null' }
  : {}
)

const values = reactive({} as Record<string, any>)
const initialValues = reactive({} as Record<string, any>)
for (const { id, getValue } of config.value.fields) {
  values[id] = clone(getValue(props.object))
  initialValues[id] = clone(values[id])
}

const submittedMutation = ref()
const summary = ref('')

const errors = ref([] as string[])
const isLoading = ref(false)
const submit = async () => {
  const url = mutationsUrl.value
  if (!url) return

  isLoading.value = true
  errors.value = []

  try {
    const response = await axios.post(url, {
      ...mutationPayload.value,
      is_approved: canEdit.value
        ? true
        : undefined
    })

    submittedMutation.value = response.data
  } catch (error) {
    errors.value = (error as BackendError).backendErrors
  }

  isLoading.value = false
}

const fieldValuesChanged = (fieldId: string) => {
  return !isEqual(values[fieldId], initialValues[fieldId])
}

const resetField = (fieldId: string) => {
  values[fieldId] = clone(initialValues[fieldId])
}
</script>

<template>
  <Alert green v-if="submittedMutation">
      <h4 class="header">
        {{ t('components.library.EditForm.header.success') }}
      </h4>
    <edit-card
      :obj="submittedMutation"
      :current-state="currentState"
    />
    <Link
      solid primary
      @click.prevent="submittedMutation = null"
    >
      {{ t('components.library.EditForm.button.new') }}
    </Link>
  </Alert>
  <div v-else>
    <edit-list
      :filters="editListFilters"
      :url="mutationsUrl"
      :obj="object"
      :current-state="currentState"
    >
      <div>
      <!--TODO: Use Section component with conditional headlines and action buttons-->
        <template v-if="showPendingReview">
          {{ t('components.library.EditForm.header.unreviewed') }}
          <button
            class="ui tiny basic right floated button"
            @click.prevent="showPendingReview = false"
          >
            {{ t('components.library.EditForm.button.showAll') }}
          </button>
        </template>
        <template v-else>
          {{ t('components.library.EditForm.header.recentEdits') }}
          <button
            class="ui tiny basic right floated button"
            @click.prevent="showPendingReview = true"
          >
            {{ t('components.library.EditForm.button.showUnreviewed') }}
          </button>
        </template>
      </div>
      <template #empty-state>
        <empty-state>
          {{ t('components.library.EditForm.empty.suggestEdit') }}
        </empty-state>
      </template>
    </edit-list>
    <Layout form
      @submit.prevent="submit()"
    >
      <div class="ui hidden divider" />
      <Alert red
        v-if="errors.length > 0"
        role="alert"
      >
        <h4 class="header">
          {{ t('components.library.EditForm.header.failure') }}
        </h4>
        <ul class="list">
          <li
            v-for="(error, key) in errors"
            :key="key"
          >
            {{ error }}
          </li>
        </ul>
      </Alert>
      <Alert red
        v-if="!canEdit"
      >
        {{ t('components.library.EditForm.message.noPermission') }}
      </Alert>
      <template v-if="values">
        <div
          v-for="fieldConfig in config.fields"
          :key="fieldConfig.id"
          class="ui field"
        >
          <template v-if="fieldConfig.type === 'text'">
            <Spacer :size="64"/>
            <Input
              :id="fieldConfig.id"
              v-model="values[fieldConfig.id]"
              :type="fieldConfig.inputType || 'text'"
              :required="fieldConfig.required"
              :name="fieldConfig.id"
              :label="fieldConfig.label"
            />
          </template>
          <template v-else-if="fieldConfig.type === 'license'">
            <label :for="fieldConfig.id">{{ fieldConfig.label }}</label>

            <select
              :id="fieldConfig.id"
              ref="license"
              v-model="values[fieldConfig.id]"
              :required="fieldConfig.required"
              class="ui fluid search dropdown"
            >
              <option :value="null">
                {{ t('components.library.EditForm.notApplicable') }}
              </option>
              <option
                v-for="{ code, name } in licenses"
                :key="code"
                :value="code"
              >
                {{ name }}
              </option>
            </select>
            <Button
              tiny
              icon="bi-x"
              form="noop"
              @click.prevent="values[fieldConfig.id] = null"
            >
              {{ t('components.library.EditForm.button.clear') }}
            </Button>
          </template>
          <template v-else-if="fieldConfig.type === 'content'">
            <label :for="fieldConfig.id">{{ fieldConfig.label }}</label>
            <content-form
              v-model="values[fieldConfig.id].text"
              :field-id="fieldConfig.id"
              :rows="3"
            />
          </template>
          <!-- TODO: Style Attachment Input -->
          <template v-else-if="fieldConfig.type === 'attachment'">
            <Spacer />
            <attachment-input
              :id="fieldConfig.id"
              v-model="values[fieldConfig.id]"
              :initial-value="initialValues[fieldConfig.id]"
              :required="fieldConfig.required"
              :name="fieldConfig.id"
              @delete="values[fieldConfig.id] = initialValues[fieldConfig.id]"
            >
              <span>{{ fieldConfig.label }}</span>
            </attachment-input>
          </template>
          <template v-else-if="fieldConfig.type === 'tags'">
          <Spacer/>
            <Pills
              :id="fieldConfig.id"
              :label="fieldConfig.label"
              ref="tags"
              v-model="values[fieldConfig.id]"
              required="fieldConfig.required"
            >
            <Button
              class="ui tiny basic left floated button"
              icon="bi-x"
              form="noop"
              @click.prevent="values[fieldConfig.id] = []"
            >
              {{ t('components.library.EditForm.button.clear') }}
            </Button>
          </Pills>
          </template>
          <div v-if="fieldValuesChanged(fieldConfig.id)">
            <Button
              tiny
              alignSelf="end"
              icon="bi-arrow-counterclockwise"
              form="noop"
              @click.prevent="resetField(fieldConfig.id)"
            >
              {{ t('components.library.EditForm.button.reset') }}
            </Button>
          </div>
        </div>
      </template>
      <Spacer/>
      <Textarea
        id="change-summary"
        v-model="summary"
        name="change-summary"
        rows="3"
        :label="t('components.library.EditForm.label.summary')"
        :placeholder="labels.summaryPlaceholder"
      />
      <Button
        v-if="objectType === 'track'"
        :to="{name: 'library.tracks.detail', params: {id: object.id }}"
      >
        {{ t('components.library.EditForm.button.cancel') }}
      </Button>
      <Button
        :class="['ui', 'right', 'floated', 'success', 'button']"
        :isLoading="isLoading"
        primary
        type="submit"
        :disabled="isLoading || !mutationPayload"
      >
        <span v-if="canEdit">
          {{ t('components.library.EditForm.button.submit') }}
        </span>
        <span v-else>
          {{ t('components.library.EditForm.button.suggest') }}
        </span>
      </Button>
    </Layout>
  </div>
</template>
