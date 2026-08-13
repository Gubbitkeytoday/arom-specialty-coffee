# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic

LD = '''<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"หน้าแรก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/"},
 {"@type":"ListItem","position":2,"name":"จองโต๊ะ","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/reserve.html"}]}
</script>
<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":"ARÓM รับจองโต๊ะล่วงหน้ากี่วัน","acceptedAnswer":{"@type":"Answer","text":"รับจองล่วงหน้าได้ถึง 30 วัน ที่สาขาอารีย์เท่านั้น ครึ่งห้องเก็บไว้ให้ walk-in เสมอ"}},
 {"@type":"Question","name":"cupping สาธารณะมีค่าใช้จ่ายไหม","acceptedAnswer":{"@type":"Answer","text":"ไม่มีค่าใช้จ่าย จัดทุกวันศุกร์ 14:00 ที่โรงคั่วเอกมัย รับ 12 ที่นั่งต่อสัปดาห์"}},
 {"@type":"Question","name":"สั่งเมล็ดล่วงหน้าต้องแจ้งก่อนกี่ชั่วโมง","acceptedAnswer":{"@type":"Answer","text":"แจ้งก่อน 24 ชั่วโมงสำหรับเมล็ด และ 48 ชั่วโมงสำหรับชุดสำหรับออฟฟิศหรือของขวัญจำนวนมาก"}}]}
</script>'''

TIMES = ["07:30", "08:30", "09:30", "10:30", "11:30", "12:30", "13:30",
         "14:30", "15:30", "16:30", "17:30", "18:30"]


def build():
    time_opts = "".join('<option value="%s">%s</option>' % (t, t) for t in TIMES)
    return head(
        "จองโต๊ะ · cupping · สั่งล่วงหน้า", "Reserve, Cupping &amp; Pre-order",
        "จองโต๊ะที่ ARÓM อารีย์ ลงชื่อร่วม cupping สาธารณะทุกศุกร์ สั่งเมล็ดล่วงหน้า หรือคุยเรื่องขายส่งและอบรมบาริสต้า",
        "Reserve a table at ARÓM Ari, join the free Friday cupping, pre-order beans, or talk to us about wholesale and barista training.",
        "reserve.html", LD, og_img="latte-art-1280.jpg") + LOADER + nav("reserve.html") + '''
<main id="main">

  <section class="pagehead">
    <div class="shell">
      <nav class="pagehead__crumbs" aria-label="เส้นทาง">
        <a href="index.html" data-en="Home">หน้าแรก</a><span aria-hidden="true">/</span><span data-en="Reserve">จองโต๊ะ</span>
      </nav>
      <h1 class="t-h1" data-en="Tell us when,<br>we will keep the window.">บอกเวลามา<br>เราเก็บที่ริมหน้าต่างไว้</h1>
      <p class="t-lead u-mt-6" data-en="Half of the Ari room is bookable up to 30 days ahead; the other half stays free for walk-ins, always. Cuppings, roastery tours and pre-orders use the same form — pick what you need below.">
        ครึ่งห้องที่อารีย์จองล่วงหน้าได้ถึง 30 วัน อีกครึ่งเก็บไว้ให้ walk-in เสมอ cupping ทัวร์โรงคั่ว และการสั่งล่วงหน้า ใช้ฟอร์มเดียวกัน เลือกสิ่งที่ต้องการด้านล่างได้เลย
      </p>
    </div>
  </section>

  <section class="section section--flush-top">
    <div class="shell split split--form">

      <!-- ============ FORM ============ -->
      <div>
        <div class="alert alert--ok u-mt-6" data-form-success hidden>
          <span aria-hidden="true">✓</span>
          <div>
            <p style="font-weight:550" data-en="Request received.">ได้รับคำขอแล้ว</p>
            <p class="t-small u-mt-6" data-en="We confirm every booking by email within two hours during opening times. Nothing is final until you have that email — if it does not arrive, call the flagship.">
              เรายืนยันทุกการจองทางอีเมลภายในสองชั่วโมงในเวลาทำการ การจองยังไม่สมบูรณ์จนกว่าคุณจะได้อีเมลนั้น ถ้าไม่ได้รับ กรุณาโทรมาที่สาขาหลัก
            </p>
          </div>
        </div>

        <form class="stack u-flow-lg u-mt-6" data-validate novalidate aria-labelledby="form-title">
          <h2 class="t-h3" id="form-title" data-en="Booking details">รายละเอียดการจอง</h2>

          <fieldset style="border:0; padding:0; margin:0">
            <legend class="footer__title" style="margin-bottom:var(--s-4)" data-en="What is this for?">ต้องการเรื่องอะไร</legend>
            <div class="radio-row">
              <input type="radio" id="p-table" name="purpose" value="table" checked>
              <label for="p-table" data-en="A table">จองโต๊ะ</label>
              <input type="radio" id="p-cupping" name="purpose" value="cupping">
              <label for="p-cupping" data-en="Friday cupping">cupping วันศุกร์</label>
              <input type="radio" id="p-tour" name="purpose" value="tour">
              <label for="p-tour" data-en="Roastery tour">ทัวร์โรงคั่ว</label>
              <input type="radio" id="p-preorder" name="purpose" value="preorder">
              <label for="p-preorder" data-en="Bean pre-order">สั่งเมล็ดล่วงหน้า</label>
              <input type="radio" id="p-wholesale" name="purpose" value="wholesale">
              <label for="p-wholesale" data-en="Wholesale / training">ขายส่ง / อบรม</label>
            </div>
          </fieldset>

          <div class="grid grid--2">
            <div class="field">
              <label for="f-name" data-en="Full name">ชื่อ-นามสกุล <span class="req">*</span></label>
              <input class="input" id="f-name" name="name" type="text" autocomplete="name"
                     data-rule="required|min:2" placeholder="เช่น สมชาย ใจดี" data-en-placeholder="e.g. Somchai Jaidee">
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-email" data-en="Email">อีเมล <span class="req">*</span></label>
              <input class="input" id="f-email" name="email" type="email" autocomplete="email"
                     data-rule="required|email" placeholder="you@example.com" data-en-placeholder="you@example.com">
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-phone" data-en="Phone">เบอร์โทร <span class="req">*</span></label>
              <input class="input" id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"
                     data-rule="required|tel" placeholder="08X-XXX-XXXX" data-en-placeholder="08X-XXX-XXXX">
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-branch" data-en="Branch">สาขา <span class="req">*</span></label>
              <select class="select" id="f-branch" name="branch" data-rule="required">
                <option value="ari" data-en="Ari flagship — full bar &amp; bakery">อารีย์ (สาขาหลัก) — บาร์เต็มรูปแบบ</option>
                <option value="ekkamai" data-en="Ekkamai roastery — cupping &amp; tours">เอกมัย (โรงคั่ว) — cupping &amp; ทัวร์</option>
                <option value="charoenkrung" data-en="Charoenkrung kiosk — takeaway only">เจริญกรุง (คีออส) — ซื้อกลับเท่านั้น</option>
              </select>
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-date" data-en="Date">วันที่ <span class="req">*</span></label>
              <input class="input" id="f-date" name="date" type="date" data-rule="required|future">
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-time" data-en="Time">เวลา <span class="req">*</span></label>
              <select class="select" id="f-time" name="time" data-rule="required">
                <option value="" data-en="Choose a time">เลือกเวลา</option>
                ''' + time_opts + '''
              </select>
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-guests" data-en="Guests">จำนวนคน <span class="req">*</span></label>
              <select class="select" id="f-guests" name="guests" data-rule="required">
                <option value="1">1</option><option value="2" selected>2</option>
                <option value="3">3</option><option value="4">4</option>
                <option value="5">5</option><option value="6">6</option>
                <option value="7">7</option><option value="8">8</option>
                <option value="9+" data-en="9 or more — we will call you">9 คนขึ้นไป — เราจะโทรกลับ</option>
              </select>
              <p class="field__error" aria-live="polite"></p>
            </div>
            <div class="field">
              <label for="f-seat" data-en="Seating preference">ที่นั่งที่ชอบ</label>
              <select class="select" id="f-seat" name="seat">
                <option value="any" data-en="No preference">ไม่ระบุ</option>
                <option value="window" data-en="By the window">ริมหน้าต่าง</option>
                <option value="bar" data-en="At the bar, watching">ที่บาร์ ดูเขาชง</option>
                <option value="communal" data-en="Long communal table">โต๊ะยาวกลางร้าน</option>
                <option value="terrace" data-en="Terrace (pet friendly)">เทอเรซ (พาสัตว์เลี้ยงได้)</option>
                <option value="quiet" data-en="Quietest corner you have">มุมที่เงียบที่สุดที่มี</option>
              </select>
            </div>
          </div>

          <div class="field">
            <label for="f-notes" data-en="Anything we should know?">มีอะไรที่เราควรรู้ไหม</label>
            <textarea class="textarea" id="f-notes" name="notes"
              placeholder="แพ้อาหาร โอกาสพิเศษ ต้องการรถเข็นเข้าถึง หรือจะสั่งเมล็ดล่วงหน้ากี่ถุง"
              data-en-placeholder="Allergies, a special occasion, wheelchair access, or how many bags to set aside"></textarea>
            <p class="form-note" data-en="Allergen sheet available at the bar. Wheelchair-accessible tables exist at Ari and Ekkamai.">ขอ allergen sheet ได้ที่บาร์ · โต๊ะสำหรับรถเข็นมีที่อารีย์และเอกมัย</p>
          </div>

          <div class="cluster" style="justify-content:space-between">
            <p class="form-note" style="max-width:34ch" data-en="By submitting you agree we may contact you about this booking only. We never sell data.">
              การส่งฟอร์มหมายถึงคุณยินยอมให้เราติดต่อเรื่องการจองนี้เท่านั้น เราไม่ขายข้อมูลของคุณ
            </p>
            <button class="btn btn--lg" type="submit" data-en="Send request">ส่งคำขอจอง</button>
          </div>
        </form>
      </div>

      <!-- ============ ASIDE ============ -->
      <aside class="stack u-flow-xl">
        <div data-reveal>
          ''' + pic("latte-art", "บาริสต้ากำลังเทลาเต้อาร์ตลายทิวลิปลงในแก้วเซรามิก",
                    "A barista pouring tulip latte art into a ceramic cup",
                    ratio="45", sizes="(max-width: 960px) 100vw, 34vw", drift=True) + '''
        </div>

        <div class="tile" id="cupping">
          <span class="tile__index" data-en="FREE · FRIDAYS 14:00">ฟรี · ศุกร์ 14:00</span>
          <h2 class="t-h4" data-en="Public cupping">Cupping สาธารณะ</h2>
          <p class="t-body u-mt-6" data-en="Eight bowls, no labels, twelve seats. Nobody speaks until the third slurp — including us. Beginners are genuinely welcome; the point is calibration, not showing off.">
            แปดถ้วย ไม่มีป้ายชื่อ สิบสองที่นั่ง ห้ามพูดจนถึงการซู้ดครั้งที่สาม — รวมถึงพวกเราเอง มือใหม่ยินดีต้อนรับจริง ๆ เพราะจุดประสงค์คือการเทียบมาตรฐาน ไม่ใช่การอวด
          </p>
          <p class="t-small u-mt-6" data-en="Ekkamai roastery · 90 minutes · book above">โรงคั่วเอกมัย · 90 นาที · จองด้านบน</p>
        </div>

        <div class="tile" id="preorder">
          <span class="tile__index" data-en="24H NOTICE">แจ้งก่อน 24 ชม.</span>
          <h2 class="t-h4" data-en="Bean pre-order">สั่งเมล็ดล่วงหน้า</h2>
          <p class="t-body u-mt-6" data-en="Tell us the lot, the grind and your brewer, and we will bag it fresh with the roast date stamped for the hour you arrive. Office trays and gift sets need 48 hours.">
            บอกล็อต เบอร์บด และอุปกรณ์ที่ใช้ เราจะบรรจุสด ปั๊มวันคั่ว ให้ตรงกับชั่วโมงที่คุณมาถึง ชุดสำหรับออฟฟิศและชุดของขวัญต้องแจ้งก่อน 48 ชั่วโมง
          </p>
          <a class="link u-mt-6" href="menu.html#retail">
            <span data-en="See the lots and prices">ดูล็อตและราคา</span>
            <svg width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M1 5h11M8.5 1.5L12 5l-3.5 3.5" stroke="currentColor" stroke-width="1.3"/></svg>
          </a>
        </div>

        <div class="tile" id="wholesale">
          <span class="tile__index" data-en="B2B">B2B</span>
          <h2 class="t-h4" data-en="Wholesale &amp; training">ขายส่ง &amp; อบรม</h2>
          <p class="t-body u-mt-6" data-en="MOQ 5 kg a month, calibration on install, quarterly re-dial, and a barista who answers the phone mid-service. Courses run at the roastery on Mondays.">
            ขั้นต่ำ 5 กิโลกรัมต่อเดือน คาลิเบรตเครื่องตอนติดตั้ง ปรับซ้ำทุกไตรมาส และบาริสต้าที่รับสายตอนคุณกำลังเปิดร้าน คอร์สจัดที่โรงคั่วทุกวันจันทร์
          </p>
          <p class="t-small u-mt-6">b2b@aromcoffee.co.th</p>
        </div>

        <div class="tile">
          <span class="tile__index" data-en="POLICY">นโยบาย</span>
          <h2 class="t-h4" data-en="The fine print, honestly">ตัวหนังสือเล็ก ๆ ตามจริง</h2>
          <ul class="stack u-flow-lg u-mt-6 t-small" role="list" style="list-style:none">
            <li data-en="Tables are held 15 minutes past your slot, then released.">เราถือโต๊ะไว้ 15 นาทีหลังเวลาที่จอง แล้วจึงปล่อย</li>
            <li data-en="No deposit and no cancellation fee — just tell us if plans change.">ไม่มีมัดจำและไม่มีค่ายกเลิก แค่บอกเราถ้าแผนเปลี่ยน</li>
            <li data-en="Groups of nine or more: we will call to plan the room.">กลุ่มตั้งแต่เก้าคน เราจะโทรไปคุยเรื่องการจัดที่นั่ง</li>
            <li data-en="Two-hour table limit on weekends, 11:00–15:00 only.">จำกัดโต๊ะ 2 ชั่วโมง เฉพาะวันหยุด ช่วง 11:00–15:00</li>
            <li data-en="Prices include VAT. No service charge, ever.">ราคารวม VAT ไม่มี service charge ไม่ว่ากรณีใด</li>
          </ul>
        </div>

        <div class="tile">
          <span class="tile__index" data-en="OR JUST CALL">หรือโทรมาเลย</span>
          <h2 class="t-h4"><a href="tel:+6621154488">+66 2 115 4488</a></h2>
          <p class="t-body u-mt-6" data-en="A person answers, usually whoever is on bar. LINE @aromcoffee works too, and is faster during the 8am rush.">
            มีคนรับสายจริง มักเป็นคนที่ยืนอยู่หน้าบาร์ LINE @aromcoffee ก็ได้ และเร็วกว่าในช่วงเร่งแปดโมงเช้า
          </p>
        </div>
      </aside>
    </div>
  </section>

</main>
''' + FOOTER
