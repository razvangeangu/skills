# skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Skill count](https://img.shields.io/badge/skills-26-blue)
[![Lint](https://github.com/razvangeangu/skills/actions/workflows/lint.yml/badge.svg)](https://github.com/razvangeangu/skills/actions/workflows/lint.yml)

A personal, portable library of agent skills — conventions and workflows worth
reusing across projects, models, and coding harnesses.

## What is a skill?

A skill is a markdown file (`SKILL.md`) with a small YAML header —
`name` and `description` — followed by whatever guidance an AI coding agent
needs to do a specific job well: a checklist, a set of conventions, a
worked example, a list of things to avoid. The `description` field doubles
as the trigger: the harness uses it to decide whether a skill is relevant
to the current request, and loads the full body only when it is. That keeps
a large library cheap to keep around — nothing loads until it's needed.

Skills are **model-agnostic** and **harness-portable**. This repo's canonical
project install path is `.agents/skills/`. The same `SKILL.md` files work
unchanged in harnesses that already understand that layout; for harnesses
that expect a different folder, use a [port](ports/README.md).

## Layout

Flat directory, one skill per folder:

```
skills/<skill-name>/SKILL.md
```

Optional harness adapters live under [`ports/`](ports/README.md). Skill
bodies stay free of vendor-specific install paths.

Skills here are triggered, situational guidance (composition patterns,
distribution workflows, audit checklists). Small always-on constraints that
should apply every time regardless of context (e.g. copy style) are still
kept as compact skills rather than a separate rules mechanism, since this
repo has no runtime that distinguishes the two — but they're written short
and unconditional on purpose.

## Skills

| Skill | What it's for |
| --- | --- |
| [`design-principles`](skills/design-principles) | Durable tradeoffs, defaults and hard invariants used to decide on the owner's behalf |
| [`project-goals`](skills/project-goals) | Ranked project and subsystem goals, each with a metric, baseline, target and verification bar |
| [`empirical-research`](skills/empirical-research) | Check a new ask against principles and goals: primary sources, a falsifying test, then adopt, reject or defer |
| [`skill-eval`](skills/skill-eval) | Gate every skill edit behind a blinded A/B eval and drop clauses with zero lift |
| [`repo-hygiene`](skills/repo-hygiene) | Definition-of-done checklist: lint/format, git hooks, documenting suppressions |
| [`copy-style`](skills/copy-style) | No Oxford comma, no em dash, in user-facing copy |
| [`no-code-comments`](skills/no-code-comments) | Never write explanatory code comments; prefer clear names |
| [`anti-vibe-ui`](skills/anti-vibe-ui) | Ban list + audit checklist against the AI-slop UI fingerprint |
| [`apple-design`](skills/apple-design) | Fluid, physical interface motion translated from Apple design talks to the web |
| [`ui-ux-craft`](skills/ui-ux-craft) | UI/UX craft for websites and apps: strategy, hierarchy, colour, type, motion, UX laws and a polish checklist |
| [`designer-website`](skills/designer-website) | Site-wide system for award-level marketing sites: nav, transitions, preloaders, page audits |
| [`creative-scroll-hero`](skills/creative-scroll-hero) | Scroll-driven and 3D hero recipes: GSAP, Lenis, canvas sequences, R3F |
| [`core-spec`](skills/core-spec) | Language-neutral SSOT: one-pagers, schemas, golden behavior recordings, manifest |
| [`ssot-dev-loop`](skills/ssot-dev-loop) | Mandatory process: core before UI, regenerate products, verify, then shell |
| [`parity-gates`](skills/parity-gates) | Local=CI verification; drift / empty-test / build-product discipline |
| [`feature-boundary`](skills/feature-boundary) | Strict core vs shell package rules (pure reducer, ports, no UI in core) |
| [`feature-folders`](skills/feature-folders) | Feature-first `src/features/` layout, layer order and a lint rule that enforces it |
| [`nextjs-app-router-composition`](skills/nextjs-app-router-composition) | Thin `page.tsx`/`layout.tsx`: data, metadata, server/client line; pages from `features/` |
| [`nextjs-design-system`](skills/nextjs-design-system) | Tailwind + shadcn-based UI conventions, tokens, motion |
| [`nextjs-i18n`](skills/nextjs-i18n) | next-intl conventions for translatable copy |
| [`expo-router-composition`](skills/expo-router-composition) | Thin Expo Router routes and layouts, screens from `features/`, `@/` imports |
| [`tanstack-start-composition`](skills/tanstack-start-composition) | Thin TanStack Start file routes: head, loaders, pages from `features/` |
| [`expo-i18n`](skills/expo-i18n) | react-i18next conventions for translatable copy |
| [`expo-shadcn-design-system`](skills/expo-shadcn-design-system) | Porting shadcn/ui components to React Native |
| [`expo-mobile-distribution`](skills/expo-mobile-distribution) | EAS build + Fastlane/eas submit → TestFlight/Play |
| [`suno`](skills/suno) | Paste-ready Suno Custom Mode pack: lyrics, style ≤1000, exclude, vocal/sliders |

### Decision pack

`design-principles`, `project-goals` and `empirical-research` are a matched
set: durable rules, ranked goals, then an empirical check of a new ask.
`skill-eval` gates edits to any skill in this library, including those
three. Keep each `SKILL.md` short. Templates and source notes live in
`references/`. Inspired by Lauren Tan ([decision skills](https://x.com/poteto/status/2137630422595231887),
[mechanical enforcement](https://x.com/poteto/status/2137749795133354178)).
See [NOTICE](NOTICE) for the pstack MIT notice.

### Website design pack

`ui-ux-craft`, `designer-website` and `creative-scroll-hero` are a matched set: taste and process, then the site-wide system, then the scroll hero. When the user names a reference brand or look, the pack fetches that brand's DESIGN.md from [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) and uses it as inspiration, not a clone. Pair them with `anti-vibe-ui`, whose ban list overlaps the craft skill's "don't look vibe-coded" checks, and with `apple-design` for gesture and spring physics. Each keeps a short `SKILL.md` and holds its code recipes and source lists in `references/`. They link into each other's files, so install the pack together.

### SSOT / parity pack

`core-spec`, `ssot-dev-loop`, `parity-gates`, and `feature-boundary` are a
matched set: format → process → gates → package geometry. Use them together
when you want AI-assisted work to maintain a portable behavior kernel (any
host language) instead of drifting into UI-first edits. Generalized from
reducer-first / parity-corpus patterns; follow a project's own `AGENTS.md` +
`parity/` paths when present.

The `nextjs-*` and `expo-*` skills are deliberately parallel by concern
(composition / i18n / design-system) rather than merged — same naming
convention, separate files, because the underlying mechanics (route file
conventions, next-intl vs react-i18next, web shadcn vs RN-ported shadcn)
diverge enough that one branching doc would be worse than two clear ones.
The folder layout itself is router-agnostic and lives once in
`feature-folders`; each `*-composition` skill covers only what its router's
route files keep.

## Using a skill elsewhere

Canonical install — project SSOT is always `.agents/skills/`:

```bash
./scripts/install-skill.sh repo-hygiene /path/to/project
```

Other harnesses get **symlink ports** onto that SSOT (never a second copy):

```bash
./scripts/install-skill.sh repo-hygiene /path/to/project --port cursor
./scripts/install-skill.sh repo-hygiene /path/to/project --port claude
./scripts/install-skill.sh repo-hygiene /path/to/project --port all
./scripts/verify-ports.sh /path/to/project --strict
```

See [ports/README.md](ports/README.md) for the one-source-of-truth layout.

Project agent front door: prefer a single `AGENTS.md`. If a harness only loads
a vendor-named file, symlink it to `AGENTS.md` — do not duplicate content.

## Contributing

Adding a skill or improving one? See [CONTRIBUTING.md](CONTRIBUTING.md) for
the shared skill shape and the authoring rules. The conventions are enforced
by `python3 scripts/lint-skills.py` (frontmatter, description shape, size
budget, cross-skill links, broken links, this README's table), which a GitHub
Action runs on push and PR.

## License

[MIT](LICENSE). Third-party notices: [NOTICE](NOTICE).
