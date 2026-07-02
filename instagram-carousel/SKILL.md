---
name: instagram-carousel
description: >
  Creates high-quality Instagram carousels as swipeable HTML previews with
  export-ready slides (1080×1350px PNG). Handles the full workflow: brand
  setup, slide copy, visual design system (colors, fonts, components), HTML
  generation, and Playwright-based export. Use this skill whenever the user
  asks to create, design, or generate an Instagram carousel, carrossel,
  slides para Instagram, or any Instagram multi-image post — even if they
  don't explicitly say "carousel" or "skill". Also trigger for requests to
  "create a post with multiple slides", "fazer carrossel", or "exportar slides
  para o Instagram".
---

# Instagram Carousel Generator

Generates fully self-contained, swipeable HTML carousels where every slide is
designed to be exported as an individual 1080×1350px PNG for Instagram.

---

## Taos IA — Brand Name Rule

**ALWAYS use "Taos IA" (display name) and "taos.ia" (handle/username).** Never "Taos AI" or "taos.ai". This applies to all text in slides, captions, brand chips, IG frame handles, and CTAs.

---

## Step 1: Collect Brand Details

Before generating, ask the user for the following (if not already provided):

1. **Brand name** — displayed on first and last slides
2. **Instagram handle** — shown in the IG frame header
3. **Primary brand color** — hex code, or describe and Claude picks one
4. **Logo** — SVG path, brand initial, or skip
5. **Font preference** — see typography table below, or specific Google Fonts
6. **Tone** — professional, casual, playful, bold, minimal, etc.
7. **Images** — profile photo, screenshots, product images, etc.
8. **Idioma dos slides** — default: **Português (BR)** unless specified otherwise
9. **Carousel format** — standard (7 slides) or alternate sequence (see sequences section)

If the user provides a website URL or brand assets, derive colors and style from those.

If the user says "make me a carousel about X" without brand details, ask before generating. Don't assume defaults.

---

## Handling User-Provided Images

**This section applies from the very first HTML generation — not only during export.**

When the user provides an image file path (e.g., `/home/user/gestante.png`, `/mnt/user-data/uploads/foto.jpg`):

### ⚠️ Critical Rules

1. **NEVER use relative paths** (`gestante.png`) — they break in every browser context except the exact folder the HTML lives in.
2. **NEVER use `background: url(filepath)`** — leads to 1.5MB+ base64 inline strings that crash the browser parser.
3. **ALWAYS embed as base64 `data:` URI** — works in preview, export, and any environment.
4. **ALWAYS generate the HTML via Python** (`Path.write_text()`) — shell heredocs interpolate `$` and backticks, corrupting base64 strings.

### Step-by-step: embed an image

```bash
# 1. Check the actual file format (extension may lie)
file /path/to/image.png
```

```python
import base64
from pathlib import Path

# 2. Read and encode
img_path = Path("/path/to/image.png")
# Use "image/jpeg" if `file` command says JPEG, else "image/png"
mime = "image/jpeg"  # or "image/png"
b64 = base64.b64encode(img_path.read_bytes()).decode()
data_uri = f"data:{mime};base64,{b64}"

# 3. Inject into HTML template as a Python variable — never via shell
html = f"""
<div style="position:relative;width:100%;height:100%;">
  <img src="{data_uri}"
       style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;">
  <div style="position:absolute;inset:0;background:rgba(255,255,255,0.35);z-index:1;"></div>
  <!-- slide content goes here, z-index:2 -->
</div>
"""

Path("/home/claude/carousel.html").write_text(html, encoding="utf-8")
```

### Image as slide background (most common use)

```html
<!-- Inside the slide div, before any content -->
<img src="{data_uri}"
     style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;">
<!-- Semi-transparent overlay so text stays readable -->
<div style="position:absolute;inset:0;background:rgba(255,255,255,0.35);z-index:1;"></div>
<!-- All slide content must have z-index:2 or higher -->
```

For dark slides, use `rgba(0,0,0,0.45)` as the overlay instead.

### Common image mistakes to avoid

| Mistake | What goes wrong | Fix |
|---------|----------------|-----|
| `<img src="gestante.png">` | Broken image — relative path only works if HTML and image share the same folder | Always use base64 `data:` URI |
| `background: url('data:...')` inline with 1.5MB base64 | Browser parser crash, 1.3M token context | Use `<img>` tag with `object-fit:cover` |
| Generating HTML via shell `echo` or heredoc | `$` and backtick characters in base64 get interpolated and corrupt the string | Always use Python `Path.write_text()` |
| Assuming `.png` extension = PNG format | File may actually be JPEG; wrong MIME type breaks rendering | Run `file` command to detect actual format |

---

## Step 2: Derive the Full Color System

From the user's **single primary brand color**, generate the full 6-token palette:

```
BRAND_PRIMARY   = {user's color}                    // Main accent — progress bar, icons, tags
BRAND_LIGHT     = {primary lightened ~20%}           // Secondary accent — tags on dark, pills
BRAND_DARK      = {primary darkened ~30%}            // CTA text, gradient anchor
LIGHT_BG        = {warm or cool off-white}           // Light slide background (never pure #fff)
LIGHT_BORDER    = {slightly darker than LIGHT_BG}    // Dividers on light slides
DARK_BG         = {near-black with brand tint}       // Dark slide background
```

**Rules for deriving colors:**
- LIGHT_BG: tinted off-white complementing the primary (warm → warm cream, cool → cool gray-white)
- DARK_BG: near-black with subtle brand tint (warm → #1A1918, cool → #0F172A)
- LIGHT_BORDER: always ~1 shade darker than LIGHT_BG
- Brand gradient: `linear-gradient(165deg, BRAND_DARK 0%, BRAND_PRIMARY 50%, BRAND_LIGHT 100%)`

---

## Step 3: Set Up Typography

Based on the user's font preference, pick a **heading font** and **body font** from Google Fonts.

| Style | Heading Font | Body Font |
|-------|-------------|-----------|
| Editorial / premium | Playfair Display | DM Sans |
| Modern / clean | Plus Jakarta Sans (700) | Plus Jakarta Sans (400) |
| Warm / approachable | Lora | Nunito Sans |
| Technical / sharp | Space Grotesk | Space Grotesk |
| Bold / expressive | Fraunces | Outfit |
| Classic / trustworthy | Libre Baskerville | Work Sans |
| Rounded / friendly | Bricolage Grotesque | Bricolage Grotesque |

**Font size scale (fixed across all brands):**
- Headings: 28–34px, weight 600, letter-spacing -0.3 to -0.5px, line-height 1.1–1.15
- Body: 14px, weight 400, line-height 1.5–1.55
- Tags/labels: 10px, weight 600, letter-spacing 2px, uppercase
- Step numbers: heading font, 26px, weight 300
- Small text: 11–12px

Apply via CSS classes `.serif` (heading font) and `.sans` (body font) throughout all slides.

---

## Slide 1 — Hook Rules

The first slide must stop the scroll in under 1 second. Prioritize these formats:

| Hook format | Example |
|---|---|
| Afirmação polêmica | "Você está usando IA errado" |
| Número + benefício | "7 ferramentas que substituem seu designer" |
| Pergunta que dói | "Por que seus carrosséis têm 0 salvamentos?" |
| Resultado concreto | "Esse post gerou 4.200 seguidores em 3 dias" |
| Inversão de expectativa | "Mais esforço no design = menos alcance" |

**Rules:**
- Never start with the brand name as headline
- Visual proof on Slide 1 whenever possible (screenshot, result, real number)
- Hook must promise value that the following slides deliver

---

## Slide Sequences

### Standard (7 slides — default)

| # | Type | Background | Purpose |
|---|------|------------|---------|
| 1 | Hero | LIGHT_BG | Hook — bold statement, logo lockup, optional watermark |
| 2 | Problem | DARK_BG | Pain point — what's broken, frustrating, or outdated |
| 3 | Solution | Brand gradient | The answer — what solves it, optional quote/prompt box |
| 4 | Features | LIGHT_BG | What you get — feature list with icons |
| 5 | Details | DARK_BG | Depth — customization, specs, differentiators |
| 6 | How-to | LIGHT_BG | Steps — numbered workflow or process |
| 7 | CTA | Brand gradient | Call to action — logo, tagline, CTA button. **No arrow. Full progress bar.** |

### Listicle (5–10 slides)

| # | Type | Background |
|---|------|------------|
| 1 | Hero | LIGHT_BG |
| 2–N | Item N | Alternating LIGHT/DARK |
| Last | CTA | Brand gradient |

Use for: "X ferramentas", "X erros", "X dicas"

### Tutorial (7 slides)

| # | Type | Background |
|---|------|------------|
| 1 | Hero | LIGHT_BG |
| 2 | Contexto / Por quê | DARK_BG |
| 3–5 | Passo 1, 2, 3 | Alternating |
| 6 | Resultado esperado | DARK_BG |
| 7 | CTA | Brand gradient |

### Comparação (5 slides)

| # | Type | Background |
|---|------|------------|
| 1 | Hero (o que será comparado) | LIGHT_BG |
| 2 | Opção A | LIGHT_BG |
| 3 | Opção B | DARK_BG |
| 4 | Veredicto | Brand gradient |
| 5 | CTA | DARK_BG |

**General rules for all sequences:**
- Start with a hook — first slide must stop the scroll
- End CTA on brand gradient — no swipe arrow, progress bar at 100%
- Alternate light and dark backgrounds for visual rhythm
- Adapt sequence to topic — not every carousel needs all slides

---

## Slide Architecture

### Format
- Aspect ratio: **4:5** (Instagram carousel standard)
- Each slide is self-contained — all UI elements baked into the image
- **Default background: full-bleed image** with minimal overlay. Solid color only when no image is available.

### Per-slide element budget: MAX 4

Every slide must contain only these elements (pick the ones that fit):

1. **Brand chip** — always present, top-left
2. **Headline** — bicolor (white/dark + BRAND_PRIMARY accent on 1-3 words), 28-36px, weight 800
3. **Subtitle** — 1-2 lines max, muted color, 13-15px
4. **Micro-CTA** — "Deslize para descobrir →" or CTA text, only on hero + last slide

**No highlight boxes. No feature lists. No tag labels. No watermark numbers. No icon lists.**
These elements create a "template" look. Hierarchy comes from color, size, and weight — not containers.

### Full-bleed image + overlay

Image fills 100% of slide. Overlay is minimal — image must remain clearly visible.

```html
<!-- Full-bleed with minimal dark overlay -->
<img src="{data_uri}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0;">
<div style="position:absolute;inset:0;background:rgba(0,0,0,0.18);z-index:1;"></div>
<!-- OR subtle bottom gradient only -->
<div style="position:absolute;inset:0;background:linear-gradient(to bottom,transparent 40%,rgba(0,0,0,0.55) 100%);z-index:1;"></div>
```

**Overlay rules:**
- Maximum opacity: **0.25 uniform** or **0.55 bottom-only gradient**
- If overlay hides the image, reduce it — the image IS the slide mood
- Dark images: use 0.10-0.18 uniform overlay
- Light/busy images: use bottom-only gradient so text reads at bottom without hiding image at top
- **Never** use the heavy top-to-bottom gradient that covers 50%+ of the image

### Text positioning

**Contextual — not forced to bottom.** Ask: where would a magazine place this headline?

- **Cinematic/dramatic images**: text in lower third, left-aligned or centered
- **Abstract/minimal images**: text centered vertically, centered alignment
- **Person/subject photos**: text avoids the subject's face — upper or lower area
- **All text is `text-align: center` by default** unless the composition calls for left-align

Use `padding: 28px 32px 52px` to clear progress bar. Use flexbox + `justify-content` to position the text block contextually.

### Brand chip (replaces full logo lockup)

Always present, top-left. Small, unobtrusive.

```html
<!-- With SVG logo (preferred) -->
<div style="display:inline-flex;align-items:center;gap:8px;padding:5px 10px 5px 5px;
background:rgba(255,255,255,0.1);border-radius:20px;backdrop-filter:blur(8px);">
  <img src="{logo_uri}" style="height:20px;width:auto;">
  <span style="font-size:11px;font-weight:600;color:#fff;letter-spacing:0.2px;">{Brand Name}</span>
</div>

<!-- Fallback: initial only -->
<div style="display:inline-flex;align-items:center;gap:7px;">
  <div style="width:26px;height:26px;border-radius:50%;background:{BRAND_PRIMARY};
  display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;color:#fff;">
    {initial}
  </div>
  <span style="font-size:11px;font-weight:600;color:rgba(255,255,255,0.85);">{Brand Name}</span>
</div>
```

### Bicolor headline

1-3 accent words in BRAND_PRIMARY, rest in white (or DARK_BG on light backgrounds).

```html
<h2 style="font-family:'{HEADING_FONT}',sans-serif;font-weight:800;font-size:32px;
line-height:1.1;letter-spacing:-0.5px;color:#fff;text-align:center;margin:0 0 10px 0;">
  OpenAI e Anthropic<br>vão para a bolsa.
</h2>
<h2 style="font-family:'{HEADING_FONT}',sans-serif;font-weight:800;font-size:28px;
line-height:1.1;letter-spacing:-0.4px;color:{BRAND_PRIMARY};text-align:center;margin:0 0 16px 0;">
  O que muda para<br>o seu negócio?
</h2>
```

Or inline accent:
```html
<h2 style="...color:#fff;">A IA está <span style="color:{BRAND_PRIMARY};">parando de ser genérica.</span></h2>
```

### Micro-CTA (hero + last slide only)

```html
<span style="font-size:11px;color:rgba(255,255,255,0.45);font-family:'{BODY_FONT}',monospace;
letter-spacing:0.5px;">Deslize para descobrir →</span>
```

### Progress Bar (bottom of every slide)

- Position: absolute bottom, full width, 28px horizontal padding, 18px bottom padding
- Track: 3px height, `rgba(255,255,255,0.15)` — same on all slides (always over image/dark bg)
- Fill: `#fff` for dark slides, BRAND_PRIMARY for light/solid slides
- Counter: "1/7" format, 11px, weight 500, `rgba(255,255,255,0.4)`

```javascript
function progressBar(index, total) {
  const pct = ((index + 1) / total) * 100;
  return `<div style="position:absolute;bottom:0;left:0;right:0;padding:14px 28px 18px;z-index:10;display:flex;align-items:center;gap:10px;">
    <div style="flex:1;height:3px;background:rgba(255,255,255,0.15);border-radius:2px;overflow:hidden;">
      <div style="height:100%;width:${pct}%;background:#fff;border-radius:2px;"></div>
    </div>
    <span style="font-size:11px;color:rgba(255,255,255,0.4);font-weight:500;">${index + 1}/${total}</span>
  </div>`;
}
```

⚠️ **Important:** Always replace `BRAND_PRIMARY` with the actual hex value before rendering. Never leave it as a variable name in the HTML output.

### Swipe Arrow (right edge — every slide EXCEPT the last)

```javascript
function swipeArrow() {
  return `<div style="position:absolute;right:0;top:0;bottom:0;width:48px;z-index:9;display:flex;align-items:center;justify-content:center;background:linear-gradient(to right,transparent,rgba(0,0,0,0.15));">
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
      <path d="M9 6l6 6-6 6" stroke="rgba(255,255,255,0.5)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  </div>`;
}
```

---

## Reusable Components

### CTA pill (last slide)
```html
<div style="display:inline-flex;align-items:center;gap:8px;padding:10px 24px;
background:rgba(255,255,255,0.12);border:1px solid rgba(255,255,255,0.25);border-radius:28px;">
  <span style="font-size:13px;font-weight:600;color:#fff;">{CTA text} →</span>
</div>
```

### Inline accent span (for bicolor headline)
```html
<span style="color:{BRAND_PRIMARY};">{accent words}</span>
```

### Subtle divider line (between headline and subtitle)
```html
<div style="width:40px;height:2px;background:{BRAND_PRIMARY};border-radius:1px;margin:12px auto 14px;"></div>
```

### Quote / pull quote (when content demands it)
```html
<p style="font-size:20px;font-weight:700;color:#fff;text-align:center;line-height:1.3;
font-style:italic;opacity:0.9;">"{Quote}"</p>
```

**Removed components (create template look — do not use):**
- ~~Highlight boxes~~ → use bicolor headline + subtitle instead
- ~~Feature lists with icons~~ → use numbered bicolor headlines or one concept per slide
- ~~Tag/category label pills~~ → replaced by brand chip
- ~~Watermark numbers~~ → creates clutter
- ~~Logo lockup (full)~~ → replaced by brand chip

---

## Layout Rules

- Content padding: `28px 32px 52px` (top / sides / bottom — bottom clears progress bar)
- **Text-align: center by default** on all slides unless user specifies otherwise
- **Text position: contextual** — use `justify-content: center`, `flex-end`, or fixed padding-top based on image composition
- Content must never overlap the progress bar — `padding-bottom: 52px` minimum
- Brand chip: always `position: absolute; top: 24px; left: 28px; z-index: 5`

---

## Instagram Frame (Preview Wrapper)

When displaying in chat, wrap in an Instagram-style frame:

- **Header:** Avatar (BRAND_PRIMARY circle + logo) + handle + subtitle
- **Viewport:** 4:5 aspect ratio, swipeable/draggable track with all slides
- **Dots:** Small dot indicators below the viewport
- **Actions:** Heart, comment, share, bookmark SVG icons
- **Caption:** Handle + short description + "2 HOURS AGO" timestamp

Include pointer-based swipe/drag interaction for preview. Slides are still standalone export-ready images.

**Important:** `.ig-frame` must be exactly **420px wide**. The carousel viewport is 420×525px. Do NOT change this width — export depends on it.

---

## Review Flow

**Always follow this flow. Never skip to export without approval.**

1. Generate the HTML preview first — never jump directly to export
2. Show the preview and ask: **"Quais slides precisam de ajuste antes de exportar?"**
3. Fix only the mentioned slides — never regenerate the entire carousel unless the direction fundamentally changes
4. Only proceed to export when the user explicitly confirms approval (e.g., "pode exportar", "aprovado", "ok")
5. After export, **always generate the Instagram caption and hashtag set** — see Caption & Hashtags section below

---

## Exporting Slides as Instagram-Ready PNGs

After the user approves the carousel preview, export each slide as an individual **1080×1350px PNG**.

### Critical Export Rules

1. **Use Python for HTML generation** — never use shell scripts with variable interpolation. Always use `Path.write_text()` or `open().write()`.

2. **Embed images as base64** — all user-uploaded images must be base64-encoded as `data:image/jpeg;base64,...` URIs. Check actual file format with the `file` command — a `.png` extension may contain a JPEG.

3. **Keep the 420px layout width** — use Playwright's `device_scale_factor` to scale up to 1080px output WITHOUT changing the layout viewport.

### Install Playwright (only if needed)

Before running the export script, check and install only if missing:

```bash
python3 -c "import playwright" 2>/dev/null || pip3 install playwright
python3 -c "from playwright.sync_api import sync_playwright; sync_playwright().__enter__().chromium" 2>/dev/null || python3 -m playwright install chromium
```

### Export Script

```python
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

INPUT_HTML = Path("/path/to/carousel.html")
OUTPUT_DIR = Path("/path/to/output/slides")
OUTPUT_DIR.mkdir(exist_ok=True)

TOTAL_SLIDES = 7  # Update to match your carousel

VIEW_W = 420
VIEW_H = 525
SCALE = 1080 / 420  # = 2.5714...

async def export_slides():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(
            viewport={"width": VIEW_W, "height": VIEW_H},
            device_scale_factor=SCALE,
        )

        html_content = INPUT_HTML.read_text(encoding="utf-8")
        await page.set_content(html_content, wait_until="networkidle")
        await page.wait_for_timeout(3000)  # Wait for Google Fonts to load

        # Hide IG frame chrome, show only the slide viewport
        await page.evaluate("""() => {
            document.querySelectorAll('.ig-header,.ig-dots,.ig-actions,.ig-caption')
                .forEach(el => el.style.display='none');

            const frame = document.querySelector('.ig-frame');
            frame.style.cssText = 'width:420px;height:525px;max-width:none;border-radius:0;box-shadow:none;overflow:hidden;margin:0;';

            const viewport = document.querySelector('.carousel-viewport');
            viewport.style.cssText = 'width:420px;height:525px;aspect-ratio:unset;overflow:hidden;cursor:default;';

            document.body.style.cssText = 'padding:0;margin:0;display:block;overflow:hidden;';
        }""")
        await page.wait_for_timeout(500)

        for i in range(TOTAL_SLIDES):
            await page.evaluate("""(idx) => {
                const track = document.querySelector('.carousel-track');
                track.style.transition = 'none';
                track.style.transform = 'translateX(' + (-idx * 420) + 'px)';
            }""", i)
            await page.wait_for_timeout(400)

            await page.screenshot(
                path=str(OUTPUT_DIR / f"slide_{i+1}.png"),
                clip={"x": 0, "y": 0, "width": VIEW_W, "height": VIEW_H}
            )
            print(f"Exported slide {i+1}/{TOTAL_SLIDES}")

        await browser.close()

asyncio.run(export_slides())
```

### Why This Works

- **`device_scale_factor=2.5714`** renders at high DPI — a 420px element becomes 1080px in the output. Layout stays at 420px.
- **`clip`** captures only the carousel viewport, not browser chrome.
- **`wait_for_timeout(3000)`** gives Google Fonts time to load.
- **`track.style.transition = 'none'`** disables swipe animation so slides snap instantly.

### Common Export Mistakes to Avoid

| Mistake | What goes wrong | Fix |
|---------|----------------|-----|
| Setting viewport to 1080×1350 | Layout reflows — fonts tiny, spacing breaks | Keep viewport at 420×525, use `device_scale_factor` |
| Using shell scripts to generate HTML | `$` signs and backticks get interpolated | Always use Python for HTML generation |
| Not waiting for fonts | Headings render in fallback system fonts | `wait_for_timeout(3000)` after page load |
| Not hiding IG frame chrome | Export includes header, dots, caption | Hide `.ig-header,.ig-dots,.ig-actions,.ig-caption` |
| Changing `.ig-frame` width | Entire layout shifts | Always keep at exactly 420px |
| Leaving `BRAND_PRIMARY` as variable name in CSS | Color renders as invalid / invisible | Always interpolate actual hex values into HTML |

---

## Design Principles

1. **Tipografia É o design** — a headline faz o trabalho visual. Zero boxes, zero icon lists, zero template elements.
2. **Imagem full-bleed, overlay mínimo** — overlay máximo 25% uniforme ou 55% bottom-only. Se a imagem some, o design falhou.
3. **Headline bicolor** — texto branco + 1-3 palavras em BRAND_PRIMARY. Hierarquia vem de cor e tamanho, nunca de containers.
4. **Brand chip, não logo lockup** — chip compacto no topo-esquerdo. Pequeno, discreto, sempre presente.
5. **Max 4 elementos por slide** — chip, headline, subtítulo, micro-CTA. Qualquer coisa a mais é ruído.
6. **Texto centralizado por padrão** — `text-align: center` em todos os slides, exceto quando composição ou pedido pedirem diferente.
7. **Posição do texto: contextual** — não forçar bottom. Pensar onde uma revista colocaria esse título.
8. **Contraste por cor, não por container** — nunca usar caixas de destaque. Usar cor, tamanho, peso tipográfico.
9. **Micro-CTA discreto** — "Deslize para descobrir →" em `rgba(255,255,255,0.45)`, só no hero e no último slide.
10. **Cada slide = um frame cinematográfico** — deve parecer editorial/magazine, não template gerado.
11. **Hook-first** — Slide 1 existe para parar o scroll em menos de 1 segundo.
12. **Último slide especial** — sem seta, progress bar 100%, CTA pill, layout centralizado.
13. **Nunca usar travessão (—)** — dois pontos ou vírgula. Sem exceção em qualquer texto gerado.
14. **Iterate fast** — mostrar preview, corrigir slides específicos, não reconstruir tudo do zero.

---

## Image Prompts for Slide Backgrounds

**Always generate one image prompt per slide** when creating a carousel. These prompts are used with Gemini (or other AI image generators) to create background/illustration images for each slide.

### Prompt Formula (apply to every slide)

```
[Style anchor] [Business scene] [Color palette] [Composition] [Negative prompts] [Output spec]
```

**5 rules for every prompt:**

1. **Style anchor** — always start with: `Flat minimal vector illustration, no photography, no photorealism`
2. **Business scene, not AI cliché** — concrete office tools (dashboard, spreadsheet, templates, pipeline). Zero robots, zero neural networks, zero brain imagery, zero glowing circuits, zero sci-fi tech
3. **Exact brand palette** — specify hex colors: `color palette: dark #0A2D15, electric green #30DC68, mid-green #1B7A3A`
4. **Composition for text overlay** — `open space in center and lower half for text overlay, visual weight concentrated at top and edges`
5. **Output spec** — end every prompt with: `Output: 1080x1350 pixels, high resolution, crisp edges, no compression artifacts, print-ready quality. Portrait 4:5.`

### Negative prompts (add to every prompt)

```
No robots, no neural networks, no brain visualization, no glowing circuits, no circuit board, no people faces, no stock photography, no photorealism.
```

### Image embedding in HTML

After images are generated:
- Check actual file format with `file` command (extension may lie)
- Resize to 1080×1350 with Pillow before base64-encoding (reduces HTML size from ~50MB to ~14MB)
- Use `<img>` tag with `object-fit:cover`, NOT `background: url(...)` — avoids browser parser crash
- Add gradient overlay per slide type so text stays readable:
  - **Dark slides**: `linear-gradient(to bottom, transparent 0%, transparent 4%, rgba(10,45,21,0.88) 46%, rgba(10,45,21,0.99) 58%)`
  - **Light slides**: `linear-gradient(to bottom, transparent 0%, transparent 4%, rgba(LIGHT_BG,0.90) 46%, rgba(LIGHT_BG,0.99) 58%)`
  - **Slides where image fills entire frame** (e.g., puzzle, abstract): stronger overlay starting from 0%, opaque by 32-46%; reduce image `opacity` to 0.70-0.80
  - **CTA slides**: uniform `rgba(dark,0.35–0.55)` overlay
- Image z-index: 0; overlay z-index: 1; content z-index: 3

---

## Caption & Hashtags

**Always generate after export.** Never skip this step.

### Caption structure (Português BR default)

```
[Hook — first line stops the scroll, no emoji at start]

[2-3 bullet lines or short paragraphs summarizing the carousel content]

[CTA question — ask the audience something directly related to the content]
[Direct response invitation — "Me conta nos comentários. Eu te digo se..."]

[Handle line — optional, e.g. "👉 @handle para mais sobre IA nos negócios"]
```

**Rules:**
- No em dashes (—). Use colon or comma instead.
- 3-5 emojis max, placed mid-text or at line ends, never at the very start of the first line
- CTA should be a genuine question the audience can answer in 1-2 words
- Keep under 2,200 characters

### Hashtag set (15-20 tags)

Generate 3 groups:
1. **Topic-specific** (4-5 tags): exactly what the carousel is about
2. **Industry/niche** (5-6 tags): broader field (IA, automação, gestão, etc.)
3. **Reach** (5-6 tags): high-volume general tags (empreendedorismo, negocios, marketing, etc.)

Place all hashtags at the end of the caption, separated from the body by a line break.
