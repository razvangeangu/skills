---
name: copy-style
description: >-
  Use when writing or reviewing user-facing copy (UI strings, messages,
  metadata descriptions, marketing text): omit the serial (Oxford) comma,
  and avoid em dashes/double hyphens as clause breaks. Triggers: copy style,
  serial comma, Oxford comma, em dash, double hyphen, user-facing text,
  siteConfig description.
---

# Copy style

Two small, always-on rules for English copy shown to users (UI strings,
messages, metadata/`siteConfig` descriptions, marketing text). Both apply
only to user-facing strings — code, comments, and internal docs are
unconstrained.

## No Oxford comma

Don't use the serial comma before the final **and**/**or** in a list of
three or more.

```
Bad:  production, songwriting, recording, mixing, release, and publishing
Good: production, songwriting, recording, mixing, release and publishing
```

Keep a comma before **and** when it joins two independent clauses, not a
list item:

```
Good: Hire the room, and stay in the chair.
```

## No em dash

Don't use an em dash (`—`) or a double hyphen (`--`) as a clause break or
title separator. Prefer a colon, comma, period or parentheses.

```
Bad:  Open daily — weekdays until 6pm
Good: Open daily: weekdays until 6pm
```

```
Bad:  Free delivery on orders — mainland UK only.
Good: Free delivery on orders: mainland UK only.
```

An en dash in a numeric range (`150–160`) is fine — this targets the em
dash and double-hyphen used as punctuation, not ranges.

## Enforce

The em dash rule is mechanical. Where the project keeps copy in message
files, offer a check in the pre-commit hook or CI that fails when those files
contain `—` or ` -- `, so the rule stops depending on anyone remembering it.
The serial comma needs judgment (a list item versus an independent clause),
so it stays a review rule.

## Related skills

- [`nextjs-i18n`](../nextjs-i18n) and [`expo-i18n`](../expo-i18n): where user-facing strings live
- [`anti-vibe-ui`](../anti-vibe-ui): lists the em dash as an AI-copy tell
