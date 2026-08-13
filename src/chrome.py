# -*- coding: utf-8 -*-
"""ARÓM — shared page chrome (head, nav, drawer, footer) + helpers."""

BRAND = "ARÓM"
DOMAIN = "https://gubbitkeytoday.github.io/arom-specialty-coffee"
PHONE = "+66 2 115 4488"
PHONE_TEL = "+6621154488"
EMAIL = "hello@aromcoffee.co.th"
LINE = "@aromcoffee"

WIDE = {"hero-bar", "roastery-wide", "interior-wide", "origin-highlands", "cupping-table"}
WIDTHS_WIDE = [640, 1280, 1920, 2560]
WIDTHS_STD = [640, 1280, 1600]

NAV = [
    ("index.html", "หน้าแรก", "Home", "01"),
    ("menu.html", "เมนู", "Menu", "02"),
    ("coffee.html", "กาแฟของเรา", "Our Coffee", "03"),
    ("story.html", "เรื่องของเรา", "Story", "04"),
    ("locations.html", "สาขา", "Locations", "05"),
    ("journal.html", "บันทึก", "Journal", "06"),
]


def t(th, en):
    """Bilingual text node: Thai is the served default, English via data-en."""
    return f'<span data-en="{en}">{th}</span>'


def attr_en(en):
    return f' data-en="{en}"'


def pic(name, alt_th, alt_en, ratio="16", sizes="100vw", cls="", eager=False, drift=False, priority=False):
    widths = WIDTHS_WIDE if name in WIDE else WIDTHS_STD
    webp = ", ".join(f"assets/img/{name}-{w}.webp {w}w" for w in widths)
    # JPEG is the fallback path only — cap it at 1920 to keep the payload lean
    jpg = ", ".join(f"assets/img/{name}-{w}.jpg {w}w" for w in widths if w <= 1920)
    frame_cls = f"frame frame--{ratio}"
    if drift:
        frame_cls += " frame--drift"
    if cls:
        frame_cls += " " + cls
    load = 'loading="eager" decoding="sync"' if eager else 'loading="lazy" decoding="async"'
    fp = ' fetchpriority="high"' if priority else ""
    return f'''<figure class="{frame_cls}">
        <picture>
          <source type="image/webp" srcset="{webp}" sizes="{sizes}">
          <img src="assets/img/{name}-1280.jpg" srcset="{jpg}" sizes="{sizes}"
               alt="{alt_th}" data-en-alt="{alt_en}" {load}{fp}>
        </picture>
      </figure>'''


def head(title_th, title_en, desc_th, desc_en, page, extra_ld="", og_img="hero-bar-1920.jpg"):
    return f'''<!DOCTYPE html>
<html lang="th" data-lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title_th} — ARÓM Specialty Coffee Roasters</title>
<meta name="description" content="{desc_th}">
<meta name="theme-color" content="#080605">
<meta name="author" content="ARÓM Specialty Coffee Roasters">
<meta name="format-detection" content="telephone=no">
<link rel="canonical" href="{DOMAIN}/{page}">

<!-- Open Graph / Twitter -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="ARÓM Specialty Coffee Roasters">
<meta property="og:locale" content="th_TH">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:title" content="{title_th} — ARÓM">
<meta property="og:description" content="{desc_th}">
<meta property="og:url" content="{DOMAIN}/{page}">
<meta property="og:image" content="{DOMAIN}/assets/img/{og_img}">
<meta property="og:image:alt" content="บรรยากาศบาร์กาแฟของ ARÓM">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title_en} — ARÓM">
<meta name="twitter:description" content="{desc_en}">
<meta name="twitter:image" content="{DOMAIN}/assets/img/{og_img}">

<!-- Icons / PWA -->
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">

<!-- Fonts -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1;1,9..144,300..700,0..100,0..1&family=Inter:wght@300..600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Thai:wght@300;400;500;600&family=Noto+Serif+Thai:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1;1,9..144,300..700,0..100,0..1&family=Inter:wght@300..600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Thai:wght@300;400;500;600&family=Noto+Serif+Thai:wght@400;500;600&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,300..700,0..100,0..1&family=Inter:wght@300..600&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans+Thai:wght@300;400;500;600&family=Noto+Serif+Thai:wght@400;500;600&display=swap"></noscript>

<link rel="stylesheet" href="assets/css/main.css">
{extra_ld}
</head>
<body>
<a class="skip-link" href="#main" data-en="Skip to content">ข้ามไปที่เนื้อหา</a>
<div class="progress" aria-hidden="true"></div>
'''


LOADER = '''<div class="loader" role="status" aria-live="polite">
  <div>
    <p class="loader__mark">ARÓM</p>
    <div class="loader__bar"><span></span></div>
    <p class="visually-hidden">กำลังโหลดเว็บไซต์</p>
  </div>
</div>
'''


def nav(active):
    cur = ' aria-current="page"'
    links = "".join(
        '<a class="nav__link" href="%s"%s data-en="%s">%s</a>' % (href, cur if href == active else "", en, th)
        for href, th, en, _ in NAV
    )
    drawer = "".join(
        f'<a href="{href}"><span data-en="{en}">{th}</span><span class="num">{no}</span></a>'
        for href, th, en, no in NAV
    )
    return f'''<header class="nav" data-nav>
  <div class="shell nav__inner">
    <a class="brand" href="index.html" aria-label="ARÓM หน้าแรก">
      ARÓM<span class="brand__dot" aria-hidden="true"></span><span class="brand__sub">EST. 2019</span>
    </a>
    <nav class="nav__links" aria-label="เมนูหลัก">{links}</nav>
    <div class="nav__actions">
      <div class="lang" role="group" aria-label="เลือกภาษา / Language">
        <button type="button" data-lang="th" aria-pressed="true">TH</button>
        <button type="button" data-lang="en" aria-pressed="false">EN</button>
      </div>
      <a class="btn btn--ghost u-hide-sm" href="reserve.html" data-en="Reserve">จองโต๊ะ</a>
      <button class="burger" type="button" aria-expanded="false" aria-controls="drawer"
              aria-label="เปิดเมนู" data-en-aria="Open menu" data-en-aria-label="Open menu">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</header>

<div class="drawer" id="drawer" aria-hidden="true">
  <nav class="drawer__list" aria-label="เมนูมือถือ">{drawer}</nav>
  <div class="stack u-flow-lg">
    <a class="btn btn--block" href="reserve.html" data-en="Reserve a table">จองโต๊ะ</a>
    <p class="t-small"><a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
</div>
'''


FOOTER = f'''<footer class="footer" id="footer">
  <div class="shell">
    <div class="footer__grid">
      <div>
        <a class="brand" href="index.html" aria-label="ARÓM">ARÓM<span class="brand__dot" aria-hidden="true"></span></a>
        <p class="t-body u-mt-6" style="max-width:34ch" data-en="A Bangkok micro-roastery and coffee bar. We source from Thai highland farms, roast in 12 kg batches, and rest every lot 48 hours before it reaches your cup.">
          โรงคั่วขนาดเล็กและคอฟฟี่บาร์ในกรุงเทพฯ เราซื้อเมล็ดตรงจากไร่บนที่สูงของไทย คั่วครั้งละ 12 กิโลกรัม และพักเมล็ด 48 ชั่วโมงก่อนถึงแก้วของคุณ
        </p>
        <form class="u-mt-6" data-newsletter novalidate>
          <label class="footer__title" for="nl-email" data-en="Newsletter">จดหมายข่าว</label>
          <div class="search">
            <input id="nl-email" type="email" name="email" required placeholder="อีเมลของคุณ"
                   data-en-placeholder="Your email address" autocomplete="email">
            <button class="link" type="submit" aria-label="สมัครรับจดหมายข่าว" data-en-aria="Subscribe">
              <span data-en="Join">สมัคร</span>
              <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
            </button>
          </div>
          <p class="form-note u-mt-6" data-en="Origin drops, cupping invites, and no spam.">ข่าวเมล็ดใหม่ คำเชิญร่วม cupping และไม่มีสแปม</p>
        </form>
      </div>

      <div>
        <p class="footer__title" data-en="Explore">สำรวจ</p>
        <div class="footer__list">
          <a href="menu.html" data-en="Menu">เมนู</a>
          <a href="coffee.html" data-en="Our coffee &amp; roastery">กาแฟและโรงคั่ว</a>
          <a href="story.html" data-en="Our story">เรื่องของเรา</a>
          <a href="journal.html" data-en="Journal">บันทึก</a>
          <a href="locations.html" data-en="Locations">สาขา</a>
          <a href="reserve.html" data-en="Reserve &amp; pre-order">จอง &amp; สั่งล่วงหน้า</a>
        </div>
      </div>

      <div>
        <p class="footer__title" data-en="Visit">มาเยี่ยม</p>
        <div class="footer__list">
          <p class="u-muted"><span data-en="Ari Flagship">อารีย์ (สาขาหลัก)</span><br>
            <span class="t-small" data-en="18 Soi Ari 4, Phaya Thai, Bangkok 10400">18 ซอยอารีย์ 4 พญาไท กรุงเทพฯ 10400</span></p>
          <p class="u-muted"><span data-en="Ekkamai Roastery">เอกมัย (โรงคั่ว)</span><br>
            <span class="t-small" data-en="7 Soi Ekkamai 12, Watthana, Bangkok 10110">7 ซอยเอกมัย 12 วัฒนา กรุงเทพฯ 10110</span></p>
          <p class="u-muted"><span data-en="Charoenkrung Kiosk">เจริญกรุง (คีออส)</span><br>
            <span class="t-small" data-en="1112 Charoenkrung Rd, Bang Rak, Bangkok 10500">1112 ถนนเจริญกรุง บางรัก กรุงเทพฯ 10500</span></p>
        </div>
      </div>

      <div>
        <p class="footer__title" data-en="Contact">ติดต่อ</p>
        <div class="footer__list">
          <a href="tel:{PHONE_TEL}">{PHONE}</a>
          <a href="mailto:{EMAIL}">{EMAIL}</a>
          <span class="u-muted">LINE {LINE}</span>
          <span class="u-muted" data-en="Wholesale &amp; training: b2b@aromcoffee.co.th">ขายส่ง &amp; อบรม: b2b@aromcoffee.co.th</span>
        </div>
        <div class="social u-mt-6" aria-label="โซเชียลมีเดีย">
          <a href="https://instagram.com" target="_blank" aria-label="Instagram">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>
          </a>
          <a href="https://facebook.com" target="_blank" aria-label="Facebook">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M14 9h3V6h-3a4 4 0 00-4 4v2H8v3h2v6h3v-6h2.5l.5-3H13v-2a1 1 0 011-1z"/></svg>
          </a>
          <a href="https://youtube.com" target="_blank" aria-label="YouTube">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2.5" y="6" width="19" height="12" rx="4"/><path d="M11 9.8l4 2.2-4 2.2z" fill="currentColor" stroke="none"/></svg>
          </a>
        </div>
      </div>
    </div>

    <p class="footer__wordmark" aria-hidden="true">ARÓM</p>

    <div class="footer__bottom">
      <p>© <span data-year>2026</span> ARÓM Specialty Coffee Roasters Co., Ltd. <span data-en="All rights reserved.">สงวนลิขสิทธิ์</span></p>
      <p><span data-en="Tax ID 0105562xxxxxx">เลขทะเบียน 0105562xxxxxx</span> · <span data-en="Privacy">ความเป็นส่วนตัว</span> · <span data-en="Terms">เงื่อนไขการใช้งาน</span></p>
      <p data-en="Design &amp; build — art direction, photography and motion produced in-house.">ออกแบบและพัฒนา — art direction ภาพนิ่งและภาพเคลื่อนไหว ผลิตเองทั้งหมด</p>
    </div>
  </div>
</footer>

<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
