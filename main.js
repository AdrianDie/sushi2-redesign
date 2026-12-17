// Mobilmeny
const drawer = document.querySelector('.drawer');
const burger = document.querySelector('.burger');
function setDrawer(open) {
  drawer.classList.toggle('open', open);
  burger.setAttribute('aria-expanded', open);
  document.body.style.overflow = open ? 'hidden' : '';
}
burger.addEventListener('click', () => setDrawer(true));
drawer.querySelector('.drawer-close').addEventListener('click', () => setDrawer(false));
drawer.querySelectorAll('nav a').forEach(a => a.addEventListener('click', () => setDrawer(false)));
document.addEventListener('keydown', e => { if (e.key === 'Escape') setDrawer(false); });

// Rolig fade-up ved scroll
const io = new IntersectionObserver(entries => {
  entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
}, { threshold: 0, rootMargin: '0px 0px -8% 0px' });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Dra-scroll i rettkarusellen (mus)
document.querySelectorAll('.rail').forEach(rail => {
  let down = false, startX = 0, startLeft = 0, moved = false;
  rail.addEventListener('pointerdown', e => {
    if (e.pointerType !== 'mouse') return;
    down = true; moved = false; startX = e.clientX; startLeft = rail.scrollLeft;
  });
  window.addEventListener('pointermove', e => {
    if (!down) return;
    const dx = e.clientX - startX;
    if (Math.abs(dx) > 5) { moved = true; rail.classList.add('dragging'); }
    rail.scrollLeft = startLeft - dx;
  });
  window.addEventListener('pointerup', () => { down = false; rail.classList.remove('dragging'); });
  rail.addEventListener('click', e => { if (moved) e.preventDefault(); }, true);
});

// Aktiv kategori i menyens navigasjon
const catLinks = document.querySelectorAll('.cat-nav a');
if (catLinks.length) {
  const map = new Map([...catLinks].map(a => [a.getAttribute('href').slice(1), a]));
  const cio = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      catLinks.forEach(a => a.classList.remove('active'));
      const a = map.get(e.target.id);
      if (a) { a.classList.add('active'); a.scrollIntoView({ block: 'nearest', inline: 'center', behavior: 'smooth' }); }
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  document.querySelectorAll('.menu-cat').forEach(s => cio.observe(s));
}

// Karusell: progresjonsstreker + piler
document.querySelectorAll('.rail').forEach(rail => {
  const foot = rail.nextElementSibling;
  if (!foot) return;
  const dotsBox = foot.querySelector('.rail-dots');
  const prev = foot.querySelector('.rail-prev'), next = foot.querySelector('.rail-next');
  if (!dotsBox || !prev || !next) return;
  const items = [...rail.children];
  const step = () => items[1] ? items[1].offsetLeft - items[0].offsetLeft : rail.clientWidth;
  let dots = [];
  function pages() { return Math.max(1, Math.ceil((rail.scrollWidth - rail.clientWidth) / step() - 0.05) + 1); }
  function build() {
    const n = pages();
    if (dots.length === n) return;
    dotsBox.innerHTML = '';
    dots = Array.from({ length: n }, (_, i) => {
      const b = document.createElement('button');
      b.type = 'button'; b.setAttribute('aria-label', 'Gå til rett ' + (i + 1));
      b.addEventListener('click', () => rail.scrollTo({ left: i * step(), behavior: 'smooth' }));
      dotsBox.appendChild(b); return b;
    });
  }
  function update() {
    build();
    const max = rail.scrollWidth - rail.clientWidth;
    const i = max <= 0 ? 0 : rail.scrollLeft >= max - 2 ? dots.length - 1 : Math.round(rail.scrollLeft / step());
    dots.forEach((d, k) => d.classList.toggle('on', k === Math.min(i, dots.length - 1)));
    prev.disabled = rail.scrollLeft <= 2;
    next.disabled = rail.scrollLeft >= max - 2;
  }
  prev.addEventListener('click', () => rail.scrollBy({ left: -step(), behavior: 'smooth' }));
  next.addEventListener('click', () => rail.scrollBy({ left: step(), behavior: 'smooth' }));
  rail.addEventListener('scroll', () => requestAnimationFrame(update), { passive: true });
  window.addEventListener('resize', update);
  update();
});
