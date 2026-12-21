---
name: expo-router-composition
description: >-
  Use when building or refactoring Expo Router screens: keeping route files
  thin, moving screen bodies into src/features/, wiring layouts and screen
  options, and using the @/ path alias instead of relative imports.
  Triggers: extract screen, refactor route, thin route file, _layout,
  Stack.Screen, route group, @/ alias, relative import.
---

# Expo Router composition

Route files wire navigation. Screens live in `src/features/` per [`feature-folders`](../feature-folders).

## Route files

Expo Router turns every file under `app/` into a route, except a few reserved `+` files (`+html`, `+native-intent`, `+api`, `+middleware`; check the installed version). So nothing but routes and layouts goes there.

- A route file default-exports a component that renders one screen:

  ```tsx
  import { HomeScreen } from '@/features/home/home-screen';

  export default function Home() {
    return <HomeScreen />;
  }
  ```

- `_layout.tsx` holds the navigator, `Stack.Screen` / `Tabs.Screen` options and app-wide hooks. Share header styling through one screen-options helper instead of repeating it per screen.
- Route groups (`(tabs)`, `(auth)`) shape navigation only. They never appear under `features/`, and a feature is not split because its screens sit in different groups.
- `router.push` and `href` keep the URL form (`/(tabs)/settings/devices`). Those are URLs, not import paths.

## `@/` imports

Map `@/*` to `src/*` in `tsconfig.json` and use it for every app-local import, never `./` or `../`. Workspace packages are imported by package name. Import app-wide setup (i18n, styling config) once from the entry file, not from routes.

## Verify

Offer a lint rule that rejects relative imports inside the app (`no-restricted-imports` with a `^\.{1,2}(/|$)` pattern) alongside the layer rule from [`feature-folders`](../feature-folders). Bundle the app for one platform (`expo export --platform ios`) after moving a screen, since typecheck alone does not prove the route still resolves.

## Related skills

- [`feature-folders`](../feature-folders): where screens, sections and shared code go, and the layer lint
- [`expo-i18n`](../expo-i18n): copy lives in screens and sections, not route files
- [`expo-shadcn-design-system`](../expo-shadcn-design-system): the primitives screens compose
- [`nextjs-app-router-composition`](../nextjs-app-router-composition), [`tanstack-start-composition`](../tanstack-start-composition): the same split on the web
