/* MINUS51 — shared behaviour: smooth scroll, the temperature readout, the "defrost" text reveal,
   button labels, the size picker and the buy bar. Page-specific motion lives in each page. */
window.M51 = (() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fmt = v => { const r = Math.round(v); return r < 0 ? '−' + (-r) : String(r); };
  const SHOP = 'https://minus51.com/ro';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* button label: duplicate it so it can roll up on hover */
  $$('.btn').forEach(b => {
    if (b.querySelector('.roll')) return;
    const label = b.childNodes.length === 1 ? b.textContent.trim() : null;
    if (!label) return;
    b.setAttribute('aria-label', label);
    b.innerHTML = `<span class="roll" aria-hidden="true"><span>${label}</span><span>${label}</span></span>`;
  });
  const setLabel = (b, txt) => { b.setAttribute('aria-label', txt); b.innerHTML = `<span class="roll" aria-hidden="true"><span>${txt}</span><span>${txt}</span></span>`; };

  /* full-screen menu (phones): glides down, the words drift a little so it feels alive */
  const nav = $('#nav'), burger = $('#burger'), mnav = $('#mnav');
  let menuOpen = false, drift = [];
  function openMenu(open) {
    if (!mnav || open === menuOpen) return; menuOpen = open;
    burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? 'Închide meniul' : 'Deschide meniul');
    nav.classList.toggle('menu-open', open); document.documentElement.classList.toggle('menu-lock', open);
    const words = $$('.mn-t', mnav), rest = $$('.mn-i, .mnav-ft', mnav);
    if (window.M51 && M51.lenis) open ? M51.lenis.stop() : M51.lenis.start();
    if (!window.gsap || reduce) { mnav.hidden = !open; mnav.style.clipPath = open ? 'inset(0 0 0% 0)' : ''; if (open) words[0].parentNode.parentNode.focus(); return; }
    gsap.killTweensOf([mnav, ...words, ...rest]); drift.forEach(t => t.kill()); drift = [];
    if (open) {
      mnav.hidden = false;
      gsap.timeline()
        .fromTo(mnav, { clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0% 0)', duration: 0.75, ease: 'power3.inOut' })
        .fromTo(words, { yPercent: 110 }, { yPercent: 0, duration: 0.9, ease: 'expo.out', stagger: 0.06 }, 0.3)
        .fromTo(rest, { autoAlpha: 0, y: 10 }, { autoAlpha: 1, y: 0, duration: 0.6, ease: 'power4.out', stagger: 0.03 }, 0.45)
        .add(() => {
          words.forEach((w, i) => drift.push(gsap.to(w, { x: (i % 2 ? -1 : 1) * gsap.utils.random(6, 12), duration: gsap.utils.random(2.6, 3.8), ease: 'sine.inOut', yoyo: true, repeat: -1 })));
          words[0].closest('a').focus({ preventScroll: true });
        });
    } else {
      gsap.timeline({ onComplete: () => { mnav.hidden = true; gsap.set(words, { x: 0 }); } })
        .to(words, { yPercent: -110, duration: 0.4, ease: 'power3.in', stagger: 0.03 })
        .to(rest, { autoAlpha: 0, duration: 0.25 }, 0)
        .to(mnav, { clipPath: 'inset(0 0 100% 0)', duration: 0.6, ease: 'power3.inOut' }, 0.2);
      burger.focus({ preventScroll: true });
    }
  }
  burger && burger.addEventListener('click', () => openMenu(!menuOpen));
  addEventListener('keydown', e => {
    if (!menuOpen) return;
    if (e.key === 'Escape') openMenu(false);
    if (e.key === 'Tab') { const f = [burger, ...$$('a', mnav)], i = f.indexOf(document.activeElement);
      if (e.shiftKey && i <= 0) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); } }
  });
  mnav && $$('a', mnav).forEach(a => a.addEventListener('click', () => { if (a.getAttribute('href').startsWith('#')) openMenu(false); }));
  addEventListener('resize', () => { if (menuOpen && innerWidth > 900) openMenu(false); });

  /* size picker + buy bar (works without GSAP) */
  const bar = $('#bar'), barTxt = $('#barTxt'), barBtn = $('#barBtn');
  let chosen = null;
  function choose(size, variant) {
    chosen = { size, variant };
    $$('[data-size]').forEach(x => x.setAttribute('aria-pressed', x.dataset.size === size));
    const url = `${SHOP}/cart/${variant}:${qty()}`;
    $$('[data-buy]').forEach(b => { b.setAttribute('aria-disabled', 'false'); b.href = url; setLabel(b, b.dataset.buy.replace('{s}', size)); });
    if (bar) { barTxt.textContent = size + ' · 499 lei'; barBtn.href = url; bar.classList.add('show'); }
    $$('[data-chosen]').forEach(e => e.textContent = size);
  }
  const qty = () => { const q = $('#qty'); return q ? Math.max(1, +q.value || 1) : 1; };
  $$('[data-size]').forEach(b => b.addEventListener('click', () => choose(b.dataset.size, b.dataset.variant)));
  const q = $('#qty');
  q && q.addEventListener('change', () => chosen && choose(chosen.size, chosen.variant));

  if (!window.gsap) { document.documentElement.classList.remove('motion'); return { reduce, fmt, $, $$ }; }
  gsap.registerPlugin(ScrollTrigger, SplitText);

  /* smooth scroll */
  let lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new Lenis({ lerp: 0.1 });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
      const id = a.getAttribute('href'); if (id.length < 2) return;
      const t = $(id); if (!t) return; e.preventDefault(); lenis.scrollTo(t, { offset: -90, duration: 1.3 });
    }));
  }

  /* the readout: every page gets colder as you go down */
  const deg = $('#deg'), degbar = $('#degbar');
  if (deg) ScrollTrigger.create({ start: 0, end: 'max', onUpdate: s => {
    deg.textContent = fmt(-51 * s.progress) + ' °C'; degbar.style.setProperty('--p', (s.progress * 100) + '%');
  }});
  $$('[data-dark]').forEach(sec => ScrollTrigger.create({ trigger: sec, start: 'top 60px', end: 'bottom 60px', toggleClass: { targets: nav, className: 'on-dark' } }));

  /* "defrost": every piece of text clears from a blur, like breath on a cold window.
     One recipe for the whole site; headings go line by line, groups go child by child. */
  function defrost(root = document) {
    $$('[data-r]', root).forEach(el => {
      if (reduce) { gsap.set(el, { autoAlpha: 1 }); return; }
      let targets = [el];
      const mode = el.dataset.r;
      if (mode === 'kids') targets = [...el.children];
      else if (/^H[1-3]$/.test(el.tagName) || mode === 'lines') targets = SplitText.create(el, { type: 'lines' }).lines;
      gsap.set(el, { autoAlpha: 1 });
      gsap.fromTo(targets, { autoAlpha: 0, y: 14, filter: 'blur(10px)' },
        { autoAlpha: 1, y: 0, filter: 'blur(0px)', duration: 1, ease: 'expo.out', stagger: 0.07, clearProps: 'filter',
          delay: +(el.dataset.d || 0), scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    });
  }
  if (!reduce) gsap.from('.foot-deg', { yPercent: 25, autoAlpha: 0, duration: 1.2, ease: 'expo.out', scrollTrigger: { trigger: '.foot-deg', start: 'top 95%' } });
  Promise.all([document.fonts.ready, window.M51_ready || 0]).then(() => { defrost(); ScrollTrigger.refresh(); });
  addEventListener('load', () => ScrollTrigger.refresh());

  /* magnetic pull on buttons, real pointers only */
  if (!reduce && matchMedia('(hover: hover) and (pointer: fine)').matches) {
    $$('.btn').forEach(b => {
      const x = gsap.quickTo(b, 'x', { duration: 0.4, ease: 'power3' }), y = gsap.quickTo(b, 'y', { duration: 0.4, ease: 'power3' });
      b.addEventListener('pointermove', e => { const r = b.getBoundingClientRect(); x((e.clientX - r.left - r.width / 2) * 0.2); y((e.clientY - r.top - r.height / 2) * 0.28); });
      b.addEventListener('pointerleave', () => { x(0); y(0); });
    });
  }
  return { reduce, fmt, $, $$, lenis };
})();
