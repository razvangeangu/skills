---
name: kolejain-website-craft
description: >-
  Use when designing or building a marketing site, landing page or portfolio
  that must look professional and not AI-generated: strategy, hierarchy, colour,
  type, layout, motion, AI-assisted build workflow, accessibility/performance
  and a polish checklist, distilled from Kole Jain's UI/UX channel plus 25 top
  web-design videos. Sits upstream of designer-website and creative-scroll-hero.
  Triggers: website craft, landing page, marketing site, portfolio, hierarchy,
  type scale, colour system, polish checklist, not vibe-coded, Kole Jain.
---
# Website craft (Kole Jain + 25 external videos)

Opinionated end-to-end process for "the best website ever". Sources: all 54 @kolejain videos plus 25 videos by other creators (see [references/sources.md](references/sources.md)). Deep detail, numbers and per-video notes: [references/techniques.md](references/techniques.md). Channel overview: [references/channel-summary.md](references/channel-summary.md).

Convention: `[Kole: x]` / `[Creator: x]` = idea comes from that video (key with URLs at the bottom). **(+)** = my addition from well-known practice, not from the transcripts. Transcripts are auto-captions; numbers are quoted as spoken.

## 0. How this skill relates to the others
- [`designer-website`](../designer-website) = site-wide system after the concept exists (nav, page transitions, preloader, cursor, per-page audits, QA). [`creative-scroll-hero`](../creative-scroll-hero) = the scroll-driven / 3D hero code recipes (GSAP, Lenis, canvas, R3F). **This skill sits upstream and around them**: strategy, taste, hierarchy/colour/type rules, the "don't look vibe-coded" tests, AI prompting workflow, conversion, final polish. Don't re-derive their code recipes; load them for the build phase.
- The "don't look vibe-coded" tests in §8 overlap [`anti-vibe-ui`](../anti-vibe-ui) (ban list and pre-ship audit for the AI-slop fingerprint). Use both. On a Next.js app, [`nextjs-design-system`](../nextjs-design-system) owns tokens and primitives. User-facing English follows [`copy-style`](../copy-style).
- Typical order: this skill §1-§6 -> [`designer-website`](../designer-website) for the system -> [`creative-scroll-hero`](../creative-scroll-hero) for the hero -> this skill §9-§11 for audit.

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
**Phase A - Brief (30-60 min)**
- Write: audience, single primary action, 3 adjectives for the feeling, proof you have (logos, numbers, testimonials), assets you can use (logo, photos, video, copy). Gather assets first. [Creator: Claude Code workflow; Creator: Awwwards portfolio "identify the main goal"]
- Don't wait for a perfect process: ship a solution-first prototype in code and judge by feel; the old step-by-step design process no longer guarantees good work. [Creator: Jenny Wen]
- Decide the price/complexity tier honestly (template vs custom-brand vs systems-level): what separates tiers is brand strategy, copy, custom interactions, conversion thinking, CMS, performance, accessibility audit and integrations. [Creator: $500 vs $5k vs $50k]
- Client work? Discovery call, signed contract + first payment before design, one revision per phase, present walkthroughs (don't just send a URL). [Creator: Web design process]

**Phase B - Reference & identity**
- Collect 5-10 references (Awwwards, Mobbin, Dribbble, Godly-type galleries (+)). Annotate each: spacing, hierarchy, what's grouped with what, how it moves. [Kole: 10 minutes]
- Build a mood board and write the visual identity as vocabulary (e.g. "parallax", "bento", "marquee", "noise", "mesh gradient", "progressive blur") because you can only prompt for what you can name. [Creator: Three.js w/ Claude; Creator: 7 levels]
- Pull palette from the imagery (earthy images -> earthy palette), 2-3 accent colours max, mix one serif for personality if the product warrants it. "None of this came from a formula." [Kole: 10 minutes]

**Phase C - Structure**
- Wireframe first; if the wireframe is boring the page stays boring. Mix 1/2/3-column rows, full-bleed bands, cards. [Kole: Awful to amazing]
- Section order for a product/landing page: hero with a live or visual proof of the product -> logo strip -> how it works (big images, little text) -> features (full-screen tabs / bento) -> testimonials/social proof -> pricing/CTA -> footer. [Kole: 10 minutes; Kole: 7 layouts from 50 companies]
- Run the 5-second scroll test: could someone get the idea scrolling for 5 seconds? [Kole: Captivating UI sections]

**Phase D - Visual design** (rules in §3-§5), prototype in Figma or directly in code; prototype animations before coding them. [Kole: Loading animations]

**Phase E - Build** (§7 tooling + §8 AI workflow), then **Phase F - Polish & QA** (§9-§11).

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

Workflow that the sources converge on:
1. **Give it a design system, not "make it pretty"**: shadcn/ui + theme, or your own tokens file; cite specific components (React Bits, 21st.dev) and ask for the dependency (Framer Motion). [Creator: Cursor 3 ways; Creator: 7 levels]
2. **Install design skills** (Anthropic front-end-design, UI/UX Pro Max, GSAP skill, shadcn skill+MCP); skills load on demand whereas MCP sits in context. Look for skills that force a *committed direction* ("break the default"). [Creator: Claude Code workflow; Creator: Claude design skills]
3. **Clone to learn, then diverge**: feed screenshots/teardown of a reference, then change layout, colour scheme, images. Screenshots alone don't clone; use a teardown pass to learn the vocabulary. [Creator: Cursor 3 ways; Creator: 7 levels]
4. **Prompt in design vocabulary and ask for options** (typography, layout, colour variants) before committing. Be specific about animation ("parallax on hero image, scrub on scroll"), not "make it animated". Ask GPT/Claude to write the prompt for a specific 3D/animation effect. [Creator: Three.js w/ Claude; Creator: Cursor 3 ways]
5. **Plan mode + have the AI ask you questions**; end the prompt with "ask me what you need". [Creator: 7 levels; Creator: Claude Code workflow]
6. **Run best-model/high effort for design**; use a writing skill so copy doesn't sound like AI. [Creator: Three.js w/ Claude]
7. **Close the loop**: screenshots at each breakpoint and in dark mode as part of the prompt; browser tool for self-check. [Creator: Codex]
8. **Hand-edit the final 20%**: remove cards that do nothing, rebuild KPI layouts, fix hierarchy, add real graphics. [Kole: SaaS mistakes]
9. **Understand the code you ship**; use AI for boilerplate, not core logic/security. [Creator: Vibe coding is a trap; Kole: vibe coder]
10. Original character comes from your references, a short subtle background video loop, and non-default 3D/shader work (+, consistent with [Creator: 7 levels]). "Truth be told, if there were one special skill everyone's site would look good."
- Whiteboard/photo sketch -> describe behaviour -> let the agent build and screenshot (Codex flow). [Creator: Codex]
- Kole's Figma->AI loop: design in Figma, paste link into a code-gen tool, or prompt Claude with one reference image + purpose + icon library + "hover effects on" and then hand-fix fonts/alignment/colour/contrast. [Kole: Vibe coding a pro UI]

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
- [ ] Layout rhythm varies; at least one deliberate pattern break; no repeating image-left/text-right wall.
- [ ] Motion has a purpose, consistent easing, reduced-motion fallback, 60 fps on scroll.
- [ ] States: hover/active/focus/disabled/empty/loading/success/error; every action responds.
- [ ] Copy: plain language, "how it helps", no jargon; microcopy and 404/finishing touches have personality. [Kole: 4 hacks]
- [ ] Mobile: one screen one purpose; thumb-reachable actions; bento collapses to one column. [Kole: Mobile UI; Creator: Cursor 3 ways]
- [ ] Performance/a11y/SEO checks run; screenshots at breakpoints.
- [ ] Trust: logos/testimonials/real numbers; present the work well (mockups, walkthrough).

## 12. Common mistakes (consolidated)
Boring repeated layout; bright backgrounds; coloured icons; too many colours; harsh Figma-default shadows; inconsistent radii/buttons; too-tight spacing; hierarchy by size only; decorative scroll animation that delays the product; scroll-jacking; no empty states; modal onboarding; every page linked only via the sidebar; AI-chosen colours/layout; emojis; pretty-but-no-conversion; shipping code you can't explain; starting design at the header instead of the key functionality. [Kole + Creators, see §1-§8]

## Source key (cited tags -> video)
Kole = Kole Jain. Full list of all 79 videos with URLs: [references/sources.md](references/sources.md).
| Tag | Video | URL |
|---|---|---|
| Kole: vibe coder | Why everyone can tell you're a vibe coder | https://www.youtube.com/watch?v=NHOCPS1G1xw |
| Kole: SaaS mistakes | 5 SaaS UI/UX mistakes that SCREAM you Vibe Code | https://www.youtube.com/watch?v=PDcQJOPby1k |
| Kole: 7 mistakes | 7 UI/UX mistakes that SCREAM you're a beginner | https://www.youtube.com/watch?v=AH_ugxmLeUM |
| Kole: 60-30-10 | Why the 60-30-10 Rule is RUINING Your UI Designs | https://www.youtube.com/watch?v=66oOi9OLMCw |
| Kole: 7 colour mistakes | The 7 Color Mistakes that RUIN your UI Designs | https://www.youtube.com/watch?v=EOcY3hPMQkk |
| Kole: Every concept | Every UI/UX Concept Explained in Under 10 Minutes | https://www.youtube.com/watch?v=EcbgbKtOELY |
| Kole: 8 cheat codes | The 8 UI/UX Cheat Codes for INSTANTLY Better Designs | https://www.youtube.com/watch?v=c1TvOcKdBVE |
| Kole: 8 hacks | 8 Web Design Hacks To ACTUALLY Make Your Designs Better | https://www.youtube.com/watch?v=Lp6ey4AyDzA |
| Kole: 10 minutes | The stupid simple way to learn UI/UX design in exactly 10 minutes | https://www.youtube.com/watch?v=9WVt1CelBfg |
| Kole: Four levels | The 4 Levels of Landing Page UI/UX Design | https://www.youtube.com/watch?v=eMMiLeo_UGI |
| Kole: 4 hacks | 4 UI Design Hacks to KILL boring designs | https://www.youtube.com/watch?v=SfX43uIubj4 |
| Kole: Captivating sections | The Formula Behind Truly Captivating UI Sections | https://www.youtube.com/watch?v=tNMAFjzapOk |
| Kole: Think like a genius designer | How to think like a GENIUS UI/UX designer | https://www.youtube.com/watch?v=HE4rLEQpiXY |
| Kole: Product designer | Stop Making Pretty UIs. Think Like a Product Designer | https://www.youtube.com/watch?v=ADaQuZS04Rc |
| Kole: 7 layouts from 50 | 7 Modern UI Layouts from 50 Top Software Companies | https://www.youtube.com/watch?v=VPeTgU7la34 |
| Kole: Website layouts 2024 | Website Layouts To Make A Professional Website Design in 2024 | https://www.youtube.com/watch?v=P2ksReDwWkE |
| Kole: Awful to amazing | Awful To AMAZING Web Designs Easily | https://www.youtube.com/watch?v=ulSOdTgoGeY |
| Kole: 5 trendy animations | 5 Trendy Animations to Steal for Your Next Web Design | https://www.youtube.com/watch?v=ZsP20PN14O0 |
| Kole: 7 trends | 7 ui design trends that are CRIMINALLY slept on | https://www.youtube.com/watch?v=EHwZzWd-OnQ |
| Kole: Typography | Mathematically Perfect Typography for Web Design | https://www.youtube.com/watch?v=7sUUzOCv47U |
| Kole: Fisker redesign | I Redesigned a Failing Tesla WANNABE Full Website To SAVE It | https://www.youtube.com/watch?v=V3Omp1hm0Sg |
| Kole: Google AI redesign | I Redesigned Google's AI Website from SCRATCH | https://www.youtube.com/watch?v=pGYLZyBE32o |
| Kole: ONE change | Make ONE Design Change to Actually Land Clients | https://www.youtube.com/watch?v=5JxUJ1fuyO8 |
| Kole: present UIs | The DEFINITIVE process to present UIs like a pro | https://www.youtube.com/watch?v=7cTdCu8HMgM |
| Kole: Vibe coding a pro UI | Vibe Coding a Pro UI in SECONDS With AI | https://www.youtube.com/watch?v=xHD01_Onac0 |
| Kole: Swipe interactions | Master the 3 Types of CRAZY Mobile UI Swipe Interactions | https://www.youtube.com/watch?v=14h1VnkQvIc |
| Kole: Mobile UI | Everything you need to know about Mobile App UI's in 8 minutes | https://www.youtube.com/watch?v=Gfsd8NNuD9g |
| Kole: no-code 3D website | How hard is it to REALLY make a no-code 3D animated website? | https://www.youtube.com/watch?v=A_Ozpb0XDuw |
| Kole: 6 things | 6 Things You Probably Need to Hear (as a web designer) | https://www.youtube.com/watch?v=6CC8lLnqa28 |
| Kole: Portfolio breakdown | Professional Portfolio Breakdown | https://www.youtube.com/watch?v=ToJiXPTNnLY |
| Kole: no experience | Create A Portfolio With No Experience | https://www.youtube.com/watch?v=59XWYgN00nQ |
| Kole: Loading animations | Prototyping Professional Load Animations in Figma / Developing Premium Load animations (Parts 1-2) | https://www.youtube.com/watch?v=nl8OFGdx75w , https://www.youtube.com/watch?v=d4MF6pdAZNw |
| Creator: 7 minutes | Give Me 7 Minutes & Your Web Design Skills Will Take Off (Self-Made Web Designer) | https://www.youtube.com/watch?v=1NTKwpAVcHg |
| Creator: 5 skills | The Only 5 Web Design Skills That Actually Matter (Self-Made Web Designer) | https://www.youtube.com/watch?v=vbFn0C-pvis |
| Creator: Web design process | Complete Web Design Process (Self-Made Web Designer) | https://www.youtube.com/watch?v=T5JglDcd54A |
| Creator: Sajid top-tier | The Easy Way to Design Top Tier Websites (Sajid) | https://www.youtube.com/watch?v=qyomWr_C_jA |
| Creator: Sajid typography | The 80% of UI Design - Typography (Sajid) | https://www.youtube.com/watch?v=9-oefwZ6Z74 |
| Creator: Sajid UI colors | The Easy Way to Pick UI Colors (Sajid) | https://www.youtube.com/watch?v=vvPklRN0Tco |
| Creator: DesignSpo | The ULTIMATE Guide To Typography For Beginners | https://www.youtube.com/watch?v=AXpxZMRM1EY |
| Creator: Satori layout | The FULL 2026 Guide To Layout & Composition (Satori Graphics) | https://www.youtube.com/watch?v=PKfZ1gnVJ44 |
| Creator: Swiss web design | Swiss web design: simple, but it works (Phoebe Yu) | https://www.youtube.com/watch?v=qdHipyZgOTY |
| Creator: Psychology of premium | The Psychology of Premium Websites (Sam Crawford) | https://www.youtube.com/watch?v=f2mGqlLLqok |
| Creator: Larose top 5 | My Top 5 Techniques for Web Animation (Olivier Larose) | https://www.youtube.com/watch?v=9eHEOAn2FOA |
| Creator: Lando Norris stack | this website is insane (stack explained) (Syntax) | https://www.youtube.com/watch?v=HzL65tTeANs |
| Creator: Codegrid 3D scroll | This 3D Scroll Animation Makes Your Product Page Feel Alive (Codegrid) | https://www.youtube.com/watch?v=gIPk9j4byQs |
| Creator: Next level websites | Why My Websites Always Look Next Level (Nicolai Palmkvist) | https://www.youtube.com/watch?v=YvLgZiwoT3U |
| Creator: Awwwards portfolio | I Built an Awwwards-Level Portfolio (Jason Zubiate) | https://www.youtube.com/watch?v=_BZZkFzuLQs |
| Creator: $500/$5k/$50k | $500 vs $5,000 vs $50,000 Websites (Flux Academy) | https://www.youtube.com/watch?v=GFTDR8_q63M |
| Creator: Accessibility | The Only Accessibility Video You Will Ever Need (Web Dev Simplified) | https://www.youtube.com/watch?v=2oiBKSjOOFE |
| Creator: 7 levels | The 7 Levels of Building ELITE Websites with Claude Code (Chase AI) | https://www.youtube.com/watch?v=1PXFAFMgdns |
| Creator: Claude Code workflow | The EASY way to build a beautiful website with Claude Code (Create a Pro Website) | https://www.youtube.com/watch?v=fDTwHIKltpc |
| Creator: Claude design skills | Insane Claude Design Skills You Need To Build Beautiful Websites (AI LABS) | https://www.youtube.com/watch?v=Ot582-E61ac |
| Creator: Cursor 3 ways | 3 Ways to Build ACTUALLY Beautiful Websites Using Cursor AI (AI LABS) | https://www.youtube.com/watch?v=djDZHAi75dk |
| Creator: Three.js w/ Claude | How I Build Insane Three.js Websites With Claude Opus 5 (DesignCode) | https://www.youtube.com/watch?v=G-F5Qvy-7KM |
| Creator: Codex | Build beautiful frontends with OpenAI Codex (OpenAI) | https://www.youtube.com/watch?v=fK_bm84N7bs |
| Creator: Vibe coding is a trap | Vibe Coding is a Trap (DevForge) | https://www.youtube.com/watch?v=ya6520zh4pQ |
| Creator: Jenny Wen | The design process is dead (Hatch Conference) | https://www.youtube.com/watch?v=4u94juYwLLM |
