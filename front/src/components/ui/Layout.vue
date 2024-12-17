<script setup lang="ts">
import { useCssModule } from 'vue'

const props = defineProps<
  { columnWidth?: number, noGap?:true }
  & { [P in "stack" | "grid" | "flex" | "columns"]?: true }
  & { [C in "nav" | "aside" | "header" | "footer" | "main"]?:true }>()
const classes = useCssModule()
const columnWidth = props.columnWidth ?? 320
</script>

<template>
  <component
    :is="props.nav ? 'nav' : props.aside ? 'aside' : props.header ? 'header' : props.footer ? 'footer' : props.main ? 'main' : 'div'"
    :class="[
    classes.layout,
    noGap || classes.gap,
    props.grid ? classes.grid
      : props.flex ? classes.flex
        : props.columns? classes.columns
          : classes.stack
  ]">
    <slot />
</component>
</template>

<style module>
.layout{
  transition:gap .15s;
  /* Override --gap with your preferred value */
  &.gap {
    gap: var(--gap, 32px);
  }
  &:not(.gap) {
    gap: 0;
  }
  /* Growth */
  &:has(:global(>.grow)){
    >:not(:global(.grow)){
      flex-grow:0;
    }
  }
  &.columns{
    column-count: auto;
    column-width: calc(v-bind(columnWidth) * 1px);
    display: block;
    column-rule: 1px solid var(--border-color);
  }
  &.grid {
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

  &.stack {
    display: flex;
    flex-direction: column;
    height:100%;
  }

  &.flex {
    display: flex;
    flex-direction: row;
    flex-wrap: wrap;
  }

}
</style>
