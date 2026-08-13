# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic, DOMAIN

LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://gubbitkeytoday.github.io/arom-specialty-coffee/#org",
      "name": "ARÓM Specialty Coffee Roasters",
      "alternateName": "อารมณ์ สเปเชียลตี้ คอฟฟี่",
      "url": "https://gubbitkeytoday.github.io/arom-specialty-coffee/",
      "logo": "https://gubbitkeytoday.github.io/arom-specialty-coffee/assets/img/favicon.svg",
      "foundingDate": "2019-03-01",
      "email": "hello@aromcoffee.co.th",
      "telephone": "+66-2-115-4488",
      "sameAs": ["https://instagram.com", "https://facebook.com"]
    },
    {
      "@type": "CafeOrCoffeeShop",
      "@id": "https://gubbitkeytoday.github.io/arom-specialty-coffee/#ari",
      "name": "ARÓM Ari Flagship",
      "parentOrganization": { "@id": "https://gubbitkeytoday.github.io/arom-specialty-coffee/#org" },
      "image": "https://gubbitkeytoday.github.io/arom-specialty-coffee/assets/img/hero-bar-1920.jpg",
      "priceRange": "฿฿",
      "servesCuisine": ["Specialty Coffee", "Bakery"],
      "currenciesAccepted": "THB",
      "paymentAccepted": "Cash, Credit Card, PromptPay",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "18 Soi Ari 4, Phahonyothin Rd",
        "addressLocality": "Phaya Thai",
        "addressRegion": "Bangkok",
        "postalCode": "10400",
        "addressCountry": "TH"
      },
      "geo": { "@type": "GeoCoordinates", "latitude": 13.7796, "longitude": 100.5418 },
      "openingHoursSpecification": [
        { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "07:00", "closes": "19:00" },
        { "@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday","Sunday"], "opens": "08:00", "closes": "20:00" }
      ],
      "hasMenu": "https://gubbitkeytoday.github.io/arom-specialty-coffee/menu.html",
      "aggregateRating": { "@type": "AggregateRating", "ratingValue": "4.8", "reviewCount": "1264" }
    },
    {
      "@type": "WebSite",
      "@id": "https://gubbitkeytoday.github.io/arom-specialty-coffee/#website",
      "url": "https://gubbitkeytoday.github.io/arom-specialty-coffee/",
      "name": "ARÓM Specialty Coffee Roasters",
      "inLanguage": ["th-TH", "en-US"],
      "publisher": { "@id": "https://gubbitkeytoday.github.io/arom-specialty-coffee/#org" }
    }
  ]
}
</script>'''


def build():
    return head(
        "โรงคั่วกาแฟพิเศษ กรุงเทพฯ", "Specialty Coffee Roasters, Bangkok",
        "ARÓM คือโรงคั่วกาแฟพิเศษและคอฟฟี่บาร์ในกรุงเทพฯ คัดเมล็ดตรงจากไร่บนที่สูงของไทย คั่วสด พักเมล็ด 48 ชั่วโมง เสิร์ฟที่อารีย์ เอกมัย และเจริญกรุง",
        "ARÓM is a Bangkok micro-roastery and coffee bar sourcing directly from Thai highland farms. Roasted in 12 kg batches, rested 48 hours, served in Ari, Ekkamai and Charoenkrung.",
        "index.html", LD) + LOADER + nav("index.html") + '''
<main id="main">

  <!-- ================= HERO ================= -->
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero__media">
      <video data-autoplay muted loop playsinline preload="metadata"
             poster="assets/img/poster-hero-loop.jpg" data-parallax="0.06"
             aria-hidden="true" tabindex="-1">
        <source src="assets/video/hero-loop.webm" type="video/webm">
        <source src="assets/video/hero-loop.mp4" type="video/mp4">
      </video>
    </div>
    <div class="hero__scrim" aria-hidden="true"></div>

    <div class="shell hero__inner">
      <p class="eyebrow" data-en="Bangkok · Est. 2019 · Six Thai origins">กรุงเทพฯ · ก่อตั้ง 2019 · เมล็ดไทย 6 แหล่งปลูก</p>
      <h1 class="t-hero hero__title u-mt-6" id="hero-title">
        <span class="mask"><span data-en="Coffee that">กาแฟที่</span></span>
        <span class="mask"><span data-en="carries a">พาอารมณ์</span></span>
        <span class="mask"><span class="t-em" data-en="mood.">กลับบ้าน</span></span>
      </h1>
      <p class="t-lead u-mt-6" data-en="We buy green coffee face-to-face from highland farms in Chiang Rai and Chiang Mai, roast it in 12 kg batches at our Ekkamai roastery, and rest every lot 48 hours before it ever meets water.">
        เราเดินขึ้นไปคุยกับเกษตรกรบนดอยที่เชียงรายและเชียงใหม่ด้วยตัวเอง คั่วครั้งละ 12 กิโลกรัมที่โรงคั่วเอกมัย และพักเมล็ดทุกล็อต 48 ชั่วโมงก่อนจะให้มันเจอน้ำ
      </p>

      <div class="hero__foot">
        <div class="cluster">
          <a class="btn btn--lg" href="menu.html" data-en="See the menu">ดูเมนู</a>
          <a class="btn btn--ghost btn--lg" href="reserve.html" data-en="Reserve a table">จองโต๊ะ</a>
        </div>
        <a class="hero__scroll" href="#manifesto" aria-label="เลื่อนลงเพื่ออ่านต่อ" data-en-aria="Scroll to read more">
          <span data-en="Scroll">เลื่อนลง</span><i aria-hidden="true"></i>
        </a>
      </div>
    </div>
  </section>

  <!-- ================= ORIGIN TICKER ================= -->
  <div class="marquee" aria-hidden="true">
    <div class="marquee__track">
      <span class="marquee__item">ดอยปางขอน · Chiang Rai <i></i></span>
      <span class="marquee__item">แม่จันใต้ · 1,450 m <i></i></span>
      <span class="marquee__item">ดอยสะโง๊ะ · Washed <i></i></span>
      <span class="marquee__item">ห้วยห้อม · Honey <i></i></span>
      <span class="marquee__item">Guji, Ethiopia <i></i></span>
      <span class="marquee__item">Huila, Colombia <i></i></span>
    </div>
  </div>

  <!-- ================= MANIFESTO ================= -->
  <section class="section" id="manifesto" aria-labelledby="manifesto-title">
    <div class="shell split">
      <div class="split__sticky stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="01 — What we are after">01 — สิ่งที่เรากำลังตามหา</p>
        <h2 class="t-h1" id="manifesto-title" data-en="Not the loudest cup.<br>The one you remember.">
          ไม่ใช่แก้วที่เสียงดังที่สุด<br>แต่เป็นแก้วที่คุณจำได้
        </h2>
        <p class="t-body" data-en="ARÓM is the Thai word อารมณ์ — mood, feeling, the weather inside a person. It is also, conveniently, what a room smells like ten seconds after a fresh grind. Both meanings are the brief we gave ourselves in 2019: build a coffee bar where the craft is uncompromising and the feeling is unhurried.">
          ARÓM มาจากคำว่า “อารมณ์” — ความรู้สึก สภาพอากาศภายในตัวคน และมันก็เป็นสิ่งเดียวกับกลิ่นที่ลอยอยู่ในห้องสิบวินาทีหลังบดเมล็ดเสร็จ ทั้งสองความหมายคือโจทย์ที่เราตั้งให้ตัวเองในปี 2019 — สร้างคอฟฟี่บาร์ที่งานฝีมือไม่ยอมลดมาตรฐาน แต่จังหวะของมันไม่เร่งใคร
        </p>
        <p class="t-body" data-en="That means direct trade with eleven farming families, a roast log for every batch we have ever run, refractometer checks twice a service, and a bar team that would rather remake your cup than let it leave wrong.">
          แปลว่า ซื้อขายตรงกับครอบครัวเกษตรกร 11 ครอบครัว มี roast log ของทุกล็อตที่เราเคยคั่ว วัดค่าด้วย refractometer วันละสองรอบ และทีมบาร์ที่ยอมทำแก้วใหม่ ดีกว่าปล่อยแก้วที่ไม่ถูกต้องออกไป
        </p>
        <a class="link" href="story.html">
          <span data-en="Read our story">อ่านเรื่องของเรา</span>
          <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
        </a>
      </div>

      <div class="stack u-flow-xl">
        <div data-reveal="scale">
          ''' + pic("interior-wide", "ภายในร้าน ARÓM สาขาอารีย์ ผนังไม้สักและบาร์หินทราเวอร์ทีน",
                    "Inside ARÓM Ari: teak slat walls and a travertine bar", ratio="16",
                    sizes="(max-width: 960px) 100vw, 52vw", drift=True) + '''
          <figcaption class="caption"><span data-en="Ari flagship">สาขาอารีย์</span><span>·</span><span data-en="82 seats">82 ที่นั่ง</span></figcaption>
        </div>
        <div class="grid grid--2" data-reveal-group>
          <div class="tile">
            <span class="tile__index">01</span>
            <h3 class="t-h4" data-en="Direct trade">ซื้อตรงจากไร่</h3>
            <p class="t-body u-mt-6" data-en="Eleven farming families across four provinces. We publish what we paid per kilogram — always above the Fair Trade floor.">
              ครอบครัวเกษตรกร 11 ครอบครัวใน 4 จังหวัด เราเปิดเผยราคาที่จ่ายต่อกิโลกรัม — สูงกว่าราคาขั้นต่ำของ Fair Trade ทุกล็อต
            </p>
          </div>
          <div class="tile">
            <span class="tile__index">02</span>
            <h3 class="t-h4" data-en="12 kg batches">คั่วครั้งละ 12 กก.</h3>
            <p class="t-body u-mt-6" data-en="Small enough to taste every change. Every batch is profiled, logged, cupped at 24 and 48 hours, and only then released.">
              เล็กพอที่จะชิมเจอทุกความเปลี่ยนแปลง ทุกล็อตมีโปรไฟล์ มีบันทึก ชิมที่ 24 และ 48 ชั่วโมง แล้วจึงปล่อยขาย
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- ================= SIGNATURE SERIES ================= -->
  <section class="section section--elevated" aria-labelledby="sig-title">
    <div class="shell">
      <div class="between" data-reveal>
        <div class="stack u-flow-lg">
          <p class="eyebrow" data-en="02 — Signature series">02 — ซิกเนเจอร์ ซีรีส์</p>
          <h2 class="t-h1" id="sig-title" data-en="Three drinks that only<br>make sense here.">สามแก้วที่<br>มีเหตุผลอยู่แค่ที่นี่</h2>
        </div>
        <a class="link u-hide-sm" href="menu.html">
          <span data-en="Full menu">เมนูทั้งหมด</span>
          <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
        </a>
      </div>

      <div class="grid grid--3 u-mt-8" data-reveal-group>
        <article class="card">
          <a href="menu.html#signature" aria-label="ดูรายละเอียด Pandan Cold Brew" data-en-aria="See Pandan Cold Brew details">
            ''' + pic("signature-iced", "Pandan Coconut Cold Brew ในแก้วทรงสูง มีน้ำแข็งและใบเตย",
                      "Pandan Coconut Cold Brew in a tall ribbed glass", ratio="45",
                      sizes="(max-width: 640px) 100vw, (max-width: 960px) 50vw, 30vw", cls="frame--zoom") + '''
          </a>
          <div class="card__meta"><span data-en="Signature">ซิกเนเจอร์</span><span>฿165</span></div>
          <h3 class="t-h4" data-en="Pandan Coconut Cold Brew">โคลด์บรูว์ใบเตยมะพร้าว</h3>
          <p class="t-body" data-en="Doi Pangkhon washed, steeped 18 hours, poured over pandan-infused coconut milk. Sweet without sugar, and the reason half of Ari queues at 8am.">
            ดอยปางขอน washed แช่เย็น 18 ชั่วโมง เทลงบนกะทิหอมใบเตย หวานได้โดยไม่ต้องใส่น้ำตาล และเป็นเหตุผลที่คนครึ่งอารีย์มายืนรอตอนแปดโมง
          </p>
        </article>

        <article class="card">
          <a href="menu.html#espresso" aria-label="ดูรายละเอียด Palm Sugar Latte" data-en-aria="See Palm Sugar Latte details">
            ''' + pic("latte-art", "บาริสต้าเทฟองนมทำลาเต้อาร์ตลายทิวลิปในแก้วเซรามิกสีเทาเข้ม",
                      "A barista pouring a tulip latte art into a charcoal ceramic cup", ratio="45",
                      sizes="(max-width: 640px) 100vw, (max-width: 960px) 50vw, 30vw", cls="frame--zoom") + '''
          </a>
          <div class="card__meta"><span data-en="Bar classic">คลาสสิกของบาร์</span><span>฿145</span></div>
          <h3 class="t-h4" data-en="Palm Sugar Latte">ลาเต้น้ำตาลมะพร้าว</h3>
          <p class="t-body" data-en="Our darker Ekkamai blend against organic palm sugar from Amphawa and milk textured to 58°C — no syrup, no shortcuts, a caramel finish that lasts.">
            เบลนด์เอกมัยคั่วเข้มขึ้นเล็กน้อย จับกับน้ำตาลมะพร้าวออร์แกนิกจากอัมพวา และนมสตีมที่ 58°C ไม่มีไซรัป ไม่มีทางลัด ปลายจบคาราเมลที่อยู่นาน
          </p>
        </article>

        <article class="card">
          <a href="menu.html#signature" aria-label="ดูรายละเอียด Cascara Tonic" data-en-aria="See Cascara Tonic details">
            ''' + pic("coldbrew", "ขวดโคลด์บรูว์ใสตั้งบนหินสเลตเปียก แสงอำพันส่องผ่านตัวน้ำกาแฟ",
                      "A clear cold brew bottle on wet slate, amber light through the coffee", ratio="1",
                      sizes="(max-width: 640px) 100vw, (max-width: 960px) 50vw, 30vw", cls="frame--zoom") + '''
          </a>
          <div class="card__meta"><span data-en="Zero waste">Zero waste</span><span>฿135</span></div>
          <h3 class="t-h4" data-en="Cascara Tonic">คาสคาร่า โทนิค</h3>
          <p class="t-body" data-en="The dried cherry skin our farms used to throw away, brewed like tea and lengthened with tonic and kaffir lime. Bright, floral, caffeine-light.">
            เปลือกเชอร์รีกาแฟตากแห้งที่ไร่เคยทิ้ง เอามาชงเหมือนชา แล้วยืดด้วยโทนิคและใบมะกรูด สดใส หอมดอกไม้ คาเฟอีนต่ำ
          </p>
        </article>
      </div>
    </div>
  </section>

  <!-- ================= STATS ================= -->
  <section class="section section--tight" aria-label="ตัวเลขของ ARÓM">
    <div class="shell">
      <div class="grid grid--4" data-reveal-group>
        <div class="stat"><span class="stat__value"><span data-count="11">11</span></span><span class="stat__label" data-en="Partner farms">ไร่พันธมิตร</span></div>
        <div class="stat"><span class="stat__value"><span data-count="48" data-suffix="h">48h</span></span><span class="stat__label" data-en="Rest before release">พักเมล็ดก่อนขาย</span></div>
        <div class="stat"><span class="stat__value"><span data-count="1450" data-suffix="m">1450m</span></span><span class="stat__label" data-en="Highest lot altitude">ความสูงล็อตสูงสุด</span></div>
        <div class="stat"><span class="stat__value"><span data-count="4.8">4.8</span></span><span class="stat__label" data-en="Google rating · 1,264 reviews">คะแนน Google · 1,264 รีวิว</span></div>
      </div>
    </div>
  </section>

  <!-- ================= ROASTERY BAND ================= -->
  <section class="band" aria-labelledby="band-title">
    <div class="band__media" data-parallax="0.1">
      <video data-autoplay muted loop playsinline preload="none"
             poster="assets/img/poster-roastery.jpg" aria-hidden="true" tabindex="-1">
        <source src="assets/video/roastery.webm" type="video/webm">
        <source src="assets/video/roastery.mp4" type="video/mp4">
      </video>
    </div>
    <div class="shell stack u-flow-lg" style="align-items:center; text-align:center" data-reveal>
      <p class="eyebrow eyebrow--plain" data-en="03 — The roastery, Ekkamai 12">03 — โรงคั่ว เอกมัย 12</p>
      <h2 class="t-h1 u-measure-sm u-center-x" id="band-title" data-en="Twelve minutes decide<br>the next twelve months.">สิบสองนาที<br>ตัดสินอีกสิบสองเดือน</h2>
      <p class="t-lead u-center-x" style="text-align:center" data-en="A farmer works a year for one harvest. We get about twelve minutes with it. That asymmetry is why our roast room is quiet, logged, and open to anyone who wants to watch.">
        เกษตรกรทำงานหนึ่งปีเพื่อผลผลิตหนึ่งครั้ง เราได้เวลากับมันประมาณสิบสองนาที ความไม่เท่ากันนี้คือเหตุผลที่ห้องคั่วของเราเงียบ มีบันทึกทุกอย่าง และเปิดให้ใครก็ได้ที่อยากมายืนดู
      </p>
      <a class="btn u-mt-6" href="coffee.html" data-en="Inside the roastery">เข้าไปดูโรงคั่ว</a>
    </div>
  </section>

  <!-- ================= ORIGINS ================= -->
  <section class="section" aria-labelledby="origin-title">
    <div class="shell split split--reverse">
      <div class="stack u-flow-lg" data-reveal="right">
        <p class="eyebrow" data-en="04 — Origins">04 — แหล่งปลูก</p>
        <h2 class="t-h1" id="origin-title" data-en="We drove there.<br>Twice a season.">เราขับรถขึ้นไปเอง<br>ฤดูละสองครั้ง</h2>
        <p class="t-body" data-en="Six of our lots come from within Thailand — Chiang Rai, Chiang Mai and Mae Hong Son — and we buy them at the farm gate, cupped on the table, price agreed in person. Two imported lots round out the espresso blend.">
          หกล็อตของเรามาจากในประเทศ — เชียงราย เชียงใหม่ และแม่ฮ่องสอน เราซื้อที่หน้าไร่ ชิมกันบนโต๊ะ ตกลงราคากันตัวต่อตัว และมีอีกสองล็อตนำเข้าเพื่อเติมโครงให้เบลนด์เอสเพรสโซ
        </p>

        <div class="stack u-flow-lg u-mt-6">
          <div class="meter">
            <div class="meter__head"><span>ดอยปางขอน · Washed</span><span data-en="Floral · Bergamot">ดอกไม้ · เบอร์กาม็อท</span></div>
            <div class="meter__track"><span class="meter__fill" data-value="34"></span></div>
            <p class="t-small" data-en="Light roast · 1,350 m · Chiang Rai">คั่วอ่อน · 1,350 ม. · เชียงราย</p>
          </div>
          <div class="meter">
            <div class="meter__head"><span>แม่จันใต้ · Honey</span><span data-en="Longan · Cocoa">ลำไย · โกโก้</span></div>
            <div class="meter__track"><span class="meter__fill" data-value="58"></span></div>
            <p class="t-small" data-en="Medium roast · 1,450 m · Chiang Rai">คั่วกลาง · 1,450 ม. · เชียงราย</p>
          </div>
          <div class="meter">
            <div class="meter__head"><span>ห้วยห้อม · Natural</span><span data-en="Dark chocolate · Fig">ดาร์กช็อกโกแลต · มะเดื่อ</span></div>
            <div class="meter__track"><span class="meter__fill" data-value="82"></span></div>
            <p class="t-small" data-en="Medium-dark roast · 1,200 m · Mae Hong Son">คั่วกลาง-เข้ม · 1,200 ม. · แม่ฮ่องสอน</p>
          </div>
        </div>

        <a class="link u-mt-6" href="coffee.html#origins">
          <span data-en="All eight lots">ดูทั้งแปดล็อต</span>
          <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
        </a>
      </div>

      <div data-reveal="left">
        ''' + pic("origin-highlands", "ไร่กาแฟขั้นบันไดบนสันเขาในภาคเหนือของไทย ยามพระอาทิตย์ขึ้นและมีหมอกจับ",
                  "Terraced coffee plantations on a misty northern Thai ridge at sunrise", ratio="43",
                  sizes="(max-width: 960px) 100vw, 52vw", drift=True) + '''
        <figcaption class="caption"><span data-en="Mae Chan Tai, Chiang Rai">แม่จันใต้ เชียงราย</span><span>·</span><span data-en="February harvest">เก็บเกี่ยวกุมภาพันธ์</span></figcaption>
      </div>
    </div>
  </section>

  <!-- ================= BAR / GALLERY ================= -->
  <section class="section section--elevated" aria-labelledby="bar-title">
    <div class="shell">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="05 — At the bar">05 — ที่บาร์</p>
        <h2 class="t-h1 u-measure" id="bar-title" data-en="Espresso, slow bar,<br>and a pastry case worth the detour.">เอสเพรสโซ สโลว์บาร์<br>และตู้ขนมที่คุ้มค่าการอ้อม</h2>
      </div>

      <div class="mosaic u-mt-8" data-reveal-group>
        ''' + pic("espresso-macro", "ภาพมาโครเอสเพรสโซกำลังไหลลงแก้วดีมิตาสจากพอร์ตาฟิลเตอร์",
                  "Macro of espresso extracting into a glass demitasse", ratio="45",
                  sizes="(max-width: 960px) 100vw, 40vw") + '''
        ''' + pic("bakery-flatlay", "ขนมอบจัดวางมุมสูงบนหินสีเข้ม ครัวซองต์ ครัฟฟินพิสตาชิโอ และบาสก์ชีสเค้ก",
                  "Overhead flat lay of croissant, pistachio cruffin and Basque cheesecake", ratio="1",
                  sizes="(max-width: 960px) 100vw, 30vw") + '''
        ''' + pic("pourover", "มือกำลังริน V60 จากกาคอห่านสีดำด้าน ไอน้ำลอยย้อนแสง",
                  "A hand pouring a V60 from a matte black gooseneck kettle, steam backlit", ratio="45",
                  sizes="(max-width: 960px) 100vw, 25vw") + '''
        ''' + pic("cupping-table", "โต๊ะ cupping มุมสูง มีถ้วยเรียงเป็นแถวและช้อน cupping",
                  "Overhead cupping table with a row of bowls and cupping spoons", ratio="16",
                  sizes="(max-width: 960px) 100vw, 55vw") + '''
      </div>

      <div class="grid grid--3 u-mt-8" data-reveal-group>
        <div class="stack"><p class="num">SLOW BAR</p><p class="t-body u-mt-6" data-en="Four filter methods, brewed to order in front of you. Ask for the lot sheet — it lists altitude, process, and the day it was roasted.">สี่วิธีชงฟิลเตอร์ ทำสดตรงหน้าคุณ ขอ lot sheet ได้ ในนั้นบอกความสูง กระบวนการ และวันที่คั่ว</p></div>
        <div class="stack"><p class="num">BAKERY</p><p class="t-body u-mt-6" data-en="Laminated at 4am upstairs, sold out by 3pm. The pandan kaya croissant is not negotiable.">รีดแป้งตอนสี่โมงเช้าที่ชั้นบน หมดบ่ายสาม ครัวซองต์สังขยาใบเตยคือสิ่งที่ต่อรองไม่ได้</p></div>
        <div class="stack"><p class="num">RETAIL</p><p class="t-body u-mt-6" data-en="Whole bean, 250 g, roast date stamped by hand. Grind free on request — we will ask what brewer you own.">เมล็ดเต็ม 250 กรัม ปั๊มวันคั่วด้วยมือ บดฟรีถ้าต้องการ — แต่เราจะถามก่อนว่าคุณใช้อุปกรณ์อะไร</p></div>
      </div>
    </div>
  </section>

  <!-- ================= JOURNAL ================= -->
  <section class="section" aria-labelledby="journal-title">
    <div class="shell">
      <div class="between" data-reveal>
        <div class="stack u-flow-lg">
          <p class="eyebrow" data-en="06 — Journal">06 — บันทึก</p>
          <h2 class="t-h1" id="journal-title" data-en="Notes from the<br>roast room.">บันทึกจาก<br>ห้องคั่ว</h2>
        </div>
        <a class="link u-hide-sm" href="journal.html">
          <span data-en="All entries">ทั้งหมด</span>
          <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
        </a>
      </div>

      <div class="grid grid--3 u-mt-8" data-reveal-group>
        <article class="post">
          <a href="journal.html#anaerobic">
            ''' + pic("cupping-table", "โต๊ะ cupping ที่ใช้ประเมินล็อต anaerobic",
                      "Cupping table used to evaluate an anaerobic lot", ratio="43",
                      sizes="(max-width: 640px) 100vw, 30vw", cls="frame--zoom") + '''
          </a>
          <div class="post__meta"><span>12.08.2026</span><span data-en="Process">กระบวนการ</span></div>
          <h3 class="post__title" data-en="What 60 hours of anaerobic fermentation actually changes">หมัก anaerobic 60 ชั่วโมง เปลี่ยนอะไรจริง ๆ</h3>
          <p class="t-body" data-en="We ran the same Doi Pangkhon cherry through four tanks and cupped them blind. The results were not what the hype promised.">เราเอาเชอร์รีดอยปางขอนล็อตเดียวกันเข้าถังสี่ใบ แล้วชิมแบบปิดตา ผลที่ได้ไม่ตรงกับที่กระแสบอกไว้</p>
        </article>

        <article class="post">
          <a href="journal.html#water">
            ''' + pic("pourover", "การชง pour over เพื่อทดสอบสูตรน้ำ",
                      "A pour over brewed to test a water recipe", ratio="43",
                      sizes="(max-width: 640px) 100vw, 30vw", cls="frame--zoom") + '''
          </a>
          <div class="post__meta"><span>28.07.2026</span><span data-en="Brewing">การชง</span></div>
          <h3 class="post__title" data-en="Bangkok tap water is the reason your V60 tastes flat">น้ำประปากรุงเทพฯ คือเหตุผลที่ V60 ของคุณจืด</h3>
          <p class="t-body" data-en="Alkalinity here runs high enough to flatten acidity. Here is the two-ingredient recipe we use in the slow bar.">ค่าอัลคาไลน์ที่นี่สูงพอจะกดความเปรี้ยวให้แบน นี่คือสูตรน้ำสองส่วนผสมที่เราใช้ในสโลว์บาร์</p>
        </article>

        <article class="post">
          <a href="journal.html#farmgate">
            ''' + pic("origin-highlands", "ไร่กาแฟบนดอยที่เราไปเยี่ยมเพื่อตกลงราคาหน้าไร่",
                      "The highland farm we visit to agree farm-gate prices", ratio="43",
                      sizes="(max-width: 640px) 100vw, 30vw", cls="frame--zoom") + '''
          </a>
          <div class="post__meta"><span>04.07.2026</span><span data-en="Sourcing">การจัดหา</span></div>
          <h3 class="post__title" data-en="What we paid this season, published in full">ฤดูนี้เราจ่ายเท่าไหร่ — เปิดทั้งหมด</h3>
          <p class="t-body" data-en="Eleven farms, eight lots, price per kilogram of parchment, and why one number went down.">สิบเอ็ดไร่ แปดล็อต ราคาต่อกิโลกรัมกะลา และเหตุผลที่มีตัวเลขหนึ่งลดลง</p>
        </article>
      </div>
    </div>
  </section>

  <!-- ================= CTA ================= -->
  <section class="section" aria-labelledby="cta-title">
    <div class="shell">
      <div class="cta" data-reveal>
        <p class="eyebrow eyebrow--plain" data-en="Ari · Ekkamai · Charoenkrung">อารีย์ · เอกมัย · เจริญกรุง</p>
        <h2 class="t-h1 u-mt-6 u-measure-sm u-center-x" id="cta-title" data-en="Come sit down.<br>We saved you a seat by the window.">แวะมานั่งสิ<br>เราเก็บที่ริมหน้าต่างไว้ให้</h2>
        <p class="t-lead u-center-x u-mt-6" style="text-align:center" data-en="Tables, cupping sessions, and roastery tours can all be booked online. Walk-ins always welcome — we just cannot promise the window.">
          จองโต๊ะ รอบ cupping และทัวร์โรงคั่วได้ทางออนไลน์ Walk-in ยินดีต้อนรับเสมอ เพียงแต่เราไม่กล้ารับประกันที่ริมหน้าต่าง
        </p>
        <div class="cluster u-mt-8" style="justify-content:center">
          <a class="btn btn--lg" href="reserve.html" data-en="Reserve now">จองเลย</a>
          <a class="btn btn--ghost btn--lg" href="locations.html" data-en="Find a branch">ดูสาขา</a>
        </div>
      </div>
    </div>
  </section>

</main>
''' + FOOTER
