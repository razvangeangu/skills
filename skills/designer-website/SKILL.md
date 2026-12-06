---
name: designer-website
description: >-
  Use when building or redesigning a whole marketing website so it feels
  award-level and designer-made (Awwwards / landonorris.com calibre), not only
  the hero: site-wide design system, navigation and full-screen menus, page
  transitions, preloaders, cursor and hover micro-interactions, listings and
  detail pages, booking flows kept plain, footers, 404s, mobile adaptation,
  motion tokens, performance, accessibility and page-by-page audits. Pair with
  creative-scroll-hero for the scroll-driven hero itself. Not for dense app UI.
  Triggers: designer website, award-level site, page transition, preloader,
  full-screen menu, custom cursor, motion tokens, site audit, Awwwards.
---
# Designer website

Make a whole site feel authored: one idea, one visual language, one motion language, applied on every page, from menu to footer to 404. The model is landonorris.com by OFF+BRAND (Awwwards Site of the Year 2025). Apple product pages are the model for product storytelling. Calm hospitality and real-estate sites (Tengile MalaMala, White Desert, DDD Hotel, Vide Infra's residential sites) show how much of that craft a booking-led business can carry.

Before anything, read the project's brand and design files (BRAND.md, DESIGN.md, tokens, theme.json, any `*-notes.md` for this skill). Never invent a palette, typeface or voice the brand already defines. Extend the system, and record every extension in the design doc. For the hero or any scroll-driven story, also load the [`creative-scroll-hero`](../creative-scroll-hero) skill (pinned chapters, Lenis, canvas image sequences, React Three Fiber explode views, SVG line drawing, CSS scroll timelines). Upstream taste, hierarchy, colour, type and the "don't look vibe-coded" checks live in [`kolejain-website-craft`](../kolejain-website-craft). The default AI-slop ban list is [`anti-vibe-ui`](../anti-vibe-ui).

## 1. What makes a site feel designer-made

1. **One thread runs through everything.** Lando's helmet appears in the hero, the hall of fame, the On Track page, the footer and even the 404. Pick one brand-owned object or mark and reuse it on every page in a different role.
2. **A signature graphic layer.** Lando's fine contour lines sit behind every page. One quiet, recurring texture or line motif glues pages together more than any single effect.
3. **Two-voice typography.** Every Lando headline mixes a heavy tight sans with a thin serif; accent words switch face and color. Display type is huge and fluid. Use typography as image.
4. **A strict, tiny palette with one signal color.** Two alternating grounds, one ink, and a signal color only for buttons, focus ring, current state and a few words. The signal color always means interactive or important.
5. **One shape language.** Lando cuts one corner off every card, button and footer panel. Repeat a single geometric idea across the UI.
6. **Art-directed photography.** Photos are muted or graded to sit on the grounds, so the signal color is the brightest thing on screen.
7. **Every state is designed.** Menu open/close, current page (Lando strikes it with a hand-drawn line), hover, focus, loading, page change, empty, error, 404.
8. **A consistent motion language.** One default ease and duration (Lando: 0.75 s) everywhere; one reveal style for text (a color block wiping across each line); velocity-reactive marquees.
9. **The system is attribute-driven.** Effects become a vocabulary editors apply (`data-gl`, `data-rive` in Lando's Webflow), not one-off code per page.
10. **It still works.** Clear IA, keyboard scrolling, focus rings, CLS 0, 60 fps. Lando's weakest Awwwards scores were Usability (7.90) and Accessibility (7.00): a 2.5 s intro, unnamed links, reduced motion ignored. Beat them there.

## 2. Workflow

1. **Brief and audit.** One sentence for the brand, primary actions per page, sitemap, stack and who edits content. Screenshot every current template at 375, 768 and 1440 px.
2. **References.** 8 to 12 sites (Awwwards, Godly, Land-book, Mobbin Sites, Codrops). For each, name the exact move to borrow and on which page it lives.
3. **Thread and signature.** Choose the recurring object, the signature graphic layer, the shape language and the signal-color rules. Write them as four sentences.
4. **System.** Type scale, grid, spacing rhythm, color roles, image treatment, motion tokens. Put them in tokens first.
5. **Key screens.** Design home, one listing, one detail, menu open, footer, 404 and their mobile versions first. Every other page is composed from these.
6. **Motion storyboard.** Per page: entrance, section transitions, at most one wow moment, and the reduced-motion version.
7. **Prototype.** Build the motion layer as a small attribute/class API (section 9) on greybox content, then real content.
8. **Polish and audit.** Run section 15 on every template, on real devices.

## 3. Site-wide design system

### Type scale with a display tier
- Fluid modular scale (for example via utopia.fyi): ratio about 1.2 mobile, 1.333 desktop. Steps `-1` to `5` for UI and content, plus display steps `6 7 8` for hero, section openers, menu links and the footer sign-off.
- Display type: line-height 0.85 to 1.0, tracking -0.02 to -0.04em for sans (less for monospace). Body: 1.5 to 1.65 line-height, 60 to 75ch.
- Mix two voices inside display lines (weight, face, case or color), but never add a family the brand does not own.
- Define the scale once as tokens; replace ad-hoc `clamp()` values.

```css
:root {
  --step-0: clamp(1rem, 0.96rem + 0.2vw, 1.125rem);
  --step-3: clamp(1.73rem, 1.5rem + 1.1vw, 2.37rem);
  --step-6: clamp(3rem, 2rem + 5vw, 6rem);
  --step-8: clamp(4rem, 1rem + 12vw, 12rem);
}
.display { font-size: var(--step-8); line-height: 0.9; letter-spacing: -0.03em; }
```

### Grid and rhythm
- 12 columns desktop, 8 tablet, 4 mobile; gutter `clamp(1rem, 2vw, 2rem)`; one max width shared by header, content and footer.
- Break the grid on purpose: a full-bleed image after two contained ones, an offset caption, an inline image inside a display line.
- Alternate density and ground (light, dark). Vertical spacing from one scale (`--space-section: clamp(6rem, 12vw, 12rem)`).
- One composition per first viewport; one job per section.

### Color usage
- Two alternating grounds, one ink, one signal color, one or two in-between tones so grounds never jump abruptly.
- Signal color is reserved for primary CTA, focus ring, current state and small accents.
- Background color changes between sections are a strong chapter marker (`data-bg` sections plus one ScrollTrigger tweening the body background).

### Image art direction
- One treatment rule (grade, shared aspect ratios such as 4:5, 3:2, 16:9). Grade in the pipeline, not with runtime CSS filters.
- Consistent crops; no busy photos behind text without a scrim.
- Always set dimensions or `aspect-ratio`, `srcset`/`sizes`, AVIF/WebP, lazy loading below the fold, `fetchpriority="high"` only on the LCP image.

### Motif usage
- List each motif with where it may appear and how often.
- Motifs animate only in their own way (a line always draws, a window always lights).

## 4. Navigation and menu

- **Header:** small, quiet, always reachable. Transparent over the hero, solid after, hides on scroll down and returns on scroll up (4 to 8 px threshold). Keep the primary CTA in the header at all sizes.
- **Full-screen menu:** huge display links, current page marked with the brand line, secondary links small at the bottom, optional muted image preview per link on desktop hover, signature texture behind. Open 500 to 700 ms with links staggered 40 to 60 ms; close faster (300 to 400 ms). The button morphs into a close icon.
- Keep an inline nav on desktop when there are more than 4 or 5 important destinations; use the full-screen menu on tablet and mobile.
- Accessibility: `<button aria-expanded aria-controls>`, focus moves in and is trapped, Escape closes and returns focus, body scroll locked, real `<a>` links.

```js
const btn = document.querySelector("[data-menu-toggle]");
const menu = document.getElementById(btn.getAttribute("aria-controls"));
const open = () => {
  menu.hidden = false; btn.setAttribute("aria-expanded", "true");
  document.documentElement.classList.add("menu-open");
  gsap.timeline()
    .fromTo(menu, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", duration: 0.6, ease: "expo.inOut" })
    .from(menu.querySelectorAll("[data-menu-link]"), { yPercent: 100, autoAlpha: 0, stagger: 0.05, duration: 0.5, ease: "expo.out" }, "-=0.25");
  menu.querySelector("a")?.focus();
};
```

```js
let last = scrollY;
addEventListener("scroll", () => {
  const y = scrollY, h = document.querySelector("[data-header]");
  if (Math.abs(y - last) > 6) h.classList.toggle("is-hidden", y > last && y > 120);
  h.classList.toggle("is-solid", y > innerHeight * 0.6);
  last = y;
}, { passive: true });
```

## 5. Page transitions

Rules: 400 to 900 ms total; the new page is interactive immediately; never block back/forward; none on reduced motion; use the brand thread (Lando: a lime panel with the animated logo).

| Stack | Tool | Notes |
| --- | --- | --- |
| Any MPA (WordPress, Webflow, static) | Cross-document View Transitions | Zero JS, progressive; Chromium and Safari 18.2+; Firefox navigates normally. Start here. |
| MPA wanting full control | Barba.js or Taxi.js (Lando) | PJAX swaps a container; re-init scripts, analytics, forms and widgets on every swap. |
| Next.js / React | React `<ViewTransition>` (experimental) or Motion `AnimatePresence` | Keep shared-element names stable; test streaming. |

```css
@view-transition { navigation: auto; }
::view-transition-old(root) { animation: 300ms var(--ease-in) both fade-out; }
::view-transition-new(root) { animation: 500ms var(--ease-out) both slide-up; }
.card-media { view-transition-name: var(--vt-name); } /* same name on card and detail hero */
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; } }
```

```js
import { Core, Transition } from "@unseenco/taxi";
class Panel extends Transition {
  onLeave({ done }) { gsap.to(".tx-panel", { yPercent: 0, duration: 0.5, ease: "expo.inOut", onComplete: done }); }
  onEnter({ done }) { gsap.to(".tx-panel", { yPercent: -100, duration: 0.6, ease: "expo.inOut", onComplete: done }); }
}
const taxi = new Core({ transitions: { default: Panel } });
taxi.on("NAVIGATE_END", () => { ScrollTrigger.refresh(); initPage(); });
```

Markup: `<main data-taxi><article data-taxi-view>...</article></main>`; links to booking engines, downloads and language switches opt out with `data-taxi-ignore`. Barba is equivalent.

## 6. Preloader and intro

- Default: no preloader. Show the real page with a poster frame immediately.
- Allowed only for a heavy hero: under 1 s on fast connections, never blocking content over 2 s, real progress or a brand-mark animation.
- Once per session (`sessionStorage`), skipped on reduced motion and internal navigation.
- The intro hands off into the hero (the logo becomes the window), not a fade to white.

## 7. Cursor, hover and micro-interactions

**Custom cursor:** desktop with a fine pointer only, and only where it adds meaning ("Drag", "Play", "View"). Never hide the native cursor on text, forms or booking flows.

```js
if (matchMedia("(hover: hover) and (pointer: fine)").matches && !reduce) {
  const dot = document.querySelector(".cursor");
  const x = gsap.quickTo(dot, "x", { duration: 0.35, ease: "power3" });
  const y = gsap.quickTo(dot, "y", { duration: 0.35, ease: "power3" });
  addEventListener("pointermove", (e) => { x(e.clientX); y(e.clientY); });
  document.querySelectorAll("[data-cursor]").forEach((el) => {
    el.addEventListener("pointerenter", () => dot.dataset.label = el.dataset.cursor);
    el.addEventListener("pointerleave", () => delete dot.dataset.label);
  });
}
```

**Magnetic hover:** primary CTAs and round icon buttons only, under 6 to 10 px, spring back. Not on nav text, lists or touch.

```js
el.addEventListener("pointermove", (e) => {
  const r = el.getBoundingClientRect();
  gsap.to(el, { x: (e.clientX - r.left - r.width / 2) * 0.2, y: (e.clientY - r.top - r.height / 2) * 0.2, duration: 0.3 });
});
el.addEventListener("pointerleave", () => gsap.to(el, { x: 0, y: 0, duration: 0.6, ease: "elastic.out(1, 0.5)" }));
```

**Link hover (text roll):** a duplicate label (`aria-hidden`) slides up.

```css
.roll { display: inline-grid; overflow: hidden; }
.roll > span { grid-area: 1 / 1; transition: transform 350ms var(--ease-out); }
.roll > span + span { transform: translateY(100%); }
.roll:hover > span:first-child, .roll:focus-visible > span:first-child { transform: translateY(-100%); }
.roll:hover > span + span, .roll:focus-visible > span + span { transform: none; }
```

**Underline draw:** `background-size` from `0 1px` to `100% 1px`, or the brand line drawn with SVG `stroke-dashoffset`. **Buttons:** fill wipe from the pointer side, press scale 0.97 at 100 ms, focus ring in the signal color, loading state that keeps width. **Rive:** small state machines for logo, menu button, icons; pause on the end state under reduced motion.

## 8. Sections, listings, details and reveals

**Section transitions:** background color tween between chapters, a section that covers the previous one (sticky stacking), a full-bleed image scaling from contained to full width, a statement line revealed by a color block wiping across each line. Use one or two site-wide, not all.

**Image reveals:** clip-path from one edge plus inner image scale 1.15 to 1, under 1 s, triggered 15 to 20% into the viewport, once.

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal-img { animation: clip-in linear both; animation-timeline: view(); animation-range: entry 10% cover 35%; }
  }
}
@keyframes clip-in { from { clip-path: inset(100% 0 0 0); } to { clip-path: inset(0); } }
```

**Listing and card grids:** one image, a name in heading type, one fact line, whole-card link. Hover: image scales 1.04 over 600 ms, a frame or underline in the signal color, optional "View" cursor label. No tilt, glare or card parallax. Alternative: an index list (big names in rows, floating preview on hover) with a grid toggle, great for under 20 items. Filters are plain chips with instant results, GSAP Flip reordering, and state in the URL.

**Detail pages:** editorial hero (title, place line, one photo), sticky summary/booking aside on desktop, gallery lightbox growing from the thumbnail (Flip or View Transitions), scannable facts, map loaded on interaction.

**Booking and search flows stay fast and plain:** no smooth scroll, no page transitions into or out of the booking engine, no custom cursor, result stagger under 200 ms total, skeletons, sticky CTA on mobile, clear errors. The spectacle sells the place; the flow must feel like a bank transfer.

**Marquee / ticker:** for places, partners or press. Velocity-reactive, paused on hover and reduced motion, duplicates `aria-hidden`.

```js
const tween = gsap.to(".marquee__track", { xPercent: -50, ease: "none", duration: 30, repeat: -1 });
ScrollTrigger.create({ onUpdate: (s) => {
  gsap.to(tween, { timeScale: 1 + Math.min(Math.abs(s.getVelocity()) / 400, 4), duration: 0.2, overwrite: true });
  gsap.to(tween, { timeScale: 1, duration: 1, delay: 0.2 });
}});
```

**Counters:** count up once at 50% visible, 1 to 1.5 s, `expo.out`, real numbers in the HTML.

**Footer as a finale:** display sign-off, brand object, primary CTA, sitemap, contact, legal. A footer that slides out from under the last section is a nice touch.

**Sound:** off by default, opt-in toggle, never autoplay. Most hospitality sites should ship none.

**404 and empty states:** reuse the brand object, plain message, primary actions (search, main listing, home). Empty results say what happened and suggest the nearest alternative.

## 9. Make effects a vocabulary (attribute API)

Expose effects as data attributes or classes editors can apply in the CMS, wired by one script:

```js
const fx = {
  "reveal-lines": (el) => SplitText.create(el, { type: "lines", mask: "lines", autoSplit: true,
    onSplit: (s) => gsap.from(s.lines, { yPercent: 105, stagger: 0.08, duration: 0.9, ease: "expo.out",
      scrollTrigger: { trigger: el, start: "top 85%", once: true } }) }),
  "reveal-img": (el) => gsap.fromTo(el, { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", duration: 1, ease: "expo.out",
      scrollTrigger: { trigger: el, start: "top 85%", once: true } }),
  "parallax": (el) => gsap.to(el, { yPercent: -10, ease: "none", scrollTrigger: { trigger: el, scrub: true } }),
  "bg": (el) => ScrollTrigger.create({ trigger: el, start: "top 50%", end: "bottom 50%",
      onToggle: (s) => s.isActive && gsap.to("body", { backgroundColor: el.dataset.bg, duration: 0.6 }) }),
};
gsap.matchMedia().add("(prefers-reduced-motion: no-preference)", () => {
  document.querySelectorAll("[data-fx]").forEach((el) => el.dataset.fx.split(" ").forEach((k) => fx[k]?.(el)));
});
```

Document every effect name, where it is allowed and its reduced-motion behavior in the design doc.

## 10. Motion token system

```css
:root {
  --ease-out: cubic-bezier(0.16, 1, 0.3, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --ease-in: cubic-bezier(0.55, 0, 1, 0.45);
  --dur-1: 150ms;  /* feedback */
  --dur-2: 250ms;  /* small UI */
  --dur-3: 450ms;  /* menu links, card hover */
  --dur-4: 750ms;  /* page transition, big reveals */
  --stagger: 60ms;
}
@media (prefers-reduced-motion: reduce) { :root { --dur-3: 1ms; --dur-4: 1ms; --stagger: 0ms; } }
```

Mirror them in JS (`gsap.defaults({ ease: "expo.out", duration: 0.75 })`, `CustomEase` with the same curves). One default transition for the whole site.

## 11. Mobile-first adaptation of every effect

| Effect | Desktop | Mobile |
| --- | --- | --- |
| Pinned scroll stories | 150 to 300vh | 80 to 150vh, or unpinned stacked frames |
| Custom cursor, magnetic hover | Fine pointer only | None |
| Hover previews | Floating image | Inline image or none |
| Horizontal galleries | Scrubbed | Native swipe with scroll-snap |
| Smooth scroll | Optional | Off |
| WebGL | Full | Lower DPR, KTX2 textures, or poster |
| Menu | Full-screen with previews | Full-screen links only |
| Header | Inline nav + CTA | Logo, CTA, menu button |

Also use `100svh`/`100dvh`, tap targets of at least 44 px, no hover-only information, sticky bottom CTA on detail pages. If an interaction competes with scrolling on touch, give it an explicit toggle.

## 12. Performance and accessibility, site-wide

**Budgets per template:** LCP under 2.5 s (4G mid phone), INP under 200 ms, CLS under 0.05, JS under 150 KB gz without WebGL, content pages under 2.5 MB first load. Load motion libraries once, deferred, and init only effects present on the page. One rAF loop (GSAP ticker) for Lenis, WebGL and custom work. Kill and re-init on page swaps.

**Accessibility:** every effect honors reduced motion; real text for all type; every link and icon button named; visible focus ring in the signal color; keyboard scrolling works; menus and lightboxes trap and restore focus; autoplay media has pause; contrast 4.5:1 on every frame; skip link; `lang` per locale; page transitions announce the new title (focus the `h1` or use an `aria-live` region).

## 13. Hero and scroll stories

Load [`creative-scroll-hero`](../creative-scroll-hero) for the hero: choosing the tech tier, pinned scrubbed chapters, Lenis, Apple-style canvas image sequences, scroll-scrubbed video, React Three Fiber explode views, SVG line drawing, CSS scroll-driven animations and split-text reveals. Principle: one brand-owned object transforming on scroll, a finished poster image on first paint, the primary action visible throughout.

## 14. Motion craft rules

- **Easing.** Entrances ease-out; moves and page transitions ease-in-out; exits ease-in and faster. Scrubbed timelines use `ease: "none"` and let `scrub` smooth them. Never ease-in something the user waits for.
- **Duration.** Feedback 100 to 200 ms; small UI 200 to 350 ms; menus and reveals 450 to 900 ms; page transitions 600 to 900 ms; scrubbed chapters 100 to 300vh.
- **Stagger.** 30 to 80 ms, total under about 400 ms; lines or words, rarely letters.
- **Distance.** 16 to 40 px offsets or mask reveals; big travel only for the hero object.
- **Springs** for direct manipulation, little or no bounce on serious brands.
- **Frequency rule.** The more often something is seen, the less it moves. Keyboard-triggered actions do not animate.
- **Hierarchy.** One element leads each beat; decide what stays still.
- **Interruptible.** Hovers use `quickTo`/`overwrite: "auto"`; scrubs reverse cleanly; back/forward can interrupt a transition.
- **Properties.** `transform`, `opacity`, `clip-path`; avoid animating layout or large shadows.

## 15. Page-by-page audit checklist

Run on every template at 375, 768, 1440 and 1920 px, on both grounds and in every locale.

**Every page**
- [ ] The thread appears in an intentional role, or is deliberately absent.
- [ ] Type uses only scale tokens; at most one display moment per viewport.
- [ ] Signal color only on CTA, focus, current state and accent words.
- [ ] Images follow the treatment rule, with dimensions, `srcset` and lazy loading.
- [ ] Header states and menu work; current page is marked.
- [ ] Entrance, section transitions and footer use the shared motion tokens.
- [ ] Reduced motion: everything visible, nothing pinned, no smooth scroll or parallax.
- [ ] Keyboard: skip link, visible focus, focus trapping, no unnamed links or buttons.
- [ ] LCP, INP, CLS within budget on a mid-range phone.
- [ ] Copy follows the brand voice; localized strings fit.

**Home:** one sentence plus primary action in the first viewport; one wow moment; listings preview; proof; footer finale.
**Listing:** instant filters in the URL; consistent cards; hover/focus states; empty state.
**Detail:** title, place, price/availability and Book visible on mobile without scrolling; lightbox from thumbnail; scannable facts; map on interaction.
**Search/booking:** no decorative motion; plain errors; handoff to the booking engine without a page transition.
**About:** one narrative device; real facts only.
**Contact:** labels, errors, success state; lazy map; phone and email as links.
**Blog:** reading width, captions, related posts; no heavy effects.
**Legal/FAQ:** zero decorative motion; anchor navigation.
**404/empty:** brand object, plain message, search plus main listing plus home.

## 16. QA checklist (before launch)

- [ ] Scrub every pinned section slowly both ways; no ugly in-between frames.
- [ ] Flick-scroll, anchors and back/forward through transitions leave correct state.
- [ ] Rotate and resize mid-animation.
- [ ] Safari iOS, Chrome Android, Firefox, Safari macOS, low-power mode.
- [ ] No-JS and slow-3G: content, navigation and booking work.
- [ ] Third-party widgets (booking engine, maps, consent, analytics) survive page swaps.
- [ ] Screen reader pass on home, listing, detail, menu and booking handoff.
- [ ] Lighthouse mobile Performance 85+, Accessibility 95+, Best Practices 95+.
- [ ] Analytics on primary CTAs, menu usage and scroll depth.

## 17. References

**Primary model: Lando Norris (OFF+BRAND)**
- https://landonorris.com/ and case study https://www.itsoffbrand.com/our-work/lando-norris
- Awwwards entry: https://www.awwwards.com/sites/lando-norris
- Teardown: https://rickcreates.com/r/2025-11-20-lando-norris
- Codrops interview with its WebGL developer: https://tympanus.net/codrops/2025/12/05/from-illusions-to-optimization-the-creative-webgl-worlds-of-adrian-gubrica/

**Hospitality, real estate and architecture**
- Tengile MalaMala: https://tengilemalamala.com/
- White Desert: https://white-desert.com/
- DDD Hotel: https://dddhotel.jp/en/
- VERHOLY: https://verholy.com/en/
- Ever (Vide Infra, Barba.js): https://ever-live-here.com/en/
- Springs: https://springs.estate/ , ERA: https://era.estate/ , Silver Pinewood: https://silver-pinewood.com/
- Horizonte Village: https://horizonte-village.com/
- Numa: https://numastays.com/
- Awwwards collections: https://www.awwwards.com/websites/hotel-restaurant/ , https://www.awwwards.com/websites/architecture/ , https://www.awwwards.com/websites/real-estate/

**Docs and tools**
- GSAP (free incl. SplitText, Flip): https://gsap.com/docs/v3/Plugins/ScrollTrigger/ and https://gsap.com/docs/v3/Plugins/Flip/
- Lenis https://lenis.darkroom.engineering , Taxi.js https://taxi.js.org , Barba.js https://barba.js.org , swup https://swup.js.org
- Cross-document View Transitions: https://developer.chrome.com/docs/web-platform/view-transitions/cross-document
- Scroll-driven animations: https://scroll-driven-animations.style
- Motion https://motion.dev , Rive https://rive.app/docs , utopia.fyi https://utopia.fyi , Every Layout https://every-layout.dev
- INP https://web.dev/articles/inp , WCAG 2.2.2 https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html

**Companion agent skills**
- GSAP official: https://github.com/greensock/gsap-skills
- Emil Kowalski: https://github.com/emilkowalski/skills
- Three.js / R3F: https://github.com/cloudai-x/threejs-skills
- Anthropic frontend-design: https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Impeccable: https://github.com/pbakaus/impeccable
- Vercel web-design-guidelines: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines

**Learning**
- Olivier Larose https://www.youtube.com/@olivierlarose1 , Codegrid https://www.youtube.com/@codegrid , Hyperplexed https://www.youtube.com/@Hyperplexed , Juxtopposed https://www.youtube.com/@Juxtopposed , Kevin Powell https://www.youtube.com/@KevinPowell , Three.js Journey https://threejs-journey.com , awwwards. https://www.youtube.com/@awwwardsTV
- "I Rebuilt 3 Awwwards Page Transitions": https://www.youtube.com/watch?v=WmvpJ4KX30s
- "Make Awwwards Worthy Website Animations": https://www.youtube.com/watch?v=oO8Eva13OY0

**Inspiration galleries**
Awwwards https://www.awwwards.com , Godly https://godly.website , Land-book https://land-book.com , Lapa Ninja https://www.lapa.ninja , SiteInspire https://www.siteinspire.com , Codrops https://tympanus.net/codrops/ , GSAP showcase https://gsap.com/showcase/ , FWA https://thefwa.com , Mobbin Sites https://mobbin.com/discover/sites/latest
