<script setup lang="ts">
import DOMPurify from 'dompurify'
import { computed, h } from 'vue'

const as = defineProp<string>('as', { default: 'div' })
const rawHtml = defineProp<string>('html', { required: true })

DOMPurify.addHook('afterSanitizeAttributes', (node) => {
  // set all elements owning target to target=_blank
  if ('target' in node) {
    node.setAttribute('target', '_blank')
  }
})

const html = computed(() => DOMPurify.sanitize(rawHtml.value))
defineRender(() => h(as.value, { innerHTML: html.value }))
</script>
