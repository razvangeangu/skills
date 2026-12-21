---
name: nextjs-app-router-composition
description: >-
  Use when building or refactoring Next.js App Router pages: keeping
  page.tsx and layout.tsx thin, moving page bodies into src/features/,
  placing data loading and metadata, and drawing the server/client line.
  Triggers: thin page, page.tsx, layout.tsx, generateMetadata, route group,
  server component, use client, App Router.
---

# Next.js App Router composition

`page.tsx` and `layout.tsx` load data, set metadata and render one page. Page bodies live in `src/features/` per [`feature-folders`](../feature-folders).

## Route files

- `page.tsx` keeps data loading (Server Components), `generateMetadata`, locale setup and the render of one page from `@/features/<feature>/<feature>-page`. Pass loaded data down as props.
- `layout.tsx` keeps providers and shared chrome from `@/components/`. `loading.tsx`, `error.tsx` and route handlers stay in `app/`.
- Do not colocate `(components)/`, `(hooks)` or `(constants)/` buckets next to routes. They tie code to URL segments, and a moved route drags its code along.
- Route groups and dynamic segments shape URLs only. `href`, `redirect` and `Link` use App Router paths.

## Server and client

- Keep `page.tsx` and page components Server Components where possible.
- Put `'use client'` on the smallest leaf that needs state, effects, browser APIs or handlers, usually a section or a feature component. Feature hooks are imported only from client files.
- Constants in a feature stay free of client-only imports so both sides can read them.

## Verify

Offer the layer lint from [`feature-folders`](../feature-folders) and a relative-import ban for `src/`. Run the build after moving a page so server/client boundary errors surface, then load the page.

## Related skills

- [`feature-folders`](../feature-folders): where pages, sections and shared code go, and the layer lint
- [`nextjs-i18n`](../nextjs-i18n): copy lives in page and section components
- [`nextjs-design-system`](../nextjs-design-system): shared primitives, tokens and motion
- [`expo-router-composition`](../expo-router-composition), [`tanstack-start-composition`](../tanstack-start-composition): the same split on other routers
