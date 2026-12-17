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
