# Contributing

Run the lint before every commit. It is the definition of done for this repo,
and CI runs the same command:

```bash
python3 scripts/lint-skills.py
```

## Writing a skill

Every `skills/<skill-name>/SKILL.md` has the same shape:

```markdown
---
name: skill-name
description: >-
  Use when <the situation that should load this skill>: <what it covers>.
  Triggers: keyword, phrase, another phrase.
---

# Skill title

One or two lines: the outcome or the rule.

## Sections that change what the agent does

## Verify

How the agent proves the work on the real artifact.

## Related skills

- [`other-skill`](../other-skill): why to load it
```

Authoring rules:

- **When in doubt, delete.** Keep only prose that changes a decision. Say
  what to do. Add the reason only when the rule is confusing without it.
- **Encode a workflow, not a script.** Describe the order of work and the
  checks. Leave exact commands to the project the skill is installed in.
- **Delegate, don't restate.** If another skill owns a rule, link it. One
  skill owns each rule.
- **Keep `SKILL.md` lean.** It loads whole every time the skill triggers.
  Recipes, source lists and long tables go in sibling files
  (`references/`, `template.md`) that the agent opens when it needs them.
- **Say how to verify.** Where a check on the real artifact exists (run it,
  render it, read the exit status), name it in a `## Verify` section.
- **Prefer a check to a sentence.** If a rule can be enforced by a lint, a
  type or a test, have the skill tell the agent to offer that check in the
  target project. The same applies here: a new convention for this repo
  goes into `scripts/lint-skills.py`, not into this file.
- **Write the description for the model.** It is the trigger, not a
  summary for a human skimming the README.

## What the lint enforces

Do not check these by hand. A failing message names the fix.

| Rule | Check |
| --- | --- |
| `name` and `description` present, `name` equals the kebab-case folder | frontmatter |
| Description starts with `Use `, has a `Triggers:` list, at most 1024 chars | description |
| Body opens with the only `# H1`, related section is `## Related skills` | shape |
| `SKILL.md` at most 20000 bytes | size |
| Another skill is always named as a markdown link to its folder (see the shape above) | cross-refs |
| No harness install folders in skill prose | vendor paths |
| Every relative markdown link resolves | links |
| README skills table and count badge match `skills/` | README |

## Generalizing a skill from a real project

Most skills here started life as a project-specific `.agents/skills/` file
(or a harness-port of that path). When porting one in:

- Strip client/project names, brand tokens, and business-specific paths.
  Replace concrete package names with a placeholder pattern
  (`@myorg/ui` instead of the real scope) and note where the project should
  adjust it.
- Strip harness/vendor install paths; document them under `ports/` if the
  target tooling cannot read `.agents/skills/` by default.
- Keep the underlying mechanics — the whole point is the pattern, not a
  sanitized restatement.
- Don't touch the source project. This repo is a read-and-generalize
  target, never a place you refactor the original from.

## Platform-paired skills (e.g. `nextjs-*` / `expo-*`)

When a concern exists on more than one stack (composition, i18n, design
system), prefer **separate, parallel-named skills** over one skill with
platform branches, unless the mechanics are genuinely identical. Keep the
pair symmetric: same sections in the same order, and each links its
counterpart under `## Related skills`.

## Always-on rules vs. triggered skills

A one-line constraint that should basically always apply (e.g. `copy-style`)
still lives as a `SKILL.md` here for portability. Keep it short and
unconditional — don't pad a simple rule into workflow-shaped prose just to
match other skills' length.

## Checklist before opening a PR

Only what the lint cannot see:

- [ ] `python3 scripts/lint-skills.py` passes
- [ ] No leftover client/project-specific names, URLs, or IDs
- [ ] The skill was tried on a real task and changed what the agent did
- [ ] A skill edit includes [`skill-eval`](skills/skill-eval) notes in the PR,
      or says why the change is mechanical and skipped the eval
- [ ] New harness ports (if any) documented in `ports/README.md`, wired in
      `scripts/install-skill.sh`, and covered by `scripts/verify-ports.sh`
