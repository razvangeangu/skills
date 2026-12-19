---
name: apple-design
description: >-
  Use when building or reviewing gesture-driven web UI that should feel fluid
  and physical in the Apple style: spring animations, drag, swipe and sheet
  interactions, momentum and interruptible transitions, translucent materials
  and depth, optical type sizing, reduced motion, and the design foundations
  behind them. Distilled from Apple's WWDC design talks. Triggers: Apple-style,
  fluid interface, spring animation, drag, swipe, bottom sheet, momentum,
  velocity handoff, rubber-band, interruptible, backdrop-filter, optical
  sizing, tracking, reduced motion.
---

# Apple design

An interface feels alive when motion starts from the current on-screen value, inherits the user's velocity, projects momentum forward, and can be grabbed and reversed at any instant. Springs make that natural because they are interruptible and velocity-aware.

Distilled from Apple's WWDC design talks, chiefly *Designing Fluid Interfaces* (WWDC 2018), and translated to the web platform (CSS, Pointer Events, `requestAnimationFrame`, spring libraries such as Motion).

## Rules

Apply every rule that touches the work. Open the linked file for the reasoning, the numbers and the code before implementing one.

Motion and gestures: [references/motion.md](references/motion.md)

1. **Response.** Give feedback on pointer-down, and keep it continuous for the whole gesture. Remove every delay on the input path.
2. **Direct manipulation.** A dragged element tracks the pointer 1:1 from where it was grabbed. Use Pointer Events with capture.
3. **Interruptibility.** Never lock input during a transition. Animate from the live on-screen value, never the target. No CSS transitions or `@keyframes` for gesture-driven motion.
4. **Springs.** Use a spring for anything a user can touch. Default to damping `1.0`. Add bounce only when the gesture carried momentum.
5. **Velocity handoff.** Pass the release velocity to the spring so drag and animation have no seam.
6. **Momentum projection.** Project where the gesture is going, then snap to the target nearest that point.
7. **Spatial consistency.** Enter and exit along the same path. Originate from the element that triggered the surface.
8. **Hinting.** In-between frames point at the outcome.
9. **Rubber-banding.** Resist progressively at a boundary. Never stop hard.
10. **Gesture detail.** About 10 px of hysteresis, parallel gesture detection, no final-state-only recognizers.
11. **Frame smoothness.** Animate `transform` and `opacity` on the display clock.

Materials, feedback and accessibility: [references/materials-and-accessibility.md](references/materials-and-accessibility.md)

12. **Materials.** Translucency carries hierarchy. Never stack a light translucent surface on another.
13. **Multimodal feedback.** Motion, sound and haptics share a cause, fire on the same frame, and appear only where they earn it.
14. **Reduced motion.** Honor `prefers-reduced-motion`, `prefers-reduced-transparency` and `prefers-contrast` with a gentler equivalent, not with no feedback.

Typography: [references/typography.md](references/typography.md)

15. **Type.** Tracking and leading are size-specific. Tighten large text, leave body near `0`, scale layout with the user's text size.

Foundations and process: [references/foundations.md](references/foundations.md)

16. **Eight principles.** Purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight. Use them as the names you reason with.
17. **Process.** Prototype interactively, design interaction and visuals together, review motion in slow motion.

## Quick reference

| Need | Technique | Concrete value |
| --- | --- | --- |
| Default UI spring | Critically damped, no overshoot | `damping 1.0`, `response 0.3–0.4` |
| Momentum / flick spring | Under-damped, slight bounce | `damping ~0.8`, `response 0.3–0.4` |
| Gesture → spring velocity | Hand off release velocity | `gestureVelocity / (target − current)` if normalized |
| Flick landing point | Project momentum | `current + (v/1000)·d/(1−d)`, `d ≈ 0.998` |
| Interrupt cleanly | Start from presentation (live) value | read the on-screen transform |
| Avoid reversal "brick wall" | Carry velocity through re-target | spring that blends velocity |
| Reversible transition | Mirror the easing curve | inverse cubic-bézier |
| Decide reverse vs. commit | Use velocity **sign**, not position | at release |
| 1:1 drag | Pointer Events + capture | respect the grab offset |
| Feedback | On pointer-down, continuous | never only at the end |
| Boundary | Rubber-band, don't hard-stop | progressive resistance |
| Translucent chrome | `backdrop-filter` layer | content scrolls under |
| Type tracking | Size-specific, never fixed | tighten large text (`-0.02em`), body near `0` |
| Reduced motion | Cross-fade, not slide/spring | `@media (prefers-reduced-motion)` |

## Verify

Check the behavior in a running page, not in the code: grab a moving element mid-flight and reverse it, flick and release, drag past a boundary, then repeat with reduced motion on. A static read of the diff cannot confirm any of rules 1 to 9.

## Related skills

- [`designer-website`](../designer-website): site-wide motion tokens and craft rules for marketing sites
- [`creative-scroll-hero`](../creative-scroll-hero): scroll-driven hero recipes
- [`nextjs-design-system`](../nextjs-design-system): CSS versus motion-library layers in a Next.js app
