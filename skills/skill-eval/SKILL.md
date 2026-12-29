---
name: skill-eval
description: >-
  Use when adding or editing a skill, or when asked to prove a skill change
  helped: preregister tasks and a pass bar, run a blinded A/B against the
  previous skill, grade with deterministic checks then a blinded judge, drop
  clauses with zero lift, and record the result in the PR. Triggers: skill
  eval, blinded A/B, skill edit, ablation, zero lift, pass bar, eval a skill.
---

# Skill eval

Every skill edit ships behind a blinded A/B eval. A clause with zero lift
is dropped.

Notes template: [references/eval-notes.template.md](references/eval-notes.template.md).
Sources: [references/sources.md](references/sources.md).

## Preregister

Before any run, freeze:

- the control (current skill) and the variant
- 3 to 5 realistic tasks, plus one task the edit should not change
- deterministic checks
- the pass bar

Write these into the eval notes. Do not change them after seeing results.

## Blind

- Candidate prompts look like ordinary user requests.
- Directory and file names stay neutral. Keep words that reveal a trial
  out of any path the candidate sees.
- Do not tell the candidate that another arm exists.
- The judge sees outputs by neutral label only.

## Run

Run control and variant on the same tasks. When results vary, run at least
two trials and treat a gap inside the spread as inconclusive.

## Grade

1. Deterministic checks first. For this library,
   `python3 scripts/lint-skills.py` is one of them.
2. A blinded judge only for quality the checks cannot score.
3. For a multi-part edit, drop each clause in turn. A clause with zero
   lift does not ship.

## Record

Put the notes in the PR description: tasks, pass bar, check results, judge
verdict if used, clauses dropped, and promote, trim or reject.

Skip a full eval for a mechanical fix that cannot change agent behaviour
(typo, broken link). Say so in the PR.

## Verify

The PR links the eval notes. Lint still passes. A clause that showed no
lift is absent from the diff.

## Related skills

- [`design-principles`](../design-principles): decision skill this eval can gate
- [`project-goals`](../project-goals): decision skill this eval can gate
- [`empirical-research`](../empirical-research): decision skill this eval can gate
- [`repo-hygiene`](../repo-hygiene): lint is a deterministic check, not the eval
