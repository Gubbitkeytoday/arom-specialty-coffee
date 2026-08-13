# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic

LD = '''<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"AboutPage",
  "name":"เรื่องของ ARÓM",
  "url":"https://gubbitkeytoday.github.io/arom-specialty-coffee/story.html",
  "mainEntity":{"@type":"Organization","name":"ARÓM Specialty Coffee Roasters","foundingDate":"2019-03-01",
  "founder":[{"@type":"Person","name":"Nattapong Aranyakul"},{"@type":"Person","name":"Pim Siriwan"}]}}
</script>
<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"หน้าแรก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/"},
 {"@type":"ListItem","position":2,"name":"เรื่องของเรา","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/story.html"}]}
</script>'''


def build():
    return head(
        "เรื่องของเรา", "Our Story",
        "ARÓM เริ่มจากเครื่องคั่วตัวอย่างขนาด 1 กิโลกรัมในโรงรถที่อารีย์ ปี 2019 — เรื่องของสถาปนิกที่เลิกออกแบบตึกมาคั่วกาแฟ และครอบครัวเกษตรกร 11 ครอบครัวที่ทำให้มันเกิดขึ้นได้",
        "ARÓM started with a 1 kg sample roaster in an Ari garage in 2019 — the story of an architect who stopped drawing buildings, and the eleven farming families who made it possible.",
        "story.html", LD, og_img="roaster-portrait-1280.jpg") + LOADER + nav("story.html") + '''
<main id="main">

  <section class="pagehead">
    <div class="shell">
      <nav class="pagehead__crumbs" aria-label="เส้นทาง">
        <a href="index.html" data-en="Home">หน้าแรก</a><span aria-hidden="true">/</span><span data-en="Story">เรื่องของเรา</span>
      </nav>
      <h1 class="t-h1" data-en="It began because<br>one cup was wrong.">มันเริ่มขึ้นเพราะ<br>แก้วหนึ่งที่ผิด</h1>
      <p class="t-lead u-mt-6" data-en="In 2018 Nat bought a bag of Thai coffee, brewed it badly, and blamed the farmer. Six months later he was standing on that farm, apologising. ARÓM is what happened next.">
        ปี 2018 ณัฐซื้อกาแฟไทยมาถุงหนึ่ง ชงไม่เป็น แล้วโทษเกษตรกร หกเดือนต่อมาเขาไปยืนอยู่บนไร่นั้น เพื่อขอโทษ ARÓM คือสิ่งที่เกิดขึ้นหลังจากนั้น
      </p>
    </div>
  </section>

  <section class="section section--flush-top">
    <div class="shell split">
      <div class="split__sticky stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="01 — The founders">01 — ผู้ก่อตั้ง</p>
        <h2 class="t-h2" data-en="An architect and a<br>sensory analyst.">สถาปนิก<br>กับนักวิเคราะห์ประสาทสัมผัส</h2>
        <p class="t-body" data-en="Nat spent eleven years designing hotels and left the day a client asked him to make a lobby “look expensive”. Pim was a food scientist running sensory panels for a beverage company and had opinions about how badly coffee was being described in Thailand.">
          ณัฐใช้เวลาสิบเอ็ดปีออกแบบโรงแรม และลาออกในวันที่ลูกค้าขอให้ทำล็อบบี้ให้ “ดูแพง” พิมเป็นนักวิทยาศาสตร์อาหารที่ดูแลแผง sensory ให้บริษัทเครื่องดื่ม และมีความเห็นชัดเจนว่ากาแฟในไทยถูกอธิบายอย่างแย่แค่ไหน
        </p>
        <p class="t-body" data-en="They met at a public cupping in 2018, disagreed about a Chiang Mai natural for two hours, and started a company four months later. The disagreement is still the operating model: he builds the room, she guards the cup.">
          พวกเขาเจอกันในงาน cupping สาธารณะปี 2018 เถียงกันเรื่องล็อต natural จากเชียงใหม่สองชั่วโมง แล้วเปิดบริษัทกันสี่เดือนถัดมา ความไม่เห็นด้วยนั้นยังเป็นโมเดลการทำงานอยู่ — เขาสร้างห้อง เธอเฝ้าแก้ว
        </p>
        <blockquote class="quote u-mt-8">
          <p data-en="“A building is finished once. A cup gets one chance every single morning.”">“ตึกเสร็จครั้งเดียว แต่กาแฟมีโอกาสแค่ครั้งเดียวทุกเช้า”</p>
          <footer class="t-small u-mt-6">— <span data-en="Nat Aranyakul, co-founder">ณัฐพงษ์ อรัญญกุล ผู้ร่วมก่อตั้ง</span></footer>
        </blockquote>
      </div>

      <div class="stack u-flow-xl">
        <div data-reveal="scale">
          ''' + pic("roaster-portrait", "ณัฐพงษ์ อรัญญกุล หัวหน้าโรงคั่ว ยืนถือถาดเมล็ดกาแฟหน้าเครื่องคั่ว",
                    "Nat Aranyakul, head roaster, holding a tray of beans in front of the roaster",
                    ratio="45", sizes="(max-width: 960px) 100vw, 52vw", drift=True) + '''
          <figcaption class="caption"><span data-en="Nat Aranyakul">ณัฐพงษ์ อรัญญกุล</span><span>·</span><span data-en="Co-founder, head roaster, Q-Grader">ผู้ร่วมก่อตั้ง · หัวหน้าโรงคั่ว · Q-Grader</span></figcaption>
        </div>
        <div data-reveal="scale">
          ''' + pic("hero-bar", "บาริสต้าทำงานอยู่หลังเครื่องเอสเพรสโซในบาร์กาแฟยามเช้า",
                    "A barista working the espresso machine in the morning light",
                    ratio="16", sizes="(max-width: 960px) 100vw, 52vw", drift=True) + '''
          <figcaption class="caption"><span data-en="Ari flagship, 07:12">อารีย์ สาขาหลัก 07:12</span></figcaption>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ TIMELINE ============ -->
  <section class="section section--elevated" aria-labelledby="tl-title">
    <div class="shell">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="02 — Seven years, honestly told">02 — เจ็ดปี เล่าตามจริง</p>
        <h2 class="t-h1" id="tl-title" data-en="Including the year<br>we nearly closed.">รวมถึงปีที่<br>เกือบต้องปิด</h2>
      </div>

      <div class="timeline u-mt-8">
        <div class="timeline__item" data-reveal>
          <p class="timeline__year">2019</p>
          <h3 class="t-h4 u-mt-6" data-en="A 1 kg sample roaster in a garage">เครื่องคั่วตัวอย่าง 1 กิโลกรัม ในโรงรถ</h3>
          <p class="t-body u-mt-6" data-en="Two lots, one from Doi Pangkhon and one bought badly from a broker. We sold 340 bags that year, mostly to friends who were being kind.">
            สองล็อต หนึ่งจากดอยปางขอน และอีกหนึ่งที่ซื้อมาแบบไม่รู้เรื่องจากนายหน้า ปีนั้นขายได้ 340 ถุง ส่วนใหญ่เป็นเพื่อนที่ใจดี
          </p>
        </div>
        <div class="timeline__item" data-reveal>
          <p class="timeline__year">2020</p>
          <h3 class="t-h4 u-mt-6" data-en="The year we nearly closed">ปีที่เกือบต้องปิด</h3>
          <p class="t-body u-mt-6" data-en="The shop we had just signed a lease for never opened. We pivoted to subscriptions, packed bags on the living room floor, and kept every farm contract we had promised. That decision is the reason those farms still sell to us first.">
            ร้านที่เพิ่งเซ็นสัญญาเช่าไม่เคยได้เปิด เราหันไปทำระบบสมาชิก แพ็กถุงกันบนพื้นห้องนั่งเล่น และรักษาสัญญากับทุกไร่ที่เคยให้ไว้ การตัดสินใจนั้นคือเหตุผลที่ไร่เหล่านั้นยังขายให้เราก่อนใครถึงวันนี้
          </p>
        </div>
        <div class="timeline__item" data-reveal>
          <p class="timeline__year">2021</p>
          <h3 class="t-h4 u-mt-6" data-en="Ari flagship opens, 32 seats">เปิดสาขาอารีย์ 32 ที่นั่ง</h3>
          <p class="t-body u-mt-6" data-en="Built with recycled teak from a demolished shophouse on the same soi. Nat drew it; the contractor still complains about the curved bar.">
            สร้างด้วยไม้สักรีไซเคิลจากตึกแถวที่ถูกรื้อในซอยเดียวกัน ณัฐเขียนแบบเอง ผู้รับเหมายังบ่นเรื่องบาร์โค้งอยู่จนทุกวันนี้
          </p>
        </div>
        <div class="timeline__item" data-reveal>
          <p class="timeline__year">2023</p>
          <h3 class="t-h4 u-mt-6" data-en="Ekkamai roastery, 12 kg drum">โรงคั่วเอกมัย ถัง 12 กิโลกรัม</h3>
          <p class="t-body u-mt-6" data-en="A Giesen W15A, a proper cupping lab, and the first season we could offer farms a forward contract before harvest instead of after.">
            เครื่อง Giesen W15A ห้องแล็บ cupping จริงจัง และเป็นฤดูแรกที่เราเสนอสัญญาล่วงหน้ากับไร่ก่อนเก็บเกี่ยวได้ ไม่ใช่หลังเก็บเกี่ยว
          </p>
        </div>
        <div class="timeline__item" data-reveal>
          <p class="timeline__year">2024</p>
          <h3 class="t-h4 u-mt-6" data-en="Thailand Brewers Cup, second place">Thailand Brewers Cup อันดับสอง</h3>
          <p class="t-body u-mt-6" data-en="Pim competed with the Ban Lao Sip anaerobic lot. We lost to a better cup and learned more from the score sheet than from any win.">
            พิมแข่งด้วยล็อต anaerobic จากบ้านเลาสิบ เราแพ้ให้กับแก้วที่ดีกว่า และได้เรียนรู้จากใบคะแนนมากกว่าชัยชนะครั้งไหน
          </p>
        </div>
        <div class="timeline__item" data-reveal>
          <p class="timeline__year">2026</p>
          <h3 class="t-h4 u-mt-6" data-en="Three sites, eleven farms, 82 seats">สามสาขา สิบเอ็ดไร่ 82 ที่นั่ง</h3>
          <p class="t-body u-mt-6" data-en="Ari, the Ekkamai roastery, and a six-square-metre kiosk on Charoenkrung that outsells both of them before 9am.">
            อารีย์ โรงคั่วเอกมัย และคีออสหกตารางเมตรบนเจริญกรุง ที่ขายได้มากกว่าอีกสองสาขารวมกันก่อนเก้าโมงเช้า
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ AMBIENCE BAND ============ -->
  <section class="band" aria-labelledby="values-band">
    <div class="band__media" data-parallax="0.08">
      <video data-autoplay muted loop playsinline preload="none"
             poster="assets/img/poster-ambience.jpg" aria-hidden="true" tabindex="-1">
        <source src="assets/video/ambience.webm" type="video/webm">
        <source src="assets/video/ambience.mp4" type="video/mp4">
      </video>
    </div>
    <div class="shell stack u-flow-lg" style="align-items:center; text-align:center" data-reveal>
      <p class="eyebrow eyebrow--plain" data-en="03 — What we will not trade">03 — สิ่งที่เราไม่แลก</p>
      <h2 class="t-h1 u-measure-sm u-center-x" id="values-band" data-en="Four rules we have<br>never once broken.">สี่ข้อ<br>ที่เรายังไม่เคยละเมิด</h2>
    </div>
  </section>

  <section class="section" aria-label="ค่านิยมของเรา">
    <div class="shell">
      <div class="grid grid--2" data-reveal-group>
        <div class="tile">
          <span class="tile__index">01</span>
          <h3 class="t-h3" data-en="Price is published">ราคาถูกเปิดเผย</h3>
          <p class="t-body u-mt-6" data-en="Every season we publish what we paid per kilogram of parchment, farm by farm. If a number looks low, we explain it. Transparency that only shows the flattering figures is marketing, not transparency.">
            ทุกฤดูเราเปิดเผยราคาที่จ่ายต่อกิโลกรัมกะลา แยกเป็นไร่ ๆ ถ้ามีตัวเลขไหนดูต่ำ เราอธิบาย ความโปร่งใสที่โชว์แต่เลขสวย ๆ คือการตลาด ไม่ใช่ความโปร่งใส
          </p>
        </div>
        <div class="tile">
          <span class="tile__index">02</span>
          <h3 class="t-h3" data-en="No lot ships tired">ไม่ปล่อยล็อตที่เหนื่อยแล้ว</h3>
          <p class="t-body u-mt-6" data-en="Beans older than 35 days come off the shelf and go to staff, training or the compost. We have written off 1,240 kg this way since 2021, and we will keep doing it.">
            เมล็ดที่เก่ากว่า 35 วันถูกเก็บออกจากชั้น ไปให้พนักงาน ไปใช้อบรม หรือไปลงกองปุ๋ย เราตัดขาดทุนแบบนี้ไปแล้ว 1,240 กิโลกรัมตั้งแต่ปี 2021 และจะทำต่อไป
          </p>
        </div>
        <div class="tile">
          <span class="tile__index">03</span>
          <h3 class="t-h3" data-en="The room stays quiet">ห้องต้องเงียบพอ</h3>
          <p class="t-body u-mt-6" data-en="No music above 68 dB, no screens on the communal table at weekends, no upselling scripts. People come here to think, and we designed for that on purpose.">
            เพลงไม่เกิน 68 เดซิเบล ไม่มีหน้าจอบนโต๊ะยาวในวันหยุด ไม่มีสคริปต์ขายพ่วง คนมาที่นี่เพื่อคิด และเราออกแบบเพื่อสิ่งนั้นอย่างตั้งใจ
          </p>
        </div>
        <div class="tile">
          <span class="tile__index">04</span>
          <h3 class="t-h3" data-en="Remake it, always">ทำใหม่ให้ ทุกครั้ง</h3>
          <p class="t-body u-mt-6" data-en="If a cup is not right — yours or ours — it gets remade with no discussion and no charge. Our baristas do not need permission and never have.">
            ถ้าแก้วไหนไม่ถูกต้อง — ของคุณหรือของเรา — มันจะถูกทำใหม่ ไม่ต้องถกเถียง ไม่คิดเงิน บาริสต้าของเราไม่ต้องขออนุญาต และไม่เคยต้องขอ
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- ============ PEOPLE + PRESS ============ -->
  <section class="section section--elevated" aria-labelledby="team-title">
    <div class="shell">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="04 — The bar team">04 — ทีมบาร์</p>
        <h2 class="t-h1" id="team-title" data-en="Nineteen people, and<br>every one of them can cup.">สิบเก้าคน<br>และทุกคน cup ได้</h2>
        <p class="t-body u-measure" data-en="Every barista at ARÓM completes forty hours of sensory training in their first three months, paid, on the clock. It is the only way a bar team can defend a cup they did not roast.">
          บาริสต้าทุกคนที่ ARÓM ผ่านการอบรม sensory สี่สิบชั่วโมงในสามเดือนแรก จ่ายค่าแรง นับเป็นเวลางาน มันเป็นวิธีเดียวที่ทีมบาร์จะปกป้องแก้วที่ตัวเองไม่ได้คั่วได้
        </p>
      </div>

      <div class="grid grid--3 u-mt-8" data-reveal-group>
        <div class="stat"><span class="stat__value"><span data-count="19">19</span></span><span class="stat__label" data-en="Staff, all full-time">พนักงาน ทุกคนประจำ</span></div>
        <div class="stat"><span class="stat__value"><span data-count="40" data-suffix="h">40h</span></span><span class="stat__label" data-en="Paid sensory training each">อบรม sensory แบบมีค่าจ้าง / คน</span></div>
        <div class="stat"><span class="stat__value"><span data-count="4">4</span></span><span class="stat__label" data-en="Certified Q-Graders on staff">Q-Grader ที่มีใบรับรองในทีม</span></div>
      </div>

      <hr class="rule u-mt-8">
      <div class="grid grid--4 u-mt-8" data-reveal-group>
        <div class="stack"><p class="num">BK MAGAZINE · 2024</p><p class="quote" style="font-size:var(--t-md)" data-en="“The most self-aware coffee bar in Bangkok.”">“คอฟฟี่บาร์ที่รู้ตัวเองดีที่สุดในกรุงเทพฯ”</p></div>
        <div class="stack"><p class="num">TIME OUT · 2025</p><p class="quote" style="font-size:var(--t-md)" data-en="“Worth the trip for the cascara alone.”">“คุ้มค่าการเดินทางแค่เพราะคาสคาร่าแก้วเดียว”</p></div>
        <div class="stack"><p class="num">THE CLOUD · 2025</p><p class="quote" style="font-size:var(--t-md)" data-en="“They publish what they pay. Almost nobody does.”">“พวกเขาเปิดเผยราคาที่จ่าย ซึ่งแทบไม่มีใครทำ”</p></div>
        <div class="stack"><p class="num">SCA THAILAND · 2026</p><p class="quote" style="font-size:var(--t-md)" data-en="“Reference roaster for Thai washed lots.”">“โรงคั่วอ้างอิงสำหรับล็อต washed ของไทย”</p></div>
      </div>
    </div>
  </section>

  <section class="section" aria-labelledby="story-cta">
    <div class="shell">
      <div class="cta" data-reveal>
        <p class="eyebrow eyebrow--plain" data-en="Every Friday, 14:00, free">ทุกวันศุกร์ 14:00 ไม่มีค่าใช้จ่าย</p>
        <h2 class="t-h1 u-mt-6 u-measure-sm u-center-x" id="story-cta" data-en="Come cup with us.<br>Bring your opinions.">มา cup กับเราสิ<br>เอาความเห็นมาด้วย</h2>
        <p class="t-lead u-center-x u-mt-6" style="text-align:center" data-en="Eight bowls, no names on the table, and nobody is allowed to speak until the third slurp. Twelve seats a week, first come first served.">
          แปดถ้วย ไม่มีชื่อบนโต๊ะ และห้ามพูดจนกว่าจะซู้ดครั้งที่สาม สิบสองที่นั่งต่อสัปดาห์ ใครมาก่อนได้ก่อน
        </p>
        <div class="cluster u-mt-8" style="justify-content:center">
          <a class="btn btn--lg" href="reserve.html#cupping" data-en="Book a cupping seat">จองที่นั่ง cupping</a>
          <a class="btn btn--ghost btn--lg" href="journal.html" data-en="Read the journal">อ่านบันทึก</a>
        </div>
      </div>
    </div>
  </section>

</main>
''' + FOOTER
