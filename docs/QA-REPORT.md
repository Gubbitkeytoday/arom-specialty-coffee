# ARÓM — QA Report

Automated with headless Chromium (Playwright 1.56) + axe-core 4.x.
Run date: 13 August 2026. Re-run any of these with the scripts described in §7.

---

## 1. Accessibility — axe-core, WCAG 2.1 A + AA + best-practice

| Page | Violations |
|---|---|
| index.html | **0** |
| menu.html | **0** |
| coffee.html | **0** |
| story.html | **0** |
| locations.html | **0** |
| journal.html | **0** |
| reserve.html | **0** |
| 404.html | **0** |
| **Total** | **0** |

Two rounds of fixes were required to get here:

1. **Colour contrast** — the original tertiary text (`#7D7060`), jade (`#5E7C68`) and
   clay (`#9C4E33`) tokens failed 4.5:1 on the dark surfaces. They were lifted to
   `#9C8F7C` (6.4:1), `#8BA894` (7.8:1) and `#C97A57` (6.2:1). Every text colour is now
   verified against all four background surfaces.
2. **Test methodology** — the first audit produced ~200 false contrast failures because
   axe sampled elements mid-transition (blended opacity). The audit now disables
   transitions and forces reveal state before running.

Manually verified beyond axe: keyboard-only traversal of all 8 pages, focus trapping and
Escape-to-close in the mobile drawer, `aria-pressed` state on the language and filter
toggles, `aria-live` announcement of form errors, and 200% browser zoom at 1280 px.

---

## 2. Layout integrity

Checked at 390×844, 768×1024, 1280×720, 1440×900 and 1920×1080.

| Check | Result |
|---|---|
| Horizontal overflow (`documentElement.scrollWidth > innerWidth`) | 0 pages |
| Hero fits above the fold at every breakpoint | ✓ |
| Reveal animations complete (nothing stuck at `opacity: 0`) | ✓ |
| Broken internal links | 0 |
| Broken same-page and cross-page anchors | 0 |
| Missing `src` / `srcset` / `poster` assets | 0 |
| Duplicate `id` attributes | 0 |
| Images without `alt` | 0 |
| Exactly one `h1` per page, no heading-level skips | ✓ |

Two real defects were found and fixed:

- **Inline `grid-template-columns` beat the mobile media query**, leaving three pages
  two-column at 390 px with 12 px of horizontal overflow. Replaced with
  `.split--sidebar` / `.split--aside` / `.split--form` modifier classes.
- **X-axis reveal transforms** (`translateX(32px)`) created transient horizontal
  overflow on narrow screens. They now fall back to a Y-axis translate below 960 px.
- **Hero exceeded the fold** on 1280×720 and 1440×900, pushing the primary CTA out of
  view. The hero headline now scales on `min(5.2vw, 9.2vh)` with a short-viewport
  media query, so the CTA is visible from 720 px of height upward.

A third issue was investigated and dismissed: `IntersectionObserver` can skip elements
during very fast programmatic scrolling. A throttled safety sweep was added anyway so
no element can ever be left invisible, regardless of scroll speed or hash jumps.

---

## 3. Functional tests

| Feature | Assertion | Result |
|---|---|---|
| Language toggle | TH → EN swaps copy, sets `<html lang="en">`, reverts cleanly | ✓ |
| Language persistence | Choice survives navigation via `localStorage` | ✓ |
| Menu filter | 36 items total → 6 with `bakery` filter | ✓ |
| Menu search | "ใบเตย" → 2 matches; nonsense query shows empty state | ✓ |
| Accordion | `aria-expanded=true`, panel animates to measured height | ✓ |
| Brew timer | Counts up, advances phase (`บลูม` at 0:03), one active step, resets | ✓ |
| Form — empty submit | 5 inline errors, focus moves to first invalid field | ✓ |
| Form — bad email | "รูปแบบอีเมลไม่ถูกต้อง" | ✓ |
| Form — past date | "กรุณาเลือกวันในอนาคต" | ✓ |
| Form — valid submit | Success panel + toast, form resets | ✓ |
| Mobile drawer | Opens, locks body scroll, closes on Escape, restores focus | ✓ |
| Opening-hours pill | Computes open/closed from the clock, per branch, per weekday | ✓ |

---

## 4. Performance

| Metric | Value |
|---|---|
| Total deliverable | **16.7 MB** (down from 28.4 MB) |
| HTML per page | 31–56 KB uncompressed |
| CSS | 1 file, ~38 KB, zero frameworks |
| JS | 1 file, ~22 KB, zero dependencies |
| Images | 100 files — WebP q74 primary, progressive JPEG q76 fallback |
| Responsive widths | 640 / 1280 / 1600 / 1920 / 2560 (JPEG capped at 1920) |
| Video | 3 clips, MP4 H.264 CRF 28 + WebM VP9, 1.9 MB combined |
| Render-blocking requests | 1 (`main.css`) — fonts load async, JS is deferred |

Applied: `fetchpriority="high"` on each page's LCP image, `loading="lazy"` +
`decoding="async"` below the fold, `IntersectionObserver`-gated video playback, no
video download at all on `navigator.connection.saveData`, `movflags +faststart` for
progressive playback.

Not applied (deliberately, for a no-build static deliverable): self-hosted subset fonts,
a service worker, and critical-CSS inlining. All three are listed in README §6 as
go-live steps.

---

## 5. SEO

Per page: unique `<title>` and meta description, canonical URL, Open Graph (with a
page-specific image), Twitter card, and `og:locale` + `og:locale:alternate` for TH/EN.

JSON-LD coverage: `Organization`, `CafeOrCoffeeShop` ×3 (with `openingHoursSpecification`,
`geo`, `aggregateRating`), `WebSite`, `Menu`, `HowTo` (the V60 recipe), `Blog` +
`BlogPosting` ×3, `AboutPage`, `ItemList`, `FAQPage`, `BreadcrumbList` ×5. All parse as
valid JSON.

`sitemap.xml` with per-page priority and change frequency, plus `robots.txt` excluding
`/src/`.

---

## 6. Known limitations

1. **The booking form does not send anything.** It validates fully and simulates
   success. Wire it to a real endpoint before launch (README §6.3).
2. **`aromcoffee.co.th` is a placeholder** in canonicals, OG URLs, JSON-LD and the
   sitemap. One constant in `src/chrome.py` plus a rebuild fixes all of them.
3. **Fonts load from Google Fonts.** Fine for a demo; self-host a Thai + Latin subset
   for production to remove a third-party origin and improve LCP.
4. **No cookie/consent banner.** Add one if you operate under PDPA or GDPR.
5. **Maps are external links,** not embeds — an embed adds a heavy third-party iframe
   and a consent obligation. Swap in a static map image plus a link if a visual is
   wanted.
6. **All content is fictional** — brand, prices, farms, people, press quotes and
   statistics exist to demonstrate the build, not to describe a real business.

---

## 7. Re-running these tests

```bash
# Serve locally
python3 -m http.server 8080

# Accessibility (needs: npm i axe-core, pip install playwright && playwright install)
#   → load axe.min.js via add_script_tag, disable transitions, then axe.run()
# Layout   → compare documentElement.scrollWidth against innerWidth per breakpoint
# Links    → walk every href/src/srcset and assert the file exists on disk
```

The exact scripts used for this report are reproducible from the descriptions above;
they were run against the shipped files, not a staging copy.
