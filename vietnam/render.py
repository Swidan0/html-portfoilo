# usage: render.py N [still t1,t2.. | mux]  (mux = redo sound only, reuse picture segments) -> out/<name>-tiktok.mp4 (thumbnail = first frames) + cover jpg. 24 fps, four workers.
import sys, os, importlib, subprocess, re, soundfile as sf, skia, numpy as np
from multiprocessing import Pool
from film10 import *
n = sys.argv[1]; st = importlib.import_module(f'story{n}'); FPS, GAP, LEAD, CF = 24, .5, .3, 5
mo = importlib.import_module(f'scenes{n}')
D = [len(sf.read(f'vo/e{n}_{i}.wav')[0]) / 44100 for i in range(1, len(st.LINES) + 2)]
T0, x = [], 0.
for d in D: T0.append(x); x += d + GAP + LEAD
D[-1] += .7; TOTAL = x + .7; SD = [b - a for a, b in zip(T0, T0[1:] + [TOTAL])]; NF = int(TOTAL * FPS)
TXT = [l[0] for l in st.LINES] + [st.END]
def chunks(s):
    for a, b in (('nineteen fifty four', '1954'), ('nineteen forty five', '1945'), ('Fifty six', '56'), ('eleven thousand', '11,000'), ('March thirteenth', 'March 13'), ('May seventh', 'May 7')) + getattr(st, 'NUM', ()): s = s.replace(a, b)
    out, cur = [], []
    for w in s.split():
        cur.append(w)
        if len(' '.join(cur)) > 19 or re.search(r'[.,?!]$', w) and len(' '.join(cur)) > 8: out.append(' '.join(cur)); cur = []
    if cur: out.append(' '.join(cur)) if len(' '.join(cur)) > 6 or not out else out.__setitem__(-1, out[-1] + ' ' + ' '.join(cur))
    return out
SUB = []
for s, t0, d in zip(TXT, T0, D):
    cs = chunks(s); w = [len(c) + 5 * bool(re.search(r'[.?!]$', c)) + 2 * c.endswith(',') + 2 for c in cs]; t = t0 + LEAD
    for c, k in zip(cs, w): e = t + d * k / sum(w); SUB.append((t, e, c)); t = e
LOGO = None
def brand(c):
    global LOGO
    LOGO = LOGO or skia.Image.open('../fight-night/art/logo.png'); c.drawImageRect(LOGO, skia.Rect.MakeXYWH(48, 118, 92, 92), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
    for dx, a in ((3, '#000000'), (0, '#fff4d6')): text(c, 'CHALK & CHAOS', 158 + dx, 160 + dx, 42, a, align='l', a=.35 if dx else 1, track=2); text(c, st.PART, 158 + dx, 202 + dx, 28, a, align='l', a=.35 if dx else .85, track=3)
def at(line, phrase):  # second (from the start of the line) at which a phrase is spoken
    s = TXT[line]; k = s.index(phrase); w = lambda q: len(q) + 5 * len(re.findall(r'[.?!]', q)) + 2 * q.count(','); return LEAD + D[line] * w(s[:k]) / w(s)
SH = []  # (start, end, class, line)
for ln, ph, cls in mo.SHOTS: SH.append([T0[ln - 1] + (at(ln - 1, ph) - .08 if ph and ph != 'x' else 0), 0, cls, ln - 1])
for a, b in zip(SH, SH[1:] + [[T0[len(st.LINES)]]]): a[1] = b[0]
def cap(c, s, k):  # words light up as they are spoken
    s = s.upper(); size = 70; f = skia.Font(tf('Anton-Regular'), size)
    while f.measureText(s) > 830: size -= 2; f.setSize(size)
    tw = f.measureText(s); w = tw / 2 + 34; x = 500; shape(c, [(x - w, 1462), (x + w + 7, 1453), (x + w, 1566), (x - w - 7, 1574)], '#0d0b14', .86); shape(c, [(x - w - 7, 1574), (x - w, 1462), (x - w + 9, 1461), (x - w + 2, 1573)], '#ffcf5a')
    q = x - tw / 2; n_ = 0
    for wd in s.split(' '): on = n_ <= k * len(s) < n_ + len(wd) + 1; c.drawString(wd, q, 1540 - 3 * on, f, fill('#ffcf5a' if on else '#fff4d6')); q += f.measureText(wd + ' '); n_ += len(wd) + 1
CACHE = {}
def scene(i):
    if i not in CACHE: CACHE.clear(); CACHE[i] = SH[i][2](); p = getattr(mo, 'CUTS', {}).get(SH[i][2]); CACHE[i].cut = T0[SH[i][3]] + at(SH[i][3], p) - .08 - SH[i][0] if p else 0
    return CACHE[i]
def new(): return skia.Surface.MakeRasterN32Premul(W, H)
def done(s): o = new(); o.getCanvas().drawImage(skia.Image.fromarray(finish(s), colorType=skia.kBGRA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True), 0, 0); return o
def frame(t):
    i = max(k for k in range(len(T0)) if t >= T0[k] - 1e-6); q = t - T0[i]; s = new(); c = s.getCanvas()
    if i < len(st.LINES):
        k = max(k for k in range(len(SH)) if t >= SH[k][0] - 1e-6); u = t - SH[k][0]; scene(k).draw(c, u, SH[k][1] - SH[k][0]); s = done(s); c = s.getCanvas(); h = st.LINES[i][1]
        if h and .3 < q < 3.0:
            k_ = 1 - snap(q, .3, .16) + snap(q, 2.8, .16); size = 100; f = skia.Font(tf('Anton-Regular'), size)
            while f.measureText(h) + 4 * len(h) > 900: size -= 2; f.setSize(size)
            w = (f.measureText(h) + 4 * len(h)) / 2 + 36; x = 540 - 1300 * k_; shape(c, [(x - w, 240), (x + w + 10, 230), (x + w, 358), (x - w - 10, 368)], '#0d0b14', .88); shape(c, [(x - w - 10, 368), (x - w, 240), (x - w + 12, 239), (x - w + 2, 367)], '#ffcf5a'); text(c, h, x, 336, size, '#fff4d6', track=4, maxw=960)
        brand(c)
        if t > .3 and u < .17 and SH[k][3] != SH[k - 1][3]: v = u / .17; x = -300 + 1900 * v; shape(c, [(x, -10), (x + 1500, -10), (x + 1240, 1930), (x - 260, 1930)], '#0d0b14'); shape(c, [(x - 60, -10), (x, -10), (x - 260, 1930), (x - 320, 1930)], '#ffcf5a')
    else:
        scene(len(SH) - 1).draw(c, 4 + q, 9); s = done(s); c = s.getCanvas(); c.drawColor(col('#0c0a1e', .74)); z = 430 * snap(q, .1); LG = skia.Image.open('../fight-night/art/logo.png'); c.drawImageRect(LG, skia.Rect.MakeXYWH(540 - z / 2, 640 - z / 2, z, z), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        k = 1 - snap(q, .35); text(c, 'CHALK & CHAOS', 540 + 1200 * k, 1010, 130, '#fff4d6', track=4); k = 1 - snap(q, .6); text(c, 'NEXT · ' + st.NEXT[0], 540 - 1200 * k, 1130, 56, '#f3b8a6', track=6); text(c, st.NEXT[1], 540 - 1200 * k, 1230, 84, '#ffcf5a', track=3)
    for a, b, x in SUB:
        if a <= t < b: cap(c, x, (t - a) / (b - a))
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
    if 'mux' not in sys.argv:
      with Pool(4) as p: [print('seg', k, flush=True) for k in p.imap_unordered(work, sorted(jobs, key=lambda j: j[1] - j[2]), 1)]
    open(f'/root/fn/list{n}.txt', 'w').write(''.join(f"file 'seg{n}_{k:02d}.mp4'\n" for k, _, _ in jobs)); import sound; sound.make(n, st, T0, SD, D, LEAD, TOTAL, CF / FPS, [q[0] for q in SH])
    surf(cover).save(f'/root/fn/cover{n}.png'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'/root/fn/cover{n}.png', '-q:v', '2', f'out/{st.NAME}-cover.jpg'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'/root/fn/list{n}.txt', '-i', f'/root/fn/mix{n}.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'out/{st.NAME}-tiktok.mp4'], check=True); print('DONE')
