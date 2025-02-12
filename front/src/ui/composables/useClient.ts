import type { paths } from '~/generated/types.ts'
import type { Simplify } from 'type-fest'

import axios from 'axios'
import useErrorHandler from '~/composables/useErrorHandler'

const prefix = "/api/v2/" as const;
type Prefix = typeof prefix;

type RemovePrefixAndSuffix<T extends string> =
  T extends `${Prefix}${infer Infix}/` ? Infix : never

type Path = RemovePrefixAndSuffix<Simplify<keyof paths>>

type Get<TPath extends Path> = paths[`${Prefix}${TPath}/`]['get']
type Post<TPath extends Path> = paths[`${Prefix}${TPath}/`]['post']

type GetRequestParameters<TPath extends Path> =
  Get<TPath> extends { parameters: { query? : any } }
  ? Get<TPath>['parameters']['query']
  : Get<TPath> extends { parameters: any }
  ? Get<TPath>['parameters']
  : never

/**
 * 200
 */
type OK<TPath extends Path> =
  Get<TPath> extends { responses: { ['200'] : { content: { ['application/json']: any } } } }
  ? Get<TPath>['responses']['200']['content']['application/json']
  : never

type PostRequestJson<TPath extends Path> =
  Post<TPath> extends { requestBody: { content: { ['application/json']: any } } }
  ? Post<TPath>['requestBody']['content']['application/json']
  : never

/**
 * 201
 */
type Created<TPath extends Path> =
  Post<TPath> extends { responses: { ['201']: { content: { ['application/json']: any } } } }
  ? Post<TPath>['responses']['201']['content']['application/json']
  : never

/**
 *
 * Returns `get` and `post` clients for the chosen path (endpoint).
```ts
const { get, post } = useClient('manage/tags');

const result0 = post({ name: 'test' })
const result1 = get({ query: { q: 'test' } })
```
 *
 * @param path The path to create a client for. Check the `paths` type in '~/generated/types.ts' to find all available paths.
 */
export const useClient = <TPath extends Path>( path: TPath ) => ({

  get: async (parameters: GetRequestParameters<TPath>) =>
    await axios.get<OK<TPath>>(`${prefix}${path}/`, {
      params: parameters
    })
    .then(({ data }) => { return data })
    .catch (useErrorHandler),

  post: async (requestBody: PostRequestJson<TPath> ) =>
    await axios.post<Created<TPath>>(`${prefix}${path}/`, {
      params: requestBody
    })
    .then(({ data }) => { return data })
    .catch (useErrorHandler)

  // TODO: Add put, patch, delete, head, options, trace

})
