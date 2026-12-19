# Website craft: AI-assisted build workflow

Detail for section 8 of [SKILL.md](../SKILL.md). Citation tags resolve in [sources.md](sources.md). **(+)** marks an addition from well-known practice, not from the transcripts.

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
