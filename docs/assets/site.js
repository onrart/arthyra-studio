// 3D telefonlar (CSS) ve ana sayfadaki WebGL logo. Betik çalışmazsa sayfa sabit görselleriyle eksiksiz kalır.
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

const stage = document.getElementById('sahne');
if (stage && !navigator.connection?.saveData) {
  const load = async () => {
    try {
      const { mount } = await import(new URL(stage.dataset.scene, document.baseURI));
      mount(stage, { still });
      stage.classList.add('live');
    } catch (error) {
      stage.querySelector('canvas')?.remove();
      console.info('3D sahne açılamadı, sabit görsel kullanılıyor.', error);
    }
  };
  // Zinciri bekletmeden hepsini birlikte indir; görsellerin (load olayı) bitmesi beklenmez.
  for (const file of ['three.module.min.js', 'three.core.min.js', 'logo-path.js']) {
    const link = document.createElement('link');
    link.rel = 'modulepreload';
    link.href = new URL('3d/' + file, import.meta.url);
    document.head.append(link);
  }
  load();
}

if (!still) for (const scene of document.querySelectorAll('.scene3d')) {
  const base = Number(scene.dataset.turn || -24);
  const now = { x: 8, y: base, l: 0.3 }, aim = { x: 0, y: 0 };
  let frame = 0, visible = false, last = 0;
  const queue = () => { if (!frame && visible) frame = requestAnimationFrame(step); };
  function step(time) {
    frame = 0;
    const ease = 1 - 0.9 ** Math.min((time - last) / 16.7, 3);
    last = time;
    const r = scene.getBoundingClientRect();
    const p = Math.max(-1, Math.min(1, (r.top + r.height / 2 - innerHeight / 2) / innerHeight));
    const to = { x: 7 + p * 10 + aim.x, y: base * (1 + p * 0.7) + aim.y, l: 1 - Math.min(Math.abs(p) * 1.1, 0.8) };
    let gap = 0;
    for (const k in now) { const d = to[k] - now[k]; now[k] += d * ease; gap += Math.abs(d); }
    scene.style.setProperty('--rx', now.x.toFixed(2) + 'deg');
    scene.style.setProperty('--ry', now.y.toFixed(2) + 'deg');
    scene.style.setProperty('--lift', now.l.toFixed(3));
    if (gap > 0.05) queue();
  }
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; queue(); }).observe(scene);
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue, { passive: true });
  const area = scene.closest('section') || scene;
  area.addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    aim.y = (e.clientX / innerWidth - 0.5) * 26;
    aim.x = (0.5 - e.clientY / innerHeight) * 14;
    queue();
  });
  area.addEventListener('pointerleave', () => { aim.x = aim.y = 0; queue(); });
}

// Açılır menü: dışına tıklayınca veya Escape ile kapanır.
const menu = document.querySelector('.menu');
if (menu) {
  document.addEventListener('click', (e) => { if (!menu.contains(e.target)) menu.open = false; });
  menu.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && menu.open) { menu.open = false; menu.querySelector('summary').focus(); }
  });
}
