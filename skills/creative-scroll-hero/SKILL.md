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

Site-wide system (nav, transitions, preloader, cursor, page audits): [`designer-website`](../designer-website). Strategy, hierarchy, colour, type and polish: [`kolejain-website-craft`](../kolejain-website-craft). Default-cluster ban list: [`anti-vibe-ui`](../anti-vibe-ui).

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
2. **References.** Collect 5 to 10 references (Awwwards, Godly, Land-book, Mobbin Sites, Codrops, Apple). For each, name the specific move to borrow ("pinned subject with copy beats crossfading on the left", not "nice vibe").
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

All recipes assume:

```js
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
```

In WordPress or plain HTML, vendor the files under the theme (for example `assets/lib/gsap/`) and enqueue them in the footer with `defer`, only on the template that needs them.

### 4.1 Pinned, scrubbed chapter (the Apple pattern)

```html
<section class="hero" aria-labelledby="hero-title">
  <div class="hero__stage">
    <div class="hero__scene"></div>
    <h1 id="hero-title" class="hero__title">Headline</h1>
    <p class="beat" data-beat="1">First beat</p>
    <p class="beat" data-beat="2">Second beat</p>
    <a class="hero__cta" href="#search">Search</a>
  </div>
</section>
```

```js
const mm = gsap.matchMedia();
mm.add({
  motion: "(prefers-reduced-motion: no-preference)",
  desktop: "(min-width: 768px)",
}, (ctx) => {
  const { motion, desktop } = ctx.conditions;
  if (!motion) return; // reduced motion: static layout from CSS
  const tl = gsap.timeline({
    defaults: { ease: "none" },
    scrollTrigger: {
      trigger: ".hero",
      start: "top top",
      end: desktop ? "+=200%" : "+=120%",
      pin: ".hero__stage",
      scrub: 0.6,
      anticipatePin: 1,
      invalidateOnRefresh: true,
    },
  });
  tl.to(".hero__scene", { scale: 1.15 }, 0)
    .fromTo('[data-beat="1"]', { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.15 }, 0.1)
    .to('[data-beat="1"]', { autoAlpha: 0, y: -24, duration: 0.15 }, 0.4)
    .fromTo('[data-beat="2"]', { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.15 }, 0.5);
});
```

Rules: put ScrollTrigger on the timeline, never on child tweens. Use `scrub` or `toggleActions`, not both. Call `ScrollTrigger.refresh()` after fonts/images change layout (`document.fonts.ready.then(() => ScrollTrigger.refresh())`). Create triggers top to bottom. In React use `useGSAP(() => {...}, { scope: ref })` from `@gsap/react` and keep the animated part a small client component.

### 4.2 Lenis smooth scroll synced with ScrollTrigger

```js
import Lenis from "lenis";
import "lenis/dist/lenis.css";
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const lenis = new Lenis({ autoRaf: false, lerp: 0.1 });
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
}
```

Keep native scroll on touch devices, never hijack keyboard scrolling, keep anchor links working (`lenis.scrollTo("#search")`). Alternative: GSAP ScrollSmoother.

### 4.3 Canvas image-sequence scrubbing (Apple style)

Render 60 to 150 frames in Blender, export AVIF/WebP at two sizes (for example 1920 and 1080 wide). Draw the current frame to a canvas from scroll progress.

```js
const canvas = document.querySelector(".seq");
const ctx = canvas.getContext("2d");
const FRAMES = 120;
const isSmall = matchMedia("(max-width: 767px)").matches;
const src = (i) => `/media/seq/${isSmall ? "s" : "l"}/${String(i).padStart(4, "0")}.webp`;
const images = new Array(FRAMES);
const state = { frame: 0 };
function load(i) {
  if (images[i]) return images[i];
  const img = new Image();
  img.decoding = "async";
  img.src = src(i + 1);
  images[i] = img;
  return img;
}
function resize() {
  const dpr = Math.min(devicePixelRatio, 2);
  canvas.width = canvas.clientWidth * dpr;
  canvas.height = canvas.clientHeight * dpr;
  render();
}
function render() {
  const img = images[Math.round(state.frame)];
  if (!img?.complete) return;
  const s = Math.max(canvas.width / img.naturalWidth, canvas.height / img.naturalHeight);
  const w = img.naturalWidth * s, h = img.naturalHeight * s;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.drawImage(img, (canvas.width - w) / 2, (canvas.height - h) / 2, w, h);
}
load(0).onload = render;
[30, 60, 90, 119].forEach(load);
requestIdleCallback?.(() => { for (let i = 0; i < FRAMES; i++) load(i); });
gsap.to(state, {
  frame: FRAMES - 1, snap: "frame", ease: "none",
  scrollTrigger: { trigger: ".seq-section", start: "top top", end: "+=250%", pin: true, scrub: 0.5 },
  onUpdate: render,
});
addEventListener("resize", resize); resize();
```

Keep a real `<img>` of frame 0 in the HTML with `fetchpriority="high"` as the LCP and no-JS fallback; fade the canvas in once loaded. Budget 25 to 60 KB per frame. On save-data or slow connections, load every second frame.

### 4.4 Scroll-scrubbed video

Encode every frame as a keyframe: `ffmpeg -i in.mov -c:v libx264 -g 1 -crf 22 -pix_fmt yuv420p -movflags +faststart -an out.mp4`. Tween `video.currentTime` with ScrollTrigger. Test Safari and Firefox; fall back to the image sequence if seeking stutters.

### 4.5 React Three Fiber: scroll-driven camera and explode view

```jsx
import { Canvas, useFrame } from "@react-three/fiber";
import { useGLTF, ScrollControls, useScroll, Environment } from "@react-three/drei";
import * as THREE from "three";
import { useMemo } from "react";

function Building() {
  const { scene } = useGLTF("/models/building.glb");
  const scroll = useScroll();
  const parts = useMemo(() => {
    const center = new THREE.Box3().setFromObject(scene).getCenter(new THREE.Vector3());
    return scene.children.map((m) => ({ m, origin: m.position.clone(), dir: m.position.clone().sub(center).normalize() }));
  }, [scene]);
  useFrame((state, dt) => {
    const explode = THREE.MathUtils.smootherstep(scroll.range(0.15, 0.5), 0, 1) * 3;
    parts.forEach(({ m, origin, dir }) => m.position.copy(origin).addScaledVector(dir, explode));
    const z = THREE.MathUtils.lerp(12, 6, scroll.range(0, 0.7));
    state.camera.position.z = THREE.MathUtils.damp(state.camera.position.z, z, 4, dt);
    state.camera.lookAt(0, 1, 0);
  });
  return <primitive object={scene} />;
}

export function Hero3D() {
  return (
    <Canvas dpr={[1, 1.75]} camera={{ fov: 35, position: [0, 2, 12] }}>
      <Environment preset="city" />
      <ScrollControls pages={3} damping={0.2}><Building /></ScrollControls>
    </Canvas>
  );
}
useGLTF.preload("/models/building.glb");
```

Alternative: keep native page scroll, drive a `progress` ref from a ScrollTrigger `onUpdate`, and read it in `useFrame`. Render on demand (`frameloop="demand"` plus `invalidate()`) when idle; pause when off screen. Vanilla Three.js or OGL is the same idea: a GSAP timeline tweens plain objects and the render loop copies them into the scene.

### 4.6 SVG line drawing (cheap assembling effect)

```js
import { DrawSVGPlugin } from "gsap/DrawSVGPlugin";
gsap.registerPlugin(DrawSVGPlugin);
gsap.timeline({ scrollTrigger: { trigger: ".logo-hero", start: "top top", end: "+=150%", pin: true, scrub: 0.5 } })
  .from(".outline path", { drawSVG: 0, stagger: 0.02, ease: "none" })
  .to(".window", { fill: "var(--primary)", stagger: { each: 0.03, from: "random" } }, "-=0.3");
```

Convert filled logo art to stroked outlines first.

### 4.7 CSS scroll-driven animations (no JS)

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal { animation: reveal linear both; animation-timeline: view(); animation-range: entry 0% cover 35%; }
    .progress { transform-origin: 0 50%; animation: grow linear both; animation-timeline: scroll(root); }
  }
}
@keyframes reveal { from { opacity: 0; transform: translateY(2rem); } to { opacity: 1; transform: none; } }
@keyframes grow { from { transform: scaleX(0); } to { transform: scaleX(1); } }
```

Safari and Firefox support is uneven, so use it for enhancements only and GSAP for critical hero choreography.

### 4.8 View Transitions

```css
@view-transition { navigation: auto; }
.card-media { view-transition-name: var(--vt); }
::view-transition-old(root), ::view-transition-new(root) { animation-duration: 350ms; }
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*) { animation: none; } }
```

```js
if (!document.startViewTransition) update(); else document.startViewTransition(() => update());
```

Use it so a card image grows into the next page's hero. Unsupported browsers navigate normally.

### 4.9 Split-text reveals

```js
import { SplitText } from "gsap/SplitText";
gsap.registerPlugin(SplitText);
SplitText.create(".hero__title", {
  type: "lines", mask: "lines", autoSplit: true,
  onSplit: (self) => gsap.from(self.lines, { yPercent: 110, duration: 0.9, ease: "expo.out", stagger: 0.08 }),
});
```

Verify the split text still reads correctly with a screen reader.

## 5. Motion craft rules

- **Easing.** Entrances ease-out (`expo.out`, `power3.out`, `cubic-bezier(0.16, 1, 0.3, 1)`). Moves on screen ease-in-out. Exits quicker than entrances. Scrubbed timelines use `ease: "none"` and let `scrub` lag supply smoothness. Never ease-in for something the user is waiting for.
- **Duration.** UI feedback 100 to 200 ms. Small transitions 200 to 350 ms. Hero entrance 600 to 1200 ms. Scrubbed chapters 100 to 300vh; under 80vh feels twitchy, over 400vh feels like a trap.
- **Stagger.** 30 to 80 ms between siblings, total near 400 ms max. Stagger lines or words, rarely characters.
- **Distance.** Reveal offsets 16 to 40 px or a mask reveal. Big travel only for the hero object.
- **Springs.** For interactive things use springs (stiffness 300 to 500, damping 30 to 40, bounce 0 to 0.15). Avoid visible bounce on a serious brand.
- **Hierarchy.** One thing leads each beat. Decide what does not move.
- **Interruptibility.** Scrubbed motion reverses cleanly; hover animations use `overwrite: "auto"` or `quickTo`.
- **Properties.** Animate `transform` and `opacity` (plus `clip-path` sparingly). Never animate layout properties or large box-shadows per frame.
- **Consistency.** Define 3 to 4 named eases and durations as tokens and reuse them.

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

**Study these sites**
- Apple product pages: pinned scenes, image sequences, realtime viewer with poster fallback. https://www.apple.com/iphone/
- Lando Norris by OFF+BRAND: Webflow + GSAP ScrollTrigger + Lenis + Three.js/OGL helmet + Rive + Taxi.js transitions. https://landonorris.com/ and case study https://www.itsoffbrand.com/our-work/lando-norris
- Numa (serviced stays): huge wordmark, full-bleed video, two-line headline, search bar in the hero. https://numastays.com/
- Mobbin (reference library, has an MCP for agents): https://mobbin.com/

**Docs and tutorials**
- GSAP ScrollTrigger: https://gsap.com/docs/v3/Plugins/ScrollTrigger/
- Lenis: https://lenis.darkroom.engineering
- React Three Fiber: https://r3f.docs.pmnd.rs
- Scroll-driven animations: https://developer.chrome.com/docs/css-ui/scroll-driven-animations and https://scroll-driven-animations.style
- View Transitions: https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API
- Apple-style sequence: https://css-tricks.com/lets-make-one-of-those-fancy-scrolling-animations-used-on-apple-product-pages/
- Codrops cinematic 3D scroll with GSAP: https://tympanus.net/codrops/2025/11/19/how-to-build-cinematic-3d-scroll-experiences-with-gsap/
- Apple HIG motion: https://developer.apple.com/design/human-interface-guidelines/motion
- glTF inspection and compression: https://gltf.report
- Video learning: Olivier Larose https://www.youtube.com/@olivierlarose1, Codegrid https://www.youtube.com/@codegrid, Three.js Journey https://threejs-journey.com

**Companion agent skills**
- GSAP official: https://github.com/greensock/gsap-skills
- Emil Kowalski design engineering and animation: https://github.com/emilkowalski/skills
- Three.js / R3F: https://github.com/cloudai-x/threejs-skills
- Anthropic frontend-design: https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Impeccable (critique, audit, polish): https://github.com/pbakaus/impeccable
- Vercel web-design-guidelines: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines

**Inspiration galleries**
Awwwards https://www.awwwards.com, Godly https://godly.website, Land-book https://land-book.com, Lapa Ninja https://www.lapa.ninja, SiteInspire https://www.siteinspire.com, Codrops https://tympanus.net/codrops/, GSAP showcase https://gsap.com/showcase/, FWA https://thefwa.com, Mobbin Sites https://mobbin.com/discover/sites/latest
