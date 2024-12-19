<script setup lang="ts">
const props = defineProps<{
  columnWidth?: number,
  noGap?:true,
  noRule?:true
}
  & { [P in "stack" | "grid" | "flex" | "columns"]?: true }
  & { [C in "nav" | "aside" | "header" | "footer" | "main"]?:true }>()
const columnWidth = props.columnWidth ?? 320
</script>

<template>
  <component
    :is="props.nav ? 'nav' : props.aside ? 'aside' : props.header ? 'header' : props.footer ? 'footer' : props.main ? 'main' : 'div'"
    :class="[
    $style.layout,
    noGap || $style.gap,
    props.grid ? $style.grid
      : props.flex ? $style.flex
        : props.columns? $style.columns
          : $style.stack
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
    column-rule: 1px solid v-bind("noRule ? 'transparent' : 'var(--border-color)'");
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
  }

  &.flex {
    display: flex;
    flex-direction: row;
    flex-wrap: wrap;
  }

}
</style>
