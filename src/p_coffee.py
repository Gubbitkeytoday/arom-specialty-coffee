# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic

# (name_th, name_en, region_th, region_en, altitude, process_th, process_en, notes_th, notes_en, roast, value)
LOTS = [
    ("ดอยปางขอน", "Doi Pangkhon", "เชียงราย", "Chiang Rai", "1,350", "Washed", "Washed",
     "ดอกส้ม เบอร์กาม็อท ชาขาว", "Orange blossom, bergamot, white tea", "คั่วอ่อน", 28),
    ("แม่จันใต้", "Mae Chan Tai", "เชียงราย", "Chiang Rai", "1,450", "Honey", "Honey",
     "ลำไย โกโก้นม พลัมสุก", "Longan, milk cocoa, ripe plum", "คั่วกลาง", 52),
    ("ดอยสะโง๊ะ", "Doi Sa-Ngo", "เชียงราย", "Chiang Rai", "1,280", "Washed", "Washed",
     "แอปเปิลเขียว น้ำผึ้ง อัลมอนด์", "Green apple, honey, almond", "คั่วอ่อน-กลาง", 38),
    ("ห้วยห้อม", "Huai Hom", "แม่ฮ่องสอน", "Mae Hong Son", "1,200", "Natural", "Natural",
     "ดาร์กช็อกโกแลต มะเดื่อ รัม", "Dark chocolate, fig, rum", "คั่วกลาง-เข้ม", 78),
    ("บ้านเลาสิบ", "Ban Lao Sip", "เชียงใหม่", "Chiang Mai", "1,320", "Anaerobic 60h", "Anaerobic 60h",
     "สตรอว์เบอร์รี ไวน์แดง เครื่องเทศ", "Strawberry, red wine, warm spice", "คั่วอ่อน", 24),
    ("ขุนช่างเคี่ยน", "Khun Chang Khian", "เชียงใหม่", "Chiang Mai", "1,400", "Washed", "Washed",
     "มะลิ พีช คาราเมลอ่อน", "Jasmine, peach, light caramel", "คั่วอ่อน", 30),
    ("Guji Shakiso", "Guji Shakiso", "เอธิโอเปีย", "Ethiopia", "1,950", "Natural", "Natural",
     "บลูเบอร์รี ลาเวนเดอร์ โกโก้", "Blueberry, lavender, cocoa", "คั่วกลาง", 46),
    ("Huila El Mirador", "Huila El Mirador", "โคลอมเบีย", "Colombia", "1,700", "Washed", "Washed",
     "คาราเมล ส้มแมนดาริน วอลนัต", "Caramel, mandarin, walnut", "คั่วกลาง", 55),
]

LD = '''<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"หน้าแรก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/"},
 {"@type":"ListItem","position":2,"name":"กาแฟของเรา","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/coffee.html"}]}
</script>
<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"HowTo",
  "name":"ARÓM V60 brew recipe",
  "totalTime":"PT2M45S",
  "yield":"1 cup, 300 ml",
  "tool":[{"@type":"HowToTool","name":"Hario V60 02"},{"@type":"HowToTool","name":"Gooseneck kettle"},{"@type":"HowToTool","name":"Scale"}],
  "supply":[{"@type":"HowToSupply","name":"22 g coffee, medium-fine"},{"@type":"HowToSupply","name":"350 g water at 92°C"}],
  "step":[
    {"@type":"HowToStep","name":"Bloom","text":"Pour 50 g of water and wait 45 seconds."},
    {"@type":"HowToStep","name":"First pour","text":"Pour in slow spirals up to 150 g."},
    {"@type":"HowToStep","name":"Second pour","text":"Pour up to 250 g, keeping the bed level."},
    {"@type":"HowToStep","name":"Final pour","text":"Pour up to 350 g."},
    {"@type":"HowToStep","name":"Drawdown","text":"Let the bed drain fully, then swirl the carafe once."}
  ]}
</script>'''


def lot_row(l):
    (th, en, rth, ren, alt, pth, pen, nth, nen, roast, val) = l
    return '''<tr>
      <th scope="row" style="text-align:left; font-weight:500">
        <span class="menu-item__name" data-en="%s">%s</span><br>
        <span class="t-small" data-en="%s · %s m">%s · %s ม.</span>
      </th>
      <td><span class="badge" data-en="%s">%s</span></td>
      <td class="u-muted" data-en="%s">%s</td>
      <td style="min-width:140px">
        <div class="meter">
          <div class="meter__head"><span data-en="%s">%s</span></div>
          <div class="meter__track"><span class="meter__fill" data-value="%s"></span></div>
        </div>
      </td>
    </tr>''' % (en, th, ren, alt, rth, alt, pen, pth, nen, nth,
                "Light" if val < 35 else ("Medium" if val < 65 else "Medium-dark"), roast, val)


def build():
    rows = "\n".join(lot_row(l) for l in LOTS)
    return head(
        "กาแฟของเรา และโรงคั่ว", "Our Coffee &amp; Roastery",
        "แหล่งปลูกทั้งแปดล็อตของ ARÓM โปรไฟล์การคั่ว สูตรน้ำ และสูตร V60 ที่เราใช้จริงในสโลว์บาร์ พร้อมตัวจับเวลาสกัด",
        "All eight ARÓM lots, our roast profiles, water recipe and the exact V60 method we use on the slow bar — with a built-in brew timer.",
        "coffee.html", LD, og_img="roastery-wide-1920.jpg") + LOADER + nav("coffee.html") + '''
<main id="main">

  <section class="pagehead">
    <div class="shell">
      <nav class="pagehead__crumbs" aria-label="เส้นทาง">
        <a href="index.html" data-en="Home">หน้าแรก</a><span aria-hidden="true">/</span><span data-en="Our coffee">กาแฟของเรา</span>
      </nav>
      <h1 class="t-h1" data-en="Green coffee is<br>a deadline, not a product.">เมล็ดดิบคือ<br>เส้นตาย ไม่ใช่สินค้า</h1>
      <p class="t-lead u-mt-6" data-en="A harvest peaks once and then declines every week it sits. Everything below — how we buy, how we roast, how we brew — exists to lose as little of that peak as possible.">
        ผลผลิตดีที่สุดครั้งเดียว แล้วจากนั้นก็ค่อย ๆ ลดลงทุกสัปดาห์ที่มันนอนรออยู่ ทุกอย่างข้างล่างนี้ — วิธีที่เราซื้อ วิธีที่เราคั่ว วิธีที่เราชง — มีอยู่เพื่อสูญเสียจุดสูงสุดนั้นให้น้อยที่สุด
      </p>
    </div>
  </section>

  <section class="section section--flush-top">
    <div class="shell">
      ''' + pic("roastery-wide", "โรงคั่วกาแฟยามค่ำ เครื่องคั่วสีดำด้านเรืองแสงอำพัน มีกระสอบเมล็ดดิบวางเรียง",
                "The roastery at night: a matte black drum roaster glowing amber beside stacked green coffee sacks",
                ratio="21", sizes="100vw", drift=True, eager=True, priority=True) + '''
      <figcaption class="caption"><span data-en="Ekkamai 12 roastery">โรงคั่วเอกมัย 12</span><span>·</span><span data-en="Giesen W15A · 12 kg batches">Giesen W15A · คั่วครั้งละ 12 กก.</span></figcaption>
    </div>
  </section>

  <!-- ============ ORIGINS TABLE ============ -->
  <section class="section" id="origins" aria-labelledby="lots-title">
    <div class="shell">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="01 — The lots, this season">01 — ล็อตของฤดูนี้</p>
        <h2 class="t-h1" id="lots-title" data-en="Eight lots. Six of them<br>grown in Thailand.">แปดล็อต หกล็อต<br>ปลูกในประเทศไทย</h2>
        <p class="t-body" data-en="Prices we paid per kilogram of parchment are published in the Journal every season. The roast bar shows where each lot sits on our development scale, not how dark it looks.">
          ราคาที่เราจ่ายต่อกิโลกรัมกะลา เปิดเผยในหน้าบันทึกทุกฤดู แถบการคั่วบอกตำแหน่งของแต่ละล็อตบนสเกลการพัฒนา ไม่ใช่ความเข้มของสี
        </p>
      </div>

      <div class="u-mt-8" data-reveal style="overflow-x:auto">
        <table>
          <caption class="visually-hidden">ตารางล็อตกาแฟของ ARÓM ฤดูกาล 2026</caption>
          <thead>
            <tr style="border-bottom:1px solid var(--line-strong)">
              <th scope="col" style="text-align:left; padding-block:var(--s-4)"><span class="num" data-en="Farm / Origin">ไร่ / แหล่งปลูก</span></th>
              <th scope="col" style="text-align:left"><span class="num" data-en="Process">กระบวนการ</span></th>
              <th scope="col" style="text-align:left"><span class="num" data-en="Tasting notes">โน้ตที่ได้</span></th>
              <th scope="col" style="text-align:left"><span class="num" data-en="Roast">การคั่ว</span></th>
            </tr>
          </thead>
          <tbody style="vertical-align:top">
''' + rows + '''
          </tbody>
        </table>
      </div>
      <p class="t-small u-mt-6" data-en="Availability rotates. Ask the bar which three lots are open on the slow bar today.">ล็อตหมุนเวียนตามฤดู ถามที่บาร์ได้ว่าวันนี้สโลว์บาร์เปิดล็อตไหนอยู่สามล็อต</p>
    </div>
  </section>

  <!-- ============ ROAST PROCESS ============ -->
  <section class="section section--elevated" aria-labelledby="roast-title">
    <div class="shell split">
      <div class="split__sticky stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="02 — How we roast">02 — วิธีที่เราคั่ว</p>
        <h2 class="t-h1" id="roast-title" data-en="Twelve minutes,<br>written down.">สิบสองนาที<br>ที่ถูกจดไว้</h2>
        <p class="t-body" data-en="Every batch since 2019 has a log: charge temperature, turning point, first crack, development time ratio, end weight loss. Nothing is roasted from memory.">
          ทุกล็อตตั้งแต่ปี 2019 มีบันทึก — อุณหภูมิเข้าเมล็ด จุดกลับตัว first crack อัตราส่วนเวลาพัฒนา และน้ำหนักที่หายไป ไม่มีล็อตไหนคั่วจากความจำ
        </p>
        ''' + pic("roaster-portrait", "หัวหน้าโรงคั่วในผ้ากันเปื้อนผ้าใบ ถือถาดเมล็ดกาแฟที่คั่วเสร็จ",
                  "The head roaster in a canvas apron holding a tray of freshly roasted beans",
                  ratio="45", sizes="(max-width: 960px) 100vw, 42vw") + '''
        <figcaption class="caption"><span data-en="Nat Aranyakul">ณัฐพงษ์ อรัญญกุล</span><span>·</span><span data-en="Head roaster, Q-Grader">หัวหน้าโรงคั่ว · Q-Grader</span></figcaption>
      </div>

      <div class="stack u-flow-xl">
        <div class="timeline">
          <div class="timeline__item" data-reveal>
            <p class="timeline__year">00:00</p>
            <h3 class="t-h4 u-mt-6" data-en="Charge at 196°C">เข้าเมล็ดที่ 196°C</h3>
            <p class="t-body u-mt-6" data-en="Twelve kilograms of green coffee, weighed to the gram, into a preheated Giesen W15A. Bean probe and environment probe both logged every second.">
              เมล็ดดิบ 12 กิโลกรัม ชั่งละเอียดถึงกรัม เข้าเครื่อง Giesen W15A ที่อุ่นไว้แล้ว บันทึกอุณหภูมิเมล็ดและอุณหภูมิอากาศทุกวินาที
            </p>
          </div>
          <div class="timeline__item" data-reveal>
            <p class="timeline__year">01:40</p>
            <h3 class="t-h4 u-mt-6" data-en="Turning point">จุดกลับตัว</h3>
            <p class="t-body u-mt-6" data-en="The bean mass stops losing heat and starts gaining. If this lands more than eight seconds off profile, we adjust airflow rather than gas — it keeps the aromatics intact.">
              มวลเมล็ดหยุดเสียความร้อนและเริ่มรับความร้อน ถ้าจุดนี้คลาดจากโปรไฟล์เกินแปดวินาที เราปรับลมก่อนปรับแก๊ส เพราะมันรักษากลิ่นหอมไว้ได้ดีกว่า
            </p>
          </div>
          <div class="timeline__item" data-reveal>
            <p class="timeline__year">08:20</p>
            <h3 class="t-h4 u-mt-6" data-en="First crack">First crack</h3>
            <p class="t-body u-mt-6" data-en="The audible one. From here the development time ratio decides whether the cup reads as fruit or as chocolate — 21% for our light lots, 25% for the espresso blend.">
              เสียงที่ได้ยินชัด จากจุดนี้ อัตราส่วนเวลาพัฒนาเป็นตัวตัดสินว่าแก้วจะอ่านออกมาเป็นผลไม้หรือช็อกโกแลต — 21% สำหรับล็อตคั่วอ่อน 25% สำหรับเบลนด์เอสเพรสโซ
            </p>
          </div>
          <div class="timeline__item" data-reveal>
            <p class="timeline__year">11:45</p>
            <h3 class="t-h4 u-mt-6" data-en="Drop and cool in 3:30">ปล่อยและลดอุณหภูมิใน 3:30</h3>
            <p class="t-body u-mt-6" data-en="Out of the drum and down to ambient in under four minutes. Slow cooling keeps roasting the bean from the inside — a mistake you can taste a week later.">
              ออกจากถังและลดถึงอุณหภูมิห้องในไม่ถึงสี่นาที การเป่าเย็นช้าคือการคั่วต่อจากภายใน — ความผิดพลาดที่คุณจะได้ชิมอีกสัปดาห์ถัดมา
            </p>
          </div>
          <div class="timeline__item" data-reveal>
            <p class="timeline__year">+24h / +48h</p>
            <h3 class="t-h4 u-mt-6" data-en="Cupped twice, then released">ชิมสองครั้ง แล้วจึงปล่อย</h3>
            <p class="t-body u-mt-6" data-en="Blind, five bowls, three staff, scored on our own sheet. A lot that scores under 84 does not go on the bar — it goes into staff training or gets re-profiled next batch.">
              ปิดตา ห้าถ้วย สามคน ให้คะแนนบนแบบฟอร์มของเราเอง ล็อตที่ได้ต่ำกว่า 84 ไม่ขึ้นบาร์ — มันไปอยู่ในการอบรมพนักงาน หรือถูกปรับโปรไฟล์ใหม่ในล็อตหน้า
            </p>
          </div>
        </div>

        <div data-reveal>
          ''' + pic("cupping-table", "โต๊ะ cupping มุมสูงพร้อมถ้วยเรียงแถว ช้อน cupping และใบให้คะแนน",
                    "Overhead cupping table with bowls, spoons and a scoring sheet",
                    ratio="16", sizes="(max-width: 960px) 100vw, 52vw") + '''
          <figcaption class="caption"><span data-en="Friday public cupping · 14:00">Cupping เปิดให้คนทั่วไป · ศุกร์ 14:00</span></figcaption>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ BREW TIMER ============ -->
  <section class="section" id="brew" aria-labelledby="brew-title">
    <div class="shell">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="03 — Brew it at home">03 — ทำที่บ้าน</p>
        <h2 class="t-h1" id="brew-title" data-en="Our slow bar V60,<br>step by step.">สูตร V60 ของสโลว์บาร์<br>ทีละขั้น</h2>
        <p class="t-body" data-en="22 g coffee, medium-fine. 350 g water at 92°C. Filter water first — Bangkok tap alkalinity will flatten the acidity of every lot on this page. Press start and follow along.">
          กาแฟ 22 กรัม บดกลางค่อนละเอียด น้ำ 350 กรัมที่ 92°C กรองน้ำก่อน — ค่าอัลคาไลน์ของน้ำประปากรุงเทพฯ จะกดความเปรี้ยวของทุกล็อตในหน้านี้ให้แบน กดเริ่มแล้วทำตามได้เลย
        </p>
      </div>

      <div class="brewer u-mt-8" data-brewer data-reveal>
        <div class="stack u-flow-lg">
          <div class="dial">
            <svg viewBox="0 0 200 200" role="img" aria-label="ตัวจับเวลาการสกัด">
              <defs>
                <linearGradient id="dialGrad" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0%" stop-color="#A86234"/>
                  <stop offset="100%" stop-color="#EBA867"/>
                </linearGradient>
              </defs>
              <circle class="dial__track" cx="100" cy="100" r="90"/>
              <circle class="dial__bar" cx="100" cy="100" r="90"/>
            </svg>
            <div class="dial__read">
              <p class="dial__time" data-brew-time>00:00</p>
              <p class="dial__phase" data-brew-phase>พร้อมเริ่ม</p>
            </div>
          </div>
          <div class="cluster" style="justify-content:center">
            <button class="btn" type="button" data-brew-start data-state="idle"
                    data-label-start="เริ่มสกัด" data-label-pause="หยุดชั่วคราว">เริ่มสกัด</button>
            <button class="btn btn--ghost" type="button" data-brew-reset data-en="Reset">รีเซ็ต</button>
          </div>
          <p class="t-small u-center" data-en="Total 2:45 · target yield 300 ml">รวม 2:45 · ปริมาณที่ได้ 300 มล.</p>
        </div>

        <div class="steps">
          <div class="step" data-at="0" data-dur="45" data-label-th="บลูม" data-label-en="Bloom">
            <span class="step__no">1</span>
            <div>
              <p style="font-family:var(--f-display); font-size:var(--t-md)" data-en="Bloom to 50 g">เทน้ำถึง 50 กรัม</p>
              <p class="t-small" data-en="Wet the whole bed, swirl once, wait. You are looking for a dome that holds.">ให้น้ำโดนผงทั้งหมด หมุนหนึ่งครั้ง แล้วรอ สิ่งที่ต้องการคือโดมที่ทรงตัวอยู่ได้</p>
            </div>
            <span class="step__t">0:00 – 0:45</span>
          </div>
          <div class="step" data-at="45" data-dur="30" data-label-th="เทรอบแรก" data-label-en="First pour">
            <span class="step__no">2</span>
            <div>
              <p style="font-family:var(--f-display); font-size:var(--t-md)" data-en="Pour to 150 g">เทถึง 150 กรัม</p>
              <p class="t-small" data-en="Slow spirals from the centre out, never onto the paper.">วนช้า ๆ จากกลางออกนอก อย่าเทลงบนกระดาษกรอง</p>
            </div>
            <span class="step__t">0:45 – 1:15</span>
          </div>
          <div class="step" data-at="75" data-dur="30" data-label-th="เทรอบสอง" data-label-en="Second pour">
            <span class="step__no">3</span>
            <div>
              <p style="font-family:var(--f-display); font-size:var(--t-md)" data-en="Pour to 250 g">เทถึง 250 กรัม</p>
              <p class="t-small" data-en="Keep the bed level. If it craters, you are pouring too fast.">รักษาระดับผิวหน้าให้เรียบ ถ้าเป็นหลุม แปลว่าเทเร็วเกินไป</p>
            </div>
            <span class="step__t">1:15 – 1:45</span>
          </div>
          <div class="step" data-at="105" data-dur="30" data-label-th="เทรอบสุดท้าย" data-label-en="Final pour">
            <span class="step__no">4</span>
            <div>
              <p style="font-family:var(--f-display); font-size:var(--t-md)" data-en="Pour to 350 g">เทถึง 350 กรัม</p>
              <p class="t-small" data-en="Finish with a gentle centre pour to settle the fines.">จบด้วยการเทเบา ๆ ตรงกลางเพื่อให้ผงละเอียดตกลง</p>
            </div>
            <span class="step__t">1:45 – 2:15</span>
          </div>
          <div class="step" data-at="135" data-dur="30" data-label-th="รอน้ำไหลลง" data-label-en="Drawdown">
            <span class="step__no">5</span>
            <div>
              <p style="font-family:var(--f-display); font-size:var(--t-md)" data-en="Drawdown, then swirl">รอให้ไหลลงหมด แล้วหมุน</p>
              <p class="t-small" data-en="Bed should be flat and damp, not cratered. Swirl the carafe once before you pour.">ผิวหน้าควรเรียบและชื้น ไม่เป็นหลุม หมุนเหยือกหนึ่งครั้งก่อนริน</p>
            </div>
            <span class="step__t">2:15 – 2:45</span>
          </div>
        </div>
      </div>

      <div class="grid grid--3 u-mt-8" data-reveal-group>
        <div class="tile">
          <span class="tile__index" data-en="WATER">น้ำ</span>
          <h3 class="t-h4" data-en="85 ppm, 40 ppm alkalinity">85 ppm อัลคาไลน์ 40 ppm</h3>
          <p class="t-body u-mt-6" data-en="Two sachets: magnesium sulfate for extraction, sodium bicarbonate for buffer, into 5 L of RO water. Recipe card free at the bar.">
            สองซอง แมกนีเซียมซัลเฟตเพื่อการสกัด โซเดียมไบคาร์บอเนตเพื่อบัฟเฟอร์ ผสมในน้ำ RO 5 ลิตร ขอการ์ดสูตรฟรีได้ที่บาร์
          </p>
        </div>
        <div class="tile">
          <span class="tile__index" data-en="GRIND">การบด</span>
          <h3 class="t-h4" data-en="Adjust grind, not time">ปรับความละเอียด ไม่ใช่เวลา</h3>
          <p class="t-body u-mt-6" data-en="If drawdown finishes before 2:30 grind finer; after 3:15 grind coarser. Keep the recipe fixed and move one variable at a time.">
            ถ้าน้ำไหลหมดก่อน 2:30 ให้บดละเอียดขึ้น ถ้าเกิน 3:15 ให้บดหยาบขึ้น คงสูตรไว้ แล้วขยับตัวแปรทีละตัว
          </p>
        </div>
        <div class="tile">
          <span class="tile__index" data-en="FRESHNESS">ความสด</span>
          <h3 class="t-h4" data-en="Days 4 to 21">วันที่ 4 ถึง 21</h3>
          <p class="t-body u-mt-6" data-en="Filter lots peak from day four and hold for about three weeks. Espresso wants a little longer — day seven onward. Freeze in 20 g doses if you buy ahead.">
            ล็อตสำหรับฟิลเตอร์ดีที่สุดตั้งแต่วันที่สี่ และอยู่ได้ราวสามสัปดาห์ เอสเพรสโซอยากได้เวลามากกว่านั้นเล็กน้อย — ตั้งแต่วันที่เจ็ด ถ้าซื้อเผื่อ ให้แบ่งแช่แข็งเป็นถุงละ 20 กรัม
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ WHOLESALE ============ -->
  <section class="section section--elevated" id="wholesale" aria-labelledby="ws-title">
    <div class="shell split split--reverse">
      <div class="stack u-flow-lg" data-reveal="right">
        <p class="eyebrow" data-en="04 — Wholesale &amp; training">04 — ขายส่ง &amp; อบรม</p>
        <h2 class="t-h1" id="ws-title" data-en="We would rather have<br>ten good accounts.">เราอยากมีลูกค้าดี ๆ<br>สิบราย</h2>
        <p class="t-body" data-en="Wholesale at ARÓM includes machine calibration on install, a dialled-in recipe card for your grinder, quarterly re-calibration, and a barista who answers the phone during service.">
          การขายส่งของ ARÓM รวมการคาลิเบรตเครื่องตอนติดตั้ง การ์ดสูตรที่ปรับไว้แล้วสำหรับเครื่องบดของคุณ การคาลิเบรตซ้ำทุกไตรมาส และบาริสต้าที่รับสายตอนคุณกำลังเปิดร้าน
        </p>
        <ul class="stack u-flow-lg u-mt-6" role="list" style="list-style:none">
          <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
            <span data-en="Café &amp; restaurant supply">ซัพพลายคาเฟ่และร้านอาหาร</span><span class="num">MOQ 5 KG / MO</span></li>
          <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
            <span data-en="Barista foundation course · 2 days">คอร์สบาริสต้าพื้นฐาน · 2 วัน</span><span class="num">฿8,900</span></li>
          <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
            <span data-en="Sensory &amp; cupping workshop · 1 day">เวิร์กช็อป sensory &amp; cupping · 1 วัน</span><span class="num">฿4,500</span></li>
          <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
            <span data-en="Roastery tour + tasting · 90 min">ทัวร์โรงคั่ว + ชิม · 90 นาที</span><span class="num">฿950</span></li>
        </ul>
        <a class="btn u-mt-6" href="reserve.html#wholesale" data-en="Talk to us">คุยกับเรา</a>
      </div>
      <div data-reveal="left">
        ''' + pic("packaging", "ถุงกาแฟสีดำด้านสองถุงวางบนแท่นหินบะซอลต์ มีเมล็ดกาแฟกระจายรอบฐาน",
                  "Two matte black coffee bags on a basalt plinth with beans scattered around",
                  ratio="45", sizes="(max-width: 960px) 100vw, 48vw", drift=True) + '''
        <figcaption class="caption"><span data-en="250 g retail · 1 kg wholesale">250 กรัมขายปลีก · 1 กก. ขายส่ง</span></figcaption>
      </div>
    </div>
  </section>

</main>
''' + FOOTER
