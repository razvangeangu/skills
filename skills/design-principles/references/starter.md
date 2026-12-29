# Starter principles

Copy only the entries that match this project. Rewrite them in the project's
own words. Delete any that never change a decision.

These examples are distilled from this library's own conventions and, with
credit, from ideas in Lauren Tan's pstack plugin. They are not a dump of
that plugin.

## Prefer a check to a sentence

- Kind: default
- Apply when: a rule can be enforced by a lint, a type or a test
- Rule: offer the check. Leave the sentence only for judgment the check
  cannot capture.
- Settles: prose versus mechanical enforcement
- Prevents: a rule that depends on someone remembering it

## When in doubt, delete

- Kind: default
- Apply when: adding prose, a helper, a flag or a principle
- Rule: keep only what changes a decision or a behaviour. Cut the rest.
- Settles: completeness versus a file the agent will actually follow
- Prevents: a long skill or principles file that nobody applies

## Verify on the real artifact

- Kind: hard invariant
- Apply when: claiming work is done
- Rule: run it, render it, or read the measured value. A proxy, a
  self-report or "it compiles" is not evidence.
- Settles: reported progress versus observed result
- Prevents: shipping on a stand-in that never touched the real thing

## Subtract before adding

- Kind: default
- Apply when: sequencing a change, a refactor or a rewrite
- Rule: remove dead weight first, then build on the simpler base.
- Settles: new surface versus a smaller system that already does the job
- Prevents: stacking a feature on unused paths and leftover guards

## Encode a repeated correction

- Kind: default
- Apply when: the same instruction or review comment appears a second time
- Rule: turn it into a type, test, lint or script. Keep a sentence only
  when the remaining part is judgment.
- Settles: another paragraph versus a check that cannot be skipped
- Prevents: the same defect returning because the note was easy to miss

## One owner per rule

- Kind: default
- Apply when: two skills, docs or principles state the same rule
- Rule: keep the rule in one place and link to it from the others.
- Settles: restating versus a single source of truth
- Prevents: two copies drifting until neither is trusted

## Steal structure, not pixels

- Kind: tradeoff
- Apply when: a reference design, repo or skill is in play
- Rule: take the layout, hierarchy or workflow. Restyle and rewrite in this
  project's identity and words.
- Settles: speed of imitation versus a result that belongs here
- Prevents: a clone that looks borrowed and ignores local constraints
