# Motion & 3D patterns (copy-adaptable)

Battle-tested patterns for adding Three.js / GSAP / Motion / anime.js to a site
*without* the jank. Adapt names/colors to the brief. React examples assume Vite +
React 18; the ideas port to vanilla or Vue.

Install: `npm i three gsap motion animejs`

---

## 0. The rule that keeps it smooth: gate every canvas

A persistent canvas runs a `requestAnimationFrame` loop and holds a WebGL context
forever. Several always-on canvases will stutter the whole page. Pause each one when
it scrolls out of view. This single pattern is the difference between "cinematic" and
"my laptop fan turned on".

```js
// Inside a canvas component's effect, after building scene/renderer:
let raf = null
let visible = false

const render = () => {
  // ...update + renderer.render(scene, camera)
  raf = requestAnimationFrame(render)
}

const io = new IntersectionObserver(([entry]) => {
  if (entry.isIntersecting && !visible) {
    visible = true
    raf = requestAnimationFrame(render)
  } else if (!entry.isIntersecting && visible) {
    visible = false
    if (raf) cancelAnimationFrame(raf)
    raf = null
  }
}, { rootMargin: '120px' })
io.observe(mount)

return () => {                 // cleanup — always do all of this
  io.disconnect()
  if (raf) cancelAnimationFrame(raf)
  window.removeEventListener('pointermove', onMove)
  window.removeEventListener('resize', onResize)
  geometry.dispose(); material.dispose(); renderer.dispose()
  if (renderer.domElement.parentNode === mount) mount.removeChild(renderer.domElement)
}
```

Also, always: `renderer.setPixelRatio(Math.min(window.devicePixelRatio, 1.5))` and
branch on `matchMedia('(prefers-reduced-motion: reduce)').matches` to skip the loop.

---

## 1. Signature background: undulating wireframe "wave field" (Three.js)

A plane whose vertices ride layered sine waves, tilted into perspective — reads as
living digital terrain. Great full-bleed section background behind glassy cards.

```jsx
import { useEffect, useRef } from 'react'
import * as THREE from 'three'

export default function WaveField({ intensity = 1 }) {
  const mountRef = useRef(null)
  useEffect(() => {
    const mount = mountRef.current
    const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches
    const isMobile = matchMedia('(max-width: 720px)').matches

    const scene = new THREE.Scene()
    const camera = new THREE.PerspectiveCamera(60, mount.clientWidth / mount.clientHeight, 0.1, 100)
    camera.position.set(0, 1.1, 7); camera.lookAt(0, 0.2, 0)

    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' })
    renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5))
    renderer.setSize(mount.clientWidth, mount.clientHeight)
    mount.appendChild(renderer.domElement)

    const segs = isMobile ? 32 : 54                 // fewer segments on mobile
    const geo = new THREE.PlaneGeometry(44, 30, segs, segs)
    geo.rotateX(-Math.PI / 2.7)
    const base = geo.attributes.position.array.slice()
    const pos = geo.attributes.position.array

    const mesh = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({
      color: new THREE.Color('#3ef07a'), wireframe: true, transparent: true, opacity: 0.14 * intensity,
    }))
    mesh.position.y = -1.4
    const points = new THREE.Points(geo, new THREE.PointsMaterial({
      color: new THREE.Color('#9df7bb'), size: 0.06, transparent: true,
      opacity: 0.35 * intensity, blending: THREE.AdditiveBlending, depthWrite: false,
    }))
    points.position.copy(mesh.position)
    scene.add(mesh, points)

    let raf = null, visible = false, frame = 0
    const clock = new THREE.Clock()
    const render = () => {
      const t = clock.getElapsedTime()
      if (frame++ % 2 === 0) {                      // throttle trig-heavy work
        for (let i = 0; i < pos.length; i += 3) {
          const x = base[i], z = base[i + 2]
          pos[i + 1] = base[i + 1]
            + Math.sin(x * 0.4 + t * 0.8) * 0.5
            + Math.cos(z * 0.5 + t * 0.6) * 0.5
            + Math.sin((x + z) * 0.25 + t * 0.4) * 0.35
        }
        geo.attributes.position.needsUpdate = true
      }
      renderer.render(scene, camera)
      raf = requestAnimationFrame(render)
    }

    const onResize = () => {
      camera.aspect = mount.clientWidth / mount.clientHeight
      camera.updateProjectionMatrix()
      renderer.setSize(mount.clientWidth, mount.clientHeight)
    }
    window.addEventListener('resize', onResize)

    const io = new IntersectionObserver(([e]) => {
      if (e.isIntersecting && !visible) { visible = true; raf = requestAnimationFrame(render) }
      else if (!e.isIntersecting && visible) { visible = false; cancelAnimationFrame(raf); raf = null }
    }, { rootMargin: '120px' })
    io.observe(mount)
    if (reduced) renderer.render(scene, camera)     // draw one static frame

    return () => {
      io.disconnect(); if (raf) cancelAnimationFrame(raf)
      window.removeEventListener('resize', onResize)
      geo.dispose(); mesh.material.dispose(); points.material.dispose(); renderer.dispose()
      if (renderer.domElement.parentNode === mount) mount.removeChild(renderer.domElement)
    }
  }, [intensity])
  return <div ref={mountRef} className="wavefield" aria-hidden="true" />
}
```

```css
.wavefield {
  position: absolute; inset: 0; z-index: 0; pointer-events: none;
  /* fade the top/bottom so it blends into the section */
  mask-image: linear-gradient(180deg, transparent 0%, #000 22%, #000 78%, transparent 100%);
}
.wavefield ~ .container { position: relative; z-index: 1; } /* content above canvas */
```

Camera framing matters: a near-flat plane renders terrain only at the *bottom*,
leaving dead space up top. Raise the camera target and tilt the plane more upright
(`-Math.PI / 2.7`, `lookAt(0, 0.2, 0)`) so the surface fills the frame.

Variations of the same idea: **hero particle field** (`THREE.Points` of ~1–2k
drifting verts + a few low-poly `IcosahedronGeometry` wireframes, pointer parallax on
the camera) and a **CTA accent** (one slow-rotating `TorusKnotGeometry`, wireframe,
low opacity).

---

## 2. Scroll reveals + parallax in one hook (GSAP ScrollTrigger)

Drive everything off data-attributes so components stay clean.

```js
import { useEffect } from 'react'
import { gsap } from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
gsap.registerPlugin(ScrollTrigger)

export function useScrollReveal() {
  useEffect(() => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
      document.querySelectorAll('[data-reveal]').forEach((el) => el.classList.add('is-in'))
      return
    }
    const ctx = gsap.context(() => {
      // grouped stagger
      gsap.utils.toArray('[data-reveal-group]').forEach((group) => {
        const items = group.querySelectorAll('[data-reveal]')
        ScrollTrigger.create({ trigger: group, start: 'top 80%',
          onEnter: () => items.forEach((el, i) => gsap.delayedCall(i * 0.08, () => el.classList.add('is-in'))) })
      })
      // standalone
      gsap.utils.toArray('[data-reveal]').forEach((el) => {
        if (el.closest('[data-reveal-group]')) return
        ScrollTrigger.create({ trigger: el, start: 'top 84%', onEnter: () => el.classList.add('is-in') })
      })
      // scrub parallax: <img data-parallax="0.05">
      gsap.utils.toArray('[data-parallax]').forEach((el) => {
        const d = parseFloat(el.dataset.parallax) || 0.15
        gsap.fromTo(el, { yPercent: -d * 100 }, { yPercent: d * 100, ease: 'none',
          scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true } })
      })
    })
    return () => ctx.revert()
  }, [])
}
```

```css
[data-reveal] { opacity: 0; transform: translateY(30px);
  transition: opacity .9s cubic-bezier(.16,1,.3,1), transform .9s cubic-bezier(.16,1,.3,1); }
[data-reveal].is-in { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) {
  [data-reveal] { opacity: 1; transform: none; }
  * { animation: none !important; transition: none !important; }
}
```

A parallaxed image needs headroom: give the frame `overflow:hidden` and make the img
`height:118%; top:-8%` so the scrub never exposes an edge.

---

## 3. Card entrance + hover (Motion for React)

```jsx
import { motion } from 'motion/react'

<motion.article
  initial={{ opacity: 0, y: 40, scale: 0.97 }}
  whileInView={{ opacity: 1, y: 0, scale: 1 }}
  viewport={{ once: true, amount: 0.3 }}
  transition={{ duration: 0.7, delay: (i % 3) * 0.08, ease: [0.16, 1, 0.3, 1] }}
  whileHover={{ y: -6 }}
/>
```

Don't stack GSAP transforms and Motion transforms on the *same* element — they fight.
Pick one owner per element (e.g. GSAP parallax on the `<img>`, Motion hover on the
`<article>`).

---

## 4. anime.js: SVG line draw + number count-up

```js
import anime from 'animejs'

// draw a connector line when it enters view
const path = el.querySelector('.line-path')
const len = path.getTotalLength()
path.style.strokeDasharray = len; path.style.strokeDashoffset = len
new IntersectionObserver((es, o) => es.forEach((e) => {
  if (!e.isIntersecting) return
  anime({ targets: path, strokeDashoffset: [len, 0], easing: 'easeInOutQuart', duration: 1600 })
  o.disconnect()
}), { threshold: 0.3 }).observe(el)

// count a stat up: <span data-count="180">0</span>
const obj = { v: 0 }
anime({ targets: obj, v: Number(el.dataset.count), duration: 1700, easing: 'easeOutExpo',
  update: () => { el.firstChild.nodeValue = Math.round(obj.v) } })
```

---

## 5. Glass card over a living background

To let the 3D read through cards without a scroll-repaint tax, use a **translucent
opaque** background — NOT `backdrop-filter: blur()` (that repaints every frame).

```css
.card {
  background: linear-gradient(160deg, rgba(12,45,22,.82), rgba(7,28,14,.82));
  border: 1px solid rgba(157,247,187,.13);
  border-radius: 6px;
}
```

---

## Pre-ship checklist

- [ ] Every canvas paused off-screen (IntersectionObserver) and fully disposed on unmount.
- [ ] `setPixelRatio(min(dpr, 1.5))`; segment/particle counts reduced on mobile.
- [ ] No `backdrop-filter` / `mix-blend-mode` on elements that repaint during scroll.
- [ ] `prefers-reduced-motion` path: loops skipped, content revealed, no smooth-scroll.
- [ ] Opened in a browser: screenshotted each section, console clean, scrolled full page for jank.
