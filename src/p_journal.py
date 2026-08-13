# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic

LD = '''<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"Blog",
  "name":"ARÓM Journal","url":"https://gubbitkeytoday.github.io/arom-specialty-coffee/journal.html","inLanguage":"th-TH",
  "publisher":{"@type":"Organization","name":"ARÓM Specialty Coffee Roasters"},
  "blogPost":[
    {"@type":"BlogPosting","headline":"หมัก anaerobic 60 ชั่วโมง เปลี่ยนอะไรจริง ๆ","datePublished":"2026-08-12",
     "author":{"@type":"Person","name":"Pim Siriwan"},"url":"https://gubbitkeytoday.github.io/arom-specialty-coffee/journal.html#anaerobic"},
    {"@type":"BlogPosting","headline":"น้ำประปากรุงเทพฯ คือเหตุผลที่ V60 ของคุณจืด","datePublished":"2026-07-28",
     "author":{"@type":"Person","name":"Nattapong Aranyakul"},"url":"https://gubbitkeytoday.github.io/arom-specialty-coffee/journal.html#water"},
    {"@type":"BlogPosting","headline":"ฤดูนี้เราจ่ายเท่าไหร่ — เปิดทั้งหมด","datePublished":"2026-07-04",
     "author":{"@type":"Person","name":"Nattapong Aranyakul"},"url":"https://gubbitkeytoday.github.io/arom-specialty-coffee/journal.html#farmgate"}]}
</script>
<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"หน้าแรก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/"},
 {"@type":"ListItem","position":2,"name":"บันทึก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/journal.html"}]}
</script>'''


def build():
    return head(
        "บันทึก", "Journal",
        "บันทึกจากห้องคั่วของ ARÓM — ผลทดสอบการหมัก anaerobic สูตรน้ำสำหรับกรุงเทพฯ และราคาหน้าไร่ที่เราจ่ายจริงทุกฤดู",
        "Notes from the ARÓM roast room — anaerobic fermentation trials, a Bangkok water recipe, and the farm-gate prices we actually paid.",
        "journal.html", LD, og_img="cupping-table-1920.jpg") + LOADER + nav("journal.html") + '''
<main id="main">

  <section class="pagehead">
    <div class="shell">
      <nav class="pagehead__crumbs" aria-label="เส้นทาง">
        <a href="index.html" data-en="Home">หน้าแรก</a><span aria-hidden="true">/</span><span data-en="Journal">บันทึก</span>
      </nav>
      <h1 class="t-h1" data-en="We write down<br>what did not work, too.">เราจดสิ่งที่<br>ไม่เวิร์กเอาไว้ด้วย</h1>
      <p class="t-lead u-mt-6" data-en="Trials, water recipes, price disclosures and the occasional expensive mistake. No sponsored posts, ever — nobody pays to appear here.">
        การทดลอง สูตรน้ำ การเปิดเผยราคา และความผิดพลาดราคาแพงเป็นครั้งคราว ไม่มีโพสต์ที่ได้รับการสนับสนุน ไม่มีใครจ่ายเงินเพื่อมาอยู่ในหน้านี้
      </p>
    </div>
  </section>

  <!-- ============ FEATURE ============ -->
  <article class="section section--flush-top" id="anaerobic" aria-labelledby="a1-title">
    <div class="shell">
      <div data-reveal>
        ''' + pic("cupping-table", "โต๊ะ cupping ที่ใช้ชิมเปรียบเทียบล็อต anaerobic สี่ถัง",
                  "The cupping table used to compare four anaerobic tanks",
                  ratio="21", sizes="100vw", drift=True, eager=True, priority=True) + '''
      </div>
      <div class="split split--aside u-mt-8">
        <div class="split__sticky stack u-flow-lg" data-reveal>
          <div class="post__meta"><span>12.08.2026</span><span data-en="Process trial">การทดลองกระบวนการ</span></div>
          <p class="t-small" data-en="By Pim Siriwan · 6 min read">โดย พิม ศิริวรรณ · อ่าน 6 นาที</p>
          <div class="cluster">
            <span class="badge badge--signature" data-en="Featured">บทความเด่น</span>
            <span class="badge" data-en="Trial data">ข้อมูลการทดลอง</span>
          </div>
        </div>
        <div class="stack u-flow-lg">
          <h2 class="t-h1" id="a1-title" data-en="What 60 hours of anaerobic fermentation actually changes">หมัก anaerobic 60 ชั่วโมง เปลี่ยนอะไรจริง ๆ</h2>
          <p class="t-lead" data-en="We split one day's cherry harvest from Ban Lao Sip across four sealed tanks — 24, 36, 48 and 60 hours — dried them identically, roasted them to the same development ratio, and cupped them blind with nine people. Here is what the score sheets said, including the part we did not want to publish.">
            เราแบ่งเชอร์รีที่เก็บวันเดียวกันจากบ้านเลาสิบใส่ถังปิดสี่ใบ — 24, 36, 48 และ 60 ชั่วโมง ตากแบบเดียวกัน คั่วให้ได้อัตราส่วนการพัฒนาเท่ากัน แล้วชิมแบบปิดตากันเก้าคน นี่คือสิ่งที่ใบคะแนนบอก รวมถึงส่วนที่เราไม่อยากเผยแพร่
          </p>
          <p class="t-body" data-en="The 24-hour tank was clean and unremarkable — a decent washed-adjacent cup that scored 83.5. At 36 hours the fruit arrived: strawberry, a soft red-wine edge, and the first hint of the spice note the market pays for. 85.25, and the panel agreed unanimously for the only time that morning.">
            ถัง 24 ชั่วโมงสะอาดแต่ไม่มีอะไรน่าจำ — เป็นแก้วคล้าย washed ที่ใช้ได้ ได้ 83.5 คะแนน ที่ 36 ชั่วโมง ผลไม้เริ่มมา สตรอว์เบอร์รี ขอบไวน์แดงบาง ๆ และเค้าลางแรกของโน้ตเครื่องเทศที่ตลาดยอมจ่ายให้ ได้ 85.25 และเป็นครั้งเดียวของเช้านั้นที่แผงเห็นตรงกันทั้งหมด
          </p>
          <p class="t-body" data-en="At 48 hours it got louder and less honest. The fruit turned from strawberry into something closer to jam, the acidity flattened, and two cuppers independently wrote the word “boozy” — which in our vocabulary is not a compliment. 84.0.">
            ที่ 48 ชั่วโมง มันเสียงดังขึ้นและซื่อสัตย์น้อยลง ผลไม้เปลี่ยนจากสตรอว์เบอร์รีไปเป็นอะไรที่ใกล้แยม ความเปรี้ยวแบนลง และมีคนชิมสองคนเขียนคำว่า “boozy” แยกกันเอง ซึ่งในคำศัพท์ของเราไม่ใช่คำชม ได้ 84.0
          </p>
          <p class="t-body" data-en="At 60 hours — the number every Instagram caption promises — the cup lost the farm entirely. You could not tell it came from Chiang Mai. It could have been from anywhere with a sealed tank. 81.75, and one bowl was defective.">
            ที่ 60 ชั่วโมง — ตัวเลขที่ทุกแคปชั่นในอินสตาแกรมสัญญาไว้ — แก้วนั้นสูญเสียไร่ไปทั้งหมด คุณบอกไม่ได้เลยว่ามันมาจากเชียงใหม่ มันมาจากที่ไหนก็ได้ที่มีถังปิดสนิท ได้ 81.75 และมีหนึ่งถ้วยที่มีข้อบกพร่อง
          </p>
          <blockquote class="quote u-mt-8">
            <p data-en="“Longer is not a flavour. It is just longer.”">“นานกว่าไม่ใช่รสชาติ มันแค่นานกว่า”</p>
          </blockquote>
          <p class="t-body u-mt-8" data-en="We bought the 36-hour tank, paid the farm the same premium they were quoted for the 60, and asked them to keep the shorter protocol next season. They agreed, on the condition that we put the numbers in writing. So here they are.">
            เราซื้อถัง 36 ชั่วโมง จ่ายพรีเมียมให้ไร่เท่ากับที่เขาเสนอไว้สำหรับ 60 ชั่วโมง และขอให้ใช้โปรโตคอลที่สั้นกว่าในฤดูหน้า เขาตกลง โดยมีเงื่อนไขว่าเราต้องเขียนตัวเลขออกมาเป็นลายลักษณ์อักษร ก็เลยเป็นตัวเลขชุดนี้
          </p>

          <div class="u-mt-8" style="overflow-x:auto">
            <table>
              <caption class="visually-hidden">ผลคะแนน cupping ตามระยะเวลาหมัก</caption>
              <thead><tr style="border-bottom:1px solid var(--line-strong)">
                <th scope="col" style="text-align:left; padding-block:var(--s-4)"><span class="num" data-en="Tank">ถัง</span></th>
                <th scope="col" style="text-align:left"><span class="num" data-en="Score">คะแนน</span></th>
                <th scope="col" style="text-align:left"><span class="num" data-en="Dominant note">โน้ตเด่น</span></th>
                <th scope="col" style="text-align:left"><span class="num" data-en="Panel agreement">ความเห็นตรงกัน</span></th>
              </tr></thead>
              <tbody>
                <tr><th scope="row" style="text-align:left">24 h</th><td>83.50</td><td class="u-muted" data-en="Clean, almond">สะอาด อัลมอนด์</td><td class="u-muted">7 / 9</td></tr>
                <tr><th scope="row" style="text-align:left">36 h</th><td class="u-accent">85.25</td><td class="u-muted" data-en="Strawberry, red wine">สตรอว์เบอร์รี ไวน์แดง</td><td class="u-muted">9 / 9</td></tr>
                <tr><th scope="row" style="text-align:left">48 h</th><td>84.00</td><td class="u-muted" data-en="Jam, boozy">แยม boozy</td><td class="u-muted">5 / 9</td></tr>
                <tr><th scope="row" style="text-align:left">60 h</th><td>81.75</td><td class="u-muted" data-en="Ferment, origin lost">กลิ่นหมัก ไร่หายไป</td><td class="u-muted">4 / 9</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  </article>

  <hr class="rule">

  <!-- ============ ARTICLE 2 ============ -->
  <article class="section" id="water" aria-labelledby="a2-title">
    <div class="shell split split--aside">
      <div class="split__sticky stack u-flow-lg" data-reveal>
        <div class="post__meta"><span>28.07.2026</span><span data-en="Brewing">การชง</span></div>
        <p class="t-small" data-en="By Nat Aranyakul · 4 min read">โดย ณัฐ อรัญญกุล · อ่าน 4 นาที</p>
        ''' + pic("pourover", "การชง pour over เพื่อทดสอบสูตรน้ำสองสูตร",
                  "A pour over brewed to compare two water recipes",
                  ratio="45", sizes="(max-width: 960px) 100vw, 26vw") + '''
      </div>
      <div class="stack u-flow-lg">
        <h2 class="t-h2" id="a2-title" data-en="Bangkok tap water is the reason your V60 tastes flat">น้ำประปากรุงเทพฯ คือเหตุผลที่ V60 ของคุณจืด</h2>
        <p class="t-lead" data-en="You bought a good grinder, you weighed everything, and the cup still tastes like a rumour of coffee. It is almost never the recipe. It is the alkalinity.">
          คุณซื้อเครื่องบดดี ๆ ชั่งทุกอย่างครบ แต่แก้วยังรสเหมือนข่าวลือเรื่องกาแฟ มันแทบไม่เคยเป็นเพราะสูตร มันเป็นเพราะค่าอัลคาไลน์
        </p>
        <p class="t-body" data-en="Bangkok mains water typically runs 90–130 ppm total alkalinity depending on your district and the season. Alkalinity is a buffer: it neutralises acid. Every bright note you paid a premium for — the bergamot in a Doi Pangkhon washed, the mandarin in a Colombian — is an acid, and your tap is quietly filing it down before it reaches your tongue.">
          น้ำประปากรุงเทพฯ โดยทั่วไปอยู่ที่ 90–130 ppm total alkalinity ขึ้นกับเขตและฤดู อัลคาไลน์คือบัฟเฟอร์ มันทำหน้าที่ทำให้กรดเป็นกลาง ทุกโน้ตสดใสที่คุณจ่ายแพงเพื่อมัน — เบอร์กาม็อทในดอยปางขอน washed ส้มแมนดารินในโคลอมเบีย — คือกรด และน้ำก๊อกของคุณกำลังค่อย ๆ ตะไบมันทิ้งอย่างเงียบ ๆ ก่อนถึงลิ้น
        </p>
        <p class="t-body" data-en="Filter jugs help with chlorine and almost nothing else — most carbon filters barely touch alkalinity. What works is starting from near-zero water and adding back only what you want.">
          เหยือกกรองช่วยเรื่องคลอรีนและแทบไม่ช่วยอย่างอื่น ไส้กรองคาร์บอนส่วนใหญ่แตะอัลคาไลน์ได้น้อยมาก สิ่งที่ได้ผลคือเริ่มจากน้ำที่แทบไม่มีแร่ธาตุ แล้วเติมกลับเฉพาะสิ่งที่ต้องการ
        </p>
        <div class="tile u-mt-8">
          <span class="tile__index" data-en="THE RECIPE">สูตร</span>
          <h3 class="t-h4" data-en="ARÓM slow bar water · 5 litres">น้ำสโลว์บาร์ ARÓM · 5 ลิตร</h3>
          <ul class="stack u-flow-lg u-mt-6" role="list" style="list-style:none">
            <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
              <span data-en="RO or distilled water">น้ำ RO หรือน้ำกลั่น</span><span class="num">5,000 G</span></li>
            <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
              <span data-en="Magnesium sulfate (Epsom)">แมกนีเซียมซัลเฟต (ดีเกลือ)</span><span class="num">0.40 G</span></li>
            <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
              <span data-en="Sodium bicarbonate">โซเดียมไบคาร์บอเนต</span><span class="num">0.20 G</span></li>
            <li class="between" style="border-top:1px solid var(--line); padding-top:var(--s-4)">
              <span data-en="Result">ผลที่ได้</span><span class="num">≈85 PPM TDS · 40 PPM ALK</span></li>
          </ul>
          <p class="t-small u-mt-6" data-en="Shake until fully dissolved, use within 48 hours, and never run this through a boiler that expects treated water.">
            เขย่าจนละลายหมด ใช้ภายใน 48 ชั่วโมง และอย่าใส่น้ำสูตรนี้ในบอยเลอร์ที่ออกแบบมาสำหรับน้ำที่ผ่านการปรับสภาพแล้ว
          </p>
        </div>
        <p class="t-body u-mt-8" data-en="Brew the same coffee, same grind, same recipe, once with tap and once with this. The difference is not subtle and it is not a placebo — it is the acidity you already paid for finally arriving.">
          ชงกาแฟตัวเดิม เบอร์บดเดิม สูตรเดิม ครั้งหนึ่งด้วยน้ำก๊อก ครั้งหนึ่งด้วยสูตรนี้ ความต่างไม่ได้ละเอียดอ่อนและไม่ใช่ยาหลอก — มันคือความเปรี้ยวที่คุณจ่ายเงินไปแล้ว มาถึงในที่สุด
        </p>
      </div>
    </div>
  </article>

  <hr class="rule">

  <!-- ============ ARTICLE 3 ============ -->
  <article class="section" id="farmgate" aria-labelledby="a3-title">
    <div class="shell split split--aside">
      <div class="split__sticky stack u-flow-lg" data-reveal>
        <div class="post__meta"><span>04.07.2026</span><span data-en="Sourcing">การจัดหา</span></div>
        <p class="t-small" data-en="By Nat Aranyakul · 5 min read">โดย ณัฐ อรัญญกุล · อ่าน 5 นาที</p>
        ''' + pic("origin-highlands", "ไร่กาแฟบนที่สูงที่เราขึ้นไปตกลงราคาหน้าไร่",
                  "The highland farm where farm-gate prices are agreed",
                  ratio="43", sizes="(max-width: 960px) 100vw, 26vw") + '''
      </div>
      <div class="stack u-flow-lg">
        <h2 class="t-h2" id="a3-title" data-en="What we paid this season, published in full">ฤดูนี้เราจ่ายเท่าไหร่ — เปิดทั้งหมด</h2>
        <p class="t-lead" data-en="Eleven farms, eight lots, price per kilogram of parchment agreed at the farm gate. One number went down this year and we owe you the explanation.">
          สิบเอ็ดไร่ แปดล็อต ราคาต่อกิโลกรัมกะลาที่ตกลงกันหน้าไร่ ปีนี้มีตัวเลขหนึ่งลดลง และเราติดค้างคำอธิบายกับคุณ
        </p>
        <div style="overflow-x:auto">
          <table>
            <caption class="visually-hidden">ราคาหน้าไร่ที่ ARÓM จ่ายในฤดู 2026</caption>
            <thead><tr style="border-bottom:1px solid var(--line-strong)">
              <th scope="col" style="text-align:left; padding-block:var(--s-4)"><span class="num" data-en="Lot">ล็อต</span></th>
              <th scope="col" style="text-align:left"><span class="num" data-en="Parchment ฿/kg">กะลา ฿/กก.</span></th>
              <th scope="col" style="text-align:left"><span class="num" data-en="vs 2025">เทียบ 2025</span></th>
              <th scope="col" style="text-align:left"><span class="num" data-en="Volume">ปริมาณ</span></th>
            </tr></thead>
            <tbody>
              <tr><th scope="row" style="text-align:left">ดอยปางขอน · Washed</th><td>195</td><td class="u-accent">+8%</td><td class="u-muted">420 kg</td></tr>
              <tr><th scope="row" style="text-align:left">แม่จันใต้ · Honey</th><td>230</td><td class="u-accent">+12%</td><td class="u-muted">610 kg</td></tr>
              <tr><th scope="row" style="text-align:left">ดอยสะโง๊ะ · Washed</th><td>182</td><td class="u-accent">+5%</td><td class="u-muted">300 kg</td></tr>
              <tr><th scope="row" style="text-align:left">ห้วยห้อม · Natural</th><td>245</td><td class="u-accent">+15%</td><td class="u-muted">380 kg</td></tr>
              <tr><th scope="row" style="text-align:left">บ้านเลาสิบ · Anaerobic</th><td>310</td><td style="color:#E38A72">−6%</td><td class="u-muted">140 kg</td></tr>
              <tr><th scope="row" style="text-align:left">ขุนช่างเคี่ยน · Washed</th><td>205</td><td class="u-accent">+9%</td><td class="u-muted">260 kg</td></tr>
            </tbody>
          </table>
        </div>
        <p class="t-body u-mt-8" data-en="The Ban Lao Sip anaerobic lot fell 6% because we switched from the 60-hour protocol to the 36-hour one after the trial in this journal. Shorter fermentation costs the farm less tank time and less risk, and we passed the saving on rather than pocket it — but we also guaranteed the same total contract value by buying 40 kg more. The family ends the season ahead, not behind.">
          ล็อต anaerobic บ้านเลาสิบลดลง 6% เพราะเราเปลี่ยนจากโปรโตคอล 60 ชั่วโมงมาเป็น 36 ชั่วโมงหลังการทดลองในบันทึกฉบับนี้ การหมักที่สั้นลงทำให้ไร่ใช้เวลาในถังน้อยลงและความเสี่ยงต่ำลง เราส่งส่วนต่างนั้นคืนแทนที่จะเก็บไว้ — แต่เรารับประกันมูลค่าสัญญารวมเท่าเดิมด้วยการซื้อเพิ่มอีก 40 กิโลกรัม ครอบครัวนั้นจบฤดูด้วยตัวเลขที่ดีขึ้น ไม่ใช่แย่ลง
        </p>
        <p class="t-body" data-en="For reference: the Fair Trade minimum converts to roughly ฿118/kg parchment at this season's rate, and the local commodity buyer in Chiang Rai was offering ฿105–140 in February. We are not publishing this to look generous. We are publishing it so that the next roaster who buys from these farms has to explain their own number.">
          เพื่ออ้างอิง: ราคาขั้นต่ำของ Fair Trade แปลงมาได้ราว ฿118/กก. กะลาที่อัตราของฤดูนี้ และพ่อค้ารับซื้อทั่วไปในเชียงรายเสนอ ฿105–140 ในเดือนกุมภาพันธ์ เราไม่เผยแพร่สิ่งนี้เพื่อให้ดูใจกว้าง เราเผยแพร่เพื่อให้โรงคั่วรายต่อไปที่ซื้อจากไร่เหล่านี้ ต้องอธิบายตัวเลขของตัวเองเหมือนกัน
        </p>
      </div>
    </div>
  </article>

  <hr class="rule">

  <!-- ============ MORE ============ -->
  <section class="section" aria-labelledby="more-title">
    <div class="shell">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="Also in the journal">ในบันทึกฉบับอื่น</p>
        <h2 class="t-h2" id="more-title" data-en="Older entries">บทความก่อนหน้า</h2>
      </div>
      <div class="grid grid--3 u-mt-8" data-reveal-group>
        <article class="post">
          ''' + pic("espresso-macro", "เอสเพรสโซกำลังไหลลงแก้ว ใช้ประกอบบทความเรื่องการดึงช็อต",
                    "Espresso extracting, illustrating an article on shot dialling",
                    ratio="43", sizes="(max-width: 640px) 100vw, 30vw", cls="frame--zoom") + '''
          <div class="post__meta"><span>16.06.2026</span><span data-en="Bar craft">งานบาร์</span></div>
          <h3 class="post__title" data-en="Stop chasing 1:2. Chase the same cup twice.">เลิกวิ่งตาม 1:2 แล้วไปวิ่งตามแก้วที่เหมือนเดิมสองครั้ง</h3>
          <p class="t-body" data-en="Why our bar dials by taste and TDS rather than by ratio, and the two-shot routine we run at every shift change.">ทำไมบาร์ของเราปรับด้วยรสและค่า TDS ไม่ใช่ด้วยอัตราส่วน และรูทีนสองช็อตที่เราทำทุกครั้งที่เปลี่ยนกะ</p>
        </article>
        <article class="post">
          ''' + pic("packaging", "ถุงกาแฟบนแท่นหิน ใช้ประกอบบทความเรื่องบรรจุภัณฑ์",
                    "Coffee bags on stone, illustrating an article on packaging",
                    ratio="43", sizes="(max-width: 640px) 100vw, 30vw", cls="frame--zoom") + '''
          <div class="post__meta"><span>02.05.2026</span><span data-en="Sustainability">ความยั่งยืน</span></div>
          <h3 class="post__title" data-en="We tested four “compostable” bags. Three failed.">เราทดสอบถุง “ย่อยสลายได้” สี่แบบ สามแบบไม่ผ่าน</h3>
          <p class="t-body" data-en="Industrial composting is not the same as your garden, and one supplier's certificate did not survive a phone call.">การหมักย่อยระดับอุตสาหกรรมไม่เหมือนกองปุ๋ยหลังบ้านคุณ และใบรับรองของซัพพลายเออร์รายหนึ่งไม่ผ่านการโทรถามแค่สายเดียว</p>
        </article>
        <article class="post">
          ''' + pic("bakery-flatlay", "ขนมอบจัดวางมุมสูง ใช้ประกอบบทความเรื่องเบเกอรี่",
                    "Overhead pastries, illustrating an article on the bakery",
                    ratio="43", sizes="(max-width: 640px) 100vw, 30vw", cls="frame--zoom") + '''
          <div class="post__meta"><span>18.03.2026</span><span data-en="Kitchen">ครัว</span></div>
          <h3 class="post__title" data-en="Laminating butter dough in 34°C humidity">รีดแป้งเนยในความชื้นที่ 34 องศา</h3>
          <p class="t-body" data-en="Every French technique book assumes a European kitchen. Here is what we changed to make it work in Bangkok.">ตำราเทคนิคฝรั่งเศสทุกเล่มสมมติว่าคุณอยู่ในครัวยุโรป นี่คือสิ่งที่เราเปลี่ยนเพื่อให้มันใช้ได้ในกรุงเทพฯ</p>
        </article>
      </div>
    </div>
  </section>

  <section class="section section--flush-top">
    <div class="shell">
      <div class="cta" data-reveal>
        <h2 class="t-h2 u-measure-sm u-center-x" data-en="One entry a month, straight to your inbox.">เดือนละหนึ่งฉบับ ส่งตรงถึงอินบ็อกซ์</h2>
        <p class="t-lead u-center-x u-mt-6" style="text-align:center" data-en="Trial data, price disclosures and origin drops. Unsubscribe in one click and we will not chase you.">
          ข้อมูลการทดลอง การเปิดเผยราคา และข่าวเมล็ดใหม่ ยกเลิกได้ในคลิกเดียว และเราไม่ตามตื้อ
        </p>
        <form class="u-mt-8 u-center-x" style="max-width:26rem" data-newsletter novalidate>
          <label class="visually-hidden" for="j-email" data-en="Email address">อีเมล</label>
          <div class="search">
            <input id="j-email" type="email" required placeholder="อีเมลของคุณ" data-en-placeholder="Your email address" autocomplete="email">
            <button class="link" type="submit"><span data-en="Join">สมัคร</span>
              <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
            </button>
          </div>
        </form>
      </div>
    </div>
  </section>

</main>
''' + FOOTER
