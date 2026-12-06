"""The tutorial clips (imported by clips.py): each tutorial step, done in the real app with a visible
cursor instead of red circles and arrows. A clip is a setup (JavaScript run in the app first, with
the helpers of shots.js as H, not recorded) and the actions (recorded), using clips.Clip as c.

Coordinates are those of a 1024 × 640 window. The boards come from the screenshots' scenes
(shots.py, scenes_more.py), so the stills and the clips show the same things."""
import math

from shots import SKETCH, GALLERY
from scenes_more import HIER, BUDDY, LIVE as _LIVE

LIVE = _LIVE + '  window.live = live;\n'                     # (used again by the actions)

CLIPS = {}


def clip(name, setup=''):
    def add(fn):
        fn.setup = setup
        CLIPS[name] = fn
        return fn
    return add


def wobbly_circle(cx, cy, r, turns=1.06, wob=0.06, seed=1.7, ry=0.92):
    pts, n = [], 64
    for i in range(int(n * turns) + 1):
        a = -1.9 + i / n * math.tau
        k = 1 + wob * math.sin(a * 3 + seed) + 0.03 * math.sin(a * 7)
        pts.append((cx + math.cos(a) * r * k, cy + math.sin(a) * r * ry * k))
    return pts


def wobbly_poly(corners, close=True, wob=4.0):
    pts, cs = [], list(corners) + ([corners[0]] if close else [])
    for (x0, y0), (x1, y1) in zip(cs, cs[1:]):
        for i in range(12):
            k = i / 12
            pts.append((x0 + (x1 - x0) * k + math.sin(i * 1.3) * wob * 0.5, y0 + (y1 - y0) * k + math.cos(i * 1.7) * wob * 0.5))
    pts.append(cs[-1])
    return pts


def wave(x0, y, w, amp=10, n=24):
    return [(x0 + w * i / n, y + math.sin(i / 2.2) * amp) for i in range(n + 1)]


def zigzag(x0, y, w, h, n=12):
    return [(x0 + w * i / n, y + (h / 2 if i % 2 else -h / 2)) for i in range(n + 1)]


SW = 'document.querySelectorAll("#swatches .swatch")[{}]'      # the dock's colours: 0 ink, 1 white, 2 red, 3 orange, 4 yellow, 5 green, 6 blue, 7 purple


# ---- Getting started ------------------------------------------------------------------------------
@clip('start-tools', SKETCH)
def _(c):
    c.tool('pen')
    c.tap(c.el(SW.format(2)))
    c.draw(wave(130, 350, 260, 12), ms=900)
    c.tap(c.el(SW.format(6)))
    c.draw(wave(130, 420, 260, 12), ms=900)
    c.wait(700)


@clip('start-brush', SKETCH)
def _(c):
    c.tool('pen')
    c.drag(c.pos('#sl-size'), c.pos('#sl-size', 0, -70), 900)
    c.draw(wave(130, 350, 260, 10), ms=900)
    c.drag(c.pos('#sl-opacity'), c.pos('#sl-opacity', 0, 45), 800)
    c.draw(wave(130, 430, 260, 10), ms=900)
    c.wait(700)


@clip('start-move', SKETCH)
def _(c):
    c.tool('hand')
    c.drag((620, 520), (500, 440), 900)
    c.move((520, 330), 400)
    for _ in range(4):
        c.wheel(0, 120)
        c.wait(90)
    c.wait(300)
    c.tap('#btn-zoom')
    c.tap('[data-act="zoom-fit"]')
    c.wait(900)


@clip('start-layout', SKETCH)
def _(c):
    # Grab the dock by its edge (not a button) and drop it at the left; then the sliders at the bottom.
    c.drag(c.pos('#dock', 0, 0, edge='left'), (40, 330), 1000, after=700)
    c.drag(c.pos('#side', 0, 0, edge='top'), (520, 610), 1000, after=900)


# ---- Pen and colours ------------------------------------------------------------------------------
@clip('pen-dash', SKETCH)
def _(c):
    c.tool('pen')
    c.tap('#btn-dash')
    c.tap('#dash-menu [data-dash="dashed"]')                        # (the style bar has buttons like these too)
    c.draw([(130, 350), (420, 350)], ms=800)
    c.tap('#btn-dash')
    c.tap('#dash-menu [data-dash="dotted"]')
    c.draw([(130, 420), (420, 420)], ms=800)
    c.wait(700)


@clip('pen-mixer', SKETCH)
def _(c):
    c.tool('pen')
    c.tap('#btn-custom', after=500)
    c.drag(c.pos('#picker .pk-hue', -60), c.pos('#picker .pk-hue', 50), 900, after=200)
    c.drag(c.pos('#picker .pk-sv', 30, -10), c.pos('#picker .pk-sv', 80, -40), 700, after=300)
    c.tap((300, 470), after=200)                                    # (closes the mixer; draws nothing)
    c.draw(wave(130, 380, 260, 12), ms=900)
    c.wait(700)


@clip('pen-pressure', r'''
  const press = (n) => Array.from({ length: n }, (_, i) => Math.sin((i / (n - 1)) * Math.PI) * 0.95 + 0.05);
  for (let k = 0; k < 3; k++) {
    const pts = []; for (let i = 0; i <= 40; i++) pts.push([120 + i * 18, 190 + k * 110 + Math.sin(i / 4) * 30]);
    H.stroke(pts, { width: 18, color: [H.ink(), '#007aff', '#ff3b30'][k] });
    H.A().doc.strokes[H.A().doc.strokes.length - 1].press = press(41);
  }
  H.redraw();
''')
def _(c):
    c.wait(500)
    c.menu('settings')
    c.js("H.$('#lbl-pressure').closest('.row').scrollIntoView({ block: 'center', behavior: 'smooth' })")
    c.wait(700)
    c.tap('[data-switch="pressure"]')
    c.tap('[data-switch="pressure"]', after=500)
    c.wait(600)


# ---- Highlighter, eraser, laser -------------------------------------------------------------------
HL_TEXT = r'''
  H.text(140, 120, 'Photosynthesis', { size: 50 });
  H.text(150, 210, 'light + water + CO₂', { size: 34 });
  H.text(150, 270, '→ sugar + oxygen', { size: 34 });
  H.text(150, 330, 'happens in the leaves', { size: 34 });
  H.redraw();
'''


@clip('hl-highlight', HL_TEXT)
def _(c):
    c.tool('highlighter')
    c.draw([(146, 236), (300, 234), (452, 236)], ms=800)
    c.tap(c.el(SW.format(3)))
    c.draw([(146, 296), (290, 294), (420, 296)], ms=750)
    c.wait(800)


@clip('hl-eraser', SKETCH)
def _(c):
    c.tool('eraser')
    c.drag(c.pos('#sl-size'), c.pos('#sl-size', 0, -40), 600)
    c.draw([(590, 150), (640, 210), (700, 245), (790, 262)], ms=1000)
    c.wait(800)


@clip('hl-laser', SKETCH)
def _(c):
    c.tool('laser')
    c.js('CLIP.quiet(true)')                                       # the laser is the pointer now
    pts = [(520 + math.cos(t / 10) * 160, 330 + math.sin(2 * t / 10) * 80) for t in range(0, 64)]
    c.hover(pts, ms=2600)
    c.wait(900)


# ---- Shapes and colour ----------------------------------------------------------------------------
@clip('shapes-snap')
def _(c):
    c.tool('pen')
    c.draw(wobbly_circle(330, 300, 115), ms=1100, hold=1100, after=400)
    c.draw(wobbly_poly([(560, 210), (820, 210), (820, 400), (560, 400)]), ms=1300, hold=1100, after=400)
    c.wait(800)


VECTOR_CIRCLE = r'''
  H.circle(470, 270, 110, { color: '#007aff', width: 7 });
  const s = H.A().doc.strokes[H.A().doc.strokes.length - 1], v = WB.vec.fromStroke(s);
  WB.vec.set(s, v.bez, v.brk);
  H.redraw();
'''


@clip('shapes-vector', VECTOR_CIRCLE)
def _(c):
    c.tool('select')
    c.tap((360, 270), after=500)
    c.drag((580, 270), (660, 270), 900, after=500)
    c.drag((470, 160), (470, 120), 700, after=600)


@clip('shapes-vectorize', r'''
  const pts = [], C = [[330, 200], [610, 212], [600, 400], [338, 392], [334, 208]];
  for (let k = 0; k < 4; k++) for (let j = 0; j < 14; j++) { const t = j / 14; pts.push([C[k][0] + (C[k + 1][0] - C[k][0]) * t + Math.sin(j * 1.3 + k) * 4, C[k][1] + (C[k + 1][1] - C[k][1]) * t + Math.cos(j * 1.7 + k) * 4]); }
  pts.push(C[4]);
  H.stroke(pts, { color: '#ff9500', width: 6 });
  H.redraw();
''')
def _(c):
    c.tool('select')
    c.tap((332, 300), after=500)
    c.tap('#ss-vector', after=700)
    c.drag((610, 212), (680, 170), 900, after=700)


@clip('shapes-fill', r'''H.circle(470, 290, 120, { color: '#007aff', width: 7 }); H.redraw();''')
def _(c):
    c.drag(c.el(SW.format(4)), (470, 300), 1100, after=900)
    c.wait(500)


@clip('shapes-recolour', r'''
  H.stroke([[160, 260], [380, 200], [600, 280], [820, 210]], { color: '#007aff', width: 8, dash: 'dashed' });
  H.text(170, 120, 'Route', { size: 46 });
  H.redraw();
''')
def _(c):
    c.drag(c.el(SW.format(2)), (490, 240), 1100, after=900)      # on the line (a smooth line runs through the middles of its segments)
    c.wait(500)


# ---- Selecting ------------------------------------------------------------------------------------
@clip('sel-lasso', SKETCH)
def _(c):
    c.tool('select')
    loop = [(290 + math.cos(i / 40 * math.pi * 2.05 + 0.3) * 230, 200 + math.sin(i / 40 * math.pi * 2.05 + 0.3) * 145) for i in range(41)]
    c.draw(loop, ms=1300, after=500)
    c.drag((300, 200), (330, 330), 900, after=700)


@clip('sel-handles', r'''
  // A house (its door included) in one line: unlike a circle, it shows when it has been turned.
  H.stroke([[390, 340], [390, 250], [470, 180], [550, 250], [550, 340], [490, 340], [490, 290], [450, 290], [450, 340], [390, 340]], { color: '#ff9500', width: 7, smooth: false, closed: true });
  H.redraw();
''')
def _(c):
    c.tool('select')
    c.tap((390, 300), after=500)
    c.drag((470, 300), (430, 280), 700, after=300)                                             # move
    b = c.js('const q = WB.contentBounds([...H.A().selection]), v = H.A().view, z = v.zoom; return [v.x + (q.x + q.w) * z, v.y + (q.y + q.h) * z, v.x + (q.x + q.w / 2) * z, v.y + q.y * z];')
    c.drag((b[0] + 4, b[1] + 4), (b[0] + 60, b[1] + 50), 900, after=400)
    c.drag((b[2] + 28, b[3] - 38), (b[2] + 120, b[3] - 10), 900, after=700)


@clip('shapes-style', r'''
  H.circle(470, 280, 120, { color: '#007aff', width: 7 });
  const pts = []; for (let i = 0; i < 96; i++) { const a = (i / 96) * Math.PI * 2; pts.push(470 + Math.cos(a) * 120, 280 + Math.sin(a) * 120); }
  H.A().doc.strokes.unshift({ tool: 'fill', color: '#ffcc00', opacity: 1, under: true, rings: [pts], width: 0 });
  H.redraw();
''')
def _(c):
    c.tool('select')
    c.tap((590, 280), after=600)
    c.tap('#ss-thicker', after=250)
    c.tap('#ss-thicker', after=250)
    c.tap(c.el('document.querySelectorAll("#ss-colors .swatch")[2] || document.querySelectorAll("#ss-colors button")[2]'), after=500)
    c.tap('#ss-dashes', after=700)


@clip('sel-bar', SKETCH)
def _(c):
    c.tool('select')
    c.tap((788, 210), after=600)
    c.move('#sel-bar', 500)
    c.tap('#sel-duplicate', after=900)


# ---- Scratch out and undo -------------------------------------------------------------------------
@clip('scratch-out', r'''
  H.text(160, 130, 'Shopping list', { size: 46 });
  H.text(170, 220, '• bread', { size: 34 });
  H.text(170, 280, '• milk', { size: 34 });
  H.text(170, 340, '• tomatos', { size: 34 });
  H.redraw();
''')
def _(c):
    c.tool('pen')
    c.draw(zigzag(182, 360, 170, 46, 14), ms=900, hold=700, after=900)
    c.wait(800)


@clip('undo', SKETCH)
def _(c):
    c.tool('pen')
    c.draw(wave(470, 540, 220, 14), ms=800, after=400)
    c.tap('#btn-undo', after=700)
    c.tap('#btn-redo', after=900)


# ---- Text ---------------------------------------------------------------------------------------
@clip('text-type', SKETCH)
def _(c):
    c.tool('text')
    c.tap((470, 500), after=300)
    c.type('Meeting at 3 pm')
    c.wait(300)
    c.tap('#tb-bigger', after=250)
    c.tap('#tb-bigger', after=600)


AI_TEXT = r'''
  WB.ai.ready = () => true;
  H.text(150, 130, 'Area of a circle', { size: 40 });
  H.text(170, 215, 'A = π · r²', { size: 50 });
  H.text(170, 300, '(x + 1) / 2 = √9', { size: 46 });
  H.redraw();
'''


@clip('ai-tidy', AI_TEXT)
def _(c):
    c.tool('select')
    c.draw([(120, 110), (560, 100), (600, 260), (560, 400), (130, 410), (100, 250), (120, 108)], ms=1200, after=500)
    c.tap('#sel-ai', after=500)
    c.move('[data-ai="tidy"]', 600)
    c.wait(1100)


# ---- AI ---------------------------------------------------------------------------------------------
@clip('ai-key', SKETCH)
def _(c):
    c.menu('settings')
    c.js("H.$('#ai-title').scrollIntoView({ block: 'start', behavior: 'smooth' })")
    c.wait(800)
    c.tap('#ai-provider [data-value="gemini"]')
    c.tap('#ai-key', after=200)
    c.type('paste-your-key-here', delay=45)
    c.wait(900)


@clip('ai-solve', r'''
  WB.ai.ready = () => true;
  H.text(170, 120, '2x + 3 = 7', { size: 56 });
  H.redraw();
''')
def _(c):
    c.tool('select')
    c.draw([(150, 70), (500, 66), (520, 160), (150, 170), (148, 72)], ms=900, after=400)
    c.tap('#sel-ai', after=400)
    c.move('[data-ai="solve"]', 500)
    c.wait(400)
    c.key('Escape')
    # The answer as the app writes it (no AI is asked while recording).
    c.js(r'''const A = H.A(); A.selection.clear();
      A.doc.strokes.push({ tool: 'text', x: 175, y: 215, rot: 0, font: 'hand', size: 40, color: '#007aff', opacity: 1, width: 0, math: true,
        text: '$2x = 7 - 3$\n$2x = 4$\n$x = \\frac{4}{2}$\n$x = 2$  ✓' });
      H.redraw(); H.toast('Solved, and the answer checks out', 'Undo');''')
    c.wait(1800)


@clip('ai-plot', r'''
  H.A().doc.strokes.push({ tool: 'plot', x: 150, y: 70, w: 640, h: 380, rot: 0, opacity: 1, width: 0, cx: 0, cy: 0, span: 20,
    fns: [{ src: 'f(x) = sin(x)', color: '#c74440' }, { src: 'y = x^2/4 - 2', color: '#2d70b3' }] });
  H.redraw();
''')
def _(c):
    c.tool('select')
    c.tap((600, 300), after=400)
    c.tap('#pb-explore', after=400)
    c.drag((470, 260), (380, 300), 1000, after=300)
    c.move((470, 260), 300)
    for _ in range(4):
        c.wheel(0, -100)
        c.wait(100)
    c.wait(800)


# ---- Study buddy --------------------------------------------------------------------------------
BUDDY_ONLY = r'''
  WB.ai.ready = () => true;
  WB.ai.chat = async () => JSON.stringify({ reply: 'Hi!', actions: [] });
'''
DRAG_NOVA = BUDDY.split('const dragNova')[0]                       # Nova out, without the scripted drag


@clip('buddy-open', SKETCH + BUDDY_ONLY)
def _(c):
    c.menu('buddy')
    c.wait(1800)


@clip('buddy-answer', DRAG_NOVA + r'''
  H.text(110, 120, '3x − 4 = 11', { size: 54 });
  H.redraw();
  WB.ai.chat = async () => JSON.stringify({ work: '', board: false,
    reply: 'Get the [3x](#t1) on its own first: add 4 to both sides. What does the right side become?',
    actions: [{ do: 'point', at: 't1' }, { do: 'write', id: 'n1', text: '$3x - 4 + 4 = 11 + 4$', at: 't1', side: 'below' }] });
''')
def _(c):
    c.tap('#bp-input', after=200)
    c.type('How do I start?', delay=60)
    c.key('Enter')
    c.wait(5200)


@clip('buddy-drop', DRAG_NOVA + r'''
  H.text(100, 130, 'Find the area:', { size: 38 });
  H.circle(250, 300, 80, { color: '#007aff', width: 6 });
  H.stroke([[250, 300], [330, 300]], { width: 4, smooth: false });
  H.text(266, 250, '3 cm', { size: 24 });
  H.redraw();
  H.$('#buddy').click(); await H.sleep(500);
''')
def _(c):
    c.drag(c.pos('#buddy'), (250, 310), 1300, after=300)
    c.wait(2000)


@clip('buddy-park', SKETCH + DRAG_NOVA + r'''H.$('#buddy').click(); await H.sleep(500);''')
def _(c):
    c.drag(c.pos('#buddy'), (12, 560), 1300, after=300)
    c.wait(1200)


# ---- Pictures and stickers ------------------------------------------------------------------------
PICTURE = r'''
  const cv = document.createElement('canvas'); cv.width = 840; cv.height = 560; const g = cv.getContext('2d');
  let gr = g.createLinearGradient(0, 0, 0, 560); gr.addColorStop(0, '#7ec8ff'); gr.addColorStop(1, '#d8f0ff'); g.fillStyle = gr; g.fillRect(0, 0, 840, 560);
  g.fillStyle = '#ffd34d'; g.beginPath(); g.arc(640, 150, 70, 0, 7); g.fill();
  g.fillStyle = '#5fbf5f'; g.beginPath(); g.moveTo(0, 420); g.quadraticCurveTo(220, 300, 460, 410); g.quadraticCurveTo(650, 330, 840, 400); g.lineTo(840, 560); g.lineTo(0, 560); g.fill();
  g.fillStyle = '#3c9a46'; g.beginPath(); g.moveTo(0, 480); g.quadraticCurveTo(300, 400, 840, 500); g.lineTo(840, 560); g.lineTo(0, 560); g.fill();
  window.__pic = cv.toDataURL('image/jpeg', 0.9);
'''


@clip('pic-import', SKETCH + PICTURE)
def _(c):
    c.menu()
    c.move('[data-act="import"]', 500)
    c.wait(500)
    c.key('Escape')
    c.js(r'''H.A().doc.strokes.push({ tool: 'image', x: 520, y: 360, w: 300, h: 200, rot: 0, opacity: 1, src: window.__pic, width: 0 });
      await WB.loadImages(H.A().doc.strokes); H.redraw();''')
    c.wait(1500)


@clip('pic-edit', PICTURE + r'''
  H.A().doc.strokes.push({ tool: 'image', x: 280, y: 150, w: 420, h: 280, rot: 0, opacity: 1, src: window.__pic, width: 0 });
  await WB.loadImages(H.A().doc.strokes); H.redraw();
''')
def _(c):
    c.tool('select')
    c.tap((490, 290), after=600)
    c.drag((700, 430), (760, 470), 800, after=300)
    b = c.js('const b = WB.boundsOf([...H.A().selection][0]), v = H.A().view, z = v.zoom; return [v.x + (b.x0 + b.x1) / 2 * z, v.y + b.y0 * z];')
    c.drag((b[0], b[1] - 38), (b[0] + 110, b[1] - 20), 900, after=800)     # the turning handle, above the top edge


@clip('sticker', SKETCH + r'''await WB.gallery.kv.set('stickersDir', { kind: 'browser' });''')
def _(c):
    c.tool('select')
    c.tap((788, 210), after=600)
    c.tap('#sel-sticker', after=1000)
    c.tap(c.el("[...document.querySelectorAll('#g-bar button')].pop()"), after=700)   # Save here
    c.type('Arrow', delay=80)
    c.key('Enter')
    c.wait(1200)


@clip('sticker-charts')
def _(c):
    c.tap('#btn-sticker', after=900)
    c.tap('#g-grid .g-tile.builtin .g-icon', after=900)
    bode = "[...document.querySelectorAll('#g-grid h3')].find((x) => /Bode/.test(x.textContent)).nextElementSibling"
    c.js(f"{bode}.scrollIntoView({{ block: 'center', behavior: 'smooth' }})")
    c.wait(900)
    c.tap(c.el(bode + ".querySelector('.g-icon')"), after=1200)
    c.wait(800)


# ---- PDFs and sheets ----------------------------------------------------------------------------
@clip('pdf-menu', SKETCH)
def _(c):
    c.menu('sheet')
    c.wait(1500)


@clip('pdf-sizes', SKETCH)
def _(c):
    c.menu('sheet')
    c.js("[...document.querySelectorAll('.sz-tile b')].find((b) => b.textContent === 'A4').parentElement.scrollIntoView({ block: 'center', behavior: 'smooth' })")
    c.wait(700)
    c.tap(c.el("[...document.querySelectorAll('.sz-tile b')].find((b) => b.textContent === 'A4').parentElement"), after=1500)


SLIDE = r'''
  const cv = document.createElement('canvas'); cv.width = 1600; cv.height = 900; const g = cv.getContext('2d');
  g.fillStyle = '#ffffff'; g.fillRect(0, 0, 1600, 900);
  g.fillStyle = '#1d2a5c'; g.fillRect(0, 0, 1600, 18);
  g.fillStyle = '#1d1d1f'; g.font = '700 74px Georgia, serif'; g.fillText('Lecture 4: Fourier series', 110, 170);
  g.font = '40px Georgia, serif'; g.fillStyle = '#333';
  ['Any periodic signal is a sum of sines', 'Each term has its own frequency', 'More terms, closer fit'].forEach((t, i) => { g.fillText('•  ' + t, 130, 300 + i * 80); });
  g.strokeStyle = '#1a6bff'; g.lineWidth = 6; g.beginPath();
  for (let x = 0; x <= 520; x += 4) { const t = (x / 520) * Math.PI * 4; const y = 640 + 90 * (Math.sin(t) + Math.sin(3 * t) / 3 + Math.sin(5 * t) / 5); x ? g.lineTo(980 + x, y) : g.moveTo(980, y); }
  g.stroke();
  const A = H.A();
  A.doc.pages = [{ x: 0, y: 0, w: 1200, h: 675, src: cv.toDataURL('image/jpeg', 0.9) }];
  A.fitView(true); await H.sleep(500);
  const v = A.view; window.__S = (x, y) => [v.x + x * 0.75 * v.zoom, v.y + y * 0.75 * v.zoom];   // slide pixels to the screen
'''


@clip('pdf-annotate', SLIDE)
def _(c):
    S = c.js('return [__S(100, 150), __S(830, 150), __S(130, 520), __S(640, 522), __S(1000, 470)]')
    c.tool('highlighter')
    c.draw([S[0], S[1]], ms=900, after=300)
    c.tool('pen')
    c.tap(c.el(SW.format(2)))
    c.draw([S[2], ((S[2][0] + S[3][0]) / 2, S[2][1] - 3), S[3]], ms=800, after=300)
    c.draw(wobbly_circle(S[4][0] + 40, S[4][1] + 40, 60, ry=0.7), ms=900, after=600)


@clip('pdf-pages', r'''
  const A = H.A();
  A.doc.pages = [{ x: 0, y: 0, w: 559.37, h: 793.7 }, { x: 0, y: 833.7, w: 559.37, h: 793.7 }];
  const z = 0.34; A.view.zoom = z; A.view.x = 512 - 280 * z; A.view.y = 78; A.invalidate(); await H.sleep(300);
  const S = (x, y) => [A.view.x + x * z, A.view.y + y * z];
  H.text(...S(50, 50), 'Notes', { size: 70 * z });
  H.scribble(...S(60, 210), 300 * z, 22 * z); H.scribble(...S(60, 290), 380 * z, 22 * z); H.scribble(...S(60, 370), 250 * z, 22 * z);
  H.text(...S(50, 884), 'Exercises', { size: 70 * z, color: '#007aff' });
  H.scribble(...S(60, 1050), 340 * z, 22 * z, { color: '#007aff' }); H.scribble(...S(60, 1130), 280 * z, 22 * z, { color: '#007aff' });
  H.redraw(); await H.sleep(400);
  // The handle of the n-th page from the top (the island beside each page).
  window.__handle = (n, part) => [...document.querySelectorAll('#page-tools .page-handle.on')].sort((a, b) => a._p.y - b._p.y)[n].querySelector(part);
  window.__pageTop = (n) => { const p = A.doc.pages.slice().sort((a, b) => a.y - b.y)[n]; return [A.view.x + (p.x + p.w / 2) * A.view.zoom, A.view.y + p.y * A.view.zoom]; };
''')
def _(c):
    # Drag "Exercises" above "Notes" by its grip; the pages swap, everything on them goes along.
    top = c.js('return __pageTop(0)')
    c.drag(c.el("__handle(1, '.ph-grip')"), (top[0] + 160, top[1] + 30), ms=1400, after=1300)
    # A new page below the first one, then away again with the bin.
    c.tap(c.el("__handle(0, '.ph-below')"), after=1500)
    c.tap(c.el("__handle(1, '.ph-del')"), after=1400)


LATEX = r'''
  const A = H.A();
  window.showSaveFilePicker = undefined;               // (the PDF is downloaded, no save window)
  A.doc.pages = [{ x: 0, y: 0, w: 559.37, h: 793.7 }];
  const z = 0.62; A.view.zoom = z; A.view.x = 150; A.view.y = 66; A.invalidate(); await H.sleep(300);
  const S = (x, y) => [A.view.x + x * z, A.view.y + y * z];
  H.text(...S(215, 40), 'Optics', { size: 64 * z });
  H.text(...S(40, 150), 'n = c / v', { size: 46 * z });
  H.text(...S(40, 250), 'f(x) = sin(x)', { size: 44 * z, color: '#ff3b30' });
  // A graph: the axes, and a hand-drawn wave that grows and shrinks a little.
  const ax = (pts) => H.stroke(pts.map(([x, y]) => S(x, y)), { width: 4 * z });
  ax([[50, 470], [500, 474]]); ax([[490, 462], [503, 474], [489, 484]]);
  ax([[90, 640], [92, 330]]); ax([[80, 344], [92, 328], [103, 343]]);
  const w = []; for (let i = 0; i <= 60; i++) { const t = i / 60; w.push([92 + t * 380, 472 - Math.sin(t * Math.PI * 4) * (70 + 18 * Math.sin(t * 5)) + Math.sin(i * 1.7) * 2]); }
  H.stroke(w.map(([x, y]) => S(x, y)), { width: 4 * z, color: '#ff3b30' });
  H.redraw();
  // The AI's part, given here (no key needed): what each marked piece of writing says.
  const SAID = { 'Optics': 'Optics', 'n = c / v': '$\\displaystyle n = \\frac{c}{v}$', 'f(x) = sin(x)': '$f(x) = \\sin(x)$' };
  WB.ai.ready = () => true;
  WB.ai.latexPage = async (png, signal, marks) => {
    await H.sleep(1600);
    return String(marks).split('\n').map((l) => {
      const m = /^([RLD])(\d+):/.exec(l); if (!m) return '';
      const t = /Typed: "(.*)"/.exec(l);
      return `%%${m[1]} ${m[2]}\n` + (m[1] === 'D' ? 'y = sin(x)' : t && SAID[t[1]] ? SAID[t[1]] : 'DRAW');
    }).join('\n');
  };
'''


@clip('pdf-latex', LATEX)
def _(c):
    c.menu('export')
    c.tap('#fmt-latex', after=600)
    c.tap('#latex-block [data-value="pdf"]', after=500)
    c.tap('#btn-export', after=300)
    # Reading, compiling, then the LaTeX pages beside the sheet's.
    c.js("for (let i = 0; i < 120 && document.querySelector('#btn-export').disabled; i++) await new Promise((r) => setTimeout(r, 250));")
    c.wait(2600)


# ---- Boards inside boards ---------------------------------------------------------------------------
BOX = HIER + r'''
  H.text(110, 80, 'Physics course', { size: 48 });
  H.text(120, 150, 'one board per topic', { size: 28 });
  H.stroke(roundRect(380, 250, 300, 180, 22), { color: '#007aff', width: 5, smooth: false, closed: true });
  H.redraw();
'''


@clip('hier-make', HIER + r'''H.text(110, 80, 'Physics course', { size: 48 }); H.text(120, 150, 'one board per topic', { size: 28 }); H.redraw();''')
def _(c):
    c.tool('pen')
    c.draw(wobbly_poly([(380, 250), (680, 250), (680, 430), (380, 430)]), ms=1300, hold=1100, after=400)
    c.tool('select')
    c.tap((530, 250), after=600)
    c.tap('#ss-mkhier', after=1300)


@clip('hier-dialog', BOX)
def _(c):
    c.tool('select')
    c.tap((530, 250), after=500)
    c.tap('#ss-mkhier', after=900)
    c.tap('#sheet-board', after=1400)


@clip('hier-note', HIER + r'''
  H.text(90, 70, 'Physics course', { size: 44 });
  window.__a = await makeItem(110, 180, 300, 210, { name: 'Waves', color: '#ff9500' });
  await makeItem(560, 180, 300, 210, { name: 'Optics', color: '#007aff', fill: '#d4e8ff' });
  H.$('.tool[data-tool="pen"]').click(); H.A().selection.clear(); H.redraw();
''')
def _(c):
    c.tool('pen')
    c.tap(c.el(SW.format(2)))
    c.draw(wave(140, 300, 240, 24, 30), ms=1000, after=300)
    c.tool('select')
    c.tap((260, 180), after=500)
    c.drag((200, 380), (250, 430), 1000, after=900)


@clip('hier-enter', HIER + r'''
  H.text(90, 70, 'Physics course', { size: 44 });
  const a = await makeItem(330, 150, 330, 220, { name: 'Waves', color: '#ff9500' });
  const wave = []; for (let i = 0; i <= 52; i++) wave.push([360 + i * 5, 270 + Math.sin(i / 4) * 26]);
  H.stroke(wave, { color: '#ff3b30', width: 4 }); onIt(a);
  H.A().selection.clear(); H.redraw();
''')
def _(c):
    c.tool('select')
    c.tap((620, 340), after=600)
    c.tap('#ss-enter', after=1600)


@clip('hier-nav', HIER + r'''
  const a = await makeItem(330, 150, 330, 220, { name: 'Waves', color: '#ff9500' });
  H.A().enterHier(a); await H.sleep(300);
  H.text(110, 90, 'Waves', { size: 46 });
  const wave = []; for (let i = 0; i <= 60; i++) wave.push([110 + i * 5, 210 + Math.sin(i / 4) * 30]);
  H.stroke(wave, { color: '#ff3b30', width: 4 });
  await makeItem(520, 170, 200, 150, { name: 'Exercise 1', color: '#34c759', fill: '#d9f7df', sheet: true });
  H.A().selection.clear(); H.redraw();
''')
def _(c):
    c.tap('#nav-path', after=900)
    c.key('Escape')
    c.tap('#nav-up', after=1500)


@clip('hier-export', HIER + r'''
  H.text(90, 70, 'Physics course', { size: 44 });
  const a = await makeItem(110, 180, 300, 210, { name: 'Waves', color: '#ff9500' });
  const b = await makeItem(560, 180, 300, 210, { name: 'Optics', color: '#007aff', fill: '#d4e8ff', sheet: true });
  const pen = (pts) => ({ tool: 'pen', color: '#ff3b30', width: 4, opacity: 1, smooth: true, closed: false, points: pts.flat() });
  a.hier.doc.strokes.push(pen([[0, 0], [80, 40], [160, 0], [240, 40]]));
  b.hier.doc.strokes.push(pen([[60, 60], [300, 120]]));
  H.A().selection.clear(); H.redraw();
''')
def _(c):
    c.menu('export')
    c.tap('[data-seg="format"] [data-value="pdf"]', after=400)
    c.js("H.$('#exp-hier-block').scrollIntoView({ block: 'center', behavior: 'smooth' })")
    c.wait(700)
    c.tap('#exp-hier', after=1000)


# ---- Gallery and files ----------------------------------------------------------------------------
GALLERY_READY = SKETCH + GALLERY + r'''H.$('#gallery [data-close]').click(); await H.sleep(300);'''


@clip('save-gallery', GALLERY_READY)
def _(c):
    c.menu('save-gallery')
    c.wait(900)
    c.menu('gallery')
    c.wait(1600)


@clip('save-file', SKETCH)
def _(c):
    c.menu()
    c.move('[data-act="save-to"]', 600)
    c.wait(700)
    c.move('[data-act="open"]', 500)
    c.wait(900)


@clip('save-backup', GALLERY_READY)
def _(c):
    c.menu('gallery')
    c.wait(500)
    c.move(c.el("[...document.querySelectorAll('#g-foot .g-link')].find((b) => /^Back up/.test(b.textContent))"), 700)
    c.wait(600)
    c.move(c.el("[...document.querySelectorAll('#g-foot .g-link')].find((b) => /^Restore/.test(b.textContent))"), 500)
    c.wait(900)


# ---- Export and share -----------------------------------------------------------------------------
@clip('save-export', SKETCH)
def _(c):
    c.menu('export')
    c.tap('[data-seg="format"] [data-value="pdf"]', after=500)
    c.tap('[data-seg="format"] [data-value="png"]', after=500)
    c.move('#btn-export', 600)
    c.wait(900)


@clip('export-pattern', SKETCH)
def _(c):
    c.menu('export')
    c.tap('#exp-pattern', after=1200)


SHARE_FIX = r'''
  { const i = H.$('#share-link'); i.value = i.value.replace(location.origin + location.pathname, 'https://citromoseper.github.io/Whiteboard/'); }
  H.$('#live-qr').innerHTML = WB.qrSvg('https://citromoseper.github.io/Whiteboard/#r=' + H.$('#live-code').textContent, 3);
'''


@clip('save-share', LIVE + SKETCH)
def _(c):
    c.menu('share')
    c.wait(700)
    c.js(SHARE_FIX + "live(0);")
    c.tap('#share-copy', after=1400)


@clip('open-link', SKETCH)
def _(c):
    c.menu('open-link')
    c.tap('#open-link-input', after=200)
    c.type('https://citromoseper.github.io/Whiteboard/#b=Y-T1SU0uKS1K', delay=25)
    c.move('#open-link-go', 500)
    c.wait(900)


# ---- Live boards ----------------------------------------------------------------------------------
@clip('live-share', LIVE + SKETCH)
def _(c):
    c.menu('share')
    c.wait(500)
    c.js(SHARE_FIX + "live(0);")
    c.wait(1400)
    c.js('live(1);')
    c.wait(1500)


@clip('live-pointers', LIVE + SKETCH + r'''
  live(1);
  const friend = document.createElement('div');
  friend.className = 'laser on'; friend.style.setProperty('--lc', '#34c759'); friend.dataset.name = 'Ben';
  document.body.appendChild(friend);
  let t = 0;
  window.__friend = setInterval(() => { t += 0.05; friend.style.transform = `translate3d(${300 + Math.cos(t) * 120}px, ${400 + Math.sin(2 * t) * 40}px, 0)`; }, 16);
''')
def _(c):
    c.tool('laser')
    c.js('CLIP.quiet(true)')
    pts = [(640 + math.cos(t / 9) * 120, 250 + math.sin(2 * t / 9) * 60) for t in range(0, 60)]
    c.hover(pts, ms=2600)
    c.js(r'''H.stroke([[150, 380], [210, 352], [270, 392], [330, 350], [390, 388], [440, 360]], { color: '#34c759', width: 5 }); H.redraw();''')
    c.wait(1200)


@clip('live-people', LIVE + SKETCH + r'''
  WB.live.setName('Anna');
  live(2);
''')
def _(c):
    c.tap('#live-pill', after=300)
    c.js(r'''const add = (color, name) => {
        const li = document.createElement('li'), dot = document.createElement('i'), n = document.createElement('span');
        dot.style.background = color; n.className = 'pp-name'; n.textContent = name;
        li.append(dot, n); H.$('#people-list').appendChild(li);
      };
      add('#34c759', 'Ben'); add('#007aff', WB.t('peopleGuest', { n: 3 }));''')
    c.move('#people-list li', 600)
    c.wait(1500)


@clip('live-turn')
def _(c):
    c.menu('settings')
    c.js("H.$('#turn-url').closest('.group').previousElementSibling.scrollIntoView({ block: 'start', behavior: 'smooth' })")
    c.wait(800)
    c.tap('#turn-url', after=200)
    c.type('turn:turn.example.com:3478', delay=35)
    c.wait(900)


# ---- Settings ---------------------------------------------------------------------------------------
@clip('set-theme', SKETCH)
def _(c):
    c.menu('settings')
    other = c.js("return document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark'")
    c.tap(f'[data-seg="theme"] [data-value="{other}"]', after=900)
    c.tap('[data-seg="theme"] [data-value="system"]', after=700)
    c.tap('[data-seg="canvas"] [data-value="custom"]', after=900)


@clip('set-pattern', SKETCH)
def _(c):
    c.menu('settings')
    c.js("H.$('[data-seg=\"grid\"]').scrollIntoView({ block: 'center', behavior: 'smooth' })")
    c.wait(600)
    c.tap('[data-seg="grid"] [data-value="ruled"]', after=700)
    c.tap('[data-seg="grid"] [data-value="lines"]', after=700)
    c.tap('#settings [data-close]', after=1200)


@clip('set-lang', SKETCH)
def _(c):
    c.menu('settings')
    c.tap('#lang-btn', after=500)
    c.move(c.el("[...document.querySelectorAll('#lang-menu .mi')].find((b) => b.dataset.lang === 'hu')"), 700)
    c.wait(900)
