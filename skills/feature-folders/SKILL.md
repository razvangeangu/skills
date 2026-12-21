---
name: feature-folders
description: >-
  Use when deciding where a screen, page, section, component, hook or helper
  goes in a React or React Native app, scaffolding a new feature, or reviewing
  folder layout: feature-first folders under src/features/, thin routes, a
  fixed layer order and a lint rule that proves it. Router-agnostic; pair with
  the router's composition skill. Triggers: folder structure, where does this
  go, features folder, sections, screen, page, layer boundaries, import
  boundaries, cross-feature import, folder architecture.
---

# Feature folders

Code lives by feature, not by URL. Routes are thin and render one screen or page. Moving a route never moves code.

## The chain

route → screen or page → section → feature component → shared component → ui primitive

```
src/
  <routes>/                    app/ (Expo Router, Next.js) or routes/ (TanStack). Wiring only
  features/<feature>/          one domain per folder, named like its i18n key prefix
    <feature>-screen.tsx       mobile; <feature>-page.tsx on the web. One file per screen the feature owns
    sections/<name>-section.tsx  blocks of a screen or page
    components/                pieces shared by this feature's sections only
    hooks/use-*.ts             feature-local hooks
    <feature>.ts               pure logic and types, no React
  components/ui/               primitives (Button, Text, Card)
  components/<name>.tsx        app chrome used by two or more features (web: components/site/)
  hooks/  lib/                 cross-feature hooks and helpers
```

- A feature starts as one `<feature>-screen.tsx` or `<feature>-page.tsx`. Add `sections/`, `components/` and `hooks/` only when a file outgrows itself (around 150 lines) or a second caller appears.
- Promote code out of a feature only when a second, unrelated feature needs it. Never import across features.
- The feature name is the i18n key prefix (`home_title` lives in `features/home/`), so copy and code are found the same way.
- Leave folders a tool owns (shadcn's `components/ui`, `lib/utils`, generated i18n output) where its config points.

## Layers

| Importer | May not import |
| --- | --- |
| `components/ui/**` | app components, features |
| `components/**`, `hooks/**`, `lib/**`, other shared folders | features |
| `features/<a>/**` | `features/<b>/**` for any b ≠ a |
| route files | `components/ui/**` (render a screen instead) |
| anything | route files |

## Verify

Offer the layer table as a lint rule in the target project, keyed on the importer's path, because `no-restricted-imports` cannot see which feature a file belongs to. [`references/boundaries-plugin.ts`](references/boundaries-plugin.ts) is a working oxlint JS plugin to adapt: it checks `import`, `export … from`, `export *` and dynamic `import()` against the app's path alias. Prove each table row fails on a scratch file that breaks it, then delete the scratch files and confirm the project's check is green.

## Related skills

- [`expo-router-composition`](../expo-router-composition): what an Expo Router route file keeps
- [`nextjs-app-router-composition`](../nextjs-app-router-composition): what a Next.js `page.tsx` and `layout.tsx` keep
- [`tanstack-start-composition`](../tanstack-start-composition): what a TanStack Start route file keeps
- [`feature-boundary`](../feature-boundary): when a feature's logic must also be a portable core package
