/* ==========================================================================
   ARÓM — Specialty Coffee Roasters
   main.js · Progressive-enhancement layer
   No dependencies. Everything degrades gracefully without JS.
   Modules: Lang · Loader · Cursor · Nav · Drawer · Reveal · Parallax
            Marquee · Counters · Meters · Accordion · MenuFilter
            BrewTimer · Forms · Hours · Video · Veil · Toast
   ========================================================================== */
(() => {
  'use strict';

  const RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  const reduced = () => RM.matches;
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => Array.from(c.querySelectorAll(s));
  const on = (el, ev, fn, o) => el && el.addEventListener(ev, fn, o);
  const raf = window.requestAnimationFrame.bind(window);
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const store = {
    get(k, d) { try { return localStorage.getItem(k) ?? d; } catch { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } }
  };

  /* ======================================================================
     1 · LANGUAGE (TH default · EN via data-en attributes)
     ====================================================================== */
  const Lang = (() => {
    const KEY = 'arom.lang';
    let current = store.get(KEY, 'th');

    const swap = (lang) => {
      const nodes = $$('[data-en]');
      nodes.forEach((el) => {
        if (!el.dataset.thCache) el.dataset.thCache = el.innerHTML;
        el.innerHTML = lang === 'en' ? el.dataset.en : el.dataset.thCache;
      });
      $$('[data-en-placeholder]').forEach((el) => {
        if (!el.dataset.thPlaceholder) el.dataset.thPlaceholder = el.placeholder || '';
        el.placeholder = lang === 'en' ? el.dataset.enPlaceholder : el.dataset.thPlaceholder;
      });
      $$('[data-en-alt]').forEach((el) => {
        if (!el.dataset.thAlt) el.dataset.thAlt = el.getAttribute('alt') || '';
        el.setAttribute('alt', lang === 'en' ? el.dataset.enAlt : el.dataset.thAlt);
      });
      $$('[data-en-aria]').forEach((el) => {
        if (!el.dataset.thAria) el.dataset.thAria = el.getAttribute('aria-label') || '';
        el.setAttribute('aria-label', lang === 'en' ? el.dataset.enAria : el.dataset.thAria);
      });
      document.documentElement.setAttribute('lang', lang);
      document.documentElement.setAttribute('data-lang', lang);
      $$('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === lang)));
      current = lang;
      store.set(KEY, lang);
      document.dispatchEvent(new CustomEvent('arom:lang', { detail: { lang } }));
    };

    const init = () => {
      $$('.lang button').forEach((b) => on(b, 'click', () => swap(b.dataset.lang)));
      if (current === 'en') swap('en');
      else {
        document.documentElement.setAttribute('data-lang', 'th');
        $$('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === 'th')));
      }
    };
    return { init, get current() { return current; } };
  })();

  /* ======================================================================
     2 · LOADER
     ====================================================================== */
  const Loader = (() => {
    const el = $('.loader');
    if (!el) return { init() { document.body.classList.add('is-ready'); } };
    const bar = $('.loader__bar span', el);
    const finish = () => {
      if (bar) bar.style.width = '100%';
      window.setTimeout(() => {
        el.classList.add('is-done');
        document.body.classList.add('is-ready');
        $('.hero')?.classList.add('is-revealed');
        el.setAttribute('aria-hidden', 'true');
      }, reduced() ? 0 : 380);
    };
    const init = () => {
      if (bar) raf(() => { bar.style.width = '38%'; });
      if (document.readyState === 'complete') finish();
      else on(window, 'load', finish);
      // Safety valve: never trap the user behind the loader.
      window.setTimeout(finish, 3500);
    };
    return { init };
  })();

  /* ======================================================================
     3 · CURSOR
     ====================================================================== */
  const Cursor = () => {
    if (reduced() || window.matchMedia('(pointer: coarse)').matches) return;
    const el = document.createElement('div');
    el.className = 'cursor';
    el.setAttribute('aria-hidden', 'true');
    document.body.appendChild(el);
    let x = innerWidth / 2, y = innerHeight / 2, cx = x, cy = y, ticking = false;

    const loop = () => {
      cx += (x - cx) * 0.18;
      cy += (y - cy) * 0.18;
      el.style.transform = `translate3d(${cx}px, ${cy}px, 0)`;
      ticking = false;
      if (Math.abs(x - cx) > 0.2 || Math.abs(y - cy) > 0.2) { ticking = true; raf(loop); }
    };
    on(window, 'pointermove', (e) => {
      x = e.clientX; y = e.clientY;
      el.classList.add('is-active');
      if (!ticking) { ticking = true; raf(loop); }
    }, { passive: true });
    on(document, 'pointerover', (e) => {
      const t = e.target.closest('a, button, [data-cursor="grow"], input, textarea, select');
      el.classList.toggle('is-hover', !!t);
    });
    on(window, 'blur', () => el.classList.remove('is-active'));
  };

  /* ======================================================================
     4 · SCROLL PROGRESS + NAV
     ====================================================================== */
  const Scroll = () => {
    const nav = $('.nav');
    const prog = $('.progress');
    let last = window.scrollY;
    let ticking = false;

    const update = () => {
      const y = window.scrollY;
      const max = document.documentElement.scrollHeight - innerHeight;
      if (prog) prog.style.transform = `scaleX(${max > 0 ? clamp(y / max, 0, 1) : 0})`;
      if (nav) {
        nav.classList.toggle('is-stuck', y > 24);
        const drawerOpen = $('.drawer')?.classList.contains('is-open');
        nav.classList.toggle('is-hidden', y > 420 && y > last && !drawerOpen);
      }
      last = y;
      ticking = false;
    };
    on(window, 'scroll', () => { if (!ticking) { ticking = true; raf(update); } }, { passive: true });
    update();
  };

  /* ======================================================================
     5 · MOBILE DRAWER (focus-trapped)
     ====================================================================== */
  const Drawer = () => {
    const btn = $('.burger');
    const drawer = $('.drawer');
    if (!btn || !drawer) return;
    let lastFocus = null;

    const focusables = () => $$('a[href], button:not([disabled])', drawer);

    const setOpen = (open) => {
      btn.setAttribute('aria-expanded', String(open));
      drawer.classList.toggle('is-open', open);
      document.body.classList.toggle('is-locked', open);
      drawer.setAttribute('aria-hidden', String(!open));
      if (open) { lastFocus = document.activeElement; focusables()[0]?.focus(); }
      else { lastFocus?.focus(); }
    };

    on(btn, 'click', () => setOpen(btn.getAttribute('aria-expanded') !== 'true'));
    $$('a', drawer).forEach((a) => on(a, 'click', () => setOpen(false)));
    on(document, 'keydown', (e) => {
      if (!drawer.classList.contains('is-open')) return;
      if (e.key === 'Escape') { setOpen(false); return; }
      if (e.key !== 'Tab') return;
      const f = focusables();
      if (!f.length) return;
      const first = f[0], lastEl = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); lastEl.focus(); }
      else if (!e.shiftKey && document.activeElement === lastEl) { e.preventDefault(); first.focus(); }
    });
    on(window, 'resize', () => { if (innerWidth > 960 && drawer.classList.contains('is-open')) setOpen(false); });
  };

  /* ======================================================================
     6 · REVEAL ON SCROLL
     ====================================================================== */
  const Reveal = () => {
    const targets = $$('[data-reveal], [data-reveal-group], .frame--drift');
    if (!('IntersectionObserver' in window) || reduced()) {
      targets.forEach((t) => t.classList.add('is-in'));
      $$('.meter__fill').forEach((m) => { m.style.width = (m.dataset.value || 0) + '%'; });
      $$('[data-count]').forEach((c) => { c.textContent = c.dataset.count; });
      return;
    }
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        en.target.classList.add('is-in');
        io.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0 });
    targets.forEach((t) => io.observe(t));

    /* Meters */
    const mio = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        en.target.style.width = clamp(parseFloat(en.target.dataset.value || 0), 0, 100) + '%';
        mio.unobserve(en.target);
      });
    }, { threshold: 0.25 });
    $$('.meter__fill').forEach((m) => mio.observe(m));

    /* Counters */
    const cio = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const el = en.target;
        const to = parseFloat(el.dataset.count);
        const dec = (el.dataset.count.split('.')[1] || '').length;
        const suffix = el.dataset.suffix || '';
        const start = performance.now();
        const dur = 1400;
        const tick = (now) => {
          const p = clamp((now - start) / dur, 0, 1);
          const eased = 1 - Math.pow(1 - p, 3);
          el.textContent = (to * eased).toFixed(dec) + suffix;
          if (p < 1) raf(tick);
        };
        raf(tick);
        cio.unobserve(el);
      });
    }, { threshold: 0.3 });
    $$('[data-count]').forEach((c) => cio.observe(c));

    /* Safety sweep — IntersectionObserver can miss elements during very fast
       scrolling or hash jumps. Nothing may ever be left invisible. */
    let sweeping = false;
    const sweep = () => {
      const vh = innerHeight;
      targets.forEach((el) => {
        if (el.classList.contains('is-in')) return;
        if (el.getBoundingClientRect().top < vh * 0.94) el.classList.add('is-in');
      });
      $$('.meter__fill').forEach((m) => {
        if (m.style.width) return;
        if (m.getBoundingClientRect().top < vh) m.style.width = clamp(parseFloat(m.dataset.value || 0), 0, 100) + '%';
      });
      sweeping = false;
    };
    on(window, 'scroll', () => { if (!sweeping) { sweeping = true; window.setTimeout(sweep, 240); } }, { passive: true });
    on(window, 'resize', sweep);
    window.setTimeout(sweep, 600);
  };

  /* ======================================================================
     7 · PARALLAX (hero + bands)
     ====================================================================== */
  const Parallax = () => {
    if (reduced()) return;
    const items = $$('[data-parallax]');
    if (!items.length) return;
    let ticking = false;
    const update = () => {
      const vh = innerHeight;
      items.forEach((el) => {
        const r = el.getBoundingClientRect();
        if (r.bottom < -200 || r.top > vh + 200) return;
        const speed = parseFloat(el.dataset.parallax) || 0.12;
        const mid = r.top + r.height / 2 - vh / 2;
        el.style.transform = `translate3d(0, ${(-mid * speed).toFixed(2)}px, 0) scale(1.08)`;
      });
      ticking = false;
    };
    on(window, 'scroll', () => { if (!ticking) { ticking = true; raf(update); } }, { passive: true });
    on(window, 'resize', update);
    update();
  };

  /* ======================================================================
     8 · MARQUEE (seamless duplication)
     ====================================================================== */
  const Marquee = () => {
    $$('.marquee').forEach((m) => {
      const track = $('.marquee__track', m);
      if (!track) return;
      const clone = track.cloneNode(true);
      clone.setAttribute('aria-hidden', 'true');
      m.appendChild(clone);
    });
  };

  /* ======================================================================
     9 · ACCORDION
     ====================================================================== */
  const Accordion = () => {
    $$('.acc__btn').forEach((btn) => {
      const panel = document.getElementById(btn.getAttribute('aria-controls'));
      if (!panel) return;
      const setH = (open) => { panel.style.height = open ? panel.scrollHeight + 'px' : '0px'; };
      setH(btn.getAttribute('aria-expanded') === 'true');
      on(btn, 'click', () => {
        const open = btn.getAttribute('aria-expanded') === 'true';
        btn.setAttribute('aria-expanded', String(!open));
        setH(!open);
      });
      on(window, 'resize', () => { if (btn.getAttribute('aria-expanded') === 'true') setH(true); });
      document.addEventListener('arom:lang', () => {
        if (btn.getAttribute('aria-expanded') === 'true') window.setTimeout(() => setH(true), 30);
      });
    });
  };

  /* ======================================================================
     10 · MENU FILTER + SEARCH
     ====================================================================== */
  const MenuFilter = () => {
    const root = $('[data-menu-root]');
    if (!root) return;
    const chips = $$('.chip', root);
    const input = $('[data-menu-search]', root);
    const items = $$('[data-menu-item]', root);
    const groups = $$('[data-menu-group]', root);
    const empty = $('[data-menu-empty]', root);
    const countEl = $('[data-menu-count]', root);
    let filter = 'all';

    const apply = () => {
      const q = (input?.value || '').trim().toLowerCase();
      let visible = 0;
      items.forEach((it) => {
        const tags = (it.dataset.tags || '').toLowerCase();
        const text = it.textContent.toLowerCase();
        const okTag = filter === 'all' || tags.includes(filter);
        const okQ = !q || text.includes(q);
        const show = okTag && okQ;
        it.hidden = !show;
        if (show) visible += 1;
      });
      groups.forEach((g) => {
        g.hidden = !$$('[data-menu-item]', g).some((i) => !i.hidden);
      });
      if (empty) empty.hidden = visible > 0;
      if (countEl) countEl.textContent = String(visible);
    };

    chips.forEach((c) => on(c, 'click', () => {
      chips.forEach((x) => x.setAttribute('aria-pressed', 'false'));
      c.setAttribute('aria-pressed', 'true');
      filter = c.dataset.filter;
      apply();
    }));
    on(input, 'input', apply);
    apply();
  };

  /* ======================================================================
     11 · BREW TIMER
     ====================================================================== */
  const BrewTimer = () => {
    const root = $('[data-brewer]');
    if (!root) return;
    const steps = $$('.step', root);
    const timeEl = $('[data-brew-time]', root);
    const phaseEl = $('[data-brew-phase]', root);
    const bar = $('.dial__bar', root);
    const startBtn = $('[data-brew-start]', root);
    const resetBtn = $('[data-brew-reset]', root);
    const total = steps.reduce((a, s) => Math.max(a, parseInt(s.dataset.at, 10) + parseInt(s.dataset.dur || 0, 10)), 0);
    const LEN = bar ? bar.getTotalLength() : 0;
    if (bar) { bar.style.strokeDasharray = LEN; bar.style.strokeDashoffset = LEN; }

    let t = 0, timer = null;
    const fmt = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}`;

    const paint = () => {
      if (timeEl) timeEl.textContent = fmt(t);
      if (bar) bar.style.strokeDashoffset = LEN * (1 - clamp(t / total, 0, 1));
      let active = null;
      steps.forEach((s) => {
        const at = parseInt(s.dataset.at, 10);
        const dur = parseInt(s.dataset.dur || 0, 10);
        const isActive = t >= at && t < at + dur;
        s.classList.toggle('is-active', isActive);
        s.classList.toggle('is-done', t >= at + dur);
        if (isActive) active = s;
      });
      if (phaseEl) {
        const label = active ? (active.dataset[Lang.current === 'en' ? 'labelEn' : 'labelTh'] || '') : (t >= total ? (Lang.current === 'en' ? 'Finished' : 'เสร็จแล้ว') : (Lang.current === 'en' ? 'Ready' : 'พร้อมเริ่ม'));
        phaseEl.textContent = label;
      }
    };

    const stop = () => { window.clearInterval(timer); timer = null; startBtn.dataset.state = 'idle'; startBtn.textContent = startBtn.dataset.labelStart; };

    on(startBtn, 'click', () => {
      if (timer) { stop(); return; }
      if (t >= total) t = 0;
      startBtn.dataset.state = 'running';
      startBtn.textContent = startBtn.dataset.labelPause;
      timer = window.setInterval(() => {
        t += 1;
        if (t >= total) { t = total; paint(); stop(); return; }
        paint();
      }, 1000);
    });
    on(resetBtn, 'click', () => { stop(); t = 0; paint(); });
    document.addEventListener('arom:lang', () => {
      startBtn.dataset.labelStart = Lang.current === 'en' ? 'Start brew' : 'เริ่มสกัด';
      startBtn.dataset.labelPause = Lang.current === 'en' ? 'Pause' : 'หยุดชั่วคราว';
      if (startBtn.dataset.state !== 'running') startBtn.textContent = startBtn.dataset.labelStart;
      paint();
    });
    paint();
  };

  /* ======================================================================
     12 · FORMS (client-side validation + optimistic UX)
     ====================================================================== */
  const Forms = () => {
    $$('form[data-validate]').forEach((form) => {
      const fields = $$('[data-rule]', form);
      const success = $('[data-form-success]', form.parentElement) || $('[data-form-success]', form);

      const messages = {
        required: { th: 'กรุณากรอกข้อมูลนี้', en: 'This field is required' },
        email: { th: 'รูปแบบอีเมลไม่ถูกต้อง', en: 'Please enter a valid email' },
        tel: { th: 'กรุณากรอกเบอร์โทร 9–10 หลัก', en: 'Enter a valid 9–10 digit phone number' },
        min: { th: 'ข้อมูลสั้นเกินไป', en: 'Too short' },
        future: { th: 'กรุณาเลือกวันในอนาคต', en: 'Please choose a future date' }
      };
      const msg = (k) => messages[k] ? messages[k][Lang.current] || messages[k].th : '';

      const validate = (el) => {
        const rules = el.dataset.rule.split('|');
        const v = (el.value || '').trim();
        let err = '';
        for (const r of rules) {
          if (r === 'required' && !v) { err = msg('required'); break; }
          if (!v) continue;
          if (r === 'email' && !/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v)) { err = msg('email'); break; }
          if (r === 'tel' && !/^[0-9+\-\s()]{9,15}$/.test(v)) { err = msg('tel'); break; }
          if (r.startsWith('min:') && v.length < parseInt(r.split(':')[1], 10)) { err = msg('min'); break; }
          if (r === 'future') {
            const d = new Date(v + 'T00:00:00');
            const today = new Date(); today.setHours(0, 0, 0, 0);
            if (!(d instanceof Date) || isNaN(d) || d < today) { err = msg('future'); break; }
          }
        }
        const wrap = el.closest('.field');
        const out = wrap ? $('.field__error', wrap) : null;
        wrap?.classList.toggle('is-invalid', !!err);
        el.setAttribute('aria-invalid', err ? 'true' : 'false');
        if (out) out.textContent = err;
        return !err;
      };

      fields.forEach((el) => {
        on(el, 'blur', () => validate(el));
        on(el, 'input', () => { if (el.closest('.field')?.classList.contains('is-invalid')) validate(el); });
      });

      on(form, 'submit', (e) => {
        e.preventDefault();
        const results = fields.map(validate);
        if (results.includes(false)) {
          const bad = fields.find((f) => f.getAttribute('aria-invalid') === 'true');
          bad?.focus();
          Toast.show(Lang.current === 'en' ? 'Please check the highlighted fields.' : 'กรุณาตรวจสอบข้อมูลที่ทำเครื่องหมายไว้');
          return;
        }
        const btn = $('button[type="submit"]', form);
        const original = btn ? btn.textContent : '';
        if (btn) { btn.disabled = true; btn.textContent = Lang.current === 'en' ? 'Sending…' : 'กำลังส่ง…'; }
        window.setTimeout(() => {
          if (btn) { btn.disabled = false; btn.textContent = original; }
          form.reset();
          if (success) {
            success.hidden = false;
            success.setAttribute('role', 'status');
            success.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'center' });
          }
          Toast.show(Lang.current === 'en' ? 'Request received — we will confirm by email.' : 'ได้รับคำขอแล้ว — เราจะยืนยันทางอีเมล');
        }, 900);
      });
    });

    /* Newsletter (inline, single field) */
    $$('form[data-newsletter]').forEach((form) => {
      on(form, 'submit', (e) => {
        e.preventDefault();
        const input = $('input[type="email"]', form);
        const ok = /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test((input.value || '').trim());
        if (!ok) {
          input.focus();
          Toast.show(Lang.current === 'en' ? 'Please enter a valid email.' : 'กรุณากรอกอีเมลให้ถูกต้อง');
          return;
        }
        form.reset();
        Toast.show(Lang.current === 'en' ? 'Subscribed. Welcome to the inner circle.' : 'สมัครเรียบร้อย ยินดีต้อนรับสู่วงในของ ARÓM');
      });
    });
  };

  /* ======================================================================
     13 · OPENING HOURS STATUS
     ====================================================================== */
  const Hours = () => {
    const nodes = $$('[data-hours]');
    if (!nodes.length) return;
    const now = new Date();
    const day = now.getDay();            // 0 Sun … 6 Sat
    const mins = now.getHours() * 60 + now.getMinutes();
    nodes.forEach((el) => {
      // data-hours="07:00-19:00" · optional data-hours-weekend="08:00-20:00"
      const range = (day === 0 || day === 6) && el.dataset.hoursWeekend ? el.dataset.hoursWeekend : el.dataset.hours;
      const [a, b] = range.split('-');
      const toMin = (s) => { const [h, m] = s.split(':').map(Number); return h * 60 + m; };
      const open = mins >= toMin(a) && mins < toMin(b);
      el.classList.toggle('is-closed', !open);
      const th = open ? 'เปิดอยู่' : 'ปิดแล้ววันนี้';
      const en = open ? 'Open now' : 'Closed now';
      const label = $('[data-hours-label]', el) || el;
      label.textContent = Lang.current === 'en' ? en : th;
      label.setAttribute('data-en', en);
    });
  };

  /* ======================================================================
     14 · VIDEO — play only when visible, honour reduced motion / data saver
     ====================================================================== */
  const Video = () => {
    const vids = $$('video[data-autoplay]');
    if (!vids.length) return;
    const saveData = navigator.connection && navigator.connection.saveData;
    if (reduced() || saveData) {
      vids.forEach((v) => { v.removeAttribute('autoplay'); v.pause(); v.controls = false; });
      return;
    }
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        const v = en.target;
        if (en.isIntersecting) { v.play().catch(() => {}); }
        else v.pause();
      });
    }, { threshold: 0.15 });
    vids.forEach((v) => io.observe(v));
  };

  /* ======================================================================
     15 · PAGE TRANSITION VEIL
     ====================================================================== */
  const Veil = () => {
    if (reduced()) return;
    const veil = document.createElement('div');
    veil.className = 'veil';
    veil.setAttribute('aria-hidden', 'true');
    document.body.appendChild(veil);
    on(document, 'click', (e) => {
      const a = e.target.closest('a');
      if (!a) return;
      const href = a.getAttribute('href') || '';
      if (a.target === '_blank' || a.hasAttribute('download')) return;
      if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return;
      if (a.origin && a.origin !== location.origin) return;
      if (a.pathname === location.pathname && a.hash) return;
      e.preventDefault();
      veil.classList.add('is-up');
      window.setTimeout(() => { location.href = href; }, 420);
    });
    on(window, 'pageshow', (e) => { if (e.persisted) veil.classList.remove('is-up'); });
  };

  /* ======================================================================
     16 · TOAST
     ====================================================================== */
  const Toast = (() => {
    let el = null, timer = null;
    const show = (text) => {
      if (!el) {
        el = document.createElement('div');
        el.className = 'toast';
        el.setAttribute('role', 'status');
        el.setAttribute('aria-live', 'polite');
        document.body.appendChild(el);
      }
      el.textContent = text;
      raf(() => el.classList.add('is-visible'));
      window.clearTimeout(timer);
      timer = window.setTimeout(() => el.classList.remove('is-visible'), 4200);
    };
    return { show };
  })();

  /* ======================================================================
     17 · MISC — year, active nav, smooth anchors, external rel
     ====================================================================== */
  const Misc = () => {
    $$('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

    const path = location.pathname.split('/').pop() || 'index.html';
    $$('.nav__link, .drawer__list a').forEach((a) => {
      const href = a.getAttribute('href');
      if (href === path) a.setAttribute('aria-current', 'page');
    });

    $$('a[href^="#"]').forEach((a) => on(a, 'click', (e) => {
      const id = a.getAttribute('href');
      if (id.length < 2) return;
      const t = document.querySelector(id);
      if (!t) return;
      e.preventDefault();
      const top = t.getBoundingClientRect().top + window.scrollY - 96;
      window.scrollTo({ top, behavior: reduced() ? 'auto' : 'smooth' });
      t.setAttribute('tabindex', '-1');
      t.focus({ preventScroll: true });
    }));

    $$('a[target="_blank"]').forEach((a) => {
      if (!a.rel.includes('noopener')) a.rel = (a.rel + ' noopener noreferrer').trim();
    });
  };

  /* ======================================================================
     BOOT
     ====================================================================== */
  const boot = () => {
    Lang.init();
    Loader.init();
    Cursor();
    Scroll();
    Drawer();
    Reveal();
    Parallax();
    Marquee();
    Accordion();
    MenuFilter();
    BrewTimer();
    Forms();
    Hours();
    Video();
    Veil();
    Misc();
    document.addEventListener('arom:lang', Hours);
    window.setInterval(Hours, 60000);
  };

  if (document.readyState === 'loading') on(document, 'DOMContentLoaded', boot);
  else boot();
})();
