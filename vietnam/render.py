# usage: render.py N [still t1,t2.. | mux]  (mux = redo sound only, reuse picture segments) -> out/<name>-tiktok.mp4 (thumbnail = first frames) + cover jpg. 24 fps, four workers.
import sys, os, importlib, subprocess, re, soundfile as sf, skia, numpy as np
from multiprocessing import Pool
from film10 import *
n = sys.argv[1]; st = importlib.import_module(f'story{n}'); FPS, GAP, LEAD, CF = 24, getattr(st, 'GAP', .5), getattr(st, 'LEAD', .3), 5
mo = importlib.import_module(f'scenes{n}')
D = [len(sf.read(f'vo/e{n}_{i}.wav')[0]) / 44100 for i in range(1, len(st.LINES) + 2)]
T0, x = [], 0.
for d in D: T0.append(x); x += d + GAP + LEAD
D[-1] += .7; TOTAL = x + .7; SD = [b - a for a, b in zip(T0, T0[1:] + [TOTAL])]; NF = int(TOTAL * FPS)
TXT = [re.sub(r' *\| *', ' ', l[0]) for l in st.LINES] + [st.END]
import json
WD = json.load(open(f'vo/e{n}_words.json'))  # exact spoken time of every word (words.py)
NUMS = (('nineteen fifty four', '1954'), ('nineteen forty five', '1945'), ('Fifty six', '56'), ('eleven thousand', '11,000'), ('March thirteenth', 'March 13'), ('May seventh', 'May 7')) + getattr(st, 'NUM', ())
def tm(i, k):  # when is character k of line i spoken
    return next((w[2] for w in WD[i] if w[1] > k), D[i])
def units(i):  # (shown word, start) with numbers merged
    s = TXT[i]; out = []; p = 0; mk = []
    for a, b in NUMS:
        if a in s: k = s.index(a); mk.append((k, k + len(a), b))
    for m_ in re.finditer(r'\S+', s):
        a, b = m_.span(); h = next((q for q in mk if q[0] <= a < q[1]), None)
        if h is None: out.append([s[a:b], tm(i, a)])
        elif a == h[0]: out += [[w, tm(i, a)] for w in h[2].split()]
        if h and b > h[1]: out[-1][0] += s[h[1]:b]
        elif h and b == h[1]: pass
    return out
SUB = []  # (start, end, [(word, start)])
for i, t0 in enumerate(T0):
    U = units(i); cur = []; gr = []
    for w in U:
        cur.append(w); L_ = len(' '.join(q[0] for q in cur))
        if L_ > 19 or re.search(r'[.,?!]$', w[0]) and L_ > 8: gr.append(cur); cur = []
    if cur: gr.append(cur) if sum(len(q[0]) for q in cur) > 6 or not gr else gr[-1].extend(cur)
    for a, b in zip(gr, gr[1:] + [None]): SUB.append((t0 + LEAD + a[0][1] - .03, t0 + LEAD + (b[0][1] - .03 if b else D[i] + .1), [(w, t0 + LEAD + q) for w, q in a]))
LOGO = None
def brand(c):
    global LOGO
    LOGO = LOGO or skia.Image.open('../fight-night/art/logo.png'); c.drawImageRect(LOGO, skia.Rect.MakeXYWH(48, 118, 92, 92), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    for dx, a in ((3, '#000000'), (0, '#fff4d6')): text(c, 'CHALK & CHAOS', 158 + dx, 160 + dx, 42, a, align='l', a=.35 if dx else 1, track=2); text(c, st.PART, 158 + dx, 202 + dx, 28, a, align='l', a=.35 if dx else .85, track=3)
def at(line, phrase): return LEAD + tm(line, TXT[line].index(phrase))  # second (from the start of the line) at which a phrase is spoken
SH = []  # (start, end, class, line)
for ln, ph, cls in mo.SHOTS: SH.append([T0[ln - 1] + (at(ln - 1, ph) - .08 if ph and ph != 'x' else 0), 0, cls, ln - 1])
for a, b in zip(SH, SH[1:] + [[T0[len(st.LINES)]]]): a[1] = b[0]
def cap(c, ws, t):  # words pop and light up exactly as they are spoken
    s = ' '.join(w for w, _ in ws).upper(); size = 74; f = skia.Font(tf('Anton-Regular'), size)
    while f.measureText(s) > 840: size -= 2; f.setSize(size)
    tw = f.measureText(s) + 9 * (len(ws) - 1); w = tw / 2 + 34; x = 500; shape(c, [(x - w, 1462), (x + w + 7, 1453), (x + w, 1566), (x - w - 7, 1574)], '#0d0b14', .86); shape(c, [(x - w - 7, 1574), (x - w, 1462), (x - w + 9, 1461), (x - w + 2, 1573)], '#ffcf5a'); q = x - tw / 2; k = max([i for i, (_, a) in enumerate(ws) if t >= a - .02] or [0])
    for i, (wd, a) in enumerate(ws): wd = wd.upper(); m_ = f.measureText(wd); e = max(0, 1 - (t - a) / .14) if i == k else 0; c.save(); c.translate(q + m_ / 2, 1541); c.scale(1 + .13 * e, 1 + .13 * e); c.drawString(wd, -m_ / 2, 0, f, fill('#ffcf5a' if i == k else '#fff4d6' if i < k else '#b9b0a4')); c.restore(); q += f.measureText(wd + ' ') + 9
CACHE = {}
def scene(i):
    if i not in CACHE: CACHE.clear(); CACHE[i] = SH[i][2](); p = getattr(mo, 'CUTS', {}).get(SH[i][2]); CACHE[i].cut = T0[SH[i][3]] + at(SH[i][3], p) - .08 - SH[i][0] if p else 0
    return CACHE[i]
def hand(c, t): c.translate(540 + 4.5 * math.sin(t * 1.3) + 2.4 * math.sin(t * 2.9 + 1), 960 + 4.5 * math.sin(t * 1.1 + 2) + 2 * math.sin(t * 3.3)); c.rotate(.16 * math.sin(t * .9 + .5)); c.scale(1.018, 1.018); c.translate(-540, -960)  # the camera is held by a person
def when(ln, ph): return T0[ln - 1] + (at(ln - 1, ph) if ph else 0)
BE = [(when(l, w), k, *o) for l, w, k, *o in getattr(st, 'BEATS', ())]; HU = [(when(l, w) - (.02 if w else 0), *o) for l, w, *o in getattr(st, 'HUD', ())]; CALM = getattr(st, 'CALM', ()); mo.BE_ = BE; mo.CUT_ = {q[2].__name__: T0[q[3]] + at(q[3], getattr(mo, 'CUTS', {})[q[2]]) - .08 - q[0] for q in SH if q[2] in getattr(mo, 'CUTS', {})}; mo.HU_ = [h[0] for h in HU if h[1]]; mo.HUSH_ = [(when(l, w), q) for l, w, q in getattr(st, 'HUSH', ())]
def move(c, k, u, d, t):  # every cut lands with a quick settle, every picture keeps pushing in, key words hit the camera
    calm = SH[k][2].__name__ in CALM; e = 0 if calm or k == 0 else math.exp(-u * 11); dx, dy = ((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]; z = 1 + (.03 if calm else .055) * u / max(d, 1.5) + .1 * e; x = 52 * e * dx; y = 46 * e * dy; fx, fy = 540, 880
    for b, kind, *o in BE:
        v = t - b
        if not SH[k][0] - .05 <= b < SH[k][1] or v < 0: continue
        if kind in ('punch', 'slam'): z += .15 * snap(v, 0, .09) - .05 * ease(v, .1, .9); (fx, fy) = o[0] if o and isinstance(o[0], tuple) else (fx, fy)
        if kind in ('shake', 'slam', 'punch'): q = (34 if kind == 'shake' else 13) * math.exp(-v * 7); x += q * math.sin(v * 71); y += q * math.cos(v * 57)
    c.translate(fx + x, fy + y); c.scale(z, z); c.translate(-fx, -fy)
def slam(c, t):  # one giant word on the beat
    for b, kind, *o in BE:
        v = t - b
        if kind != 'slam' or not 0 <= v < .95: continue
        w = o[0]; q = 1.5 - .5 * snap(v, 0, .1); g = snap(v, .8, .15); Y = o[1] if len(o) > 1 else 760; c.save(); c.translate(540 - 1300 * g, Y); c.rotate(-3); c.scale(q, q); shape(c, [(-700, -150), (700, -150), (700, 130), (-700, 130)], '#0d0b14', .93); shape(c, [(-700, -162), (700, -162), (700, -150), (-700, -150)], '#ffcf5a'); shape(c, [(-700, 130), (700, 130), (700, 142), (-700, 142)], '#ffcf5a'); text(c, w, 0, 78, 250, '#ffcf5a', maxw=900, track=4); c.restore()
def hud(c, t):  # the running count of the episode, top right
    H_ = [h for h in HU if h[0] <= t]
    if not H_ or H_[-1][1] is None: return
    b, lab, val, *o = H_[-1]; v = t - b; hx = o[0] if o else '#ffcf5a'
    if isinstance(val, tuple): a_, z_, d_, suf = val; val = f'{int(round(a_ + (z_ - a_) * cl(v / d_))):,}{suf}'
    f = skia.Font(tf('Anton-Regular'), 62); g = skia.Font(tf('Anton-Regular'), 25); w = max(f.measureText(val), g.measureText(lab) + 2 * len(lab)) + 44; p = 1 + .22 * math.exp(-v * 9); X = 1030; c.save(); c.translate(X, 118); c.scale(p, p); shape(c, [(-w, 0), (8, -5), (0, 106), (-w - 8, 110)], '#0d0b14', .86); shape(c, [(-6, 0), (8, -5), (0, 106), (-12, 106)], hx); text(c, lab, -w / 2 - 6, 33, 25, '#fff4d6', track=2); text(c, val, -w / 2 - 6, 96, 62, hx); c.restore()
def new(): return skia.Surface.MakeRasterN32Premul(W, H)
def done(s): o = new(); o.getCanvas().drawImage(skia.Image.fromarray(finish(s), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0); return o
def frame(t):
    i = max(k for k in range(len(T0)) if t >= T0[k] - 1e-6); q = t - T0[i]; s = new(); c = s.getCanvas()
    if i < len(st.LINES):
        k = max(k for k in range(len(SH)) if t >= SH[k][0] - 1e-6); u = t - SH[k][0]; c.save(); hand(c, t); hasattr(st, 'BEATS') and move(c, k, u, SH[k][1] - SH[k][0], t); scene(k).draw(c, u, SH[k][1] - SH[k][0]); c.restore(); s = done(s); c = s.getCanvas(); h = st.LINES[i][1]
        fd = next(z[1] - z[0] for z in SH if z[3] == i); hE = fd - .16 if 1.6 < fd < 2.96 else 2.8  # a headline leaves with its own picture
        if h and .3 < q < hE + .2:
            k_ = 1 - snap(q, .3, .16) + snap(q, hE, .16); size = 100; f = skia.Font(tf('Anton-Regular'), size)
            while f.measureText(h) + 4 * len(h) > 900: size -= 2; f.setSize(size)
            w = (f.measureText(h) + 4 * len(h)) / 2 + 36; x = 540 - 1300 * k_; shape(c, [(x - w, 240), (x + w + 10, 230), (x + w, 358), (x - w - 10, 368)], '#0d0b14', .88); shape(c, [(x - w - 10, 368), (x - w, 240), (x - w + 12, 239), (x - w + 2, 367)], '#ffcf5a'); text(c, h, x, 336, size, '#fff4d6', track=4, maxw=960)
        slam(c, t); brand(c); hud(c, t)
        if t > .3 and u < .17 and SH[k][3] != SH[k - 1][3]: v = u / .17; x = -300 + 1900 * v; shape(c, [(x, -10), (x + 1500, -10), (x + 1240, 1930), (x - 260, 1930)], '#0d0b14'); shape(c, [(x - 60, -10), (x, -10), (x - 260, 1930), (x - 320, 1930)], '#ffcf5a')
    else:
        scene(len(SH) - 1).draw(c, 4 + q, 9); s = done(s); c = s.getCanvas(); c.drawColor(col('#0c0a1e', .74)); z = 430 * snap(q, .1); LG = skia.Image.open('../fight-night/art/logo.png'); c.drawImageRect(LG, skia.Rect.MakeXYWH(540 - z / 2, 640 - z / 2, z, z), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        k = 1 - snap(q, .35); text(c, 'CHALK & CHAOS', 540 + 1200 * k, 1010, 130, '#fff4d6', track=4); k = 1 - snap(q, .6); text(c, ('' if st.NEXT[0] == 'THE END' else 'NEXT · ') + st.NEXT[0], 540 - 1200 * k, 1130, 56, '#f3b8a6', track=6); text(c, st.NEXT[1], 540 - 1200 * k, 1230, 84, '#ffcf5a', track=3)
    for a, b, x in SUB:
        if a <= t < b: cap(c, x, t)
    return s
def cover():
    k, t, L, sub = st.COVER; sc = scene(k); sc.cover = 1; s = new(); sc.draw(s.getCanvas(), t, 3); sc.cover = 0; s = done(s); c = s.getCanvas()
    shape(c, [(-10, 1400), (1090, 1360), (1090, 1930), (-10, 1930)], '#0d0b14', .92); shape(c, [(-10, 1388), (1090, 1348), (1090, 1364), (-10, 1404)], '#ffcf5a')
    text(c, L[0], 540, 1540, 150, '#fff4d6', track=3); text(c, L[1], 540, 1715, 170, '#ffcf5a', track=3); shape(c, [(60, 232), (1020, 222), (1028, 352), (52, 360)], '#cf2a28'); text(c, sub, 540, 330, 100, '#fff4d6', maxw=900, track=2); brand(c); return s
def surf(fn, *a): return fn(*a).makeImageSnapshot()
def work(job):
    k, a, b = job; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'fast', '-threads', '1', f'/root/fn/seg{n}_{k:02d}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write((surf(cover) if f < CF else surf(frame, (f - CF) / FPS)).toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0; return k
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'still':
        for x in sys.argv[3].split(','): surf(cover).save('/root/fn/r_cover.png') if x == 'c' else surf(frame, float(x)).save(f'/root/fn/r_{x}.png')
        print('total', round(TOTAL, 1), [round(x, 1) for x in T0], len(SUB)); sys.exit()
    # one job per scene (split long ones) so that each worker builds a scene once
    cuts = [0] + [int(np.ceil(q[0] * FPS)) + CF for q in SH[1:]] + [int(np.ceil(T0[len(st.LINES)] * FPS)) + CF, NF + CF]; jobs = []
    for a, b in zip(cuts, cuts[1:]): m = (a + b) // 2; jobs += [(a, m), (m, b)] if b - a > 110 else [(a, b)]
    jobs = [(k, a, b) for k, (a, b) in enumerate(jobs)]
    if 'mix' in sys.argv: import sound; sys.modules['render'] = sys.modules['__main__']; sound.make(n, st, T0, SD, D, LEAD, TOTAL, CF / FPS, SH, mo); sys.exit()
    if 'part' in sys.argv: A_, B_ = map(float, sys.argv[3:5]); jobs_ = [j for j in jobs if j[2] > A_ * FPS + CF and j[1] < B_ * FPS + CF]
    else: jobs_ = jobs
    if 'mux' not in sys.argv:
      with Pool(4) as p: [print('seg', k, flush=True) for k in p.imap_unordered(work, sorted(jobs_, key=lambda j: j[1] - j[2]), 1)]
    open(f'/root/fn/list{n}.txt', 'w').write(''.join(f"file 'seg{n}_{k:02d}.mp4'\n" for k, _, _ in jobs)); import sound; sys.modules['render'] = sys.modules['__main__']; sound.make(n, st, T0, SD, D, LEAD, TOTAL, CF / FPS, SH, mo)
    surf(cover).save(f'/root/fn/cover{n}.png'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'/root/fn/cover{n}.png', '-q:v', '2', f'out/{st.NAME}-cover.jpg'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'/root/fn/list{n}.txt', '-i', f'/root/fn/mix{n}.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'out/{st.NAME}-tiktok.mp4'], check=True); print('DONE')
