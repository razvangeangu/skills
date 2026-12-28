---
name: ui-ux-craft
description: >-
  Use when designing, building or reviewing a website, landing page, portfolio
  or app UI/form that must feel professional, fast and not AI-generated:
  strategy, hierarchy, colour, type, layout, motion, UX laws (Postel, Doherty,
  Fitts, Hick, Jakob...), AI-assisted build workflow, accessibility/performance
  and a polish checklist. Triggers: ui-ux-craft, website craft, landing page,
  marketing site, portfolio, app UI, forms, UX laws, Postel's Law, Fitts's Law,
  hierarchy, type scale, colour system, polish checklist, not vibe-coded,
  Kole Jain.
---

# UI/UX craft (websites and apps)

Opinionated end-to-end process for "the best website ever". Sources: all 54 @kolejain videos plus 25 videos by other creators (see [references/sources.md](references/sources.md)). Deep detail, numbers and per-video notes: [references/techniques.md](references/techniques.md). Channel overview: [references/channel-summary.md](references/channel-summary.md). UX laws for product UI, forms and flows: section 3b and [references/ux-laws.md](references/ux-laws.md).

Convention: `[Kole: x]` / `[Creator: x]` = idea comes from that video (tag key in [references/sources.md](references/sources.md)). **(+)** = my addition from well-known practice, not from the transcripts. Transcripts are auto-captions; numbers are quoted as spoken.

Typical order: sections 1 to 6 here, then [`designer-website`](../designer-website) for the site-wide system, then [`creative-scroll-hero`](../creative-scroll-hero) for the hero, then sections 9 to 11 here for the audit. Load those skills for the build phase. Do not re-derive their code recipes.

## 1. Non-negotiables (the 12 rules)
1. **Decide an opinion before you prompt or open Figma.** "If you don't have an opinion, AI will give you one." Answer: who is this for, what must they do, what feeling in the first seconds. [Kole: vibe coder]
2. **Design for action, not decoration.** One goal per page and per section; reduce friction; trust, clarity, feeling. Pretty-but-useless doesn't convert; a redesign that ignored the user journey tanked a client's sales. [Creator: 5 skills; Kole: ONE change]
3. **Hierarchy first.** Size, weight, colour/opacity, position and space; the thing that matters is biggest/boldest, everything else turned down. CTA = highest contrast on the page. [Creator: 7 minutes; Kole: Every concept]
4. **Fewer elements, more space.** "Good design is as little design as possible"; elements need more space than you think - start generous, then remove. [Creator: Sajid top-tier] 
5. **One type family, a type scale, max two weights, two text colours.** [Kole: Every concept; Kole: 8 hacks; Creator: 5 skills]
6. **Colour is neutral foundation + one brand colour + semantic colours.** Never let AI pick colours or layout. [Kole: 60-30-10; Kole: SaaS mistakes]
7. **Layout follows what the content is trying to do.** Vary section layouts; break the box once in a while; don't repeat image-left/text-right. [Kole: 10 minutes; Kole: Awful to amazing]
8. **Motion must support clarity.** Animate to introduce the product / give feedback, not "because". Subtle, short, consistent easing. [Kole: Captivating sections; Creator: Larose]
9. **Steal structure, not pixels.** Pick references, annotate spacing/hierarchy/grouping, rebuild, then restyle with your own identity. [Kole: 10 minutes]
10. **The first 50 ms and first 10 seconds decide the impression.** Engineer the hero. [Creator: Psychology of premium; Creator: Awwwards portfolio]
11. **Every interaction gets a response; every state exists** (hover, active, disabled, empty, loading, success, error). [Kole: Every concept; Kole: Product designer]
12. **Check your own work in the browser at breakpoints** (screenshots, dark mode, reduced motion) before calling it done. [Creator: Codex; Creator: Three.js w/ Claude]

## 2. Process (start to finish)
Brief, references and identity, structure, visual design, build, then polish and QA. Full phases: [references/process.md](references/process.md). Named look: [brand reference](references/brand-reference.md).

## 3. Design principles (hierarchy, spacing, layout)
- **Hierarchy tools**: size, weight, colour, position, spacing. Use weight+colour, not only size: max **2 font weights** (separate by at least one weight step) and **2 text colours** - primary plus the same colour at ~45-70% opacity. [Kole: 8 hacks] Same size with 55% opacity already reads as secondary. [Kole: 10 minutes]
- **Grouping (Gestalt)**: proximity and similarity group things; spacing is the cheapest separator. Remove dividers and card containers first; let distance do the grouping. [Creator: Sajid typography; Kole: 8 hacks]
- **Spacing system**: 4 or 8 px base grid; set nudge to 8. [Kole: 8 cheat codes; Creator: 5 skills "eight-point grid"] Use grid + auto layout / CSS grid+gap rather than eyeballing. [Kole: 7 mistakes]
- **Grid**: 12-column on desktop [Creator: 5 skills]; align most things to it, break it deliberately for emphasis. [Kole: 7 mistakes; Creator: Satori layout]
- **One dominant focal point per view**: ask "what is the single most important thing?" then use scale, contrast, position or isolation to make it win; control reading speed with spacing. [Creator: Satori layout]
- **Information flows top-to-bottom, left-to-right**; start from user intent, not from icons or cards. [Kole: Think like a genius designer]
- **Content decides layout**: profound statement -> centred, huge type, lots of air; many parallel items -> bento/grid; process -> stacked large images. [Kole: 10 minutes]
- **Same layout, different identity** gives a wholly different feel (imagery, colour, type) - decide layout and identity separately. [Kole: 10 minutes; Kole: Four levels]
- **Break the box**: overlapping elements, cards offset up/down, elements extending outside the frame (sliding card rows) - after the basics are solid. [Kole: Awful to amazing; Kole: 4 hacks]
- **Avoid**: stacked full-screen-image sections copied from Tesla (lazy); over-large whitespace that disjoints a page; sticky sideways text that distracts. [Kole: Fisker redesign]
- **Swiss/grid minimalism** is a safe premium baseline: strict grid, one neutral sans, only what's necessary, nav that doesn't make people dig. [Creator: Swiss web design]
- Prefer **"Load more" over infinite scroll** so the footer stays reachable. [Kole: Think like a genius designer]

## 3b. UX laws for fast, effortless apps and forms (+)
Well-known UX laws (lawsofux.com canon), not from the video transcripts. Apply to product UI, forms and flows as much as to marketing pages. Examples and checks per law: `references/ux-laws.md`.
- **Postel's Law**: be liberal in what you accept, strict in what you output. Accept phone numbers, dates, card numbers with spaces/dashes/any case, then normalise; never reject input you could have cleaned.
- **Doherty Threshold**: respond within ~400 ms or it feels slow. Optimistic UI, instant press states, skeletons for >400 ms, progress for >2 s, background work for the rest.
- **Fitts's Law**: time to hit a target depends on its size and distance. Big primary buttons near the thumb or cursor, ≥44×44 px touch targets, enough gap between destructive and safe actions.
- **Hick's Law**: more choices, slower decisions. Cut options, recommend a default, progressive disclosure, split long forms into steps.
- **Jakob's Law**: users expect your product to work like the ones they already use. Keep standard patterns (nav, cart, search, form controls); innovate in content, not in conventions.
- **Miller's Law / chunking**: working memory holds ~7±2 items. Chunk codes and numbers (`1234 5678`), group fields, keep menus short.
- **Tesler's Law**: every system has irreducible complexity; the product should absorb it, not the user. Smart defaults, autofill, inferring country/city from postcode.
- **Goal-Gradient Effect**: people speed up as they near the goal. Show progress, count completed steps, pre-complete the first step.
- **Zeigarnik Effect**: unfinished tasks stick in memory. Visible checklists and "2 of 5 done" onboarding; save drafts and let users resume.
- **Peak-End Rule**: experiences are judged by their peak and their end. Make the success state and the best moment delightful; make errors kind.
- **Von Restorff Effect**: the different thing gets remembered. One highlighted CTA or plan per view; don't make everything stand out.
- **Serial Position Effect**: first and last items are remembered best. Put key nav items at the ends; put the key fact first in lists.
- **Aesthetic-Usability Effect**: attractive UI is perceived as easier and forgiven more, so polish matters, but it can hide usability bugs in testing.
- **Law of Common Region / Proximity / Similarity**: things in one bordered area, close together or looking alike read as a group (see §3 Grouping).
- **Occam's Razor / Pareto**: remove anything that doesn't earn its place; optimise the 20% of flows that 80% of users hit.

## 4. Colour
- Product/marketing UI is **mostly neutrals**, not 60-30-10: Vercel ~90% black, 8% white, 2% red. Four layers: (1) neutral foundation (≈4 background levels, 1-2 strokes, ~3 text shades), (2) brand ramp (use 500/600 as main in light; hover one step darker; in dark mode 300/400 main), (3) semantic (success/error/warning - destructive is always red even for a purple brand), (4) data/chart colours via OKLCH stepping hue ~25-30°. [Kole: 60-30-10]
- Dark mode: dark steps look alike, so space ramp steps ~2x further apart; **surfaces get lighter as they elevate**. [Kole: 60-30-10]
- Don't use pure black/white as bg - tint toward the accent (dark navy like GitHub; very light orange). Tailwind trick: shade 50 for light bg, 500 for accent. Layer cards by raising brightness ~4-6 and lowering saturation ~10-20 (HSB). [Kole: 8 cheat codes]
- Colour has jobs: status, active state, primary action. Icons mostly need no colour. Backgrounds never bright - use a tint of the brand colour (Headspace). [Kole: 7 colour mistakes]
- States by colour: hover = slightly lighter/brighter, active/pressed = slightly darker, disabled = desaturated. [Kole: 7 colour mistakes]
- Contrast must pass WCAG (AA at least; AAA text where practical); don't convey meaning with colour alone. [Kole: 7 colour mistakes; Creator: Accessibility; Creator: 7 minutes]
- Neutral palette recipe: define HSL/OKLCH vars, saturation 0, lightness steps (e.g. 5% card, 10% raised on dark), headings not at 100% lightness, muted text for the rest; Tailwind v4 uses OKLCH by default. [Creator: Sajid UI colors]
- Don't build palettes from scratch; use generators (Coolors, UI Colors (Kole used), Realtime Colors (+)) and explore beyond saturated corner of the picker; take colours from nature/artwork. [Kole: 6 things; Creator: 5 skills]
- Fewer colours, each with a specific job; use opacity instead of extra hues. [Creator: 5 skills]
- Gradients: same-hue only, or none; mesh gradients + noise + fully-rounded corners = current "AI-brand" look, use deliberately. [Kole: 7 mistakes; Kole: Google AI redesign]
- Shadows: change shadow colour to light grey and raise blur a lot, or delete the shadow. [Kole: 7 mistakes]

## 5. Typography
- **One family** is enough; **≤6 font sizes** on marketing pages (huge range ok); dashboards rarely above 24 px. Sizes as a consistent scale (multiples/ratio) - generate with typescale.net: base size + ratio. [Kole: Every concept; Creator: 5 skills]
- Body line-height ≈150%; headings tighter; letter-spacing: leave body default, tighten large headings (kerning on big text is a "pro tip"). [Creator: 5 skills; Kole: 8 cheat codes; Kole: Typography]
- Use **rem**, not px, so type respects user settings. [Creator: Sajid typography; Creator: 5 skills]
- Serif = tradition/authority/print feel; sans = clean/modern; display for giant text only; a serif mixed with a sans adds personality ("printed menu"). [Kole: Typography; Creator: DesignSpo; Kole: 10 minutes]
- Text is ~80% of most sites - make the copy move (word swaps, hand-drawn underlines/circles over bold type) but only enough to pull attention to the words. [Kole: 4 hacks; Kole: 7 trends]
- Copy: plain language; shift from "what it does" to "how it helps/turns into decisions"; cut 90% of feature text next to a big image. [Kole: Four levels; Kole: 4 hacks; Kole: 10 minutes]

## 6. Components & page patterns worth copying
- **Hero**: stacked (headline then product visual) beats side-by-side; colour pops come from the product UI; consider a real input (search/prompt box) in the hero so the visitor is already engaged. [Kole: Four levels; Kole: Google AI redesign]
- **Logo strip**: 41 of 50 SaaS sites had one; simple row or marquee with edge gradient + progressive blur. [Kole: 7 layouts]
- **Nav**: visual hierarchy (outline/solid primary CTA, centred secondary links); mega menu signals depth. [Kole: Four levels]
- **Cards on dark band**, **thin cropped photo with profound text + gradient under it** as an interlude. [Kole: Website layouts 2024]
- **Show the product**: slightly edited screenshots of the real UI beat lame icons; use mockups (AI-generated device scenes) to present. [Kole: SaaS mistakes; Kole: present UIs]
- **Loaders/preloaders short**; content under the loader moves too. [Kole: 5 trendy animations]
- **Empty/loading/success/error states, onboarding that builds the product to the user's needs** (ask a question or two, then configure), interlinked pages (Wikipedia-style) rather than sidebar-only. [Kole: vibe coder; Kole: Product designer]
- **Portfolio**: headshot above the fold, concise intro (name + what you do), 2-3 pages max, 2-3 strong case studies. [Kole: Portfolio breakdown; Kole: no experience]

## 7. Motion & interaction
- Five types: entrance, hover/click, scroll, looped, mouse. Keep subtle; "too big or flashy" slows the site and overwhelms. [Kole: 5 trendy animations]
- Top industry techniques (Larose): scroll tracking (progress 0-1; GSAP ScrollTrigger / Framer `useScroll`), **smooth scroll (Lenis / Locomotive)** so scroll-linked motion isn't jumpy, viewport detection (IntersectionObserver or GSAP/Framer), CSS `position: sticky` (native, bug-free), **easing sets the mood** (slow/fast/bouncy), text splitting (SplitText / SplitType - handle a11y and resize). Bonus: map() range remap, lerp in rAF, shaders. [Creator: Larose top 5]
- Micro-interactions create "peaks" (peak-end rule): hover colour change, field confirmation, smooth transitions. [Creator: Psychology of premium] Buttons nearly always get a small animation; **scroll-jacking sparingly if ever**. [Kole: Think like a genius designer]
- Parallax in the margins gives life without crazy backgrounds; entrance of an illustrated object (fly in, bob slowly). [Kole: 4 hacks]
- Always use easing, almost never linear. [Kole: Swipe interactions]
- Break pattern once: after the dashboard/hero, take the moment to fade UI out and bring in simple text on features. [Kole: Captivating UI sections]
- **Performance of fancy sites**: animate `transform`/opacity, avoid drop shadows, measure with DevTools FPS meter; clip-path masks instead of SVG masks; CSS scroll-driven animations + sticky as alternatives to scroll-jacking. [Creator: Lando Norris stack]
- 3D: product model in Three.js + GSAP ScrollTrigger + Lenis + SplitText, scrub linked to scroll progress with modular thresholds. [Creator: Codegrid 3D scroll] No-code 3D: Spline, or Blender -> exported video. [Kole: no-code 3D website]
- Full-height background video (100vh) that complements the design tells a story - but keep file small (+). [Creator: Next level websites]
- For code recipes -> [`creative-scroll-hero`](../creative-scroll-hero), [`designer-website`](../designer-website).

## 8. AI-assisted build workflow (anti-"vibe-coded look")
The three tells of a vibe-coded product: (1) components copied for how they look not why they exist (arrow direction, email in popover), (2) generic onboarding modal and sidebar-only navigation, (3) no opinion/product thinking. Also: emojis as icons, bright AI-picked colours, AI-picked layouts, KPI cards that do nothing, feature-per-page. [Kole: vibe coder; Kole: SaaS mistakes]

Those product-thinking tells stay in this section. For the clustered visual and copy fingerprint (gradient heroes, equal feature cards, fake trust, copy crutches), also run [`anti-vibe-ui`](../anti-vibe-ui). Use both lists.

The build workflow the sources converge on (10 steps plus two loops): [references/ai-build-workflow.md](references/ai-build-workflow.md). In short: give the model a design system, prompt in design vocabulary and ask for options, close the loop with screenshots at every breakpoint, then hand-edit the final 20%.

## 9. Stack choices
- Design: Figma (auto layout, variables, smart-animate prototypes) [Kole: Figma videos]. Prototype loaders: delay 1000 ms then 800 ms custom bezier. [Kole: Prototyping load animations]
- No-code/low-code: Framer, Webflow (animation, CMS, interactions) for brand sites; Webflow was the choice for the $5k tier example. [Creator: $500/$5k/$50k]
- Code: Next.js (+ Tailwind, Framer Motion/GSAP, Lenis, Three.js/R3F when 3D). [Creator: Awwwards portfolio; Creator: Larose]
- Asset sources and tools: see [references/techniques.md](references/techniques.md) §Resources.

## 10. Performance, SEO, accessibility (short list)
- A11y: semantic HTML (headings for structure, not size); real `<label for>`; never positive `tabindex`; `tabindex=0` on scrollable regions; keyboard works (space/escape/arrows); no timing-dependent interactions; honour `prefers-reduced-motion` (kill/replace animation); test with Lighthouse and DevTools vision emulations (reduced contrast, colour-blind). [Creator: Accessibility]
- Text splitting hurts screen readers unless handled. [Creator: Larose]
- Performance: transform-only animation, no drop shadows, FPS meter, short preloader, compress video; check on a mid-range phone (+).
- SEO (+ well-known practice, not in sources): one H1, descriptive titles/meta, alt text, Open Graph image, fast LCP, sitemap, structured data.

## 11. Polish checklist (run before launch)
- [ ] Hero: single message, one primary CTA with top contrast, product/visual proof above the fold, passes the 5-second test.
- [ ] Hierarchy on every section: one focal point; ≤2 weights, ≤2 text colours; ≤6 sizes.
- [ ] Spacing on 4/8 grid; generous; dividers/cards removed where distance suffices.
- [ ] Colour: neutral base, one brand hue, semantic colours; contrast passes; no AI-default gradients/emoji icons.
- [ ] Icons: one set, SVG, matched stroke, sized to text line-height; labelled or tooltipped.
- [ ] Consistency: one radius scale, one button style per role, soft or no shadows.
- [ ] Layout rhythm varies; at least one deliberate pattern break; no repeating image-left/text-right wall.
- [ ] Motion has a purpose, consistent easing, reduced-motion fallback, 60 fps on scroll.
- [ ] States: hover/active/focus/disabled/empty/loading/success/error; every action responds.
- [ ] Copy: plain language, "how it helps", no jargon; microcopy and 404/finishing touches have personality. [Kole: 4 hacks]
- [ ] Mobile: one screen one purpose; thumb-reachable actions; bento collapses to one column. [Kole: Mobile UI; Creator: Cursor 3 ways]
- [ ] Performance/a11y/SEO checks run; screenshots at breakpoints.
- [ ] Trust: logos/testimonials/real numbers; present the work well (mockups, walkthrough).

## Related skills

- [`designer-website`](../designer-website): the site-wide system once a concept exists (nav, page transitions, preloader, cursor, per-page audits, QA)
- [`creative-scroll-hero`](../creative-scroll-hero): scroll-driven and 3D hero recipes
- [`anti-vibe-ui`](../anti-vibe-ui): ban list and audit for the visual AI-slop fingerprint. Section 8 here covers the product-thinking tells. Run both.
- [`nextjs-design-system`](../nextjs-design-system): owns tokens and primitives on a Next.js app
- [`copy-style`](../copy-style): rules for user-facing English
