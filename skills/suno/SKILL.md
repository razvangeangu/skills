---
name: suno
description: >-
  Use when the user wants a song for Suno, as an idea song, a cover or an
  inspired-by track: builds a paste-ready Custom Mode pack with title,
  structured lyrics (generated, pasted or fetched for covers), Style tags
  (max 1000 chars), optional Exclude tags, vocal gender, weirdness, style
  influence and variety. Chat-only output. Triggers: Suno, Custom Mode, style
  tags, exclude styles, weirdness, style influence, variety, lyrics, song
  prompt, cover, inspired-by, generate song.
---

# Suno Custom Mode pack

Emit one **chat paste pack** the user drops into suno.com/create → Custom.
No files, no session writes. Count Style characters before delivering, with a tool when a shell is
available (`printf %s "$style" | wc -m`). Do not estimate the length.

For tags, sliders, and lyric-mode detail, read [reference.md](reference.md).
For worked packs, see [examples.md](examples.md).

## Defaults (override only if the user says so)

| Control | Default |
| --- | --- |
| Vocal gender | Female |
| Weirdness | 50% |
| Style influence | 70% |
| Variety | off |

Variety labels → UI intent: `off` (0, keep Style verbatim), `normal`, `high`, `extra`, `max`.

Never put slider values, “no drums”, or other negatives into Style. Negatives go in Exclude.

## Modes

Pick one. Ask at most one clarifying question if mode or essentials are ambiguous.

1. **Idea** — original lyrics + Style from theme / mood / genre.
2. **Cover** — pasted lyrics preferred; else look up by title + artist; structure with section tags. Verbatim third-party lyrics are for the user’s own cover workflow only.
3. **Inspired-by** — reference vibe → Style + Exclude; **original** lyrics only (no copied lines).

## Workflow

1. Detect mode (idea / cover / inspired-by).
2. Resolve lyrics (generate, paste, or fetch + structure).
3. Build Style ≤ **1000** characters; report `n/1000`.
4. Build Exclude or `(none)`.
5. Apply settings defaults unless overridden.
6. Reply with the pack template below only (plus a one-line paste hint if useful).

## Output template (always)

```markdown
## Suno pack: <Title>

### Settings
- Vocal gender: Female
- Weirdness: 50%
- Style influence: 70%
- Variety: off

### Style (<n>/1000)
<comma-separated style tags and phrases>

### Exclude
<(none) or comma-separated unwanted styles/instruments>

### Lyrics
[Verse]
...
[Chorus]
...
```

## Hard rules

- Style hard cap: **1000** characters. Trim before deliver; never ship over budget.
- Exclude holds unwanted elements; Style holds desired sound only.
- Do not bake weirdness / style influence / variety into the Style string.
- Prefer paste over fetch when the user already provided lyrics.
- Inspired-by and idea modes: original lyrics only.
- Chat-only: do not write packs to disk or external session folders.
