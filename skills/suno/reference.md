# Suno Custom Mode reference

Companion to [SKILL.md](SKILL.md). Load when building Style/Exclude, choosing sliders, or resolving lyric mode.

## Style formula (≤1000 chars)

Fill these slots with freeform tags/phrases (comma-separated). Skip empty slots; do not force all seven if the brief is thin.

1. **Genre / subgenre** — e.g. dark synthpop, UK garage, chamber folk
2. **Tempo feel** — midtempo, driving 128 feel, ballad pacing (BPM optional, approximate)
3. **Mood** — intimate, triumphant, nocturnal, bittersweet
4. **Instruments** — 2–5 concrete roles (fingerpicked acoustic, 808s, muted trumpet)
5. **Vocal character** — soft airy female vocal, raspy belt, stacked harmonies (gender also set in Settings)
6. **Era / production** — 2010s indie polish, tape-warm 70s, dry room, wide stereo pop mix
7. **Texture / arrangement** — sparse verse, dense chorus, sidechained pads

### Char-budget tactics

- Prefer short tags over prose sentences.
- Drop low-value words (`very`, `really`, `beautiful`).
- One vocal adjective in Style is enough; gender lives in Settings.
- If over 1000: cut era clichés first, then redundant mood synonyms, then the weakest instrument.
- Artist names are unreliable as Style tags; describe the sound instead.

### Exclude (optional)

Put unwanted categories here: drums, autotune, screamed vocals, EDM drops, choir.
Never write `no X` inside Style (the token can pull X in).
If nothing to exclude, use `(none)`.

## Structure tags (Lyrics)

Put one tag on its own line before each section. Common set:

- `[Intro]`, `[Verse]`, `[Verse 2]`, `[Pre-Chorus]`, `[Chorus]`
- `[Bridge]`, `[Breakdown]`, `[Drop]`, `[Hook]`, `[Outro]`
- `[Instrumental]`, `[Spoken Word]`, `[Build]`

Optional timing or delivery hints on the tag line or in parentheses under it, sparingly:

```text
[Chorus]
(stacked doubles, leave space on the last line)

Can you save me tonight
```

For instrumental tracks: say `instrumental, no vocals` in Style; leave Lyrics empty or use section tags only.

## Creative sliders

These are UI controls. Do not encode them as Style text.

| Control | Meaning | Default |
| --- | --- | --- |
| **Weirdness** | Safe → Chaos; how exploratory the arrangement/choices are. Mid (~50%) is the normal baseline. | 50% |
| **Style influence** | Loose → Strong; how hard the model pulls toward the Style string. | 70% |
| **Variety** | How much the model may rewrite/expand Style before generating. `off` keeps tags as typed. | off |

Variety labels for this skill:

| Label | Intent |
| --- | --- |
| off | Keep Style verbatim (treat as 0) |
| normal | Light rewrite |
| high | Noticeable rewrite |
| extra | Heavy rewrite |
| max | Maximum rewrite |

Raise Weirdness when results feel generic inside the Style. Raise Style influence when tags are ignored. Set Variety to `off` when iterating on exact tags.

**Audio influence** only appears when the user attaches audio in Suno; omit from the pack unless they ask.

## Lyric modes

| Mode | Lyrics source | Style / Exclude |
| --- | --- | --- |
| **Idea** | Generate original | From brief |
| **Cover** | Paste preferred; else web lookup by title + artist; then structure with tags | From the reference sound |
| **Inspired-by** | Generate original (themes/structure only; no copied lines) | From reference vibe; Exclude carryovers the user does not want |

Order of preference for cover lyrics: user paste → web fetch → ask for paste if fetch fails.

Verbatim third-party lyrics: cover workflow only; do not present them as original writing.

## Paste checklist (for the user)

1. Create → **Custom**
2. Paste **Lyrics**
3. Paste **Style** (confirm length ≤1000 in the pack header)
4. Advanced → **Exclude**, **Vocal gender**, **Weirdness**, **Style influence**, **Variety**
5. Generate; change one control at a time on retries
