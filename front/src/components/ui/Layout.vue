<script setup lang="ts">
const props = defineProps<{
  columnWidth?: number,
  noGap?:true,
  noRule?:true,
  noWrap?:true
}
  & { [P in "stack" | "grid" | "flex" | "columns" | "row" | "page"]?: true | string }
  & { [C in "nav" | "aside" | "header" | "footer" | "main" | "label" | "form" | "h1" | "h2" | "h3" | "h4" | "h5"]?:true }>()

  const columnWidth = props.columnWidth ?? 46

</script>

<template>
<component
  :is="props.nav ? 'nav' : props.aside ? 'aside' : props.header ? 'header' : props.footer ? 'footer' : props.main ? 'main' : props.label ? 'label' : props.form ? 'form' : props.h1? 'h1' : props.h2? 'h2' : props.h3? 'h3' : props.h4? 'h4' : props.h5? 'h5' : 'div'"
  :class="[
  $style.layout,
  noGap || $style.gap,
  noWrap || $style.wrap,
  props.grid ? $style[props.grid===true ? 'grid' : 'grid-custom']
    : props.flex ? $style.flex
      : props.columns? $style.columns
        : $style.stack
]">
  <slot />
</component>
</template>

<style module>
.layout{
  transition:all .15s;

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

  /* Layout strategy */

  &.columns {
    column-count: auto;
    column-width: calc(v-bind(columnWidth) * 1px);
    display: block;
    column-rule: 1px solid v-bind("noRule ? 'transparent' : 'var(--border-color)'");
  }

  &.grid {
    display: grid;
    grid-template-columns:
      repeat(auto-fit, calc(v-bind(columnWidth) * 1px));
    grid-auto-flow: row dense;
    place-content: center; /* If the grid has a fixed size smaller than its container, center it */
  }

  &.grid-custom {
    display: grid;
    grid: v-bind("props.grid");
    grid-auto-flow: row dense;
    place-content: center; /* If the grid has a fixed size smaller than its container, center it */
  }

  &.stack {
    display: flex;
    flex-direction: column;
  }

  &.flex {
    display: flex;
    flex-direction: row;
    flex-wrap: v-bind('props.noWrap ? "nowrap" : "wrap"');
  }

}
</style>
