# Techniques and per-video notes

Tags: **(+)** = my addition from well-known practice, not in the transcripts. Everything else is paraphrased from the named video (URLs in [sources.md](sources.md); tag key in [sources.md](sources.md)).

## 1. Kole Jain: web and landing page craft

**4 Levels of Landing Page UI/UX** - L1 template look: side-by-side hero, identical nav items, no animation, images doing colour work. L2 (~6/10): stacked hero, colour comes from product dashboard, white buttons, outline on primary nav button. L3 (~8/10): shorter compact sections, hierarchy from colour+size, mega menu. L4: flexible layouts, copy shifts from "what it does" to "how it helps" (analytics -> decisions), colour threaded through page, motion and detail. "The difference between good and great is almost never one big thing."

**4 UI Design Hacks to Kill Boring Designs** - (1) break the grid/box: centre text, scatter elements around it, but keep spacing so elements are context not clutter; (2) nail the vibe/identity (playful vs sterile; "modern became synonym for sterile"); (3) motion even where not required: parallax on elements living in margins, an object that flies in and bobs slowly; (4) animate text since text is ~80% of a site; use human language ("we sweat the details"); finishing touches (404 etc.) are the place to be quirky.

**The stupid simple way to learn UI/UX (10 min)** - Learn by stealing: pick one design, annotate (spacing, hierarchy, grouping), clone it, do the feature section, clone a second site with a different layout, then restyle your layout twice for two user types. Layout decisions follow "what is the content trying to do". Add a noise texture over background (also helps text contrast). 28-day plan.

**Formula behind captivating sections** - structure + rhythm + surprise. 5-second scroll test. Restraint (clear grid) beats crammed. Animation should introduce the product early (fade text out, dashboard in) rather than showing cool-but-irrelevant motion; single-section hover demos (Intercom). Break the expected pattern once; keep mobile onboarding as the captivating moment.

**How to think like a genius UI/UX designer** - Think of web design as story. Start from user intent (rent a vacation: search bar first). Two content steps: decide what to display, then structure it (truncate names, circle behind icon for contrast). Animations add clarity/function; buttons almost always a small animation; scroll-jacking sparingly if ever; "Load more" > infinite scroll (footer access); design systems = architecture for expansion; you break it with intention.

**7 Modern UI Layouts from 50 Top Software Companies** - Logos strip on 41/50 sites; marquee with edge gradient + progressive blur; competitor-comparison section; and a hero layout shared by ~30 sites listed. Figma file offered.

**Website Layouts 2024** - nine trending sections, e.g. cards on a dark band (tight spacing precision), a thin cropped photo with profound text as an interlude with gradient under the text and a carefully cropped aspect ratio.

**Awful to Amazing** - good ≠ interesting. Wireframe with variety (1-4 columns, full-screen, cards) - repeating image/text columns is the boredom culprit (Shopify as varied example). Break the box (overlaps, offset cards, elements extending out of frame). Image quality matters; AI images ok where they fit.

**8 Web Design Hacks** - hierarchy by weight+colour (≤2 weights, ≥1 weight step apart; text colours primary + 45-70% opacity), more space/fewer containers/lines, consistently-styled simple icons at intended size (rest of list not captured in extract).

**8 UI/UX Cheat Codes** - kerning on large text; HSB-based palettes from a base colour (don't touch hue, change S/B); card layouts: remove labels, prioritise info, give lesser info its own row; 4/8 px grid with nudge 8; accent-tinted dark/light backgrounds (GitHub navy, Studio Rubric light orange); Tailwind 50/500 pairing; layer cards by +4-6 brightness, -10-20 saturation.

**5 Trendy Animations** - five types: entrance, hover/click, scroll, looped, mouse. Preloader: keep short, move underlying content and background slightly too. Subtle > flashy (slows site, overwhelms). Examples: Fabric, One Nil.

**7 UI trends slept on** - text swapping (two text styles in one spot), hand-drawn scribbles/arrows over crisp text, interesting type found via inspect-element, video morph; use with restraint.

**Redesign breakdowns (Fisker, Google AI, skincare, finance dashboard, Spotify Wrapped)** - method: critique why it fails, gather competitor inspiration, build a roadmap/outline (can be AI-generated), steal patterns, keep one identity system (mesh gradients + noise + fully rounded corners for AI brand), put an engaging input in the header, merge fragmented landing pages into one flow, tighten spacing to create hierarchy, avoid overlong pages.

**Product / vibe-code tells** - see SKILL.md §8. Extra details: arrow direction in popover shows copy-without-reason; email in popover only useful with multi-account; date pickers: calendar+typed input beats three dropdowns; modal slide onboarding explains rather than removes complexity; Wikipedia-style cross-linking; "before you prompt answer the questions this video asks".

**Color videos** - see SKILL.md §4; extra: Vercel-like mix ~90% black, 8% white, 2% accent; four layers (neutral foundation with ~4 bg levels, brand ramp 500/600 in light and 300/400 in dark, semantic colours, chart OKLCH hue steps 25-30); "double the distance" ramp rule for dark mode; tint bg toward the accent rather than pure black/white; Tailwind 50/500 pairing; layer cards by +4-6 brightness and -10-20 saturation; "if you need a gradient, use variations of one colour, but it's cleaner with no gradient".

**Presenting designs** - showcase (portfolio): plain/blurred-circle backgrounds, "exploding the image" where the UI bleeds off-screen, skew lightly, pop out key frame, avoid perfect grid; professional: clean mockups. AI is poor at thoughtful UIs but good at mockups; example prompt shape: device on a lived-in scene, blurred background, soft shadows, moody lighting.

**Micro-animations (11)** - hover, press, toast sliding up, reorder cards where others move to fill gap, shimmer gradient stroke, delayed (≈1 s) hover tooltip; Figma smart-animate requires identical layer names across frames.

**Loading animations (Figma -> code)** - loader panel slides up (y -100%, ~1.3 s, Expo in-out), content beneath rises too, nav fades in after; in Figma prototype: 1000 ms delay, 800 ms custom bezier, nav fade 200 ms ease in-out. Code: GSAP timeline, paused, chained `.to()`.

**Business** - pricing: hourly (guideline ranges are location-specific), flat project (break-even = hours x rate, adjust for client value/interest), value-based (5-10% of additional revenue, per transcript). Portfolio: headshot, concise intro, simple architecture; fake projects from briefs; 2-3 case studies; case study = problem, solution snapshot, process, outcome (8 steps). Landing clients: sell the business problem (more customers), niche down, think marketing not just visuals.

## 2. External creators: distilled technique notes

- **Self-Made Web Designer, 7 minutes**: don't rely on F-pattern; use visual hierarchy; CTA contrast; palette checks with contrast checker; 60-30-10 as a starting guideline; H1 biggest, paragraph plain; conversion = reduce friction + motivating.
- **Self-Made Web Designer, 5 skills**: typography (type scale: base size + ratio via typescale.net, rem, body line-height ~150%, tighten heading letter-spacing, free fonts), layout (12-col, 8-pt spacing, visual hierarchy via size/contrast/alignment), colour (2-3 colours with jobs, opacity variants, contrast check, don't start palettes from scratch), conversion (design for action; a prior pretty redesign dropped sales).
- **Self-Made Web Designer, process**: onboarding (discovery call, contract + first payment), design (wireframe -> design in bite-size steps; font choice in wireframe sticks), development, launch, offboarding; over-communicate; one revision per step; Trello template.
- **Sajid, top-tier websites**: 5+ rules: as little design as possible; similarity+proximity (Gestalt); more spacing than you think; use a design system; hierarchy is everything (start small, size/weight/colour).
- **Sajid, typography**: hierarchy via size, colour, spacing (proximity), weight; deemphasise secondary info to emphasise the title; px -> rem; line-height.
- **Sajid, UI colours**: roles (neutral, brand, semantic); HSL/OKLCH; neutral dark palette with lightness steps; light comes from top; CSS variables; subtle border gradient highlight + shadow for depth; Tailwind v4 default OKLCH.
- **DesignSpo typography**: serif/sans history and associations (serif = tradition, trust; sans = modern), pick font to match the project's tone of voice, leading = line height.
- **Satori layout**: guide the eye (direction, hierarchy/visual weight, flow), grids (column, manuscript, modular, compound; hierarchy grid), rule of thirds, friction and flow, ask for the single most important element.
- **Phoebe Yu Swiss**: grid + typography (Helvetica) + only necessary content; "no-BS navigation"; efficiency; form follows function.
- **Sam Crawford premium**: 50 ms impression, halo effect, cognitive load (premium = calm, hierarchy), peak-end rule via micro-interactions, extreme whitespace as confidence (Hermès, Bottega), Stripe/Figma clear layouts; 3-step framework: engineer first impression, war on cognitive load, hunt micro-interaction opportunities.
- **Olivier Larose top 5**: scroll tracking; viewport detection; CSS sticky; easing; text splitting; bonus: map(), lerp(), shaders. 80/20: a few techniques repeat across award sites. Smooth scroll (Lenis/Locomotive) required for scroll-linked animation.
- **Syntax (Lando Norris site)**: multi-layer 3D with roughness maps; clip-path masks; mostly transform animations, no drop shadows; DevTools FPS meter; coloured console logs as easter egg (percent-C styling); loader copy as a tip of the hat; native scroll-driven animation + sticky as less intrusive options.
- **Codegrid**: Three.js model in a page; GSAP ScrollTrigger scrub, pinning with pin spacing, SplitText on headings, Lenis, modular timeline array with scroll-progress thresholds, rotate model mapped from scroll range.
- **Nicolai Palmkvist**: full-height video background (100vh) that complements the design and tells a story; header with negative margin overlaying the video; sources: stock video sites; needs transparent/dark-friendly clip.
- **Jason Zubiate (Awwwards portfolio)**: goal -> 10 seconds to wow -> art direction/identity -> mood board -> palette (Tailwind) + type -> wireframe -> Figma desktop+mobile -> Next.js; hero with mouse-reactive horizontal video reel that expands into the About section.
- **Flux Academy tiers**: $500 template (no brand strategy/copy/custom interaction/CRO), $5k (brand story, content strategy, built to convert, Webflow animation/CMS), $50k (iterations, performance optimisation, custom interactions, accessibility audits, integrations like HubSpot/Segment).
- **Web Dev Simplified accessibility**: contrast AA/AAA; semantic HTML; labels with `for`; tab order (no positive tabindex, tabindex=0 for scrollable areas); keyboard operability; no time limits; prefers-reduced-motion / contrast media queries; Lighthouse; DevTools emulate vision deficiencies.
- **Chase AI 7 levels**: prompt -> design skills -> references/inspiration -> cloner/teardown skill -> component-level pulls (21st.dev), subtle ~15 s looping bg video -> outside tools (Stitch: variants for layout/colour/images) -> custom WebGL/shaders/3D. Articulating taste needs vocabulary. Order of levels 3-5 paraphrased loosely.
- **Create a Pro Website (Claude Code workflow)**: gather business info/logo/colours/photos/video; install front-end-design (Anthropic) + UI/UX Pro Max skills; browse Awwwards for inspiration; prompt names the skill, company, goal, and says "ask me questions"; plan mode; scroll-driven video; fit key elements above the fold; zip folder contents (not the folder) for upload.
- **AI LABS Claude design skills**: skills that force a committed direction ("break the default" derived from Anthropic's frontend-design); separate functional (dashboard) vs marketing skills; shadcn skill vs shadcn MCP (skill loads on demand); engine-based skill picks palette/fonts/layout per industry; GSAP skill to avoid default slide-in-on-scroll; mobile skill: thumb zone, limited font sizes.
- **AI LABS Cursor 3 ways**: clone a reference; give a design system (shadcn theme) instead of "make it pretty"; premium components (React Bits) with Framer Motion; Google Fonts via embed code; specific animation prompts; bento -> single column on mobile.
- **DesignCode Three.js + Claude**: local desktop agent with browser/computer use and MCP; best inspiration; highest effort; vocabulary prompts ("parallax"); ask for prototype options; skills incl. writing skill (anti AI-slop); generate video instead of 3D where possible.
- **OpenAI Codex**: sketch + photo -> describe behaviours (3D globe, tooltip, travel lock screen); responsive checks with screenshots, dark mode; browser tool loop before PR.
- **DevForge**: AI for boilerplate/tests/config; not core logic, critical paths, security; understand then implement; critically review.
- **Jenny Wen**: design process is no longer reliable; solution-first via AI prototypes; trust practitioner judgement; attend user research regularly.
- **uxpeak psychology**: smart defaults and goal-gradient are already in SKILL.md §3b (Tesler's Law, Goal-Gradient). Also: reciprocity (show a useful partial result before signup), IKEA/endowment (let people choose or build before the account screen; button says Continue), contrast/anchoring (never show a price alone), loss aversion used sparingly and only with a true cost. Do not fake urgency, scarcity, progress, results or reviews. Checks: [ux-laws.md](ux-laws.md).

## 3. Prompt templates (+ mine, built from the workflow above; adjust per project)
(+) **Direction brief**: "Audience: X. Primary action: Y. Feeling: A, B, C. References: [urls/screenshots] - copy structure and spacing from ref 1, colour mood from ref 2, motion from ref 3, do not copy assets. Design system: [tokens/shadcn theme]. Typography: one family + one serif accent, scale ratio 1.25, body 150% line-height. Colour: neutral base, one brand hue, semantic colours; no emojis, no gradients except same-hue. Motion: GSAP+Lenis, ease [x], reduced-motion fallback. Provide 3 layout options for the hero before building. Ask me questions first."
(+) **Self-QA**: "Screenshot at 375, 768, 1280, 1920 and dark mode; list hierarchy problems, contrast failures, spacing off 8 px grid, any repeated image/text rows; fix and re-screenshot."

## 4. Resources named in the videos
UIverse (copy UI elements to Figma), Logo System, Fonty (font pairing), a motion editor for animating designs (Kole: *20 Underrated Web Design Resources*), Mobbin (UI/flow library, sponsor), 21st.dev, React Bits, shadcn/ui, Tailwind colours, Coolors, UI Colors, typescale.net, Google Fonts, Spline and Blender (3D), Stitch, Awwwards, Dribbble, Lenis, Locomotive Scroll, GSAP (ScrollTrigger, SplitText), SplitType, Framer Motion.
