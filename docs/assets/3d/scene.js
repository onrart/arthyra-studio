// Arthyra logosu, gerçek 3D: A ve halka iki ayrı bakır darbe. Önden bakınca logo, dönünce halka A'nın önünden dolanır.
import * as THREE from './three.module.min.js';
import paths from './logo-path.js';

const REST = { x: 0.1, y: -0.34 };
const FRAME = 1.5; // sahnede görünen kare alanın yarı kenarı

/** İki kenar eğrisi arasına yuvarlak kesitli gövde gerer. depth(s): darbenin öne/arkaya kıvrımı. */
function loft([e1, e2], depth, seg = 28) {
  const n = e1.length / 2, pos = [], idx = [], centers = [], len = [0];
  for (let i = 0; i < n; i++) centers.push([(e1[2 * i] + e2[2 * i]) / 2, (e1[2 * i + 1] + e2[2 * i + 1]) / 2]);
  for (let i = 1; i < n; i++) len.push(len[i - 1] + Math.hypot(centers[i][0] - centers[i - 1][0], centers[i][1] - centers[i - 1][1]));
  for (let i = 0; i < n; i++) {
    const [cx, cy] = centers[i], wx = e1[2 * i] - cx, wy = e1[2 * i + 1] - cy;
    const a = centers[Math.max(i - 1, 0)], b = centers[Math.min(i + 1, n - 1)];
    const tl = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1;
    const half = Math.abs(wx * (b[1] - a[1]) - wy * (b[0] - a[0])) / tl;
    const z = depth(len[i] / len[n - 1]), h = half * 0.62;
    for (let j = 0; j < seg; j++) {
      const t = (j / seg) * Math.PI * 2, c = Math.cos(t), s = Math.sin(t);
      const cc = Math.sign(c) * Math.abs(c) ** 0.85, ss = Math.sign(s) * Math.abs(s) ** 0.85;
      pos.push(cx + wx * cc, cy + wy * cc, z + h * ss);
      if (i < n - 1) {
        const p = i * seg + j, q = i * seg + ((j + 1) % seg);
        idx.push(p, q, p + seg, q, q + seg, p + seg);
      }
    }
  }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

/** Stüdyo ışığı: metalin yansıtacağı yumuşak paneller. */
function studio(renderer) {
  const s = new THREE.Scene();
  s.background = new THREE.Color(0x9a8d84);
  const panel = (w, h, x, y, z, color, power) => {
    const material = new THREE.MeshBasicMaterial({ color: new THREE.Color(color).multiplyScalar(power), side: THREE.DoubleSide });
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), material);
    m.position.set(x, y, z);
    m.lookAt(0, 0, 0);
    s.add(m);
  };
  panel(7, 3, -3, 6, 3, 0xffffff, 7);
  panel(2, 8, -7, 0, 2, 0xfff1e2, 4);
  panel(1.2, 7, 6, 1, 3, 0xffffff, 6);
  panel(9, 3, 0, -6, 2, 0xffc79a, 1.4);
  panel(5, 5, 1, 1, 9, 0xffe9d6, 0.9);
  const pm = new THREE.PMREMGenerator(renderer);
  const tex = pm.fromScene(s, 0.03).texture;
  pm.dispose();
  return tex;
}

export function mount(host, { still = false } = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.VSMShadowMap;
  host.append(renderer.domElement);

  const scene = new THREE.Scene();
  scene.environment = studio(renderer);
  const camera = new THREE.PerspectiveCamera(24, 1, 0.1, 40);

  const copper = new THREE.MeshStandardMaterial({ color: 0xf0a878, metalness: 1, roughness: 0.3, side: THREE.DoubleSide });
  const a = new THREE.Mesh(loft(paths.a, (s) => 0.12 * Math.cos(s * Math.PI * 1.3) - 0.1), copper);
  const ring = new THREE.Mesh(loft(paths.ring, (s) => 0.3 - (s < 0.32 ? 7.2 : 2.1) * (s - 0.32) ** 2), copper);
  for (const m of [a, ring]) m.castShadow = m.receiveShadow = true;
  const logo = new THREE.Group();
  logo.add(a, ring);
  scene.add(logo);

  const key = new THREE.DirectionalLight(0xfff4e8, 1.6);
  key.position.set(-2.6, 3.6, 5);
  key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  key.shadow.radius = 9;
  key.shadow.blurSamples = 20;
  key.shadow.bias = -0.0008;
  key.shadow.normalBias = 0.02;
  Object.assign(key.shadow.camera, { left: -2.6, right: 2.6, top: 2.6, bottom: -2.6, near: 1, far: 14 });
  scene.add(key);
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(14, 14), new THREE.ShadowMaterial({ color: 0x3a2114, opacity: 0.26 }));
  wall.position.z = -1.35;
  wall.receiveShadow = true;
  scene.add(wall);

  const draw = () => renderer.render(scene, camera);
  function resize() {
    const w = host.clientWidth, h = host.clientHeight;
    if (!w || !h) return;
    renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
    renderer.setSize(w, h);
    camera.aspect = w / h;
    camera.position.z = (FRAME * Math.max(1, h / w)) / Math.tan(THREE.MathUtils.degToRad(12));
    camera.updateProjectionMatrix();
    draw();
  }

  const cur = { ...REST }, aim = { x: 0, y: 0 }, spin = { x: 0, y: 0 };
  let drag = null, frame = 0, start = 0, last = 0, visible = true;
  const pose = () => logo.rotation.set(cur.x, cur.y, 0);
  const ease = (t) => 1 - (1 - t) ** 4;
  const queue = () => { if (!frame && visible && !document.hidden && !still) frame = requestAnimationFrame(tick); };

  function tick(now) {
    frame = 0;
    start ||= now;
    const dt = Math.min((now - (last || now)) / 16.7, 4); // 60 Hz kare birimi; hız ekran yenilemesinden bağımsız
    last = now;
    const t = (now - start) / 1000, k = ease(Math.min(t / 2.2, 1));
    if (!drag) { spin.x *= 0.95 ** dt; spin.y *= 0.95 ** dt; }
    const scroll = Math.min(scrollY / innerHeight, 1), f = 1 - (drag ? 0.65 : 0.91) ** dt;
    const tx = REST.x + aim.x + spin.x + Math.sin(t * 0.6) * 0.03 + scroll * 0.25;
    const ty = REST.y + aim.y + spin.y + Math.sin(t * 0.45) * 0.1 + scroll * 1.1 - (1 - k) * 2.2;
    cur.x += (tx - cur.x) * f;
    cur.y = t < 2.2 ? ty : cur.y + (ty - cur.y) * f;
    ring.rotation.y = (1 - k) * -3.6;
    logo.scale.setScalar(0.82 + 0.18 * k);
    pose();
    draw();
    queue();
  }

  const el = renderer.domElement;
  el.addEventListener('pointerdown', (e) => {
    host.classList.add('turned'); // ipucu artık gerekmez
    drag = { x: e.clientX, y: e.clientY, sx: spin.x, sy: spin.y };
    el.setPointerCapture(e.pointerId);
  });
  el.addEventListener('pointermove', (e) => {
    if (!drag) return;
    spin.y = drag.sy + (e.clientX - drag.x) * 0.009;
    spin.x = Math.max(-0.9, Math.min(0.9, drag.sx + (e.clientY - drag.y) * 0.006));
    if (still) { cur.x = REST.x + spin.x; cur.y = REST.y + spin.y; pose(); draw(); }
  });
  for (const type of ['pointerup', 'pointercancel']) el.addEventListener(type, () => { drag = null; });
  if (!still) addEventListener('pointermove', (e) => {
    if (e.pointerType !== 'mouse') return;
    aim.y = (e.clientX / innerWidth - 0.5) * 0.5;
    aim.x = (e.clientY / innerHeight - 0.5) * 0.25;
  }, { passive: true });
  document.addEventListener('visibilitychange', queue);
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; queue(); }).observe(host);
  new ResizeObserver(resize).observe(host);

  pose();
  resize();
}
