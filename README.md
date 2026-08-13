# ARÓM — Specialty Coffee Roasters

**Self-initiated concept project.** ARÓM is not a real business — the brand, prices,
farms, staff and press quotes are written to give the build something honest to hold.
Photography and video were AI-generated (see §8) and then graded, resized and encoded
for the web. Nothing here was produced for a paying client.

Static, dependency-free marketing site for a Bangkok specialty coffee brand. Built to
production standard: bilingual (TH/EN), 0 axe-core violations across all 8 pages,
responsive, SEO- and PWA-ready. No build step required to run it.

> **Highlights** · 8 pages · 1 CSS file, 1 JS file, zero dependencies · TH/EN that works
> with JavaScript disabled · interactive V60 brew timer · live menu filter over 36 items
> · opening-hours status computed from the clock · 11 JSON-LD schema types · full
> `prefers-reduced-motion` support · [QA report with the three real bugs found and
> fixed](docs/QA-REPORT.md)

---

## 1. Run it

Double-click `index.html`, or serve the folder for correct `manifest`/relative-path behaviour:

```bash
python3 -m http.server 8080
# → http://localhost:8080
```

Everything works from `file://` too, except the web app manifest (browser restriction).

---

## 2. What's in the box

```
arom-coffee/
├── index.html            Home — cinematic hero video, manifesto, signature series,
│                         stats, roastery band, origins, gallery, journal, CTA
├── menu.html             Full menu, 36 items, live filter + search, allergen FAQ
├── coffee.html           Origins table (8 lots), roast timeline, interactive V60
│                         brew timer, water recipe, wholesale & training
├── story.html            Founders, 7-year timeline, four operating rules, press
├── locations.html        3 sites with live open/closed status, transit, access FAQ
├── journal.html          3 long-form articles + 3 teasers, data tables
├── reserve.html          Validated booking form, cupping / pre-order / wholesale
├── 404.html
├── robots.txt · sitemap.xml · manifest.webmanifest
├── assets/
│   ├── css/main.css      Single design system (tokens → components → sections)
│   ├── js/main.js        One vanilla module, 17 features, zero dependencies
│   ├── img/              123 files: responsive WebP + JPEG at 640/1280/1600/1920/2560
│   └── video/            3 clips, MP4 (H.264) + WebM (VP9) + poster frames
├── docs/
│   ├── BRAND-GUIDELINES.md
│   └── QA-REPORT.md
└── src/                  Python page generator (see §5) — not shipped to the web root
```

---

## 3. Features

**Design system** — 60+ CSS custom properties: colour (semantic, not literal), a fluid
type scale (`clamp()`, minor third → perfect fourth), an 8 px space scale with fluid
gutters, elevation, motion easings, and a z-index ladder. No magic numbers in components.

**Bilingual TH ⇄ EN** — Thai is the served default so the page is complete without
JavaScript. English lives in `data-en` / `data-en-placeholder` / `data-en-alt` /
`data-en-aria` attributes and is swapped in place; the choice persists in
`localStorage` and updates `<html lang>` for screen readers.

**Motion** — scroll-reveal (IntersectionObserver + a safety sweep so nothing can be
left invisible), hero line-mask reveal, scroll-linked parallax, ken-burns drift,
magnetic buttons, page-transition veil, seamless marquee, animated counters and roast
meters. Every one of them is disabled under `prefers-reduced-motion: reduce`.

**Interactive** — menu filter + search across 36 items, a real V60 brew timer with
phased steps and an SVG progress dial, form validation with bilingual inline errors,
a focus-trapped mobile drawer, and opening-hours pills that recompute from the clock
every 60 seconds.

**Performance** — responsive `<picture>` with WebP first and JPEG fallback,
`loading="lazy"` below the fold with `fetchpriority="high"` on the LCP image, video
that only plays while in view and never loads on `saveData` connections, deferred JS,
non-blocking font loading with a `<noscript>` fallback.

**SEO** — per-page canonical, Open Graph and Twitter cards, and JSON-LD for
`Organization`, `CafeOrCoffeeShop` (with `openingHoursSpecification` and `geo`),
`WebSite`, `Menu`, `HowTo`, `Blog`, `AboutPage`, `ItemList`, `FAQPage` and
`BreadcrumbList`. Plus `sitemap.xml` and `robots.txt`.

**Accessibility** — 0 axe-core violations (WCAG 2.1 A + AA + best practice) on all 8
pages. Skip link, visible focus rings, semantic landmarks, one `h1` per page with no
heading skips, labelled form fields with `aria-live` errors, `aria-pressed` toggles,
Escape-to-close and focus trapping in the drawer, table `<caption>`s.

---

## 4. Editing content

Content is inline in the HTML — no CMS, no JSON to hunt through.

| I want to change… | Go to |
|---|---|
| Brand colours, type scale, spacing | `assets/css/main.css` → §02 TOKENS |
| A menu item or price | `src/p_menu.py` → `GROUPS`, then rebuild |
| A coffee lot | `src/p_coffee.py` → `LOTS`, then rebuild |
| Nav links, footer, contact details | `src/chrome.py` |
| Any wording | edit the HTML directly, or the matching `src/p_*.py` |

Both Thai and English live on the same element:
`<h2 data-en="Our coffee">กาแฟของเรา</h2>`. If you edit one, edit the other.

---

## 5. Rebuilding from source (optional)

The HTML is generated from a small Python template layer so the nav, footer, `<head>`
and `<picture>` markup can never drift between pages.

```bash
python3 src/build.py
```

This regenerates all 8 pages plus `robots.txt`, `sitemap.xml`, `manifest.webmanifest`
and `favicon.svg`. Editing the HTML by hand is fine — just know the next build
overwrites it.

---

## 6. Going live

1. Upload the whole folder (you can leave `src/` and `docs/` out of the web root).
2. Replace `aromcoffee.co.th` with the real domain — it appears in the canonical tags,
   Open Graph URLs, JSON-LD and `sitemap.xml`. One find-and-replace in `src/chrome.py`
   (`DOMAIN`) plus a rebuild does all of it.
3. Point the booking form at a real endpoint. `Forms` in `assets/js/main.js` currently
   validates and simulates success; swap the `setTimeout` for a `fetch()` POST.
4. Serve over HTTPS with compression (Brotli/gzip) and long-lived cache headers on
   `assets/`. Add `Cache-Control: no-cache` on the HTML.
5. Optional: add an analytics snippet before `</body>` and a consent banner if you
   operate under PDPA/GDPR.

---

## 7. Browser support

Chrome/Edge 105+, Safari 15.4+, Firefox 110+. Uses `clamp()`, `aspect-ratio`,
`:focus-visible`, `svh` units, `backdrop-filter`, `text-wrap: balance` and
`mask-image` — all with graceful degradation. IE is not supported.

---

## 8. Asset provenance

All photography and video was generated for this project (Higgsfield: Nano Banana Pro
for stills, Seedance 2.5 for motion), then colour-graded to one art direction, resized
into responsive sets and re-encoded for the web. Every image is original to this
deliverable — no stock licensing to clear. Brand, prices, people, farms and press
quotes are fictional and exist to demonstrate the build.
