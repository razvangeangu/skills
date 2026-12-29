---
name: design-principles
description: >-
  Use when a choice is not settled by the task, two instructions conflict, or
  you are writing, applying or pruning a project's durable decision rules:
  tradeoffs, defaults and hard invariants. Cite the principle that decided
  each call. Record a new one when none fits. Triggers: design principles,
  decision principles, tradeoffs, defaults, hard invariants, cite the
  principle, principles file, prune principles.
---

# Design principles

A short file of durable rules the agent uses to decide on the owner's behalf.
Code, types and tests enforce mechanics. This file holds only judgment.

Template: [references/principles.template.md](references/principles.template.md).
Starter examples: [references/starter.md](references/starter.md).
Sources: [references/sources.md](references/sources.md).

## Find the file

Use the principles file `AGENTS.md` names. If none is named, look for
`principles.md` at the repo root or under `.agents/`. If none exists, draft
one from the template and keep it unconfirmed until the owner accepts it.

## Shape of a principle

Each entry has a short name, apply-when, the rule, the tradeoff it settles,
and one failure it prevents.

Three kinds:

- **Tradeoff.** What wins when two goals conflict.
- **Default.** What to do when nothing is specified.
- **Hard invariant.** Never broken without the owner. If a type, lint or test
  can enforce it, offer that check and keep the principle as the reason.

## Apply

On a contested call, name the principle and the choice it changed. If two
principles conflict, the more specific one wins. If they still tie, ask.

If no principle covers the fork, decide, record the decision, and propose a
new principle. Do not silently promote a one-off into standing law.

## Keep it short

Merge duplicates. Delete a principle that never changes a decision. Move a
mechanical rule out of the file and into a check.

## Verify

Every contested decision in the report cites a principle or records a new
one. A hard invariant that a check can enforce is either enforced or listed
as a proposed check.

## Related skills

- [`project-goals`](../project-goals): ranked goals; principles break ties
- [`empirical-research`](../empirical-research): tests a new ask against these rules
- [`skill-eval`](../skill-eval): gates edits to this skill
