---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build web components, pages, artifacts, posters, or applications (examples include websites, landing pages, dashboards, React components, HTML/CSS layouts, or when styling/beautifying any web UI). Generates creative, polished code and UI design that avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

This skill guides creation of distinctive, production-grade frontend interfaces that avoid generic "AI slop" aesthetics. Implement real working code with exceptional attention to aesthetic details and creative choices.

The user provides frontend requirements: a component, page, application, or interface to build. They may include context about the purpose, audience, or technical constraints.

## Design Thinking

Before coding, understand the context and commit to a BOLD aesthetic direction:
- **Purpose**: What problem does this interface solve? Who uses it?
- **Tone**: Pick an extreme: brutally minimal, maximalist chaos, retro-futuristic, organic/natural, luxury/refined, playful/toy-like, editorial/magazine, brutalist/raw, art deco/geometric, soft/pastel, industrial/utilitarian, etc. There are so many flavors to choose from. Use these for inspiration but design one that is true to the aesthetic direction.
- **Constraints**: Technical requirements (framework, performance, accessibility).
- **Differentiation**: What makes this UNFORGETTABLE? What's the one thing someone will remember?

**CRITICAL**: Choose a clear conceptual direction and execute it with precision. Bold maximalism and refined minimalism both work - the key is intentionality, not intensity.

Then implement working code (HTML/CSS/JS, React, Vue, etc.) that is:
- Production-grade and functional
- Visually striking and memorable
- Cohesive with a clear aesthetic point-of-view
- Meticulously refined in every detail

## Frontend Aesthetics Guidelines

Focus on:
- **Typography**: Choose fonts that are beautiful, unique, and interesting. Avoid generic fonts like Arial and Inter; opt instead for distinctive choices that elevate the frontend's aesthetics; unexpected, characterful font choices. Pair a distinctive display font with a refined body font.
- **Color & Theme**: Commit to a cohesive aesthetic. Use CSS variables for consistency. Dominant colors with sharp accents outperform timid, evenly-distributed palettes.
- **Motion**: Use animations for effects and micro-interactions. Prioritize CSS-only solutions for HTML. Use Motion library for React when available. Focus on high-impact moments: one well-orchestrated page load with staggered reveals (animation-delay) creates more delight than scattered micro-interactions. Use scroll-triggering and hover states that surprise.
- **Spatial Composition**: Unexpected layouts. Asymmetry. Overlap. Diagonal flow. Grid-breaking elements. Generous negative space OR controlled density.
- **Backgrounds & Visual Details**: Create atmosphere and depth rather than defaulting to solid colors. Add contextual effects and textures that match the overall aesthetic. Apply creative forms like gradient meshes, noise textures, geometric patterns, layered transparencies, dramatic shadows, decorative borders, custom cursors, and grain overlays.

NEVER use generic AI-generated aesthetics like overused font families (Inter, Roboto, Arial, system fonts), cliched color schemes (particularly purple gradients on white backgrounds), predictable layouts and component patterns, and cookie-cutter design that lacks context-specific character.

Interpret creatively and make unexpected choices that feel genuinely designed for the context. No design should be the same. Vary between light and dark themes, different fonts, different aesthetics. NEVER converge on common choices (Space Grotesk, for example) across generations.

**IMPORTANT**: Match implementation complexity to the aesthetic vision. Maximalist designs need elaborate code with extensive animations and effects. Minimalist or refined designs need restraint, precision, and careful attention to spacing, typography, and subtle details. Elegance comes from executing the vision well.

Remember: Claude is capable of extraordinary creative work. Don't hold back, show what can truly be created when thinking outside the box and committing fully to a distinctive vision.

## Motion & 3D libraries (when the stack allows)

For "cinematic" / high-end sites, reach for real libraries instead of faking motion with CSS alone. Each has a distinct job — don't make them overlap:

- **Three.js** — the *signature moment*. One living 3D element that makes the page memorable: a drifting particle field + slow wireframe shards behind a hero, an undulating wireframe "wave field" as a section background, a rotating wireframe solid (torus-knot/icosahedron) behind a CTA. This is what separates "designed" from "template". Pick ONE motif and echo it (shapes from the brand mark work well).
- **GSAP + ScrollTrigger** — scroll narrative: staggered reveals as sections enter, `scrub` parallax on images/photos, pinned/scrubbed sequences. This is the backbone of scroll feel.
- **Motion (motion.dev / Motion for React)** — component-level polish: `whileInView` entrances (opacity/translate/scale with spring), `whileHover` micro-interactions. Use for cards and interactive bits.
- **anime.js** — small precise touches: SVG path draw-on (a connecting line), number count-up on scroll-in. Note: GSAP already covers most of what anime does — only add anime for a specific small effect, don't duplicate.

Anti-cliché for AI/tech products: avoid the literal "neural network / glowing brain / robot" imagery. Abstract living geometry (waves, particles, wireframe terrain) reads as sophisticated without the cliché.

## Performance budget (non-negotiable)

Beautiful and janky is a failure. Persistent motion is where sites choke. Rules learned the hard way:

- **Every canvas is a `requestAnimationFrame` loop + a WebGL context.** Multiple always-on loops = jank. **Gate each canvas with an IntersectionObserver**: `cancelAnimationFrame` when it scrolls off-screen, restart on re-enter. Having 3–5 canvases is fine *only* if off-screen ones are paused.
- **Cap pixel ratio**: `renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5))`.
- **Throttle heavy per-frame work**: update trig-heavy vertex displacement every *other* frame; drop segment counts / particle counts on mobile.
- **Avoid `backdrop-filter: blur()` on elements that repaint during scroll** (cards, rows). It's a per-frame repaint tax — use an opaque `rgba()` background instead; it usually looks identical over a dark scene.
- **Avoid `mix-blend-mode` on fixed full-viewport overlays** — forces a re-blend every scroll frame. Use a plain gradient layer.
- **Always honor `prefers-reduced-motion`**: skip the rAF loops, reveal all content immediately (no stuck opacity:0), no smooth-scroll.
- **Full cleanup on unmount**: cancel rAF, disconnect observers, remove listeners, and `dispose()` every geometry/material/renderer. Leaks compound across route changes and exhaust WebGL contexts.

Concrete, copy-adaptable code for all of the above (canvas gating, a WaveField background, a GSAP reveal/parallax hook) lives in `references/motion-3d-patterns.md`. Read it before writing 3D/scroll code.

## Typography: concrete pairings

"Avoid Inter" is not enough — a distinctive display font still has to *fit*. Poppins, Montserrat, and Space Grotesk now read as the *new* generic defaults; skip them unless the brief demands them. Reach for characterful pairings and vary across builds:

- **Bricolage Grotesque** (display) + **Sora** (body) + **JetBrains Mono** (labels/eyebrows) — modern tech, warm.
- **Fraunces** (display, opsz) + **Söhne/Inter-alt like "Sora"** (body) — editorial, cinematic.
- **Clash Display / Cabinet Grotesk** (display) + **Satoshi** (body) — startup-premium (Fontshare).
- **Instrument Serif** (display accent) + a clean grotesque (body) — luxe.
- Mono for micro-labels (eyebrows, tags, meta) is a cheap, reliable way to signal "engineered/technical".

## Verify before calling it done

Design work isn't finished at "it compiles". Run it: start the dev server, open the page in a browser, screenshot each section, read the console for errors, scroll the full page to feel for jank, and toggle reduced-motion. Fix what you see. A screenshot pass catches broken reveals, off-screen overflow, and contrast problems that reading the code never will.
