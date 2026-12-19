# Creative scroll hero: tech recipes

Referenced by name from the recipe index in [SKILL.md](../SKILL.md). Site-wide recipes (menu, page transitions, cursor, marquee, attribute effect registry) live in [designer-website](../../designer-website/references/recipes.md).

All recipes assume:

```js
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
gsap.registerPlugin(ScrollTrigger);
```

In WordPress or plain HTML, vendor the files under the theme (for example `assets/lib/gsap/`) and enqueue them in the footer with `defer`, only on the template that needs them.

## Pinned, scrubbed chapter (the Apple pattern)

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

## Lenis smooth scroll synced with ScrollTrigger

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

## Canvas image-sequence scrubbing (Apple style)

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

## Scroll-scrubbed video

Encode every frame as a keyframe: `ffmpeg -i in.mov -c:v libx264 -g 1 -crf 22 -pix_fmt yuv420p -movflags +faststart -an out.mp4`. Tween `video.currentTime` with ScrollTrigger. Test Safari and Firefox; fall back to the image sequence if seeking stutters.

## React Three Fiber: scroll-driven camera and explode view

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

## SVG line drawing (cheap assembling effect)

```js
import { DrawSVGPlugin } from "gsap/DrawSVGPlugin";
gsap.registerPlugin(DrawSVGPlugin);
gsap.timeline({ scrollTrigger: { trigger: ".logo-hero", start: "top top", end: "+=150%", pin: true, scrub: 0.5 } })
  .from(".outline path", { drawSVG: 0, stagger: 0.02, ease: "none" })
  .to(".window", { fill: "var(--primary)", stagger: { each: 0.03, from: "random" } }, "-=0.3");
```

Convert filled logo art to stroked outlines first.

## CSS scroll-driven animations (no JS)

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

## View Transitions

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

## Split-text reveals

```js
import { SplitText } from "gsap/SplitText";
gsap.registerPlugin(SplitText);
SplitText.create(".hero__title", {
  type: "lines", mask: "lines", autoSplit: true,
  onSplit: (self) => gsap.from(self.lines, { yPercent: 110, duration: 0.9, ease: "expo.out", stagger: 0.08 }),
});
```

Verify the split text still reads correctly with a screen reader.
