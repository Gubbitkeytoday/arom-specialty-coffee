# -*- coding: utf-8 -*-
"""
ARÓM static site builder.
Run:  python3 src/build.py
Emits the production HTML + SEO/PWA files into the project root.
"""
import os
import sys
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from chrome import head, nav, LOADER, FOOTER, DOMAIN  # noqa: E402
import p_home, p_menu, p_coffee, p_story, p_locations, p_journal, p_reserve  # noqa: E402

PAGES = {
    "index.html": p_home.build,
    "menu.html": p_menu.build,
    "coffee.html": p_coffee.build,
    "story.html": p_story.build,
    "locations.html": p_locations.build,
    "journal.html": p_journal.build,
    "reserve.html": p_reserve.build,
}

TODAY = datetime.date.today().isoformat()

NOT_FOUND = head(
    "ไม่พบหน้านี้", "Page not found",
    "ไม่พบหน้าที่คุณกำลังหา — กลับไปหน้าแรกของ ARÓM หรือดูเมนูและสาขาได้จากลิงก์ด้านล่าง",
    "The page you were looking for does not exist. Head back to the ARÓM home page, menu or locations.",
    "404.html") + LOADER + nav("") + '''
<main id="main">
  <section class="section" style="min-height:70svh; display:grid; place-items:center; text-align:center">
    <div class="shell stack u-flow-lg" style="align-items:center">
      <p class="eyebrow eyebrow--plain">404</p>
      <h1 class="t-h1 u-measure-sm" data-en="This cup was never<br>on the menu.">แก้วนี้ไม่เคย<br>อยู่ในเมนู</h1>
      <p class="t-lead" style="text-align:center" data-en="The page you asked for does not exist — or it was retired with a season. Everything still standing is below.">
        หน้าที่คุณเรียกหาไม่มีอยู่ — หรือมันถูกปลดไปพร้อมฤดูกาล ทุกอย่างที่ยังอยู่ รวมไว้ด้านล่างนี้
      </p>
      <div class="cluster u-mt-6" style="justify-content:center">
        <a class="btn btn--lg" href="index.html" data-en="Home">หน้าแรก</a>
        <a class="btn btn--ghost btn--lg" href="menu.html" data-en="Menu">เมนู</a>
        <a class="btn btn--ghost btn--lg" href="locations.html" data-en="Locations">สาขา</a>
      </div>
    </div>
  </section>
</main>
''' + FOOTER

ROBOTS = """User-agent: *
Allow: /
Disallow: /src/

Sitemap: %s/sitemap.xml
""" % DOMAIN

FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="14" fill="#080605"/>
  <text x="32" y="43" font-family="Georgia, 'Times New Roman', serif" font-size="34"
        font-weight="500" fill="#D08A4A" text-anchor="middle" letter-spacing="-1">A</text>
  <circle cx="47" cy="18" r="3" fill="#EBA867"/>
</svg>
'''

MANIFEST = '''{
  "name": "ARÓM Specialty Coffee Roasters",
  "short_name": "ARÓM",
  "description": "โรงคั่วกาแฟพิเศษและคอฟฟี่บาร์ในกรุงเทพฯ — อารีย์ เอกมัย เจริญกรุง",
  "lang": "th-TH",
  "start_url": "./index.html",
  "scope": "./",
  "display": "standalone",
  "orientation": "portrait-primary",
  "background_color": "#080605",
  "theme_color": "#080605",
  "categories": ["food", "lifestyle", "shopping"],
  "icons": [
    { "src": "assets/img/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any maskable" },
    { "src": "assets/img/apple-touch-icon.png", "sizes": "180x180", "type": "image/png" },
    { "src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable" }
  ]
}
'''


def sitemap():
    prio = {"index.html": "1.0", "menu.html": "0.9", "coffee.html": "0.8",
            "reserve.html": "0.8", "locations.html": "0.7", "story.html": "0.6",
            "journal.html": "0.6"}
    urls = []
    for page in PAGES:
        loc = DOMAIN + "/" + ("" if page == "index.html" else page)
        urls.append(
            "  <url>\n"
            "    <loc>%s</loc>\n"
            "    <lastmod>%s</lastmod>\n"
            "    <changefreq>%s</changefreq>\n"
            "    <priority>%s</priority>\n"
            "  </url>" % (loc, TODAY, "weekly" if page in ("index.html", "menu.html") else "monthly", prio[page])
        )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemap s.org/schemas/sitemap/0.9">\n'.replace("sitemap s", "sitemaps")
            + "\n".join(urls) + "\n</urlset>\n")


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("  ✓ %-28s %6.1f KB" % (path, len(content.encode("utf-8")) / 1024))


def main():
    print("Building ARÓM …")
    for page, fn in PAGES.items():
        write(page, fn())
    write("404.html", NOT_FOUND)
    write("robots.txt", ROBOTS)
    write("sitemap.xml", sitemap())
    write("manifest.webmanifest", MANIFEST)
    write("assets/img/favicon.svg", FAVICON)
    print("Done.")


if __name__ == "__main__":
    main()
