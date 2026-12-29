---
name: project-goals
description: >-
  Use when ranking work, scoping a task, or deciding whether something is
  done: project and subsystem goals in priority order, each with a metric,
  how it is measured, a baseline, a target and a verification bar. A task
  names the goal it serves. Proxies are not evidence. Triggers: project
  goals, success metric, verification bar, priority order, baseline, target,
  what does done mean, subsystem goals.
---

# Project goals

Success is a ranked list of goals, each with a metric and a verification
bar. A task that serves no goal is out of scope.

Template: [references/project-goals.template.md](references/project-goals.template.md).
Sources: [references/sources.md](references/sources.md).

## Find the file

Use the goals file `AGENTS.md` names. If none is named, look for `goals.md`
at the repo root or under `.agents/`. If none exists, draft one from the
template and keep it unconfirmed until the owner accepts it.

## Goal record

Each goal has:

- the goal, in one line
- the metric
- how it is measured (command, dashboard or user test)
- the current baseline
- the target
- the verification bar: what evidence counts

Subsystem goals roll up to a project goal. Priority order is explicit.
Ties go to [`design-principles`](../design-principles).

## Rules

- Every task names the goal it serves.
- Report a number with its baseline and spread.
- A proxy (coverage percent, "it compiles", a self-report) is not evidence.
- Done means the named metric moved, or did not regress, on the real
  artifact.

## Verify

The change names its goal. The metric is measured on the real artifact
against the baseline. A proxy is reported as a proxy, never as the result.

## Related skills

- [`design-principles`](../design-principles): tie-break when goals conflict
- [`empirical-research`](../empirical-research): tests a new ask against these goals
- [`parity-gates`](../parity-gates): when the project already has a verify gate
- [`repo-hygiene`](../repo-hygiene): definition of done for lint and hooks
