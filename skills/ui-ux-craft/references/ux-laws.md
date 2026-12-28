# UX laws: examples and checks

Well-known UX principles (see lawsofux.com) plus signup, pricing and conversion psychology. Use as a review checklist for any screen, form or flow.

| Law | Rule of thumb | Do | Check |
|---|---|---|---|
| Postel's Law | Accept messy input, output clean data | Phone field accepts `+40 712-345 678`, `0712345678`; date field accepts several formats; trim spaces; case-insensitive email | Paste in odd formats: does anything get rejected that could have been normalised? |
| Doherty Threshold | < 400 ms feels instant | Optimistic updates, instant pressed state, prefetch on hover, skeleton after 400 ms, progress bar after 2 s | Throttle network to "Fast 3G": every action gives feedback within 100 ms? |
| Fitts's Law | Bigger + closer = faster | Full-width mobile CTA in thumb zone, ≥ 44×44 px targets, labels clickable, destructive actions far from primary | Can you tap each target one-handed without zooming? |
| Hick's Law | Fewer choices = faster decision | One recommended plan, defaults preselected, "More options" disclosure, one question per step in long flows | Count choices per screen; can any be removed or defaulted? |
| Jakob's Law | Match familiar patterns | Logo top-left links home, cart top-right, standard inputs, native date/keyboard types | Would a first-time user guess where everything is? |
| Miller's Law | Chunk into ~7 or fewer | Format IBAN/card/OTP in groups, group form fields under headings, ≤ 7 top-level nav items | Any list or code longer than ~7 unbroken items? |
| Tesler's Law | System absorbs complexity | Autofill, address lookup, remember last choices, infer from context | What is the user typing that the system already knows? |
| Goal-Gradient | Progress accelerates effort | Step indicator, progress ring, "You're almost done" | Does the user always know how far they are from done? |
| Reciprocity | Give before you ask | Show a real partial result, then "Save your report" | Does the user get something useful before any signup or paywall? |
| IKEA / Endowment | What people build feels like theirs | Let users pick goals or style before signup; button says "Continue" | Has the user created anything before being asked to sign up? |
| Anchoring / Contrast | Prices are judged relative to the last number seen | Show an add-on next to the main purchase, with its share of that price if true | Is any price shown alone with no context? |
| Loss aversion | Losses weigh more than equal gains | Name a real consequence of not acting, honestly | Any fake countdown, scarcity or guilt-trip dismiss label? Remove it. |
| Zeigarnik Effect | Unfinished tasks are remembered | Onboarding checklist, autosave drafts, resume where you left off | Leave mid-flow and return: is progress kept? |
| Peak-End Rule | Peak and end define memory | Celebrate success, clear confirmation page, friendly error copy | Is the final screen of each key flow satisfying? |
| Von Restorff | Distinct item stands out | One accent-coloured CTA per view | Squint test: does exactly one thing pop? |
| Serial Position | First and last remembered | Key items at start/end of nav and lists | Are the most important items in the middle? Move them. |
| Aesthetic-Usability | Pretty feels easier | Polish visuals, but test tasks, not opinions | Did usability testing measure task success, not just liking? |
| Common Region / Proximity / Similarity | Grouping by border, distance, look | Cards or spacing around related controls | Are related controls visually grouped, unrelated ones separated? |
| Occam's Razor / Pareto | Simplest solution, focus on top flows | Remove unused features; polish the top 3 flows first | What can be deleted without anyone noticing? |

## Perceived-speed patterns for fast apps
- Optimistic UI: show the result immediately, reconcile or roll back on error.
- Skeletons matching final layout instead of spinners; no layout shift when content arrives.
- Instant feedback on press (< 100 ms), then the real work.
- Prefetch likely next screens and data; cache aggressively; paginate or virtualise long lists.
- Input masks that format as you type but never block typing or pasting.
