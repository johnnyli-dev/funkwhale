<script setup>
import Input from "~/components/ui/Input.vue"
import Button from "~/components/ui/Button.vue"
import Layout from "~/components/ui/Layout.vue"
import Spacer from "~/components/ui/layout/Spacer.vue"
</script>

# Input

Inputs are areas in which users can enter information. In Funkwhale, these mostly take the form of search fields.

| Prop            | Data type | Required? | Description                                                                 |
| --------------- | --------- | --------- | --------------------------------------------------------------------------- |
| `placeholder`   | String    | No        | The placeholder text that appears when the input is empty.                  |
| `icon`          | String    | No        | The [Bootstrap icon](https://icons.getbootstrap.com/) to show on the input. |
| `v-model:value` | String    | Yes       | The text entered in the input.                                              |

## Input model

You can link a user's input to form data by referencing the data in a `v-model` directive.

```vue-html{2}
<Input v-model="value" placeholder="Search" />
```

<Input placeholder="Search" />

## Input icons

Add a [Bootstrap icon](https://icons.getbootstrap.com/) to an input to make its purpose more visually clear.

```vue-html{3}
<Input v-model="value" icon="bi-search" placeholder="Search" />
```

<Input icon="bi-search" placeholder="Search" />

## Label slot

```vue-html{2-4}
<Input>
  <template #label>
    User name
  </template>
</Input>
```

<Input>
  <template #label>
    User name
  </template>
</Input>

If you just have a string, we have a convenience prop, so instead you can write:

```vue-html
<Input label="User name" />
```

<Input label="User name" />

## Input-right slot

You can add a template on the right-hand side of the input to guide the user's input.

```vue-html{2-4}
<Input v-model="value" placeholder="Search">
  <template #input-right>
    suffix
  </template>
</Input>
```

<Input placeholder="Search">
  <template #input-right>
    suffix
  </template>
</Input>

## Presets

### Search

```vue-html
<Input search />
```

<Input search />

### Password

```vue-html
<Layout flex no-gap style="align-items:flex-end">
  <Spacer v
    :size="80"
    style="align-self: baseline;"
  />
  <Input>
    <template #label>
      User name
    </template>
  </Input>
</Layout>
<Layout flex no-gap style="align-items:flex-end">
  <Spacer v
    :size="80"
    style="align-self: baseline;"
  />
  <Input password>
    <template #label>
      Password
    </template>
  </Input>
</Layout>
```

<!-- Implement a component for baseline alignments like this -->

<Layout flex no-gap style="align-items:flex-end">
  <Spacer v
    :size="80"
    style="align-self: baseline;"
  />
  <Input>
    <template #label>
      User name
    </template>
  </Input>
</Layout>
<Layout flex no-gap style="align-items:flex-end">
  <Spacer v
    :size="80"
    style="align-self: baseline;"
  />
  <Input password>
    <template #label>
      Password
    </template>
  </Input>
</Layout>

## Fallthrough attributes

If you add attributes that are no props, they will be added to the component:

```vue-html
<Input required
  field-id="password-field"
/>
```

<Input required
  field-id="password-field"
/>
