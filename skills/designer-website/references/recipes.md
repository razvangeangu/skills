# Designer website: code recipes

Referenced by name from [SKILL.md](../SKILL.md). All assume GSAP with ScrollTrigger registered, `--ease-*` tokens from the motion token system, and a `reduce` flag from `matchMedia("(prefers-reduced-motion: reduce)").matches`. Scroll-story recipes (pinned chapters, Lenis, image sequences, R3F) live in [creative-scroll-hero](../../creative-scroll-hero/references/recipes.md).

## Full-screen menu open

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

## Header hide and show

```js
let last = scrollY;
addEventListener("scroll", () => {
  const y = scrollY, h = document.querySelector("[data-header]");
  if (Math.abs(y - last) > 6) h.classList.toggle("is-hidden", y > last && y > 120);
  h.classList.toggle("is-solid", y > innerHeight * 0.6);
  last = y;
}, { passive: true });
```

## Cross-document View Transitions

```css
@view-transition { navigation: auto; }
::view-transition-old(root) { animation: 300ms var(--ease-in) both fade-out; }
::view-transition-new(root) { animation: 500ms var(--ease-out) both slide-up; }
.card-media { view-transition-name: var(--vt-name); } /* same name on card and detail hero */
@media (prefers-reduced-motion: reduce) { ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none !important; } }
```

## Taxi.js panel transition

```js
import { Core, Transition } from "@unseenco/taxi";
class Panel extends Transition {
  onLeave({ done }) { gsap.to(".tx-panel", { yPercent: 0, duration: 0.5, ease: "expo.inOut", onComplete: done }); }
  onEnter({ done }) { gsap.to(".tx-panel", { yPercent: -100, duration: 0.6, ease: "expo.inOut", onComplete: done }); }
}
const taxi = new Core({ transitions: { default: Panel } });
taxi.on("NAVIGATE_END", () => { ScrollTrigger.refresh(); initPage(); });
```

## Custom cursor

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

## Magnetic hover

```js
el.addEventListener("pointermove", (e) => {
  const r = el.getBoundingClientRect();
  gsap.to(el, { x: (e.clientX - r.left - r.width / 2) * 0.2, y: (e.clientY - r.top - r.height / 2) * 0.2, duration: 0.3 });
});
el.addEventListener("pointerleave", () => gsap.to(el, { x: 0, y: 0, duration: 0.6, ease: "elastic.out(1, 0.5)" }));
```

## Link text roll

```css
.roll { display: inline-grid; overflow: hidden; }
.roll > span { grid-area: 1 / 1; transition: transform 350ms var(--ease-out); }
.roll > span + span { transform: translateY(100%); }
.roll:hover > span:first-child, .roll:focus-visible > span:first-child { transform: translateY(-100%); }
.roll:hover > span + span, .roll:focus-visible > span + span { transform: none; }
```

## Image reveal (CSS scroll-driven)

```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .reveal-img { animation: clip-in linear both; animation-timeline: view(); animation-range: entry 10% cover 35%; }
  }
}
@keyframes clip-in { from { clip-path: inset(100% 0 0 0); } to { clip-path: inset(0); } }
```

## Velocity-reactive marquee

```js
const tween = gsap.to(".marquee__track", { xPercent: -50, ease: "none", duration: 30, repeat: -1 });
ScrollTrigger.create({ onUpdate: (s) => {
  gsap.to(tween, { timeScale: 1 + Math.min(Math.abs(s.getVelocity()) / 400, 4), duration: 0.2, overwrite: true });
  gsap.to(tween, { timeScale: 1, duration: 1, delay: 0.2 });
}});
```

## Attribute effect registry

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
