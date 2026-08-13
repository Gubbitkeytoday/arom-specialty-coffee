# ARÓM — Brand Guidelines v1.0

*Specialty Coffee Roasters · Bangkok · est. 2019*

---

## 1. The name

**ARÓM** — from the Thai **อารมณ์** (*a-rom*): mood, feeling, the weather inside a
person. It is also, conveniently, the first thing a room does ten seconds after a fresh
grind.

Both readings are the brief. The craft is uncompromising; the feeling is unhurried.

**Written form**

| Context | Form |
|---|---|
| Primary wordmark | `ARÓM` — all caps, acute accent on the O, letter-spacing `0.26em` |
| Full legal | ARÓM Specialty Coffee Roasters Co., Ltd. |
| Thai | อารมณ์ — โรงคั่วกาแฟพิเศษ |
| Lock-up | `ARÓM ● EST. 2019` — amber dot as separator |
| Never | Arom, AROM, Aróm, A.R.Ó.M, or the accent dropped |

**Positioning statement**
> A Bangkok micro-roastery that buys green coffee face-to-face from Thai highland farms,
> roasts in 12 kg batches, publishes what it paid, and would rather remake your cup than
> let it leave wrong.

---

## 2. Voice

ARÓM sounds like a very good barista explaining something they care about — to an adult,
without condescension, and without selling.

**We do**

- Lead with the specific. `1,450 m`, `36 hours`, `฿230/kg` — numbers earn trust that
  adjectives cannot.
- Admit cost. "The year we nearly closed." "One number went down and we owe you the
  explanation."
- Use short declaratives with the occasional dry aside. Confidence, not volume.
- Write Thai as Thai. Never a machine translation of the English; the Thai copy is
  written first for the sections that matter most.

**We don't**

- Say *journey*, *passion*, *elevate*, *curated*, *artisanal*, *hidden gem*, or *the
  perfect cup*.
- Use exclamation marks in body copy. One in the whole site is one too many.
- Use emoji in brand copy.
- Claim awards, certifications, or origin stories that are not literally true.

**Bilingual rule** — Thai is the default served language; English is a parallel voice,
not a translation layer. When you edit one, edit the other. Thai copy is set at looser
line-height (1.72 body / 1.16 display) and zero letter-spacing; never apply the Latin
negative tracking to Thai text.

---

## 3. Colour

The palette is a dark room with one warm light in it. Ink dominates; amber is the
single accent and is rationed.

### Core

| Token | Hex | Use |
|---|---|---|
| `--c-ink-900` | `#080605` | Page background |
| `--c-ink-850` | `#0D0A08` | Footer, drawer |
| `--c-ink-800` | `#14100D` | Elevated sections, inputs |
| `--c-ink-700` | `#1C1712` | Raised cards, media placeholder |
| `--c-ink-600` | `#262019` | Hover surface, meter track |
| `--c-cream-100` | `#F7F2EA` | Primary text |
| `--c-cream-400` | `#A79880` | Secondary text (7.2:1 on ink-900) |
| `--c-cream-500` | `#9C8F7C` | Tertiary / mono labels (6.4:1) |
| `--c-amber` | `#D08A4A` | **The** accent — links, eyebrows, primary button |
| `--c-amber-bright` | `#EBA867` | Hover, gradient top, focus ring |
| `--c-copper` | `#B4703A` | Gradient base, meter fill start |
| `--c-jade` | `#8BA894` | Plant-based badge, open status |
| `--c-clay` | `#C97A57` | Seasonal badge |

### Rules

1. **Amber is rationed.** One primary action per view. If two things are amber, neither
   reads as the next step.
2. **Never amber on cream** or cream-on-amber below 4.5:1 — the amber button uses
   `--c-ink-900` text.
3. **All body and label colours are verified at ≥4.5:1** against every surface they can
   appear on. Changing a colour token means re-running the contrast check.
4. **No pure black, no pure white.** `#000` reads as a hole; `#FFF` glares on a dark
   page.
5. **Green and red are status only** — never decoration.

---

## 4. Typography

| Role | Family | Notes |
|---|---|---|
| Display | **Fraunces** (variable) | `SOFT 20–60`, `WONK 1`, weight 420–480. Italic for emotional beats only. |
| Display (Thai) | **Noto Serif Thai** | Automatic fallback in the same stack |
| Body | **Inter** | 350–400. Latin only |
| Body (Thai) | **IBM Plex Sans Thai** | 300–500 |
| Mono / labels | **IBM Plex Mono** | 400–500, uppercase, `letter-spacing 0.14–0.22em` |

**Scale** — fluid, `clamp()`-driven, minor third at mobile widening to a perfect fourth
at desktop. Nine steps from `--t-2xs` (11 px) to `--t-4xl` (hero, 44–100 px). The hero
step scales on `min(vw, vh)` so the headline always fits the fold.

**Rules**

1. Display type is set tight (`-0.03em`) and Thai display is never tracked negatively.
2Uppercase mono labels carry wide tracking — that contrast *is* the typographic system.
3. Body measure caps at 68 characters; leads at 46.
4. `text-wrap: balance` on all headings.
5. Two type sizes maximum per component.

---

## 5. Photography & motion

**Art direction** — one warm key light, deep espresso shadows, everything else falls
away. Shot as if the room only has one window.

| Parameter | Direction |
|---|---|
| Palette | Ink black, warm cream, burnt amber, copper. Jade only in landscape. |
| Light | Single warm key, hard-ish, from one side. No fill. No ring light. |
| Lens | 35 mm environmental, 50 mm bar, 85–100 mm macro and product |
| Depth | Shallow. One thing in focus, always. |
| Grain | Fine, present. Digital-clean reads as stock. |
| Never | Top-lit flat lay on white, hands in frame holding a cup at the camera, steam faked in post, saturated teal-and-orange grading |

**Video** — 5-second loops, one slow move per shot (push-in, drift, or dolly), no cuts,
no music baked in, always muted and loopable. Motion exists to make a still frame
breathe, never to demand attention.

**Delivery** — WebP first with JPEG fallback, responsive sets at
640/1280/1600/1920/2560, MP4 (H.264) + WebM (VP9) with a poster frame. Every image
carries a written Thai and English `alt`.

---

## 6. Layout & motion language

- **Grid** — 12 columns, `88rem` max width, fluid gutters `1.25rem → 4.5rem`.
- **Rhythm** — `--section-y` of `4.5rem → 11rem`. Generous. The dark palette needs air
  or it turns into a wall.
- **Editorial splits** — sticky text beside scrolling media. This is the signature
  layout; use it rather than symmetric two-up cards.
- **Hairlines over boxes** — a 1px rule at 12% opacity does the work a border and a
  shadow used to.
- **Motion** — `cubic-bezier(0.16, 1, 0.3, 1)`, 320–620 ms, 24–28 px of travel.
  Everything moves once, in one direction, and stops.
- **Reduced motion is not a downgrade.** Under `prefers-reduced-motion` the site is
  complete, static, and equally good. Never gate content behind an animation.

---

## 7. Applying it

**Do**

- Start from the tokens. If a value isn't in `§02 TOKENS`, ask whether the system is
  missing something before hard-coding it.
- Give every claim a number.
- Leave the room quiet — visually and literally.

**Don't**

- Add a second accent colour "for variety".
- Put a drop shadow on anything that isn't lifting off the page.
- Centre body copy. Centre headlines only in full-bleed bands and CTA panels.
- Ship a component that breaks under `prefers-reduced-motion`, at 320 px wide, or at
  200% zoom.
