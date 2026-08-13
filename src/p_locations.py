# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic

LD = '''<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"ItemList","name":"ARÓM locations","itemListElement":[
  {"@type":"ListItem","position":1,"item":{"@type":"CafeOrCoffeeShop","name":"ARÓM Ari Flagship",
    "address":{"@type":"PostalAddress","streetAddress":"18 Soi Ari 4","addressLocality":"Phaya Thai","addressRegion":"Bangkok","postalCode":"10400","addressCountry":"TH"},
    "geo":{"@type":"GeoCoordinates","latitude":13.7796,"longitude":100.5418},
    "telephone":"+66-2-115-4488","priceRange":"฿฿",
    "openingHoursSpecification":[
      {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"07:00","closes":"19:00"},
      {"@type":"OpeningHoursSpecification","dayOfWeek":["Saturday","Sunday"],"opens":"08:00","closes":"20:00"}]}},
  {"@type":"ListItem","position":2,"item":{"@type":"CafeOrCoffeeShop","name":"ARÓM Ekkamai Roastery",
    "address":{"@type":"PostalAddress","streetAddress":"7 Soi Ekkamai 12","addressLocality":"Watthana","addressRegion":"Bangkok","postalCode":"10110","addressCountry":"TH"},
    "geo":{"@type":"GeoCoordinates","latitude":13.7273,"longitude":100.5849},"priceRange":"฿฿"}},
  {"@type":"ListItem","position":3,"item":{"@type":"CafeOrCoffeeShop","name":"ARÓM Charoenkrung Kiosk",
    "address":{"@type":"PostalAddress","streetAddress":"1112 Charoenkrung Rd","addressLocality":"Bang Rak","addressRegion":"Bangkok","postalCode":"10500","addressCountry":"TH"},
    "geo":{"@type":"GeoCoordinates","latitude":13.7208,"longitude":100.5142},"priceRange":"฿"}}]}
</script>
<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"หน้าแรก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/"},
 {"@type":"ListItem","position":2,"name":"สาขา","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/locations.html"}]}
</script>'''


def build():
    return head(
        "สาขา", "Locations",
        "ARÓM มีสามสาขาในกรุงเทพฯ — อารีย์ (สาขาหลัก 82 ที่นั่ง) เอกมัย (โรงคั่วและ cupping lab) และเจริญกรุง (คีออส) พร้อมเวลาเปิดปิด วิธีเดินทาง และที่จอดรถ",
        "ARÓM has three Bangkok sites — Ari flagship, the Ekkamai roastery and cupping lab, and the Charoenkrung kiosk. Hours, transit and parking below.",
        "locations.html", LD, og_img="interior-wide-1920.jpg") + LOADER + nav("locations.html") + '''
<main id="main">

  <section class="pagehead">
    <div class="shell">
      <nav class="pagehead__crumbs" aria-label="เส้นทาง">
        <a href="index.html" data-en="Home">หน้าแรก</a><span aria-hidden="true">/</span><span data-en="Locations">สาขา</span>
      </nav>
      <h1 class="t-h1" data-en="Three rooms.<br>Three different reasons.">สามห้อง<br>สามเหตุผลที่ต่างกัน</h1>
      <p class="t-lead u-mt-6" data-en="One to sit in for three hours. One to watch coffee being roasted. One to grab a cup in ninety seconds on your way to the river. Live status below updates with the clock.">
        ห้องหนึ่งสำหรับนั่งสามชั่วโมง ห้องหนึ่งสำหรับดูการคั่ว และอีกที่หนึ่งสำหรับคว้าแก้วในเก้าสิบวินาทีตอนเดินไปแม่น้ำ สถานะด้านล่างอัปเดตตามเวลาจริง
      </p>
    </div>
  </section>

  <section class="section section--flush-top">
    <div class="shell">

      <!-- ARI -->
      <article class="loc" id="ari" data-reveal>
        <div>
          ''' + pic("interior-wide", "ภายในสาขาอารีย์ ผนังไม้สัก บาร์หินทราเวอร์ทีน และเก้าอี้หวายหนัง",
                    "Inside ARÓM Ari: teak walls, travertine bar and rattan-leather chairs",
                    ratio="43", sizes="(max-width: 960px) 100vw, 42vw", cls="frame--zoom") + '''
        </div>
        <div class="stack u-flow-lg">
          <div class="cluster">
            <span class="pill-open" data-hours="07:00-19:00" data-hours-weekend="08:00-20:00">
              <i aria-hidden="true"></i><span data-hours-label>เปิดอยู่</span>
            </span>
            <span class="num" data-en="FLAGSHIP · 82 SEATS">สาขาหลัก · 82 ที่นั่ง</span>
          </div>
          <h2 class="t-h2" data-en="Ari Flagship">อารีย์ (สาขาหลัก)</h2>
          <p class="t-body" data-en="The full bar: espresso, slow bar, bakery counter and the long teak table nobody wants to leave. Built from reclaimed shophouse timber, north-facing so the light lands soft all morning.">
            บาร์เต็มรูปแบบ เอสเพรสโซ สโลว์บาร์ เคาน์เตอร์เบเกอรี่ และโต๊ะไม้สักยาวที่ไม่มีใครอยากลุกจาก สร้างจากไม้ตึกแถวเก่า หันหน้าทางทิศเหนือ แสงจึงนุ่มตลอดเช้า
          </p>
          <dl class="hours">
            <dt data-en="Address">ที่อยู่</dt>
            <dd data-en="18 Soi Ari 4, Phahonyothin Rd, Phaya Thai, Bangkok 10400">18 ซอยอารีย์ 4 ถนนพหลโยธิน พญาไท กรุงเทพฯ 10400</dd>
            <dt data-en="Mon – Fri">จ. – ศ.</dt><dd>07:00 – 19:00</dd>
            <dt data-en="Sat – Sun">ส. – อา.</dt><dd>08:00 – 20:00</dd>
            <dt data-en="Transit">เดินทาง</dt>
            <dd data-en="BTS Ari, exit 1, then 6 minutes on foot">BTS อารีย์ ทางออก 1 เดินต่อ 6 นาที</dd>
            <dt data-en="Parking">ที่จอดรถ</dt>
            <dd data-en="4 spaces in the lane; street parking after 09:00">4 คันในซอย จอดริมถนนได้หลัง 09:00</dd>
            <dt data-en="Good for">เหมาะกับ</dt>
            <dd data-en="Working (weekdays), brunch, groups up to 8">นั่งทำงาน (วันธรรมดา) บรันช์ กลุ่มไม่เกิน 8 คน</dd>
          </dl>
          <div class="cluster">
            <a class="btn" href="reserve.html" data-en="Reserve a table">จองโต๊ะ</a>
            <a class="btn btn--ghost" href="https://maps.google.com/?q=Soi+Ari+4+Bangkok" target="_blank" data-en="Open in Maps">เปิดใน Maps</a>
          </div>
        </div>
      </article>

      <!-- EKKAMAI -->
      <article class="loc" id="ekkamai" data-reveal>
        <div>
          ''' + pic("roastery-wide", "โรงคั่วเอกมัยยามค่ำ เครื่องคั่วเรืองแสงและกระสอบเมล็ดดิบ",
                    "The Ekkamai roastery at night, glowing drum roaster and green coffee sacks",
                    ratio="43", sizes="(max-width: 960px) 100vw, 42vw", cls="frame--zoom") + '''
        </div>
        <div class="stack u-flow-lg">
          <div class="cluster">
            <span class="pill-open" data-hours="09:00-17:00" data-hours-weekend="10:00-16:00">
              <i aria-hidden="true"></i><span data-hours-label>เปิดอยู่</span>
            </span>
            <span class="num" data-en="ROASTERY · CUPPING LAB">โรงคั่ว · ห้องแล็บ CUPPING</span>
          </div>
          <h2 class="t-h2" data-en="Ekkamai Roastery">เอกมัย (โรงคั่ว)</h2>
          <p class="t-body" data-en="Production floor with a twelve-seat counter looking straight into the roast room. Public cupping every Friday at 14:00, roastery tours by appointment, and wholesale collection at the side door.">
            พื้นที่ผลิตพร้อมเคาน์เตอร์สิบสองที่นั่งที่มองตรงเข้าไปในห้องคั่ว cupping สาธารณะทุกศุกร์ 14:00 ทัวร์โรงคั่วต้องนัดล่วงหน้า และรับสินค้าขายส่งที่ประตูข้าง
          </p>
          <dl class="hours">
            <dt data-en="Address">ที่อยู่</dt>
            <dd data-en="7 Soi Ekkamai 12, Watthana, Bangkok 10110">7 ซอยเอกมัย 12 วัฒนา กรุงเทพฯ 10110</dd>
            <dt data-en="Mon – Fri">จ. – ศ.</dt><dd>09:00 – 17:00</dd>
            <dt data-en="Sat – Sun">ส. – อา.</dt><dd>10:00 – 16:00</dd>
            <dt data-en="Transit">เดินทาง</dt>
            <dd data-en="BTS Ekkamai, exit 1, 11 minutes on foot or 3 by taxi">BTS เอกมัย ทางออก 1 เดิน 11 นาที หรือแท็กซี่ 3 นาที</dd>
            <dt data-en="Parking">ที่จอดรถ</dt>
            <dd data-en="12 spaces on site, free for cupping guests">12 คันในพื้นที่ ฟรีสำหรับผู้ร่วม cupping</dd>
            <dt data-en="Good for">เหมาะกับ</dt>
            <dd data-en="Cupping, tours, wholesale pickup, training">Cupping ทัวร์ รับของขายส่ง อบรม</dd>
          </dl>
          <div class="cluster">
            <a class="btn" href="reserve.html#cupping" data-en="Book a cupping">จอง cupping</a>
            <a class="btn btn--ghost" href="coffee.html" data-en="Inside the roastery">ดูโรงคั่ว</a>
          </div>
        </div>
      </article>

      <!-- CHAROENKRUNG -->
      <article class="loc" id="charoenkrung" data-reveal>
        <div>
          ''' + pic("hero-bar", "คีออสกาแฟขนาดเล็กพร้อมเครื่องเอสเพรสโซและบาริสต้ากำลังทำงาน",
                    "A compact coffee kiosk with an espresso machine and a working barista",
                    ratio="43", sizes="(max-width: 960px) 100vw, 42vw", cls="frame--zoom") + '''
        </div>
        <div class="stack u-flow-lg">
          <div class="cluster">
            <span class="pill-open" data-hours="06:30-15:00" data-hours-weekend="07:30-16:00">
              <i aria-hidden="true"></i><span data-hours-label>เปิดอยู่</span>
            </span>
            <span class="num" data-en="KIOSK · TAKEAWAY ONLY">คีออส · เฉพาะซื้อกลับ</span>
          </div>
          <h2 class="t-h2" data-en="Charoenkrung Kiosk">เจริญกรุง (คีออส)</h2>
          <p class="t-body" data-en="Six square metres, two grinders, one very fast bar. Espresso, cold brew, cascara and three pastries a day. Opens at 06:30 because the neighbourhood asked us to.">
            หกตารางเมตร เครื่องบดสองตัว บาร์ที่เร็วมากหนึ่งบาร์ มีเอสเพรสโซ โคลด์บรูว์ คาสคาร่า และขนมสามอย่างต่อวัน เปิด 06:30 เพราะคนแถวนั้นขอมา
          </p>
          <dl class="hours">
            <dt data-en="Address">ที่อยู่</dt>
            <dd data-en="1112 Charoenkrung Rd, Bang Rak, Bangkok 10500">1112 ถนนเจริญกรุง บางรัก กรุงเทพฯ 10500</dd>
            <dt data-en="Mon – Fri">จ. – ศ.</dt><dd>06:30 – 15:00</dd>
            <dt data-en="Sat – Sun">ส. – อา.</dt><dd>07:30 – 16:00</dd>
            <dt data-en="Transit">เดินทาง</dt>
            <dd data-en="MRT Sam Yan or Saphan Taksin pier, 8 minutes on foot">MRT สามย่าน หรือท่าเรือสะพานตากสิน เดิน 8 นาที</dd>
            <dt data-en="Parking">ที่จอดรถ</dt>
            <dd data-en="None — please arrive on foot or by boat">ไม่มี — แนะนำให้เดินหรือมาทางเรือ</dd>
            <dt data-en="Good for">เหมาะกับ</dt>
            <dd data-en="Fast takeaway, bean pickup, early mornings">ซื้อกลับเร็ว รับเมล็ด ตอนเช้าตรู่</dd>
          </dl>
          <div class="cluster">
            <a class="btn" href="reserve.html#preorder" data-en="Pre-order beans">สั่งเมล็ดล่วงหน้า</a>
            <a class="btn btn--ghost" href="https://maps.google.com/?q=Charoenkrung+Road+Bangkok" target="_blank" data-en="Open in Maps">เปิดใน Maps</a>
          </div>
        </div>
      </article>

    </div>
  </section>

  <!-- ============ VISITING FAQ ============ -->
  <section class="section section--elevated" aria-labelledby="visit-faq">
    <div class="shell split">
      <div class="split__sticky stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="Before you come">ก่อนจะมา</p>
        <h2 class="t-h2" id="visit-faq" data-en="The questions we get<br>on the phone every day.">คำถามที่เรา<br>ได้รับทางโทรศัพท์ทุกวัน</h2>
        <p class="t-body" data-en="Still not answered? Call the flagship on +66 2 115 4488 — a human picks up, and it is usually whoever is on bar.">
          ยังไม่ได้คำตอบ? โทรมาที่สาขาหลัก 02 115 4488 — มีคนรับสายจริง และมักจะเป็นคนที่ยืนอยู่หน้าบาร์
        </p>
      </div>
      <div class="acc">
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="lq1">
            <span data-en="Do you take reservations?">รับจองโต๊ะไหม?</span><span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="lq1"><div><p class="t-body" data-en="At Ari, yes — half the room is bookable and half is always kept for walk-ins. Ekkamai takes bookings only for cuppings and tours. The kiosk is takeaway only.">
            ที่อารีย์ รับครับ — ครึ่งห้องจองได้ อีกครึ่งเก็บไว้ให้ walk-in เสมอ เอกมัยรับจองเฉพาะ cupping และทัวร์ ส่วนคีออสเป็นซื้อกลับเท่านั้น
          </p></div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="lq2">
            <span data-en="Is it pet friendly?">พาสัตว์เลี้ยงมาได้ไหม?</span><span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="lq2"><div><p class="t-body" data-en="Dogs are welcome on the Ari terrace and at the kiosk. Not inside the roastery — food safety rules, not preference. Water bowls are by the door.">
            สุนัขยินดีต้อนรับที่เทอเรซอารีย์และที่คีออส แต่เข้าโรงคั่วไม่ได้ — เป็นกฎความปลอดภัยด้านอาหาร ไม่ใช่ความชอบ ชามน้ำอยู่ข้างประตู
          </p></div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="lq3">
            <span data-en="Wi-Fi and power?">Wi-Fi กับปลั๊กไฟ?</span><span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="lq3"><div><p class="t-body" data-en="Fibre Wi-Fi and power at every seat except the communal table, which is deliberately unplugged. Weekday laptop hours are before 11:00 and after 15:00.">
            Wi-Fi ไฟเบอร์และปลั๊กไฟทุกที่นั่ง ยกเว้นโต๊ะยาวกลางร้านที่ตั้งใจไม่มีปลั๊ก ช่วงใช้แล็ปท็อปวันธรรมดาคือก่อน 11:00 และหลัง 15:00
          </p></div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="lq4">
            <span data-en="Is the flagship accessible?">สาขาหลักเข้าถึงได้สำหรับผู้ใช้รถเข็นไหม?</span><span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="lq4"><div><p class="t-body" data-en="Yes — step-free entry from the lane, an 82 cm doorway, one accessible toilet, and a 74 cm-high table kept free near the window. The Ekkamai counter is step-free; the kiosk unfortunately has a 12 cm kerb.">
            ได้ครับ — ทางเข้าไม่มีขั้นบันไดจากซอย ประตูกว้าง 82 ซม. ห้องน้ำสำหรับผู้พิการหนึ่งห้อง และโต๊ะสูง 74 ซม. ที่เว้นว่างไว้ใกล้หน้าต่าง เคาน์เตอร์เอกมัยไม่มีขั้น แต่คีออสยังมีขอบทางสูง 12 ซม.
          </p></div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="lq5">
            <span data-en="Can we book the whole room?">เหมาทั้งร้านได้ไหม?</span><span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="lq5"><div><p class="t-body" data-en="Ari can be taken privately after 19:30 on weekdays for up to 60 standing guests, with a minimum spend. The roastery is available for tastings of up to 24 seated. Email hello@aromcoffee.co.th with a date and we will send options.">
            อารีย์เหมาส่วนตัวได้หลัง 19:30 วันธรรมดา รับได้ถึง 60 คนแบบยืน มียอดใช้จ่ายขั้นต่ำ โรงคั่วจัดงานชิมได้ถึง 24 ที่นั่ง ส่งวันที่มาที่ hello@aromcoffee.co.th เราจะส่งตัวเลือกให้
          </p></div></div>
        </div>
      </div>
    </div>
  </section>

</main>
''' + FOOTER
