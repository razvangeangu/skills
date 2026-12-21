---
name: tanstack-start-composition
description: >-
  Use when building or refactoring TanStack Start or TanStack Router file
  routes: keeping route files thin, moving page bodies into src/features/,
  and placing head, loaders and search-param validation. Triggers:
  createFileRoute, createRootRoute, routes folder, thin route, head,
  loader, TanStack Start, TanStack Router, -components.
---

# TanStack Start composition

Route files declare the route and render one page. Page bodies live in `src/features/` per [`feature-folders`](../feature-folders).

## Route files

- `createFileRoute(...)` keeps `head` (title, meta, links), `loader`, `beforeLoad`, `validateSearch` and `component` set to one page from `@/features/<feature>/<feature>-page`:

  ```tsx
  import { createFileRoute } from '@tanstack/react-router';

  import { HomePage } from '@/features/home/home-page';

  export const Route = createFileRoute('/')({
    component: HomePage,
  });
  ```

- `__root.tsx` keeps the document shell (`html`, `HeadContent`, `Scripts`) and global stylesheet links. Site chrome comes from `@/components/site/`.
- The router ignores `-`-prefixed files, so `-components/` could colocate next to a route. Do not use it: it ties code to URLs, and [`feature-folders`](../feature-folders) keeps one layout across every app.
- Pages read loader data with `Route.useLoaderData()` only if they import the route, which the layer lint forbids. Pass loader data as props from a small route component, or use `getRouteApi('/path')` inside the page.
- Never edit the generated route tree.

## Verify

Offer the layer lint from [`feature-folders`](../feature-folders). Start the dev server and load each moved route, checking the page renders and the console is clean.

## Related skills

- [`feature-folders`](../feature-folders): where pages, sections and shared code go, and the layer lint
- [`expo-router-composition`](../expo-router-composition), [`nextjs-app-router-composition`](../nextjs-app-router-composition): the same split on other routers
