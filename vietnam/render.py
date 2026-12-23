# usage: render.py N [still t1,t2.. | mux]  (mux = redo sound only, reuse picture segments) -> out/<name>-tiktok.mp4 (thumbnail = first frames) + cover jpg. 24 fps, four workers.
import sys, os, importlib, subprocess, re, soundfile as sf, skia, numpy as np
from multiprocessing import Pool
from film import *
n = sys.argv[1]; st = importlib.import_module(f'story{n}'); FPS, GAP, LEAD, CF = 24, .5, .3, 5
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
def cap(c, s):
    s = s.upper(); f = skia.Font(tf('Anton-Regular'), 66); w = min(860, f.measureText(s)) / 2 + 34; x = 500
    shape(c, [(x - w, 1468), (x + w + 6, 1460), (x + w, 1566), (x - w - 6, 1572)], '#0d0b14', .82); text(c, s, x, 1542, 66, '#fff4d6', maxw=860)
CACHE = {}
def scene(i):
    if i not in CACHE: CACHE.clear(); m = importlib.import_module(f'scenes{n}'); CACHE[i] = m.SCENES[i]()
    return CACHE[i]
def frame(c, t):
    i = max(k for k in range(len(T0)) if t >= T0[k] - 1e-6); q = t - T0[i]
    if i < len(st.LINES):
        s = scene(i); c.drawColor(skia.ColorBLACK); s.draw(c, q, SD[i]); h = st.LINES[i][1]
        if h and q > .55: k = 1 - snap(q, .55, .16); text(c, h, 543 - 1200 * k, 321, 92, '#000000', a=.35, track=4, maxw=940); text(c, h, 540 - 1200 * k, 318, 92, '#fff4d6', track=4, maxw=940)
        brand(c)
    else:
        s = scene(i - 1); s.draw(c, 9, 9); c.drawColor(col('#0c0a1e', .72)); z = 430 * snap(q, .1); LG = skia.Image.open('../fight-night/art/logo.png'); c.drawImageRect(LG, skia.Rect.MakeXYWH(540 - z / 2, 640 - z / 2, z, z), skia.SamplingOptions(skia.CubicResampler.Mitchell()))
        k = 1 - snap(q, .35); text(c, 'CHALK & CHAOS', 540 + 1200 * k, 1010, 130, '#fff4d6', track=4); k = 1 - snap(q, .7); text(c, 'NEXT · ' + st.NEXT[0], 540 - 1200 * k, 1130, 56, '#f3b8a6', track=6); text(c, st.NEXT[1], 540 - 1200 * k, 1230, 84, '#ffcf5a', track=3)
    for a, b, s in SUB:
        if a <= t < b: cap(c, s)
def cover(c):
    k, t, L, sub = st.COVER; s = scene(k - 1); s.cover = 1; s.draw(c, SD[k - 1] * t, SD[k - 1]); s.cover = 0
    shape(c, [(-10, 1330), (1090, 1290), (1090, 1930), (-10, 1930)], '#0d0b14', .9); shape(c, [(-10, 1318), (1090, 1278), (1090, 1294), (-10, 1334)], '#ffcf5a')
    text(c, L[0], 540, 1470, 150, '#fff4d6', track=3); text(c, L[1], 540, 1650, 180, '#ffcf5a', track=3); shape(c, [(60, 232), (1020, 222), (1028, 352), (52, 360)], '#cf2a28'); text(c, sub, 540, 330, 100, '#fff4d6', maxw=900, track=2); brand(c)
def surf(fn, *a): s = skia.Surface.MakeRasterN32Premul(W, H); fn(s.getCanvas(), *a); return s.makeImageSnapshot()
def work(job):
    k, a, b = job; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '19', '-preset', 'fast', '-threads', '1', f'/root/fn/seg{n}_{k:02d}.mp4'], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write((surf(cover) if f < CF else surf(frame, (f - CF) / FPS)).toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
    p.stdin.close(); assert p.wait() == 0; return k
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'still':
        for x in sys.argv[3].split(','): surf(cover).save('/root/fn/r_cover.png') if x == 'c' else surf(frame, float(x)).save(f'/root/fn/r_{x}.png')
        print('total', round(TOTAL, 1), [round(x, 1) for x in T0], len(SUB)); sys.exit()
    # one job per scene (split long ones) so that each worker builds a scene once
    cuts = [0] + [int(np.ceil(t * FPS)) + CF for t in T0[1:]] + [NF + CF]; jobs = []
    for a, b in zip(cuts, cuts[1:]): m = (a + b) // 2; jobs += [(a, m), (m, b)]
    jobs = [(k, a, b) for k, (a, b) in enumerate(jobs)]
    if 'mux' not in sys.argv:
      with Pool(4) as p: [print('seg', k, flush=True) for k in p.imap_unordered(work, sorted(jobs, key=lambda j: j[1] - j[2]), 1)]
    open(f'/root/fn/list{n}.txt', 'w').write(''.join(f"file 'seg{n}_{k:02d}.mp4'\n" for k, _, _ in jobs)); import sound; sound.make(n, st, T0, SD, D, LEAD, TOTAL, CF / FPS)
    surf(cover).save(f'/root/fn/cover{n}.png'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'/root/fn/cover{n}.png', '-q:v', '2', f'out/{st.NAME}-cover.jpg'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'/root/fn/list{n}.txt', '-i', f'/root/fn/mix{n}.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'out/{st.NAME}-tiktok.mp4'], check=True); print('DONE')
