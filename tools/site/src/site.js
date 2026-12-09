/* BARVIS Studio — navigacija i motion momenti (GSAP). Skrol je uvek prirodan (bez Lenisa).
   Sadržaj je potpun i bez ovog fajla: početna stanja animacija postoje samo dok je <html class="anim">.
   Motion momenti: (1) hero, (2) priča — pin samo na desktopu, (3) zavesa na videu studije, (4) linija procesa. */
(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const header = document.querySelector('.site-header');

  /* ---------- zaglavlje ---------- */
  const onScroll = () => header?.classList.toggle('is-scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------- mobilni meni (dijalog sa zarobljenim fokusom; skrol stranice se vraća na isto mesto) ---------- */
  const menuBtn = document.querySelector('.menu-btn[aria-controls]');
  const menu = document.getElementById('mobile-menu');
  const setMenu = (open, returnFocus = true) => {
    if (!menu || menu.hidden === !open) return;
    menu.hidden = !open; menuBtn.setAttribute('aria-expanded', String(open));
    root.classList.toggle('menu-open', open);
    if (open) menu.querySelector('a, button').focus();
    else if (returnFocus) menuBtn.focus();
  };
  menuBtn?.addEventListener('click', () => setMenu(menu.hidden));
  menu?.querySelector('.menu-close')?.addEventListener('click', () => setMenu(false));
  // Link u meniju: zatvori bez vraćanja fokusa na dugme, da fokus ode na cilj linka.
  menu?.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false, false); });
  menu?.addEventListener('keydown', e => {
    if (e.key === 'Escape') return setMenu(false);
    if (e.key !== 'Tab') return;
    const f = [...menu.querySelectorAll('a, button, summary')].filter(x => x.offsetParent);
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f.at(-1).focus(); }
    else if (!e.shiftKey && document.activeElement === f.at(-1)) { e.preventDefault(); f[0].focus(); }
  });
  // Meni postoji samo ispod 1100 px; ako se prozor proširi dok je otvoren, zatvori ga.
  matchMedia('(min-width: 1100px)').addEventListener('change', e => { if (e.matches) setMenu(false, false); });
  document.querySelectorAll('details.lang').forEach(d => document.addEventListener('click', e => { if (!d.contains(e.target)) d.open = false; }));
  document.addEventListener('keydown', e => { if (e.key === 'Escape') document.querySelectorAll('details.lang[open]').forEach(d => { d.open = false; d.querySelector('summary').focus(); }); });

  /* ---------- slike koje se nisu učitale: okvir ostaje, umesto praznog polja ide naziv ekrana ---------- */
  document.querySelectorAll('.screen img').forEach(img => {
    const fail = () => img.closest('.screen').classList.add('is-broken');
    if (img.complete && img.naturalWidth === 0 && img.currentSrc) fail(); else img.addEventListener('error', fail, { once: true });
    img.addEventListener('load', () => img.closest('.screen').classList.add('is-loaded'), { once: true });
    if (img.complete && img.naturalWidth) img.closest('.screen').classList.add('is-loaded');
  });

  /* ---------- video u studiji: dugme tačno u centru, poster dok se ne pusti ---------- */
  document.querySelectorAll('[data-film]').forEach(film => {
    const video = film.querySelector('video'), btn = film.querySelector('.film-play');
    btn?.addEventListener('click', async () => {
      film.classList.add('is-playing'); video.controls = true;
      try { await video.play(); video.focus(); } catch (_) { film.classList.remove('is-playing'); }
    });
    video?.addEventListener('error', () => film.classList.add('is-broken'), true);
    video?.querySelector('source')?.addEventListener('error', () => film.classList.add('is-broken'));
  });

  /* ---------- anchor linkovi: posle skrola fokus ide na cilj (scroll-padding pazi na zaglavlje) ---------- */
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]');
    if (!a || a.getAttribute('href').length < 2) return;
    const target = document.getElementById(decodeURIComponent(a.hash.slice(1)));
    if (!target) return;
    e.preventDefault();
    if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1');
    target.scrollIntoView({ behavior: reduce.matches ? 'auto' : 'smooth' });
    target.focus({ preventScroll: true });
    history.pushState(null, '', a.hash);
  });

  /* ---------- mobilna tastatura: polje u fokusu ostaje iznad tastature ---------- */
  if (window.visualViewport) {
    let vh = visualViewport.height;
    visualViewport.addEventListener('resize', () => {
      const el = document.activeElement, shrank = visualViewport.height < vh - 80;
      vh = visualViewport.height;
      if (shrank && el && el.matches('input, textarea, select')) el.scrollIntoView({ block: 'nearest' });
    });
  }

  /* ---------- pokret ---------- */
  const gsap = window.gsap, ST = window.ScrollTrigger;
  if (!gsap || !ST || reduce.matches) { root.classList.add('no-anim'); return; }
  gsap.registerPlugin(ST);
  root.classList.add('anim');

  document.addEventListener('visibilitychange', () => document.hidden ? gsap.ticker.sleep() : gsap.ticker.wake());
  const mm = gsap.matchMedia();
  // Stranica koja ide u back/forward keš (persisted) se vraća bez ponovnog izvršavanja skripte: animacije i okidači
  // moraju ostati živi. Gasi se samo pri stvarnom napuštanju; pri povratku iz keša pozicije se ponovo računaju.
  addEventListener('pagehide', e => { if (e.persisted) return; mm.revert(); ST.getAll().forEach(t => t.kill()); });
  addEventListener('pageshow', e => { if (e.persisted) ST.refresh(); });
  // Dimenzije se menjaju kad stignu fontovi i slike (i kad se priča pinuje): ScrollTrigger tada ponovo računa pozicije.
  // Ako je stranica otvorena sa #sekcija, pregledač je skočio pre tih promena — vrati cilj na mesto,
  // osim ako je korisnik u međuvremenu sam skrolovao. Samo pri novoj navigaciji: pri reload-u i Back/Forward
  // pregledač vraća poziciju na kojoj je korisnik bio i to se ne dira.
  const navType = performance.getEntriesByType?.('navigation')[0]?.type;
  let userMoved = false;
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(t => addEventListener(t, () => { userMoved = true; }, { once: true, passive: true }));
  const hashTarget = () => { try { return location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (_) { return null; } };
  const refresh = () => { ST.refresh(); const t = hashTarget(); if (t && !userMoved && navType === 'navigate') t.scrollIntoView({ block: 'start' }); };
  document.fonts?.ready.then(refresh);
  addEventListener('load', refresh, { once: true });

  // 1) Hero: redovi naslova izlaze iz maske; izvori dolaze na mesto, linije se spajaju u sistem.
  const heroEl = document.querySelector('.hero');
  if (heroEl) {
    const title = heroEl.querySelector('.hero-title');
    gsap.to('.hero-title .row > span', { y: 0, duration: 0.7, stagger: 0.08, ease: 'power3.out', onComplete: () => title.classList.add('is-done') });
    mm.add('(min-width: 700px)', () => {
      gsap.timeline({ defaults: { ease: 'power3.out' } })
        // samo providnost: kartice su centrirane CSS svojstvom translate, a linije su vezane za te tačke
        .from('.hero .stage-sources .art', { autoAlpha: 0, duration: 0.45, stagger: 0.08 }, 0.15)
        .fromTo('.hero .stage-lines path', { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 0.6, stagger: 0.06, ease: 'power2.inOut' }, 0.45)
        .from('.hero .stage-lines circle', { autoAlpha: 0, duration: 0.25, stagger: 0.04 }, 0.5);
    });
    mm.add('not all and (min-width: 700px)', () => {
      gsap.timeline({ defaults: { ease: 'power3.out' } })
        .from('.hero .stage-sources .art', { autoAlpha: 0, y: 14, duration: 0.5, stagger: 0.08 }, 0.2)
        .fromTo('.hero .stage-merge svg', { clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0% 0)', duration: 0.6, ease: 'power2.inOut' }, 0.5)
        .from('.hero .stage-merge i', { scale: 0, duration: 0.3 }, 1.0);
    });
  }

  // 2) Priča: samo desktop sa animacijom pinuje scenu (rasuti papiri → zapisi → stvarni ekran).
  //    Ispod 1100 px i bez JS-a ostaje podrazumevani raspored „korak → njegov vizual“.
  const flow = document.querySelector('[data-story-flow]');
  if (flow) {
    const steps = [...flow.querySelectorAll('[data-step]')];
    const arts = flow.querySelectorAll('.phase-chaos .art');
    const records = flow.querySelector('.phase-records');
    const result = flow.querySelector('.phase-result');
    const mark = i => steps.forEach((s, k) => s.classList.toggle('is-on', k === i));
    mm.add('(min-width: 1100px)', () => {
      flow.classList.add('is-pinned');
      gsap.set(records, { opacity: 0 }); gsap.set(result, { opacity: 0, y: 40 });
      steps.forEach((s, i) => ST.create({ trigger: s, start: 'top 55%', end: 'bottom 55%', onToggle: self => self.isActive && mark(i) }));
      const tl = gsap.timeline({ scrollTrigger: { trigger: steps[0], endTrigger: steps.at(-1), start: 'top 55%', end: 'top 60%', scrub: 0.6 } });
      tl.to(arts, { rotation: 0, x: i => ['8%', '-60%', '-40%'][i], y: i => ['0%', '20%', '-90%'][i], scale: 0.9, duration: 1 })
        .to(arts, { opacity: 0, duration: 0.4 }, 1)
        .to(records, { opacity: 1, duration: 0.4 }, 1.05)
        .from(records.children, { x: -30, opacity: 0, stagger: 0.12, duration: 0.5 }, 1.05)
        .to(records, { opacity: 0, y: -40, duration: 0.5 }, 2.1)
        .to(result, { opacity: 1, y: 0, duration: 0.6 }, 2.2);
      ST.refresh();
      return () => { flow.classList.remove('is-pinned'); mark(-1); gsap.set([...arts, records, result, ...records.children], { clearProps: 'all' }); };
    });
  }

  // 4) Proces: linija se iscrtava kroz markere (vodoravno na desktopu, uspravno ispod 1100 px; CSS bira osu).
  //    Jednom, kad lista uđe u ekran, i uvek do kraja (--p: 1). Nije vezana za skrol (bez scrub-a), pa ne može da
  //    ostane delimično iscrtana kad sekcija stane u ekranu. end: 'max' → ako je stranica već ispod početka
  //    (reload, anchor link), onEnter se okida odmah pri kreiranju.
  document.querySelectorAll('[data-steps]').forEach(list => {
    const draw = gsap.fromTo(list, { '--p': 0 }, { '--p': 1, duration: 1.1, ease: 'power2.inOut', paused: true });
    ST.create({ trigger: list, start: 'top 85%', end: 'max', once: true, onEnter: () => draw.play() });
  });

  // 3) Studija: zavesa otvara film.
  document.querySelectorAll('.film').forEach(film => {
    gsap.to(film, { clipPath: 'inset(0% 0% 0% 0% round 18px)', ease: 'power2.out', scrollTrigger: { trigger: film, start: 'top 85%', end: 'top 35%', scrub: 0.5 } });
  });
})();

/* ---------- zbirna analitika bez kolačića i identifikatora ---------- */
(() => {
  const endpoint = 'https://api.barvis-studio.dev/v1/events';
  const lang = (document.documentElement.lang || 'sr').split('-')[0];
  const source = (() => {
    const tagged = new URLSearchParams(location.search).get('utm_source');
    let value = tagged;
    if (!value) { try { value = document.referrer ? new URL(document.referrer).hostname : 'direct'; } catch (_) { value = 'other'; } }
    if (value === location.hostname) value = 'direct';
    try {
      const saved = sessionStorage.getItem('barvis-source');
      if (!saved && value !== 'direct') sessionStorage.setItem('barvis-source', value);
      else if (saved) value = saved;
    } catch (_) {}
    return String(value || 'direct').toLowerCase().replace(/[^a-z0-9.-]/g, '').slice(0, 100) || 'direct';
  })();
  window.barvisSource = source;
  const track = event => {
    const body = JSON.stringify({ event, path: location.pathname, lang, source });
    fetch(endpoint, { method: 'POST', mode: 'cors', keepalive: true,
      headers: { 'Content-Type': 'application/json' }, body }).catch(() => {});
  };
  window.barvisTrack = track;
  (window.requestIdleCallback || (fn => setTimeout(fn, 500)))(() => track('pageview'));
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]'); if (!a) return;
    const href = a.getAttribute('href') || '';
    if (/^(mailto:|tel:)|wa\.me/.test(href)) return track('contact_click');
    if (/pokrenite-projekat|start-a-project|[?&]put=upit/.test(href)) return track('start_project');
    if (/\/procena\/|\/estimate\/|[?&]put=procena/.test(href)) track('estimate_start');
  });
})();
