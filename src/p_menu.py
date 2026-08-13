# -*- coding: utf-8 -*-
from chrome import head, nav, LOADER, FOOTER, pic

# (name_th, name_en, desc_th, desc_en, price, badges, tags)
GROUPS = [
    ("espresso", "เอสเพรสโซ บาร์", "Espresso Bar",
     "เบลนด์บ้าน “อารีย์ ไฟว์” — แม่จันใต้ 60% ห้วยห้อม 25% Guji 15% ดึงที่ 1:2.1 ใน 28 วินาที",
     "House blend “Ari Five” — 60% Mae Chan Tai, 25% Huai Hom, 15% Guji. Pulled 1:2.1 in 28 seconds.",
     [
         ("เอสเพรสโซ", "Espresso", "ดับเบิลช็อต 18 กรัมเข้า 38 กรัมออก เสิร์ฟพร้อมโซดามะนาวหนึ่งช็อต",
          "Double, 18 g in / 38 g out, served with a lime soda chaser.", 95, ["signature"], "espresso hot"),
         ("อเมริกาโน่", "Americano", "ร้อนหรือเย็น เติมน้ำกรอง 120 มล. รักษาเครมาไว้ด้านบน",
          "Hot or iced, lengthened with 120 ml filtered water, crema kept intact.", 105, [], "espresso hot iced vegan"),
         ("คอร์ตาโด", "Cortado", "ช็อตคู่กับนมสตีม 60 มล. อัตราส่วนที่ทำให้ความหวานของเมล็ดเด่นที่สุด",
          "Double shot with 60 ml textured milk — the ratio that shows the bean's own sweetness.", 125, [], "espresso hot"),
         ("แฟลตไวท์", "Flat White", "เนื้อนมบางเป็นกำมะหยี่ที่ 58°C ไม่มีฟองหนา",
          "Velvet-thin microfoam at 58°C, no dry foam.", 135, [], "espresso hot"),
         ("ลาเต้", "Latte", "นมโคสดจากฟาร์มราชบุรี หรือเปลี่ยนเป็นนมโอ๊ต/อัลมอนด์ +15",
          "Fresh Ratchaburi dairy, or swap to oat / almond +฿15.", 135, [], "espresso hot iced"),
         ("คาปูชิโน่", "Cappuccino", "สัดส่วนอิตาเลียนแท้ 1:1:1 โรยผงโกโก้ 70% เฉพาะเมื่อขอ",
          "True Italian 1:1:1, dusted with 70% cocoa only if you ask.", 135, [], "espresso hot"),
         ("ลาเต้น้ำตาลมะพร้าว", "Palm Sugar Latte", "น้ำตาลมะพร้าวออร์แกนิกจากอัมพวา เคี่ยวเองเป็นน้ำเชื่อมบาง ไม่มีไซรัปสำเร็จ",
          "Organic Amphawa palm sugar, reduced in-house to a thin syrup. Never bottled syrup.", 145, ["signature"], "espresso hot iced"),
         ("มอคค่าถ่านไม้", "Charcoal Honey Mocha", "ช็อกโกแลตไทย 65% จากจันทบุรี ผงถ่านไผ่ และน้ำผึ้งดอกลำไย",
          "65% Chanthaburi chocolate, bamboo charcoal, longan-blossom honey.", 165, ["new"], "espresso hot iced"),
     ]),
    ("filter", "สโลว์บาร์ · ฟิลเตอร์", "Slow Bar · Filter",
     "ชงสดต่อแก้ว น้ำปรับสูตรเอง 85 ppm ทุกแก้วมาพร้อม lot sheet บอกความสูงและวันคั่ว",
     "Brewed to order on our own 85 ppm water recipe. Every cup arrives with a lot sheet.",
     [
         ("V60 ซิงเกิลออริจิน", "V60 Single Origin", "1:16 สี่รอบเทใน 2:45 เลือกล็อตได้จากกระดานหน้าบาร์",
          "1:16, four pours in 2:45. Choose your lot from the board.", 160, ["signature"], "filter hot vegan"),
         ("แอโรเพรส", "AeroPress", "สูตรกลับหัว แช่ 1:30 กดช้า 30 วินาที เนื้อแน่นกว่า V60",
          "Inverted, 1:30 steep, 30-second slow press. Heavier body than V60.", 160, [], "filter hot vegan"),
         ("ไซฟ่อน", "Siphon", "เสิร์ฟบนโต๊ะ ใช้เวลา 8 นาที เหมาะกับล็อตคั่วอ่อนที่หอมดอกไม้",
          "Table-side theatre, 8 minutes, best on our floral light-roast lots.", 220, [], "filter hot vegan"),
         ("โคลด์บรูว์", "Cold Brew", "แช่เย็น 18 ชั่วโมง กรองสองชั้น เสิร์ฟบนน้ำแข็งก้อนใหญ่หนึ่งก้อน",
          "18-hour steep, double-filtered, served over one large clear cube.", 145, [], "filter iced vegan"),
         ("ไนโตรโคลด์บรูว์", "Nitro Cold Brew", "อัดไนโตรเจน เนื้อเนียนคล้ายสเตาต์ ไม่ใส่นมก็หวานเอง",
          "Nitrogen-charged, stout-soft, sweet without a drop of milk.", 175, ["new"], "filter iced vegan"),
         ("ฟลายท์ชิม 3 แก้ว", "Tasting Flight of Three", "สามล็อตเดียวกันสามกระบวนการ 90 มล. ต่อแก้ว พร้อมใบให้คะแนน",
          "One origin, three processes, 90 ml each, with a scoring sheet.", 320, ["signature"], "filter hot vegan"),
     ]),
    ("signature", "ซิกเนเจอร์ ซีรีส์", "Signature Series",
     "คิดที่โต๊ะ cupping ไม่ใช่ที่โต๊ะการตลาด ทุกแก้วต้องผ่านการชิมแบบปิดตาจากทีมบาร์ทั้งทีม",
     "Developed at the cupping table, not the marketing table. Every drink survives a blind team tasting.",
     [
         ("โคลด์บรูว์ใบเตยมะพร้าว", "Pandan Coconut Cold Brew", "ดอยปางขอน washed เทลงบนกะทิหอมใบเตย หวานโดยไม่ใส่น้ำตาล",
          "Doi Pangkhon washed over pandan-infused coconut milk. Sweet with zero added sugar.", 165, ["signature", "vegan"], "signature iced vegan"),
         ("คาสคาร่า โทนิค", "Cascara Tonic", "เปลือกเชอร์รีตากแห้ง ชงเป็นชา ยืดด้วยโทนิคและใบมะกรูด คาเฟอีนต่ำ",
          "Dried cherry skin brewed like tea, lengthened with tonic and kaffir lime. Caffeine-light.", 135, ["vegan"], "signature iced vegan"),
         ("เอสเพรสโซ ชาไทย", "Thai Tea Espresso", "ชาไทยไม่ใส่สี ตีเป็นโฟม วางบนช็อตเข้ม ราดนมข้นเล็กน้อย",
          "Uncoloured Thai tea whipped to a foam over a dark shot, a thread of condensed milk.", 155, [], "signature iced"),
         ("ลาเต้ดอกอัญชัน", "Butterfly Pea Latte", "ไม่มีกาแฟ ดอกอัญชันกับนมและน้ำผึ้ง เปลี่ยนสีเมื่อบีบมะนาว",
          "Caffeine-free. Butterfly pea, milk and honey — it changes colour when you squeeze the lime.", 135, [], "signature nocoffee iced"),
         ("เอสเพรสโซ มะกรูดโทนิค", "Kaffir Espresso Tonic", "ช็อตเดี่ยวบนโทนิคเย็นจัด ใบมะกรูดฉีก เปรี้ยวสดจบสะอาด",
          "Single shot over ice-cold tonic with torn kaffir leaf. Sharp, clean finish.", 155, ["vegan"], "signature iced vegan"),
         ("อัฟโฟกาโต้มะพร้าวเผา", "Burnt Coconut Affogato", "ไอศกรีมมะพร้าวเผาโฮมเมด ราดด้วยช็อตร้อนตรงหน้าคุณ",
          "House burnt-coconut gelato, drowned in a hot shot at your table.", 185, ["seasonal"], "signature iced"),
     ]),
    ("nocoffee", "ไม่ใช่กาแฟ", "Not Coffee",
     "สำหรับคนที่มากับเพื่อนที่ดื่มกาแฟ — เราไม่คิดว่าคุณควรได้เมนูที่แย่กว่า",
     "For whoever came with the coffee drinker. We do not think you deserve the worse menu.",
     [
         ("มัทฉะอุจิ", "Uji Matcha", "เกรดพิธีชงจากอุจิ ตีด้วยน้ำ 78°C เสิร์ฟร้อนหรือเย็น",
          "Ceremonial-grade Uji, whisked at 78°C, hot or iced.", 155, [], "nocoffee hot iced vegan"),
         ("ช็อกโกแลตร้อน 65%", "65% Hot Chocolate", "ช็อกโกแลตไทยจันทบุรี ละลายในนมร้อน ไม่ใช่ผงสำเร็จ",
          "Chanthaburi Thai chocolate melted into hot milk. Not a powder.", 145, [], "nocoffee hot"),
         ("โซดามะยงชิด", "Marian Plum Soda", "ตามฤดู เชื่อมเอง เปรี้ยวหวานสดชื่น",
          "Seasonal, house-poached, bracing and bright.", 125, ["seasonal", "vegan"], "nocoffee iced vegan"),
         ("ชาอู่หลงดอยแม่สลอง", "Doi Mae Salong Oolong", "ชาอู่หลงเบอร์ 12 ชงในกาแก้ว เติมน้ำได้สองรอบ",
          "No. 12 oolong in a glass pot. Two refills included.", 135, ["vegan"], "nocoffee hot vegan"),
     ]),
    ("bakery", "เบเกอรี่", "Bakery",
     "รีดแป้งตอนสี่โมงเช้าที่ชั้นบน อบเป็นรอบตลอดวัน ปกติหมดบ่ายสาม",
     "Laminated upstairs at 4am, baked in rolling batches, usually gone by 3pm.",
     [
         ("ครัวซองต์เนยฝรั่งเศส", "Butter Croissant", "แป้ง 72 ชั้น เนย Isigny หมัก 18 ชั่วโมง",
          "72 layers, Isigny butter, 18-hour ferment.", 95, [], "bakery"),
         ("ครัวซองต์สังขยาใบเตย", "Pandan Kaya Croissant", "สังขยาใบเตยกวนเอง ไม่ใส่สี โรยมะพร้าวคั่ว",
          "House pandan kaya, no colouring, toasted coconut.", 125, ["signature"], "bakery"),
         ("ครัฟฟินพิสตาชิโอ", "Pistachio Cruffin", "ไส้พิสตาชิโอซิซิลี บดเองสัปดาห์ละครั้ง",
          "Sicilian pistachio paste, ground in-house weekly.", 145, [], "bakery"),
         ("บาสก์ชีสเค้กเผา", "Burnt Basque Cheesecake", "ผิวไหม้เข้ม เนื้อกลางยังไหล เสิร์ฟที่อุณหภูมิห้อง",
          "Deep-burnt top, molten centre, served at room temperature.", 165, [], "bakery"),
         ("บานอฟฟี่กล้วยหอมทอง", "Hom Thong Banoffee", "กล้วยหอมทองไทย คาราเมลเกลือ ครีมสดไม่หวาน",
          "Thai Hom Thong banana, salted caramel, unsweetened cream.", 155, ["new"], "bakery"),
         ("ซาวร์โดว์โทสต์ อะโวคาโด", "Avocado Sourdough Toast", "ซาวร์โดว์แป้งโฮลวีต 24 ชั่วโมง อะโวคาโด พริกไทยดำ มะนาว",
          "24-hour wholewheat sourdough, avocado, cracked pepper, lime.", 185, ["vegan"], "bakery vegan"),
     ]),
    ("retail", "เมล็ดกาแฟ · ของฝาก", "Beans &amp; Retail",
     "เมล็ดเต็ม 250 กรัม ปั๊มวันคั่วด้วยมือ บดฟรี — แต่เราจะถามก่อนว่าคุณใช้อุปกรณ์อะไร",
     "Whole bean, 250 g, roast date hand-stamped. Free grinding — but we will ask what brewer you own.",
     [
         ("เบลนด์ “อารีย์ ไฟว์”", "“Ari Five” Espresso Blend", "โกโก้ ลำไย น้ำตาลไหม้ เข้ากับนมได้ดีที่สุด 250 กรัม",
          "Cocoa, longan, burnt sugar. Our best blend for milk. 250 g.", 480, ["signature"], "retail vegan"),
         ("ดอยปางขอน washed", "Doi Pangkhon Washed", "ดอกไม้ เบอร์กาม็อท ชาขาว คั่วอ่อน สำหรับฟิลเตอร์ 250 กรัม",
          "Floral, bergamot, white tea. Light roast, filter. 250 g.", 620, [], "retail vegan"),
         ("แม่จันใต้ honey", "Mae Chan Tai Honey", "ลำไย โกโก้นม พลัม คั่วกลาง ใช้ได้ทั้งสองทาง 250 กรัม",
          "Longan, milk cocoa, plum. Medium roast, works both ways. 250 g.", 590, [], "retail vegan"),
         ("ห้วยห้อม natural", "Huai Hom Natural", "ดาร์กช็อกโกแลต มะเดื่อ รัม คั่วกลาง-เข้ม 250 กรัม",
          "Dark chocolate, fig, rum. Medium-dark. 250 g.", 650, ["new"], "retail vegan"),
         ("ชุดของขวัญสามล็อต", "Three-Lot Gift Set", "สามล็อต 100 กรัม ในกล่องไม้ พร้อมการ์ดชิม",
          "Three 100 g lots in a wooden box with tasting cards.", 890, [], "retail vegan"),
         ("แก้วเซรามิกทำมือ", "Hand-thrown Ceramic Cup", "ปั้นมือที่ราชบุรี เคลือบขี้เถ้า 180 มล. มีจำนวนจำกัด",
          "Thrown in Ratchaburi, ash glaze, 180 ml. Limited run.", 690, [], "retail vegan"),
     ]),
]

BADGE_LABEL = {
    "signature": ("ซิกเนเจอร์", "Signature"),
    "vegan": ("แพลนต์เบส", "Plant-based"),
    "new": ("ใหม่", "New"),
    "seasonal": ("ตามฤดู", "Seasonal"),
}

FILTERS = [
    ("all", "ทั้งหมด", "Everything"),
    ("signature", "ซิกเนเจอร์", "Signature"),
    ("hot", "ร้อน", "Hot"),
    ("iced", "เย็น", "Iced"),
    ("espresso", "เอสเพรสโซ", "Espresso"),
    ("filter", "ฟิลเตอร์", "Filter"),
    ("nocoffee", "ไม่ใช่กาแฟ", "Not coffee"),
    ("bakery", "เบเกอรี่", "Bakery"),
    ("retail", "เมล็ด", "Beans"),
    ("vegan", "แพลนต์เบส", "Plant-based"),
]

LD = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Menu",
  "name": "ARÓM Menu",
  "inLanguage": "th-TH",
  "url": "https://gubbitkeytoday.github.io/arom-specialty-coffee/menu.html",
  "hasMenuSection": [
    { "@type": "MenuSection", "name": "Espresso Bar", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Espresso", "offers": { "@type": "Offer", "price": "95", "priceCurrency": "THB" } },
      { "@type": "MenuItem", "name": "Palm Sugar Latte", "offers": { "@type": "Offer", "price": "145", "priceCurrency": "THB" } }
    ]},
    { "@type": "MenuSection", "name": "Signature Series", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Pandan Coconut Cold Brew", "offers": { "@type": "Offer", "price": "165", "priceCurrency": "THB" } },
      { "@type": "MenuItem", "name": "Cascara Tonic", "offers": { "@type": "Offer", "price": "135", "priceCurrency": "THB" } }
    ]},
    { "@type": "MenuSection", "name": "Beans & Retail", "hasMenuItem": [
      { "@type": "MenuItem", "name": "Ari Five Espresso Blend", "offers": { "@type": "Offer", "price": "480", "priceCurrency": "THB" } }
    ]}
  ]
}
</script>
<script type="application/ld+json">
{ "@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"หน้าแรก","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/"},
 {"@type":"ListItem","position":2,"name":"เมนู","item":"https://gubbitkeytoday.github.io/arom-specialty-coffee/menu.html"}]}
</script>'''


def item_html(it):
    th, en, dth, den, price, badges, tags = it
    b = "".join(
        '<span class="badge badge--%s" data-en="%s">%s</span>' % (k, BADGE_LABEL[k][1], BADGE_LABEL[k][0])
        for k in badges
    )
    return '''<li class="menu-item" data-menu-item data-tags="%s %s">
          <div class="menu-item__head">
            <span class="menu-item__name" data-en="%s">%s</span>
            <span class="menu-item__th" data-en="%s">%s</span>
            %s
          </div>
          <p class="menu-item__price">฿%s</p>
          <p class="menu-item__desc" data-en="%s">%s</p>
        </li>''' % (tags, " ".join(badges), en, th, th, en, b, price, den, dth)


def group_html(g):
    key, th, en, blurb_th, blurb_en, items = g
    lis = "\n".join(item_html(i) for i in items)
    return '''<section class="section section--tight" id="%s" data-menu-group aria-labelledby="h-%s">
      <div class="split split--sidebar">
        <div class="split__sticky stack u-flow-lg" data-reveal>
          <p class="eyebrow" data-en="%s">%s</p>
          <h2 class="t-h3" id="h-%s" data-en="%s">%s</h2>
          <p class="t-body" data-en="%s">%s</p>
        </div>
        <ul class="menu-list" role="list">
%s
        </ul>
      </div>
    </section>''' % (key, key, en, th, key, en, th, blurb_en, blurb_th, lis)


def build():
    chips = "".join(
        '<button class="chip" type="button" data-filter="%s" aria-pressed="%s" data-en="%s">%s</button>'
        % (k, "true" if k == "all" else "false", en, th)
        for k, th, en in FILTERS
    )
    groups = "\n".join(group_html(g) for g in GROUPS)

    return head(
        "เมนู", "Menu",
        "เมนูเต็มของ ARÓM — เอสเพรสโซบาร์ สโลว์บาร์ฟิลเตอร์ ซิกเนเจอร์ซีรีส์ เบเกอรี่อบสด และเมล็ดกาแฟคั่วใหม่ พร้อมราคาทั้งหมด",
        "The full ARÓM menu — espresso bar, slow bar filter, signature series, fresh bakery and retail beans, with prices.",
        "menu.html", LD, og_img="signature-iced-1280.jpg") + LOADER + nav("menu.html") + '''
<main id="main">

  <section class="pagehead">
    <div class="shell">
      <nav class="pagehead__crumbs" aria-label="เส้นทาง">
        <a href="index.html" data-en="Home">หน้าแรก</a><span aria-hidden="true">/</span><span data-en="Menu">เมนู</span>
      </nav>
      <h1 class="t-h1" data-en="Everything we serve,<br>and why.">ทุกอย่างที่เราเสิร์ฟ<br>และเหตุผลของมัน</h1>
      <p class="t-lead u-mt-6" data-en="Prices include VAT and there is no service charge. Milk alternatives +฿15. Every filter cup arrives with a lot sheet listing farm, altitude, process and roast date.">
        ราคารวม VAT แล้ว และไม่มี service charge เปลี่ยนนมทางเลือก +฿15 ทุกแก้วฟิลเตอร์มาพร้อม lot sheet ที่บอกไร่ ความสูง กระบวนการ และวันคั่ว
      </p>
    </div>
  </section>

  <div data-menu-root>
    <div class="section section--tight section--flush-bottom">
      <div class="shell stack u-flow-lg">
        <div class="between" style="align-items:flex-end; flex-wrap:wrap">
          <div class="filters" role="group" aria-label="กรองเมนู / Filter the menu">''' + chips + '''</div>
          <div class="search">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>
            <label class="visually-hidden" for="menu-search" data-en="Search the menu">ค้นหาในเมนู</label>
            <input id="menu-search" type="search" data-menu-search placeholder="ค้นหา เช่น ใบเตย, V60, ครัวซองต์"
                   data-en-placeholder="Search e.g. pandan, V60, croissant">
          </div>
        </div>
        <p class="t-small"><span data-menu-count>0</span> <span data-en="items shown">รายการที่แสดง</span></p>
      </div>
    </div>

    <div class="shell">
''' + groups + '''
      <div class="alert u-mt-8" data-menu-empty hidden>
        <span aria-hidden="true">☕</span>
        <div>
          <p data-en="Nothing matches that search.">ไม่พบรายการที่ตรงกับคำค้นนี้</p>
          <p class="t-small u-mt-6" data-en="Try “pandan”, “V60”, or clear the filters.">ลอง “ใบเตย”, “V60” หรือล้างตัวกรองดูครับ</p>
        </div>
      </div>
    </div>
  </div>

  <section class="section" aria-labelledby="allergen-title">
    <div class="shell split">
      <div class="stack u-flow-lg" data-reveal>
        <p class="eyebrow" data-en="Good to know">เรื่องที่ควรรู้</p>
        <h2 class="t-h3" id="allergen-title" data-en="Allergens, milk, and the small print we would want to read.">สารก่อภูมิแพ้ นม และตัวหนังสือเล็ก ๆ ที่เราเองก็อยากอ่าน</h2>
        <p class="t-body" data-en="Ask any barista for the full allergen sheet — it lives under the till and is updated whenever a recipe changes.">
          ขอ allergen sheet ฉบับเต็มได้จากบาริสต้าทุกคน มันอยู่ใต้เคาน์เตอร์แคชเชียร์ และอัปเดตทุกครั้งที่สูตรเปลี่ยน
        </p>
      </div>
      <div class="acc">
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="faq-m1">
            <span data-en="Which drinks are fully plant-based?">แก้วไหนเป็นแพลนต์เบสทั้งหมด?</span>
            <span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="faq-m1"><div>
            <p class="t-body" data-en="Anything tagged Plant-based is made without dairy, honey or egg. Our pandan cold brew uses coconut milk by default; the cascara tonic and all black coffee are naturally plant-based.">
              ทุกรายการที่ติดป้าย “แพลนต์เบส” ไม่มีนมวัว น้ำผึ้ง หรือไข่ โคลด์บรูว์ใบเตยใช้กะทิเป็นค่าเริ่มต้น ส่วนคาสคาร่าโทนิคและกาแฟดำทุกแบบเป็นแพลนต์เบสอยู่แล้ว
            </p>
          </div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="faq-m2">
            <span data-en="Can I choose the lot for my filter cup?">เลือกล็อตสำหรับแก้วฟิลเตอร์ได้ไหม?</span>
            <span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="faq-m2"><div>
            <p class="t-body" data-en="Yes — three to five lots are open on the slow bar at any time and the board behind the barista lists roast dates. If you tell us what you usually drink, we will pick for you.">
              ได้ครับ สโลว์บาร์เปิดล็อตไว้ 3–5 ล็อตตลอดเวลา และกระดานหลังบาริสต้าบอกวันคั่วไว้ ถ้าบอกเราว่าปกติดื่มแบบไหน เราเลือกให้ได้
            </p>
          </div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="faq-m3">
            <span data-en="Do you do decaf?">มีดีแคฟไหม?</span>
            <span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="faq-m3"><div>
            <p class="t-body" data-en="We keep one Colombian sugarcane-process decaf on the grinder every day. It is a real coffee, not an apology — any espresso drink can be made with it at no extra charge.">
              เรามีดีแคฟจากโคลอมเบียกระบวนการ sugarcane อยู่ในเครื่องบดทุกวัน มันเป็นกาแฟจริง ไม่ใช่คำขอโทษ เมนูเอสเพรสโซทุกแก้วเปลี่ยนเป็นดีแคฟได้ ไม่คิดเพิ่ม
            </p>
          </div></div>
        </div>
        <div class="acc__item">
          <button class="acc__btn" type="button" aria-expanded="false" aria-controls="faq-m4">
            <span data-en="Is there a laptop policy?">มีกฎเรื่องแล็ปท็อปไหม?</span>
            <span class="acc__icon" aria-hidden="true"></span>
          </button>
          <div class="acc__panel" id="faq-m4"><div>
            <p class="t-body" data-en="Laptops are welcome on weekdays before 11:00 and after 15:00. On weekends the communal table stays screen-free so the room keeps its volume down.">
              แล็ปท็อปยินดีต้อนรับวันธรรมดาก่อน 11:00 และหลัง 15:00 ส่วนวันหยุด โต๊ะยาวกลางร้านเป็นโซนไม่มีหน้าจอ เพื่อให้เสียงในห้องอยู่ในระดับที่ควร
            </p>
          </div></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--flush-top" aria-hidden="false">
    <div class="shell">
      <div class="cta" data-reveal>
        <h2 class="t-h2 u-measure-sm u-center-x" data-en="Order ahead and skip the 8am queue.">สั่งล่วงหน้า แล้วข้ามคิวแปดโมงไปเลย</h2>
        <p class="t-lead u-center-x u-mt-6" style="text-align:center" data-en="Pre-order beans or a full tray for the office and we will have it bagged and stamped when you arrive.">
          สั่งเมล็ดหรือชุดใหญ่สำหรับออฟฟิศไว้ล่วงหน้า เราจะบรรจุและปั๊มวันคั่วไว้ให้เรียบร้อยตอนคุณมาถึง
        </p>
        <div class="cluster u-mt-8" style="justify-content:center">
          <a class="btn btn--lg" href="reserve.html#preorder" data-en="Pre-order">สั่งล่วงหน้า</a>
          <a class="btn btn--ghost btn--lg" href="coffee.html#origins" data-en="Browse the lots">ดูล็อตทั้งหมด</a>
        </div>
      </div>
    </div>
  </section>

</main>
''' + FOOTER
