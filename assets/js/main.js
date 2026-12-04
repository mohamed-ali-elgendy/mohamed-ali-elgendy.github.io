/* Portfolio interactions: theme toggle, mobile menu, scroll reveal,
   active section highlighting and a screenshot lightbox. No dependencies. */
(function () {
  const root = document.documentElement;

  /* ---- theme ---- */
  const toggle = document.getElementById('themeToggle');
  const current = () => root.dataset.theme || (matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');
  if (toggle) {
    toggle.addEventListener('click', () => {
      const next = current() === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('theme', next); } catch (_) { /* storage may be blocked */ }
    });
  }

  /* ---- mobile menu ---- */
  const menuBtn = document.getElementById('menuBtn');
  const links = document.getElementById('navLinks');
  if (menuBtn && links) {
    const close = () => { links.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); };
    menuBtn.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', String(open));
    });
    links.addEventListener('click', (ev) => { if (ev.target.closest('a')) close(); });
    document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape') close(); });
  }

  /* ---- nav border on scroll ---- */
  const nav = document.querySelector('.nav');
  const onScroll = () => nav && nav.classList.toggle('scrolled', window.scrollY > 8);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---- reveal on scroll ---- */
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach((el) => io.observe(el));
  } else {
    items.forEach((el) => el.classList.add('in'));
  }

  /* ---- active link for sections (home nav + case-study table of contents) ---- */
  const tocLinks = [...document.querySelectorAll('.nav-links a[href^="#"], .toc a[href^="#"]')];
  const targets = tocLinks.map((a) => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window && targets.length) {
    const spy = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const id = '#' + en.target.id;
        tocLinks.forEach((a) => a.classList.toggle('active', a.getAttribute('href') === id));
      });
    }, { rootMargin: '-25% 0px -65% 0px' });
    targets.forEach((t) => spy.observe(t));
  }

  /* ---- lightbox ---- */
  const lb = document.getElementById('lightbox');
  const shots = [...document.querySelectorAll('img[data-lb]')];
  if (lb && shots.length) {
    const img = lb.querySelector('img');
    const cap = lb.querySelector('figcaption');
    let idx = 0, last = null;
    const show = (i) => {
      idx = (i + shots.length) % shots.length;
      img.src = shots[idx].currentSrc || shots[idx].src;
      img.alt = shots[idx].alt;
      cap.textContent = shots[idx].dataset.cap || '';
    };
    const open = (i) => { last = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus(); };
    const close = () => { lb.hidden = true; document.body.style.overflow = ''; if (last) last.focus(); };
    shots.forEach((s, i) => {
      s.tabIndex = 0;
      s.setAttribute('role', 'button');
      s.addEventListener('click', () => open(i));
      s.addEventListener('keydown', (ev) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); open(i); } });
    });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', () => show(idx - 1));
    lb.querySelector('.lb-next').addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', (ev) => { if (ev.target === lb) close(); });
    document.addEventListener('keydown', (ev) => {
      if (lb.hidden) return;
      if (ev.key === 'Escape') close();
      if (ev.key === 'ArrowRight') show(idx + 1);
      if (ev.key === 'ArrowLeft') show(idx - 1);
    });
  }
})();
