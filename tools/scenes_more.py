"""More tutorial scenes (imported by shots.py). Each is the body of an async function run in the app,
with the helpers from shots.js as H; SKETCH is the shared board drawing."""


def scenes(SKETCH):
    return {
        # ---- Pen and colours
        'pen-dash': SKETCH + r'''
  H.stroke([[470, 470], [700, 470]], { color: '#007aff', width: 5, smooth: false, dash: 'dashed' });
  H.stroke([[470, 510], [700, 510]], { color: '#ff3b30', width: 5, smooth: false, dash: 'dotted' });
  H.redraw();
  H.$('#btn-dash').click(); await H.sleep(350);
  H.ring('#dash-menu', 8, 18);
  const r = H.rect('#dash-menu');
  H.arrow([r.x + r.w + 170, r.y + r.h + 50], '#dash-menu', 0.25);
''',
        'pen-mixer': SKETCH + r'''
  H.$('#btn-custom').click(); await H.sleep(450);
  H.ring('#picker', 8, 19);
  const r = H.rect('#picker');
  H.arrow([r.x - 170, r.y + 60], '#picker', -0.25);
''',
        'pen-pressure': r'''
  const press = (n) => Array.from({ length: n }, (_, i) => Math.sin((i / (n - 1)) * Math.PI) * 0.95 + 0.05);
  for (let k = 0; k < 3; k++) {
    const pts = []; for (let i = 0; i <= 40; i++) pts.push([120 + i * 18, 190 + k * 110 + Math.sin(i / 4) * 30]);
    H.stroke(pts, { width: 18, color: ['#111111', '#007aff', '#ff3b30'][k] === '#111111' ? H.ink() : ['#111111', '#007aff', '#ff3b30'][k] });
    H.A().doc.strokes[H.A().doc.strokes.length - 1].press = press(41);
  }
  H.redraw();
  await H.menu('settings'); await H.sleep(300);
  const row = H.$('#lbl-pressure').closest('.row'); row.scrollIntoView({ block: 'center' }); await H.sleep(300);
  H.ring(row, 6, 20);
  const r = H.rect(row);
  H.arrow([r.x - 150, r.y - 90], row, 0.25);
''',
        # ---- Highlighter, eraser, laser
        'hl-highlight': r'''
  H.text(140, 120, 'Photosynthesis', { size: 50 });
  H.text(150, 210, 'light + water + CO₂', { size: 34 });
  H.text(150, 270, '→ sugar + oxygen', { size: 34 });
  H.text(150, 330, 'happens in the leaves', { size: 34 });
  H.redraw(); await H.sleep(100);
  const z = H.A().view.zoom;
  H.A().doc.strokes.unshift({ tool: 'pen', hl: true, color: '#ffee00', width: 34, opacity: 0.5, smooth: false, closed: false, points: [140, 236, 450, 236] });
  H.A().doc.strokes.unshift({ tool: 'pen', hl: true, color: '#2bff88', width: 34, opacity: 0.5, smooth: false, closed: false, points: [140, 296, 420, 296] });
  H.redraw();
  H.$('.tool[data-tool="highlighter"]').click(); await H.sleep(300);
  H.ring('.tool[data-tool="highlighter"]', 9, 21);
  H.ring('#swatches', 8, 22);
  const p = H.centre('.tool[data-tool="highlighter"]');
  H.arrow([p[0] - 130, p[1] - 170], '.tool[data-tool="highlighter"]', 0.2);
''',
        'hl-eraser': SKETCH + r'''
  H.A().doc.strokes.push({ tool: 'eraser', width: 34, opacity: 1, smooth: true, closed: false, points: [590, 160, 640, 220, 700, 250, 780, 260] });
  H.redraw();
  H.$('.tool[data-tool="eraser"]').click(); await H.sleep(300);
  H.ring('.tool[data-tool="eraser"]', 9, 23);
  H.ring('#sl-size', 8, 24);
  const p = H.centre('.tool[data-tool="eraser"]');
  H.arrow([p[0] + 150, p[1] - 160], '.tool[data-tool="eraser"]', -0.25);
''',
        'hl-laser': SKETCH + r'''
  H.$('.tool[data-tool="laser"]').click(); await H.sleep(200);
  let t = 0;
  window.__laser = setInterval(() => {
    t += 0.09;
    const x = 520 + Math.cos(t) * 150, y = 330 + Math.sin(2 * t) * 70;
    H.$('#canvas').dispatchEvent(new PointerEvent('pointermove', { bubbles: true, clientX: x, clientY: y, pointerId: 1, pointerType: 'mouse', buttons: 0, isPrimary: true }));
  }, 16);
  await H.sleep(900);
  H.ring('.tool[data-tool="laser"]', 9, 25);
  const p = H.centre('.tool[data-tool="laser"]');
  H.arrow([p[0] + 160, p[1] - 150], '.tool[data-tool="laser"]', -0.25);
''',
        # ---- Shapes: recolour
        'shapes-recolour': r'''
  H.stroke([[160, 260], [380, 200], [600, 280], [820, 210]], { color: '#007aff', width: 8, dash: 'dashed' });
  H.text(170, 120, 'Route', { size: 46 });
  H.redraw(); await H.sleep(200);
  const sw = document.querySelectorAll('#swatches .swatch')[2];
  const b = H.$('#drop-blob'); b.style.setProperty('--c', sw.dataset.color);
  b.style.transform = 'translate3d(600px, 278px, 0)'; b.classList.add('on'); await H.sleep(350);
  H.ring(sw, 9, 26);
  const s = H.centre(sw);
  H.arrow([s[0] + 20, s[1] - 26], [596, 306], -0.3);
''',
        # ---- Selecting
        'sel-lasso': SKETCH + r'''
  H.$('.tool[data-tool="select"]').click(); await H.sleep(150);
  const pts = []; for (let i = 0; i <= 40; i++) { const a = (i / 40) * Math.PI * 1.9 + 0.3; pts.push([290 + Math.cos(a) * 225, 200 + Math.sin(a) * 140]); }
  H.pointer('pointerdown', pts[0][0], pts[0][1]);
  for (const [x, y] of pts.slice(1)) { await H.sleep(8); H.pointer('pointermove', x, y); }
  await H.sleep(200);
  H.ring('.tool[data-tool="select"]', 9, 27);
  const p = H.centre('.tool[data-tool="select"]');
  H.arrow([p[0] + 170, p[1] - 160], '.tool[data-tool="select"]', -0.25);
''',
        'sel-handles': r'''
  H.circle(470, 290, 110, { color: '#ff9500', width: 7 });
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(580, 290); await H.sleep(500);
  const b = WB.boundsOf([...H.A().selection][0]), v = H.A().view, z = v.zoom;
  const x0 = v.x + b.x0 * z, y0 = v.y + b.y0 * z, x1 = v.x + b.x1 * z, y1 = v.y + b.y1 * z;
  H.ring([(x0 + x1) / 2 - 14, y0 - 54, 28, 28], 10, 28);
  H.ring([x1 - 6, y1 - 6, 20, 20], 10, 29);
  H.arrow([x1 + 170, y0 - 40], [(x0 + x1) / 2 + 30, y0 - 42], 0.2);
''',
        'sel-bar': SKETCH + r'''
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(788, 210); await H.sleep(500);
  H.ring('#sel-bar', 8, 30);
  const r = H.rect('#sel-bar');
  H.arrow([r.x + r.w + 120, r.y + r.h + 120], '#sel-bar', -0.25);
''',
        # ---- Scratch out and undo
        'scratch-out': r'''
  H.text(160, 130, 'Shopping list', { size: 46 });
  H.text(170, 220, '• bread', { size: 34 });
  H.text(170, 280, '• milk', { size: 34 });
  H.text(170, 340, '• tomatos', { size: 34 });
  const z = []; for (let i = 0; i <= 14; i++) z.push([182 + i * 12, 360 + (i % 2 ? -26 : 22)]);
  H.stroke(z, { color: '#ff3b30', width: 4, smooth: false });
  H.redraw(); H.toast('Scratched out', 'Undo'); await H.sleep(300);
  H.ring([175, 325, 175, 70], 8, 31);
  H.ring('#toast', 8, 32);
  const r = H.rect('#toast');
  H.arrow([r.x + r.w + 150, r.y - 120], '#toast', -0.25);
''',
        'undo': SKETCH + r'''
  H.pointer('pointerdown', 470, 520); for (let i = 1; i < 8; i++) { await H.sleep(10); H.pointer('pointermove', 470 + i * 25, 520 + Math.sin(i) * 10); } H.pointer('pointerup', 645, 520);
  await H.sleep(400);
  H.ring('#btn-undo', 6, 33); H.ring('#btn-redo', 6, 34);
  const r = H.rect('#btn-undo');
  H.arrow([r.x - 170, r.y + 140], '#btn-undo', 0.25);
''',
        # ---- Text and handwriting
        'text-type': SKETCH + r'''
  H.$('.tool[data-tool="text"]').click(); await H.sleep(150);
  await H.tap(470, 470); await H.sleep(300);
  const ta = H.$('#text-edit'); ta.value = 'Meeting at 3 pm'; ta.dispatchEvent(new Event('input', { bubbles: true })); await H.sleep(300);
  H.ring('#text-bar', 8, 35);
  const r = H.rect('#text-bar');
  H.arrow([r.x + r.w + 150, r.y - 80], '#text-bar', -0.25);
''',
        # ---- Pictures and stickers
        'pic-import': SKETCH + r'''
  await H.menu();
  H.ring('[data-act="import"]', 6, 37);
  const r = H.rect('[data-act="import"]');
  H.arrow([r.x + r.w + 190, r.y + 40], '[data-act="import"]', 0.25);
''',
        'pic-edit': r'''
  const cv = document.createElement('canvas'); cv.width = 840; cv.height = 560; const g = cv.getContext('2d');
  let gr = g.createLinearGradient(0, 0, 0, 560); gr.addColorStop(0, '#7ec8ff'); gr.addColorStop(1, '#d8f0ff'); g.fillStyle = gr; g.fillRect(0, 0, 840, 560);
  g.fillStyle = '#ffd34d'; g.beginPath(); g.arc(640, 150, 70, 0, 7); g.fill();
  g.fillStyle = '#5fbf5f'; g.beginPath(); g.moveTo(0, 420); g.quadraticCurveTo(220, 300, 460, 410); g.quadraticCurveTo(650, 330, 840, 400); g.lineTo(840, 560); g.lineTo(0, 560); g.fill();
  g.fillStyle = '#3c9a46'; g.beginPath(); g.moveTo(0, 480); g.quadraticCurveTo(300, 400, 840, 500); g.lineTo(840, 560); g.lineTo(0, 560); g.fill();
  const src = cv.toDataURL('image/jpeg', 0.9);
  H.A().doc.strokes.push({ tool: 'image', x: 280, y: 150, w: 420, h: 280, rot: 0.08, opacity: 1, src, width: 0 });
  await WB.loadImages(H.A().doc.strokes); H.redraw(); await H.sleep(200);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(490, 290); await H.sleep(500);
  H.ring([260, 100, 460, 370], 16, 38);
  H.arrow([840, 140], [720, 200], 0.2);
''',
        'sticker': SKETCH + r'''
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(788, 210); await H.sleep(500);
  H.ring('#sel-sticker', 6, 39);
  H.ring('#btn-sticker', 8, 40);
  const r = H.rect('#sel-sticker');
  H.arrow([r.x + r.w + 140, r.y + 150], '#sel-sticker', 0.25);
''',
        # ---- Shapes: vector lines
        'shapes-vector': r'''
  H.circle(470, 250, 105, { color: '#007aff', width: 7 });
  const s = H.A().doc.strokes[H.A().doc.strokes.length - 1], v = WB.vec.fromStroke(s);
  // Pull the right-hand point out into a corner, so the circle becomes a drop.
  const b = v.bez, z = H.A().view.zoom, w = (x, y) => [(x - H.A().view.x) / z, (y - H.A().view.y) / z];
  [b[0], b[1]] = w(630, 250); [b[2], b[3]] = w(585, 165); [b[4], b[5]] = w(585, 335); v.brk[0] = 1;
  WB.vec.set(s, b, v.brk);
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(365, 250); await H.sleep(500);
  await H.tap(630, 250); await H.sleep(500);
  H.ring([616, 236, 28, 28], 8, 41);
  H.ring([571, 151, 28, 28], 8, 42);
  H.arrow([820, 120], [646, 228], 0.2);
''',
        'shapes-vectorize': r'''
  const pts = [], C = [[330, 200], [610, 212], [600, 400], [338, 392], [334, 208]];
  for (let k = 0; k < 4; k++) for (let j = 0; j < 14; j++) { const t = j / 14; pts.push([C[k][0] + (C[k + 1][0] - C[k][0]) * t + Math.sin(j * 1.3 + k) * 4, C[k][1] + (C[k + 1][1] - C[k][1]) * t + Math.cos(j * 1.7 + k) * 4]); }
  pts.push(C[4]);
  H.stroke(pts, { color: '#ff9500', width: 6 });
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(330 + 140 * 0, 300); await H.sleep(500);
  H.ring('#ss-vector', 8, 43);
  const r = H.rect('#ss-vector');
  H.arrow([r.x + r.w + 230, r.y - 40], '#ss-vector', -0.2);
''',
        'sticker-charts': r'''
  const ink = H.ink(), items = WB.builtins.tree(ink).flatMap((c) => c.items);
  const put = (key, x, y) => {
    const d = WB.parse(items.find((it) => it.key === key).make()), bb = WB.contentBounds(d.strokes), v = H.A().view, z = v.zoom;
    const dx = (x - v.x) / z - bb.x, dy = (y - v.y) / z - bb.y;   // (x, y): where its top left goes on the screen
    for (const o of d.strokes) {
      if (o.tool === 'text') { o.x += dx; o.y += dy; }
      else for (let i = 0; i < o.points.length; i += 2) { o.points[i] += dx; o.points[i + 1] += dy; }
      delete o._b; delete o._fb; delete o._path;   // (measured where it was made)
      H.A().doc.strokes.push(o);
    }
  };
  put('bode-p-gain', 130, 100);
  put('bode-p-phase', 130, 345);
  put('smith-z', 560, 95);
  H.redraw(); await H.sleep(300);
  H.ring('#btn-sticker', 8, 44);
  const p = H.centre('#btn-sticker');
  H.arrow([p[0] + 150, p[1] - 110], '#btn-sticker', 0.25);
''',
        # ---- PDFs and sheets: pages
        'pdf-pages': r'''
  const A = H.A();
  A.doc.pages = [{ x: 0, y: -896, w: 559.37, h: 793.7 }, { x: 0, y: 0, w: 559.37, h: 793.7 }];
  const z = 0.6; A.view.zoom = z; A.view.x = 512 - 280 * z; A.view.y = 340 + 499 * z; A.invalidate(); await H.sleep(400);
  H.text(...[A.view.x + 40 * A.view.zoom, A.view.y + 40 * A.view.zoom], 'Notes', { size: 60 * A.view.zoom });
  H.redraw(); await H.sleep(400);
  H.ring('#page-add-top', 5, 41); H.ring('#page-del-top', 5, 42);
  const p = H.centre('#page-del-top');
  H.arrow([p[0] + 190, p[1] + 60], '#page-del-top', -0.25);
''',
        # ---- Gallery and files
        'save-file': SKETCH + r'''
  await H.menu();
  H.ring('[data-act="save-to"]', 6, 43);
  H.ring('[data-act="open"]', 6, 44);
  const r = H.rect('[data-act="save-to"]');
  H.arrow([r.x + r.w + 190, r.y + 20], '[data-act="save-to"]', 0.2);
''',
        # ---- Export and share
        'export-pattern': SKETCH + r'''
  await H.menu('export'); await H.sleep(300);
  H.$('#exp-pattern').click(); await H.sleep(200);
  H.ring('#exp-pattern-block', 6, 45);
  const r = H.rect('#exp-pattern-block');
  H.arrow([r.x + r.w + 110, r.y - 80], '#exp-pattern-block', -0.3);
''',
        'open-link': SKETCH + r'''
  await H.menu('open-link'); await H.sleep(400);
  const i = H.$('#open-link-input'); i.value = 'https://citromoseper.github.io/Whiteboard/#b=Y-T1SU0uKS1K…';
  H.ring(i, 6, 46);
  H.ring('#open-link-go', 6, 47);
  const r = H.rect('#open-link-go');
  H.arrow([r.x + r.w + 110, r.y + 110], '#open-link-go', 0.25);
''',
        # ---- Settings
        'set-theme': SKETCH + r'''
  await H.menu('settings'); await H.sleep(300);
  H.ring('[data-seg="theme"]', 6, 48);
  H.ring('[data-seg="canvas"]', 6, 49);
  const r = H.rect('[data-seg="canvas"]');
  H.arrow([r.x - 130, r.y + 150], '[data-seg="canvas"]', -0.25);
''',
        'set-pattern': SKETCH + r'''
  H.$('#board').dataset.grid = 'ruled';
  await H.menu('settings'); await H.sleep(300);
  H.$('[data-seg="grid"] [data-value="ruled"]').click();
  const seg = H.$('[data-seg="grid"]'); seg.scrollIntoView({ block: 'center' }); await H.sleep(300);
  H.ring(seg, 6, 50);
  const r = H.rect(seg);
  H.arrow([r.x - 140, r.y - 110], seg, 0.25);
''',
        'set-lang': SKETCH + r'''
  await H.menu('settings'); await H.sleep(300);
  H.$('#lang-btn').click(); await H.sleep(350);
  H.ring('#lang-menu', 6, 51);
  const r = H.rect('#lang-menu');
  H.arrow([r.x - 150, r.y + 60], '#lang-menu', -0.25);
''',
        # ---- AI (bring your own key)
        'ai-key': SKETCH + r'''
  await H.menu('settings'); await H.sleep(300);
  H.$('#ai-key').value = 'just-a-picture-not-a-real-key';
  H.$('#ai-title').scrollIntoView({ block: 'start' }); await H.sleep(350);
  const row = H.$('#ai-key').closest('.row');
  H.ring(row, 6, 60);
  H.ring('#ai-provider', 5, 61);
  const r = H.rect(row);
  H.arrow([r.x - 160, r.y + r.h + 90], row, -0.25);
''',
        'ai-tidy': r'''
  H.text(150, 130, 'Area of a circle', { size: 40 });
  H.text(170, 215, 'A = π · r²', { size: 50 });
  H.text(170, 300, '(x + 1) / 2 = √9', { size: 46 });
  H.redraw(); await H.sleep(200);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  const loop = [[120, 110], [560, 100], [600, 260], [560, 400], [130, 410], [100, 250], [120, 110]];
  H.pointer('pointerdown', ...loop[0]);
  for (let i = 1; i < loop.length; i++) for (let k = 1; k <= 8; k++) {
    const a = loop[i - 1], b = loop[i];
    H.pointer('pointermove', a[0] + (b[0] - a[0]) * k / 8, a[1] + (b[1] - a[1]) * k / 8);
  }
  H.pointer('pointerup', ...loop[loop.length - 1]); await H.sleep(400);
  H.$('#sel-ai').click(); await H.sleep(400);
  H.ring('#sel-ai', 6, 62);
  H.ring('[data-ai="tidy"]', 6, 63);
  const r = H.rect('[data-ai="tidy"]');
  H.arrow([r.x + r.w + 190, r.y + 170], [r.x + r.w + 18, r.y + r.h / 2 + 4], -0.3);
''',
        'ai-solve': r'''
  H.text(170, 120, '2x + 3 = 7', { size: 56 });
  const A = H.A();
  A.doc.strokes.push({ tool: 'text', x: 175, y: 215, rot: 0, font: 'hand', size: 40, color: '#007aff', opacity: 1, width: 0, math: true,
    text: '$2x = 7 - 3$\n$2x = 4$\n$x = \\frac{4}{2}$\n$x = 2$  ✓' });
  H.redraw(); await H.sleep(200);
  H.toast('Solved, and the answer checks out', 'Undo');
  H.ring([165, 205, 290, 270], 12, 64);
  H.arrow([640, 260], [480, 330], -0.25);
''',
        'ai-plot': r'''
  const A = H.A();
  A.doc.strokes.push({ tool: 'plot', x: 150, y: 70, w: 640, h: 380, rot: 0, opacity: 1, width: 0, cx: 0, cy: 0, span: 20,
    fns: [{ src: 'f(x) = sin(x)', color: '#c74440' }, { src: 'y = x^2/4 - 2', color: '#2d70b3' }] });
  H.redraw(); await H.sleep(200);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(100);
  await H.tap(600, 300); await H.sleep(300);
  H.$('#pb-explore').click(); await H.sleep(400);
  H.ring('#pb-explore', 6, 65);
  H.ring('#pb-edit', 6, 66);
  const r = H.rect('#pb-explore');
  H.arrow([r.x + r.w + 160, r.y + 40], '#pb-explore', 0.25);
''',
        # ---- Live boards (the meeting points are left out: the status shown is set by hand)
        'live-share': LIVE + SKETCH + r'''
  await H.menu('share'); await H.sleep(900);
  live(1);
  { const i = H.$('#share-link'); i.value = i.value.replace(location.origin + location.pathname, 'https://citromoseper.github.io/Whiteboard/'); }
  H.$('#live-qr').innerHTML = WB.qrSvg('https://citromoseper.github.io/Whiteboard/#r=' + H.$('#live-code').textContent, 3);
  H.ring('#live-box', 6, 71);
  const r = H.rect('#live-box');
  H.arrow([r.x + r.w + 110, r.y - 70], [r.x + r.w + 12, r.y + 18], -0.3);
''',
        'live-pointers': LIVE + SKETCH + r'''
  await H.menu('share'); await H.sleep(700);
  H.$('#share [data-close]').click(); await H.sleep(300);
  // A friend's line and pointer (green), and mine (red).
  H.stroke([[150, 380], [210, 352], [270, 392], [330, 350], [390, 388], [440, 360]], { color: '#34c759', width: 5 });
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="laser"]').click(); await H.sleep(100);
  H.pointer('pointermove', 600, 300, { buttons: 0 }); await H.sleep(30); H.pointer('pointermove', 612, 296, { buttons: 0 });
  const friend = document.createElement('div');
  friend.className = 'laser on'; friend.style.setProperty('--lc', '#34c759'); friend.style.transform = 'translate3d(452px, 356px, 0)';
  friend.dataset.name = 'Ben';
  document.body.appendChild(friend);
  live(1);
  H.toast(WB.t('tLiveJoined'));
  H.ring('#live-pill', 6, 72);
  const r = H.rect('#live-pill');
  H.arrow([r.x + r.w + 150, r.y + 110], '#live-pill', 0.3);
''',
        'live-people': LIVE + SKETCH + r'''
  await H.menu('share'); await H.sleep(700);
  H.$('#share [data-close]').click(); await H.sleep(300);
  WB.live.setName('Anna');
  live(2);
  H.$('#live-pill').click(); await H.sleep(400);
  // The others (no one is really connected here): Ben, and someone without a name yet.
  const add = (color, name) => {
    const li = document.createElement('li'), dot = document.createElement('i'), n = document.createElement('span');
    dot.style.background = color; n.className = 'pp-name'; n.textContent = name;
    li.append(dot, n); H.$('#people-list').appendChild(li);
  };
  add('#34c759', 'Ben'); add('#007aff', WB.t('peopleGuest', { n: 3 }));
  H.ring('#people-list li.me', 4, 74);
  const r = H.rect('#people-list li.me');
  H.arrow([r.x + r.w + 170, r.y + 120], [r.x + r.w + 10, r.y + r.h / 2], 0.3);
''',
        'live-turn': r'''
  await H.menu('settings'); await H.sleep(300);
  H.$('#turn-url').value = 'turn:turn.example.com:3478';
  const g = H.$('#turn-url').closest('.group');
  g.previousElementSibling.scrollIntoView({ block: 'start' }); await H.sleep(350);
  H.ring(H.$('#turn-url').closest('.row'), 6, 73);
  const r = H.rect(H.$('#turn-url').closest('.row'));
  H.arrow([r.x - 150, r.y + r.h + 90], [r.x - 8, r.y + r.h / 2], -0.25);
''',
        # ---- Getting started: the dock and the sliders moved to other edges
        'start-layout': SKETCH + r'''
  H.A().settings.dockEdge = 'left'; H.A().settings.sideEdge = 'bottom';
  dispatchEvent(new Event('resize')); await H.sleep(500);
  H.ring('#dock', 8, 90);
  H.ring('#side', 8, 91);
  const d = H.rect('#dock'), s = H.rect('#side');
  H.arrow([d.x + d.w + 200, d.y + d.h - 90], '#dock', 0.2);
  H.arrow([s.x + s.w + 170, s.y - 110], '#side', -0.25);
''',
        # ---- Study buddy
        'buddy-open': SKETCH + BUDDY + r'''
  H.ring('#buddy', 6, 92);
  const r = H.rect('#buddy');
  H.arrow([r.x - 60, r.y + r.h + 40 > innerHeight - 10 ? r.y - 150 : r.y + r.h + 40], '#buddy', 0.25);
''',
        'buddy-answer': BUDDY + r'''
  H.text(110, 120, '3x − 4 = 11', { size: 54 });
  H.redraw(); await H.sleep(200);
  WB.ai.chat = async () => JSON.stringify({ work: '', board: false,
    reply: 'Get the [3x](#t1) on its own first: add 4 to both sides. What does the right side become?',
    actions: [{ do: 'point', at: 't1' }, { do: 'write', id: 'n1', text: '$3x - 4 + 4 = 11 + 4$', at: 't1', side: 'below' }] });
  const inp = H.$('#bp-input'); inp.value = 'How do I start?'; inp.dispatchEvent(new Event('input'));
  H.$('#bp-form').requestSubmit(); await H.sleep(5200);
  const msg = [...document.querySelectorAll('#bp-log .bp-msg.pip')].pop();
  H.ring(msg, 6, 93);
  const r = H.rect(msg);
  H.arrow([r.x - 170, r.y + r.h + 70], msg, -0.25);
''',
        'buddy-drop': BUDDY + r'''
  H.text(100, 130, 'Find the area:', { size: 38 });
  H.circle(250, 300, 80, { color: '#007aff', width: 6 });
  H.stroke([[250, 300], [330, 300]], { width: 4, smooth: false });
  H.text(266, 250, '3 cm', { size: 24 });
  H.redraw(); await H.sleep(200);
  H.$('#buddy').click(); await H.sleep(500);                    // (its chat closed first)
  await dragNova(250, 310);
  await H.sleep(1600);
  H.ring('.bp-focus', 6, 94);
  const r = H.rect('.bp-focus');
  H.arrow([r.x - 150, r.y - 60], '.bp-focus', 0.25);
''',
        # ---- Boards inside boards
        'hier-make': HIER + r'''
  H.text(110, 80, 'Physics course', { size: 48 });
  H.text(120, 150, 'one board per topic', { size: 28 });
  H.stroke(roundRect(380, 250, 300, 180, 22), { color: '#007aff', width: 5, smooth: false, closed: true });
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(80);
  await H.tap(530, 250); await H.sleep(500);
  H.ring('#ss-mkhier', 8, 101);
  const r = H.rect('#ss-mkhier');
  H.arrow([r.x + r.w + 170, r.y - 80], '#ss-mkhier', -0.25);
''',
        'hier-dialog': HIER + r'''
  H.text(110, 80, 'Physics course', { size: 48 });
  H.stroke(roundRect(380, 250, 300, 180, 22), { color: '#007aff', width: 5, smooth: false, closed: true });
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(80);
  await H.tap(530, 250); await H.sleep(400);
  H.$('#ss-mkhier').click(); await H.sleep(600);
  H.ring('#sheet-board-block .group', 6, 102);
  const r = H.rect('#sheet-board-block .group');
  H.arrow([r.x + r.w + 120, r.y + r.h + 110], [r.x + r.w - 40, r.y + r.h + 4], 0.3);
''',
        'hier-note': HIER + r'''
  H.text(90, 70, 'Physics course', { size: 44 });
  const a = await makeItem(110, 180, 300, 210, { name: 'Waves', color: '#ff9500' });
  const b = await makeItem(560, 180, 300, 210, { name: 'Optics', color: '#007aff', fill: '#d4e8ff' });
  const wave = []; for (let i = 0; i <= 48; i++) wave.push([140 + i * 5, 290 + Math.sin(i / 4) * 26]);
  H.stroke(wave, { color: '#ff3b30', width: 4 }); onIt(a);
  H.text(150, 330, 'v = f · λ', { size: 30, color: '#111111' }); onIt(a);
  H.circle(710, 300, 46, { color: '#007aff', width: 4, ry: 0.35 }); onIt(b);
  H.stroke([[600, 270], [710, 300], [820, 330]], { color: '#111111', width: 3, smooth: false }); onIt(b);
  H.stroke([[600, 330], [710, 300], [820, 270]], { color: '#111111', width: 3, smooth: false }); onIt(b);
  turn(a, -0.09);
  H.redraw(); await H.sleep(200);
  const q = WB.boundsOf(a), v = H.A().view, z = v.zoom;
  H.ring([q.x0 * z + v.x, q.y0 * z + v.y, (q.x1 - q.x0) * z, (q.y1 - q.y0) * z], 10, 103);
  H.arrow([300, 560], [q.x0 * z + v.x + 160, q.y1 * z + v.y + 14], -0.3);
''',
        'hier-enter': HIER + r'''
  H.text(90, 70, 'Physics course', { size: 44 });
  const a = await makeItem(330, 150, 330, 220, { name: 'Waves', color: '#ff9500' });
  const wave = []; for (let i = 0; i <= 52; i++) wave.push([360 + i * 5, 270 + Math.sin(i / 4) * 26]);
  H.stroke(wave, { color: '#ff3b30', width: 4 }); onIt(a);
  H.redraw(); await H.sleep(150);
  H.$('.tool[data-tool="select"]').click(); await H.sleep(80);
  await H.tap(620, 340); await H.sleep(500);
  H.ring('#ss-enter', 8, 104);
  const r = H.rect('#ss-enter');
  H.arrow([r.x + r.w + 160, r.y + 100], '#ss-enter', 0.25);
''',
        'hier-nav': HIER + r'''
  const a = await makeItem(330, 150, 330, 220, { name: 'Waves', color: '#ff9500' });
  H.A().enterHier(a); await H.sleep(300);
  H.text(110, 90, 'Waves', { size: 46 });
  const wave = []; for (let i = 0; i <= 60; i++) wave.push([110 + i * 5, 210 + Math.sin(i / 4) * 30]);
  H.stroke(wave, { color: '#ff3b30', width: 4 });
  await makeItem(520, 170, 200, 150, { name: 'Exercise 1', color: '#34c759', fill: '#d9f7df', sheet: true });
  await makeItem(520, 360, 200, 150, { name: 'Lab notes', color: '#af52de', fill: '#f0e0fb' });
  H.redraw(); await H.sleep(200);
  H.$('#nav-path').click(); await H.sleep(500);
  H.ring('#nav-menu', 8, 105);
  H.ring('#nav-up', 6, 106);
  const r = H.rect('#nav-menu');
  H.arrow([r.x + 30, r.y + r.h + 170], [r.x + r.w * 0.35, r.y + r.h + 14], 0.2);
''',
        'hier-export': HIER + r'''
  H.text(90, 70, 'Physics course', { size: 44 });
  const a = await makeItem(110, 180, 300, 210, { name: 'Waves', color: '#ff9500' });
  const b = await makeItem(560, 180, 300, 210, { name: 'Optics', color: '#007aff', fill: '#d4e8ff', sheet: true });
  const pen = (pts) => ({ tool: 'pen', color: '#ff3b30', width: 4, opacity: 1, smooth: true, closed: false, points: pts.flat() });
  a.hier.doc.strokes.push(pen([[0, 0], [80, 40], [160, 0], [240, 40]]));
  b.hier.doc.strokes.push(pen([[60, 60], [300, 120]]));
  H.redraw();
  await H.menu('export'); await H.sleep(300);
  H.$('[data-seg="format"] [data-value="pdf"]').click(); await H.sleep(300);
  H.$('#exp-hier-block').scrollIntoView({ block: 'center' }); await H.sleep(300);
  H.ring('#exp-hier-block .group', 6, 107);
  const r = H.rect('#exp-hier-block .group');
  H.arrow([r.x - 170, r.y + r.h + 60], [r.x - 10, r.y + r.h * 0.7], -0.25);
''',
        'buddy-park': SKETCH + BUDDY + r'''
  H.$('#buddy').click(); await H.sleep(500);
  await dragNova(-40, 560);
  await H.sleep(900);
  H.ring('#buddy', 6, 95);
  const r = H.rect('#buddy');
  H.arrow([r.x + r.w + 180, r.y - 90], '#buddy', -0.25);
''',
    }


# Boards inside boards: makeItem(x, y, w, h, { name, color, fill, sheet }) draws a rounded box on the
# screen and makes it a hierarchical item with the app's own buttons; onIt(item) puts the object
# drawn last on it; turn(item, angle) turns it with what lies on it.
HIER = r'''
  H.A().doc.title = 'Physics course'; H.$('#doc-title').value = 'Physics course';
  const roundRect = (x, y, w, h, r) => {
    const p = [], c = [[x + w - r, y + r, -Math.PI / 2], [x + w - r, y + h - r, 0], [x + r, y + h - r, Math.PI / 2], [x + r, y + r, Math.PI]];
    for (const [cx, cy, a0] of c) for (let i = 0; i <= 8; i++) { const a = a0 + (i / 8) * Math.PI / 2; p.push([cx + Math.cos(a) * r, cy + Math.sin(a) * r]); }
    return p;
  };
  const makeItem = async (x, y, w, h, o = {}) => {
    const before = new Set(H.A().doc.strokes.filter((q) => q.hier));
    H.stroke(roundRect(x, y, w, h, 20), { color: o.color || '#007aff', width: 4, smooth: false, closed: true });
    H.redraw(); await H.sleep(120);
    H.$('.tool[data-tool="select"]').click(); await H.sleep(80);
    await H.tap(x + w / 2, y); await H.sleep(300);
    H.$('#ss-mkhier').click(); await H.sleep(400);
    if (o.sheet) [...document.querySelectorAll('.sz-tile')].find((t) => t.querySelector('b').textContent === 'A4').click();
    else H.$('#sheet-board').click();
    await H.sleep(250);
    const s = H.A().doc.strokes.find((q) => q.hier && !before.has(q));
    s.hier = Object.assign({}, s.hier, { name: o.name || s.hier.name, fill: o.fill || s.hier.fill });
    window.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
    H.$('#toast').classList.remove('on'); H.redraw(); await H.sleep(150);
    return s;
  };
  const onIt = (s) => { const d = H.A().doc.strokes; d[d.length - 1].on = s.hier.id; };
  const turn = (s, ang) => {
    const list = H.A().doc.strokes.filter((q) => q === s || q.on === s.hier.id), b = WB.boundsOf(s);
    const cx = (b.x0 + b.x1) / 2, cy = (b.y0 + b.y1) / 2, c = Math.cos(ang), n = Math.sin(ang);
    const rot = (x, y) => [cx + (x - cx) * c - (y - cy) * n, cy + (x - cx) * n + (y - cy) * c];
    for (const q of list) {
      if (q.tool === 'text') { [q.x, q.y] = rot(q.x, q.y); q.rot = (q.rot || 0) + ang; }
      else for (let i = 0; i < q.points.length; i += 2) [q.points[i], q.points[i + 1]] = rot(q.points[i], q.points[i + 1]);
      for (const k of Object.keys(q)) if (k[0] === '_') delete q[k];
    }
  };
'''

# The study buddy in the screenshots: an AI key is taken as set (no request goes anywhere: each scene
# gives Nova its answer itself), Nova comes out with its chat, and dragNova(x, y) drags it there by hand.
BUDDY = r'''
  WB.ai.ready = () => true;
  WB.ai.chat = async () => JSON.stringify({ reply: 'Hi!', actions: [] });
  await H.menu('buddy'); await H.sleep(900);
  const dragNova = async (x, y) => {
    const m = H.$('#buddy'), r = m.getBoundingClientRect(), x0 = r.left + r.width / 2, y0 = r.top + r.height / 2;
    const ev = (type, px, py) => m.dispatchEvent(new PointerEvent(type, { bubbles: true, cancelable: true, clientX: px, clientY: py, pointerId: 9, pointerType: 'mouse', button: type === 'pointermove' ? -1 : 0, buttons: type === 'pointerup' ? 0 : 1, isPrimary: true }));
    ev('pointerdown', x0, y0);
    const n = 40;
    for (let i = 1; i <= n; i++) { await H.sleep(16); ev('pointermove', x0 + (x - x0) * i / n, y0 + (y - y0) * i / n); }
    await H.sleep(200);
    ev('pointerup', x, y);
  };
'''


# Live boards in the screenshots: no meeting points are reached, and live(n) shows n others as here.
LIVE = r'''
  window.WebSocket = function () { return { readyState: 0, send() {}, close() {} }; };
  const live = (n) => {
    const pill = H.$('#live-pill'), box = H.$('#live-box');
    pill.hidden = false; pill.classList.toggle('alone', !n);
    pill.querySelector('span').textContent = n ? String(n + 1) : WB.t('livePill');
    if (box) { box.hidden = false; box.classList.toggle('alone', !n); H.$('#live-state').textContent = n ? WB.t('liveConnected', { n }) : WB.t('liveWaiting'); }
  };
'''
