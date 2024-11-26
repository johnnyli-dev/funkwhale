<script setup lang="ts">
import { useCssModule } from 'vue'

const props = defineProps<{ [P in "stack" | "grid" | "flex"]?: true } & { columnWidth?: number }>()
const classes = useCssModule()
const columnWidth = props.columnWidth ?? 320
</script>

<template>
  <div :class="[
    classes.gap,
    props.grid ? classes.grid
      : props.flex ? classes.flex
        : classes.stack
  ]">
    <slot />
  </div>
</template>

<style module>
/* Override --gap with your preferred value */
.gap {
  gap: var(--gap, 32px);
}

.grid {
  display: grid;
  grid-template-columns:
    repeat(auto-fit, minmax(calc(v-bind(columnWidth) * 1px), min-content));
  grid-auto-flow: row dense;

  :global(>.span-2-rows) {
    grid-row: span 2;
    height: auto;
    --height: auto;
  }

  :global(>.span-3-rows) {
    grid-row: span 3;
    height: auto;
    --height: auto;
  }

  :global(>.span-4-rows) {
    grid-row: span 4;
    height: auto;
    --height: auto;

  }

  :global(>.span-2-columns) {
    grid-column: span 2;
    width: auto;
    --width: auto;
  }

  :global(>.span-3-columns) {
    grid-column: span 3;
    width: auto;
    --width: auto;
  }

  :global(>.span-4-columns) {
    grid-column: span 4;
    width: auto;
    --width: auto;
  }
}

.stack {
  display: flex;
  flex-direction: column;
}

.flex {
  display: flex;
  flex-direction: row;
  flex-wrap: wrap;
}
</style>
