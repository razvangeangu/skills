---
name: creative-scroll-hero
description: >-
  Use when designing or building an award-level marketing hero or landing
  section, such as a scroll-driven story, an Apple-style pinned product
  sequence, a 3D/WebGL hero, an exploded or assembling object, cinematic page
  transitions, or "make the site feel extraordinary". Covers brief to storyboard
  to prototype to polish, tech recipes (GSAP ScrollTrigger, Lenis, canvas image
  sequences, React Three Fiber, CSS scroll-driven animations, View Transitions),
  motion craft rules, performance budgets, accessibility and a QA checklist. Not
  for routine app UI chrome, where restraint wins.
  Triggers: scroll hero, pinned section, ScrollTrigger, Lenis, image sequence,
  WebGL, React Three Fiber, explode view, cinematic landing, award-level hero.
---

# Creative scroll hero

Build heroes people remember, that still load fast, read clearly and convert. The bar is Apple product pages, Awwwards Site of the Day work (for example landonorris.com by OFF+BRAND) and calm, confident hospitality brands (for example numastays.com).

Read the project's brand and design files first (BRAND.md, DESIGN.md, tokens, theme.json). Never invent a palette, typeface or tone that the brand already defines. If the project has brand-specific notes for this skill, read them too.

## 1. Why great UI/UX works (principles to design from)

1. **One idea per screen.** Every great hero has a single sentence it is trying to make you feel. Apple: "this camera is pro". Numa: "We do the hotel. You do the city." Write that sentence before you open any tool. Motion exists to deliver it, not to decorate it.
2. **Scroll is a timeline the user controls.** Scrubbed motion feels good because the user is the playhead: cause and effect are immediate and reversible. Make it reversible, never one-shot.
3. **Pin to focus, release to breathe.** Pinned sections hold the subject still while its state changes (Apple's sticky product). Alternate pinned chapters with normal-flow content so the page never feels like a trap.
4. **Continuity creates meaning.** The same object transforming (building opens, room assembles, phone rotates) is easier to follow than cuts between unrelated visuals. Morph, do not swap.
5. **Typography is the second hero.** Huge, confident type (Numa's oversized wordmark, Lando's display type) carries personality more cheaply than 3D. Let type move with the scene (split lines, masked reveals), but keep it readable at every frame.
6. **Contrast of pace.** Fast, crisp UI feedback (100 to 250 ms) plus slow, cinematic scene motion (scrubbed over 100 to 300vh). Mixing the two tempos is what reads as expensive.
7. **Restraint is the luxury.** One wow moment per page. Everything else is quiet, aligned and fast. The more often something is seen, the less it should animate.
8. **The job still comes first.** On commercial sites the primary action (Search, Book, Buy) is visible in the first viewport, or one short scroll away, and never trapped behind the animation.
9. **Perceived performance is UX.** A poster frame on first paint, progressive loading and no jank beat a richer scene that stutters.
10. **Accessible by construction.** Reduced-motion, keyboard and screen-reader paths are designed in the storyboard, not bolted on.

## 2. Workflow

Follow these stages in order. Do not jump to code before the storyboard is agreed.

1. **Brief.** Capture the one sentence, audience, primary CTA, brand constraints (colors, type, motifs, words to avoid), stack (Next.js/React, WordPress block theme, Webflow, plain HTML), deploy limits (bundle size, CDN, can we ship video/3D assets), and deadline.
2. **References.** Collect 5 to 10 references (Awwwards, Godly, Land-book, Mobbin Sites, Codrops, Apple). For each, name the specific move to borrow ("pinned subject with copy beats crossfading on the left", not "nice vibe"). If the user named a reference brand or look, follow [brand reference](../ui-ux-craft/references/brand-reference.md) so the hero borrows that look without cloning it.
3. **Concepts.** Propose 2 or 3 concepts that each express the one sentence through a brand-owned object (a logo shape, a building, a product, a place). For each: the metaphor, the tech tier, effort, risk and fallback.
4. **Storyboard.** Write the beats as a table: `scroll % | what the scene does | what the copy says | what the CTA does`. Mark pinned beats. Include the reduced-motion and mobile version of every beat. Get sign-off.
5. **Prototype.** Greybox first: boxes and placeholder frames driven by the real ScrollTrigger timeline. Tune timing and scroll distances before final art. Ship a staging URL.
6. **Assets.** Produce final renders/models only after timing is locked.
7. **Polish.** Easing, stagger, type reveals, CTA micro-interactions, hover details, sound off by default. Check every frame of the scrub for an ugly in-between state.
8. **Audit.** Run the performance, accessibility and QA checks below on real devices (a mid-range Android phone and an older laptop).

## 3. Choosing the tech tier

| Tier | Technique | Use when | Cost |
| --- | --- | --- | --- |
| 0 | CSS scroll-driven animations (`animation-timeline: view()/scroll()`) | Reveals, parallax, progress bars; progressive enhancement | Tiny, no JS |
| 1 | GSAP + ScrollTrigger on DOM/SVG | Pinned chapters, split text, SVG line drawing, 2.5D layers | ~50 to 70 KB gz with plugins |
| 2 | Canvas image sequence (Apple style) | Photoreal object or architectural motion, pre-rendered in Blender/C4D | Asset heavy (3 to 8 MB), CPU light, very reliable |
| 3 | Scroll-scrubbed video | Long cinematic shots where frame-exact scrub is not essential | Needs all-keyframe encode; seeking can stutter |
| 4 | Realtime 3D (Three.js / R3F / OGL) | Interactive exploration, explode views, reactive materials | Heaviest dev + GPU cost; needs strong fallback |
| + | Rive / Lottie | Vector state machines: icons, buttons, logo animations | Small runtime, designer-owned |
| + | Spline | Fast 3D prototyping; export to glTF for production | Embeds are heavy |

Default: tier 1 for structure plus tier 2 for the wow object. Use tier 4 only when the user must interact with the 3D or the scene must react in real time. GSAP (including SplitText, ScrollSmoother, DrawSVG, MorphSVG) is free for all users since 2025.

## 4. Tech recipes

Code and per-recipe rules: [references/recipes.md](references/recipes.md). Open it once the tier is chosen, and read only the recipe you need.

| Recipe | Tier | Reach for it when |
| --- | --- | --- |
| Pinned, scrubbed chapter (the Apple pattern) | 1 | A subject holds still while copy beats change |
| Lenis smooth scroll synced with ScrollTrigger | 1 | Scroll-linked motion looks jumpy on desktop |
| Canvas image-sequence scrubbing (Apple style) | 2 | The wow object is pre-rendered and photoreal |
| Scroll-scrubbed video | 3 | A long cinematic shot, frame-exact scrub not essential |
| React Three Fiber: scroll-driven camera and explode view | 4 | The user must interact, or the scene reacts in real time |
| SVG line drawing (cheap assembling effect) | 1 | A logo or outline assembles on scroll |
| CSS scroll-driven animations (no JS) | 0 | Reveals and progress bars as progressive enhancement |
| View Transitions | 0 | A card image grows into the next page's hero |
| Split-text reveals | 1 | The headline is the second hero |

## 5. Motion craft rules

The site-wide rules (easing, duration, stagger, distance, frequency, hierarchy, interruptibility, properties) are owned by [`designer-website`](../designer-website) section 14. Apply them, then add these hero-specific values:

- **Hero entrance.** 600 to 1200 ms, ease-out (`expo.out`, `power3.out`, `cubic-bezier(0.16, 1, 0.3, 1)`).
- **Scrub length.** 100 to 300vh per chapter. Under 80vh feels twitchy, over 400vh feels like a trap. Scrubbed timelines use `ease: "none"` and let `scrub` lag supply the smoothness.
- **Springs.** Stiffness 300 to 500, damping 30 to 40, bounce 0 to 0.15. No visible bounce on a serious brand.
- **Tokens.** Define 3 to 4 named eases and durations and reuse them.

## 6. Performance budgets

| Metric | Budget |
| --- | --- |
| LCP | under 2.5 s on 4G mid-range phone; poster under 200 KB |
| Hero JS (gz) | under 120 KB without 3D; under 250 KB with three.js/R3F |
| 3D model | under 2 MB after Draco/meshopt + KTX2/WebP; under 100k triangles; under 100 draw calls |
| Image sequence | under 6 MB desktop, 3 MB mobile, progressively loaded |
| Frame time | 60 fps desktop, 30+ fps mid-range Android; no long tasks over 50 ms while scrolling |
| CLS | 0 for the hero |
| DPR | cap at 2, 1.5 on low-end GPUs |

Lazy-load the 3D/sequence after the poster paints; preload only the poster; pause render loops off screen; use `will-change` only during animation; check `saveData` and `deviceMemory` to pick a lighter tier; measure with Chrome DevTools Performance.

## 7. Accessibility

- `prefers-reduced-motion: reduce` shows a static composition: the most meaningful frame, all copy visible, no pin, no smooth scroll, no parallax.
- Real HTML text for headline and copy, never baked into frames. One `h1`.
- Decorative canvas/video gets `aria-hidden="true"`.
- The CTA is in the first Tab stops and never covered by a pinned layer. Add a "Skip intro" link when the pin exceeds about 150vh.
- No flashing over 3 times per second; autoplaying media over 5 s gets a pause control.
- Text contrast at least 4.5:1 over every frame (use a scrim).
- Do not hijack wheel or keyboard; keep the native scrollbar.
- Test with VoiceOver/NVDA, keyboard only, 200% zoom and OS reduced motion.

## 8. QA checklist

- [ ] The one sentence is clear in the first viewport before any animation plays.
- [ ] The primary CTA is visible or one short scroll away and works without JS.
- [ ] Poster paints immediately; no blank canvas flash; no layout shift.
- [ ] Scrub slowly both ways: no ugly in-between frames or text overlaps.
- [ ] Fast flick scroll, anchors and Skip intro leave a correct state.
- [ ] Resize/rotate mid-animation works.
- [ ] Reduced-motion, no-JS, slow-3G and save-data paths look intentional.
- [ ] Safari iOS (`100svh/dvh`), Chrome Android, Firefox, Safari macOS.
- [ ] Frame rate within budget on a mid-range phone.
- [ ] Lighthouse mobile Performance 85+, Accessibility 95+.
- [ ] Keyboard and screen-reader pass; contrast checked on brightest and darkest frames.
- [ ] Copy follows the brand voice file; localized versions fit.
- [ ] CTA clicks and scroll depth tracked.
- [ ] Triggers and render loops are killed on page change or unmount.

## 9. References

Sites to study, docs and tutorials: [references/sources.md](references/sources.md).

## Related skills

- [`designer-website`](../designer-website): the site-wide system (nav, page transitions, preloader, cursor, page audits) and the shared motion craft rules
- [`ui-ux-craft`](../ui-ux-craft): strategy, hierarchy, colour, type and polish
- [`anti-vibe-ui`](../anti-vibe-ui): the default-cluster ban list
- [`apple-design`](../apple-design): spring and gesture physics
