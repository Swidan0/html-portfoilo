"""Chalk & Chaos on top of the painted film: chalk marks drawn live, the two logo characters (Chalk, the stick man, and Chaos, the lit bomb), close-up cuts, four scene changes and the logo ending.
A doodle is a function f(c, u, d): canvas, seconds since it started, how long it lives. Marks with .world = 1 stick to the picture under the moving camera, the others to the screen."""
from film10 import *
CREAM, YEL, RED, BOARD = '#f8f4e6', '#ffd24a', '#ff6a52', '#1d4432'
_G = {}
def dk(h, k): return '#' + ''.join(f'{int(int(h[i:i + 2], 16) * (1 - k)):02x}' for i in (1, 3, 5))
def grain(h):  # chalk: the paint is broken by the grain of the board
    if h not in _G:
        r = np.random.default_rng(4); bl = lambda sx, sy: cv2.GaussianBlur(np.tile(r.random((256, 256)).astype(np.float32), (3, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[256:512, 256:512]; n = bl(.8, .8); n = (n - n.min()) / (n.max() - n.min()); s = bl(9, 1.1); s = (s - s.min()) / (s.max() - s.min())
        a = np.clip(.82 + (n - .42) * 1.9 + (s - .45) * .9, .5, 1); q = np.zeros((256, 256, 4), np.uint8); q[..., :3] = (np.array(C(h))[None, None] * a[..., None]).astype(np.uint8); q[..., 3] = (a * 255).astype(np.uint8)
        _G[h] = skia.Image.fromarray(np.ascontiguousarray(q), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True).makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Matrix())
    return _G[h]
def chalkp(h, w=0, a=1.):
    p = skia.Paint(AntiAlias=True, Alphaf=a); p.setShader(grain(h))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
def curve(*P, n=22):  # smooth line through points
    P = np.array(P, float)
    if len(P) == 2: return [tuple(P[0] + (P[1] - P[0]) * i / n) for i in range(n + 1)]
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        for k in range(n): t = k / n; a, b, c_, d = Q[i - 1:i + 3]; out.append(tuple(.5 * (2 * b + (c_ - a) * t + (2 * a - 5 * b + 4 * c_ - d) * t * t + (3 * b - a - 3 * c_ + d) * t ** 3)))
    return out + [tuple(P[-1])]
def line_(c, pts, k=1., w=10, h=CREAM, seed=0, t=0., wob=2.2, sh=.42):  # the first k of a line, redrawn eight times a second so that it lives
    if k <= 0 or len(pts) < 2: return
    A = np.array(pts, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(A, axis=0).T))]; e = L[-1] * min(1, k); m = L <= e; B = A[m]
    if k < 1: i = min(int(m.sum()), len(A) - 1); q = (e - L[i - 1]) / max(1e-6, L[i] - L[i - 1]); B = np.vstack([B, A[i - 1] + (A[i] - A[i - 1]) * q])
    if len(B) < 2: return
    r = np.random.default_rng(abs(int(seed)) * 97 + int(t * 8) % 5); s = np.linspace(0, 1, len(B)); j = sum(np.sin(s[:, None] * f * L[-1] / 160 + r.uniform(0, 6.3, 2)) * wob / (i + 1) for i, f in enumerate((1.3, 3.1, 6.2))); B = B + j; p = skia.Path(); p.moveTo(*B[0]); [p.lineTo(*q) for q in B[1:]]
    if sh: c.save(); c.translate(3, 5); c.drawPath(p, skia.Paint(AntiAlias=True, Color=col('#08070c', sh), Style=skia.Paint.kStroke_Style, StrokeWidth=w + 7, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)); c.restore()
    c.drawPath(p, chalkp(h, w))
def circ(x, y, rx, ry=None, turns=1., a0=-1.9, n=64): ry = ry or rx; return [(x + rx * math.cos(a0 + 6.283 * turns * i / n) * (1 + .03 * i / n), y + ry * math.sin(a0 + 6.283 * turns * i / n) * (1 + .05 * i / n)) for i in range(int(n) + 1)]
def ctext(c, s, x, y, size, h=CREAM, k=1., font='CabinSketch-Bold', maxw=960, sh=.5):  # chalk lettering, written from left to right
    f = skia.Font(tf(font), size)
    while f.measureText(s) > maxw: size -= 2; f.setSize(size)
    w = f.measureText(s); x0 = x - w / 2; c.save(); c.clipRect(skia.Rect.MakeLTRB(x0 - 30, y - size * 1.2, x0 - 30 + (w + 60) * min(1, k), y + size * .5))
    if sh: c.drawString(s, x0 + 3, y + 5, f, skia.Paint(AntiAlias=True, Color=col('#08070c', sh), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=size * .1, StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s, x0, y, f, skia.Paint(AntiAlias=True, Color=col(dk(h, .3)), Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=size * .055, StrokeJoin=skia.Paint.kRound_Join)); c.drawString(s, x0, y, f, fill(h)); p = chalkp(h); c.drawString(s, x0, y, f, p); c.restore()
# ---------- marks ----------
def W_(f, snd='chalk'): f.world = 1; f.snd = snd; return f
def S_(f, snd='chalk'): f.world = 0; f.snd = snd; return f
def ring(x, y, rx, ry=None, h=YEL, w=12): return W_(lambda c, u, d: line_(c, circ(x, y, rx, ry, 1.85, n=90), ease(u, 0, .34), w, h, x, u))
def arrow(x0, y0, x1, y1, bend=.25, h=YEL, w=12, head=54):
    mx, my = (x0 + x1) / 2 - (y1 - y0) * bend, (y0 + y1) / 2 + (x1 - x0) * bend; P = curve((x0, y0), (mx, my), (x1, y1)); a = math.atan2(y1 - P[-6][1], x1 - P[-6][0])
    def f(c, u, d): j = 7 * math.sin(u * 9) if u > .4 else 0; c.save(); c.translate(-j * math.cos(a), -j * math.sin(a)); line_(c, P, ease(u, 0, .2), w, h, x0, u); [line_(c, [(x1, y1), (x1 - head * math.cos(a + q), y1 - head * math.sin(a + q))], ease(u, .18, .27), w, h, x1 + q, u) for q in (-.55, .55)]; c.restore()
    return W_(f)
def cross(x, y, r, h=RED, w=22): return W_(lambda c, u, d: (line_(c, [(x - r, y - r), (x + r, y + r)], ease(u, 0, .11), w, h, 1, u), line_(c, [(x + r, y - r * .95), (x - r, y + r * 1.05)], ease(u, .14, .25), w, h, 2, u)), 'chalk2')
def tick(x, y, r, h='#8df0a0', w=22): return W_(lambda c, u, d: line_(c, [(x - r, y), (x - r * .3, y + r * .7), (x + r, y - r * .8)], ease(u, 0, .22), w, h, 1, u))
def under(x0, y, x1, h=RED, w=11): return W_(lambda c, u, d: (line_(c, curve((x0, y), ((x0 + x1) / 2, y + 7), (x1, y - 5)), ease(u, 0, .16), w, h, 3, u), line_(c, curve((x1 - 20, y + 20), ((x0 + x1) / 2, y + 23), (x0 + 30, y + 17)), ease(u, .16, .3), w, h, 4, u)))
def path(P, h=YEL, w=12, dur=.4): Q = curve(*P); return W_(lambda c, u, d: line_(c, Q, ease(u, 0, dur), w, h, 5, u))
def tally(x, y, n, s=1., h=CREAM, step=.13): return W_(lambda c, u, d: [line_(c, [(x + (i % 5) * 34 * s + (i // 5) * 210 * s, y), (x + (i % 5) * 34 * s + (i // 5) * 210 * s + 5, y + 120 * s)] if i % 5 < 4 else [(x - 26 * s + (i // 5) * 210 * s, y + 96 * s), (x + 128 * s + (i // 5) * 210 * s, y + 18 * s)], ease(u, i * step, i * step + .09), 11 * s, h, i, u) for i in range(n)])
def word(s, x, y, size=110, ang=-4, h=CREAM, dur=.24, world=0, lines=None):
    L = s.split('\n')
    def f(c, u, d): p = 1 + .16 * math.exp(-u * 13) * math.cos(u * 30); c.save(); c.translate(x, y); c.rotate(ang + .8 * math.sin(int(u * 8) * 2.1)); c.scale(p, p); [ctext(c, q, 0, i * size * .92, size, h, ease(u, i * .12, dur + i * .12) * 1.02) for i, q in enumerate(L)]; c.restore()
    f.snd = 'chalk'; f.world = world; return f
# ---------- Chalk, the man in the logo (feet at 0,0, 330 tall) ----------
def man_(c, pose, t, h=CREAM, face='dot', chalk=1, w=13, soot=0, aim=-.5):
    s_, k = math.sin, math.cos; hip, neck = [0, -132], [0, -236]; hx, hy = 0, -286; fL, fR, kL, kR = [-34, 0], [36, 0], None, None; aL, aR = [-86, -140], [84, -276]; eL, eR = None, None; b = 4 * s_(t * 5)
    if pose == 'run':
        q = t * 17; hip = [0, -138 + 9 * abs(s_(q))]; neck = [26, hip[1] - 100]; hx, hy = 40, neck[1] - 48
        def leg(p): a = .95 * s_(p); kx, ky = hip[0] + 70 * s_(a), hip[1] + 70 * k(a); b_ = a - .25 - .95 * max(0, k(p)); return [kx, ky], [kx + 70 * s_(b_), ky + 70 * k(b_)]
        (kL, fL), (kR, fR) = leg(q), leg(q + math.pi); arm = lambda p: (lambda a: ([neck[0] + 55 * s_(a), neck[1] + 20 + 55 * k(a)], [neck[0] + 55 * s_(a) + 50 * s_(a + 1.5), neck[1] + 20 + 55 * k(a) + 50 * k(a + 1.5)]))(1. * s_(p)); eL, aL = arm(q + math.pi); eR, aR = arm(q)
    elif pose == 'shrug': u_ = min(1, t * 6) * (1 + .1 * s_(t * 6)); neck[1] += 6 * u_; hy += 14 * u_; eL, eR = [-62, -168], [62, -168]; aL, aR = [-112, -190 - 40 * u_], [112, -190 - 40 * u_]
    elif pose == 'point': eR = None; aR = [neck[0] + 118 * k(aim), neck[1] + 26 + 118 * s_(aim)]; aR[0] += 7 * s_(t * 10); aL = [-60, -140]; eL = [-66, -190]
    elif pose == 'cover': j = 3.5 * s_(t * 46); hip = [j, -84]; neck = [8 + j, -166]; hx, hy = 14 + j, -208; kL, kR = [-46, -70], [52, -70]; eL, eR = [-52, -216], [72, -216]; aL, aR = [-14 + j, -262], [44 + j, -262]
    elif pose == 'cheer': j = -46 * abs(s_(t * 8)); hip[1] += j; neck[1] += j; hy += j; fL, fR = [-40 - (j / 5), j * .7], [42 - j / 5, j * .7]; aL, aR = [-88, neck[1] - 78], [90, neck[1] - 82]
    elif pose == 'wave': aR = [92 + 26 * s_(t * 14), -326]; eR = [74, -232]
    elif pose == 'think': eR = [58, -168]; aR = [22, -246]; aL = [44, -176]; eL = [-52, -172]
    elif pose == 'look': eR = [76, -252]; aR = [26, -304]; neck = [14, -234]; hx = 22; aL = [-60, -140]
    elif pose == 'pull': q = .5 + .5 * s_(t * 7); hip = [-18 - 10 * q, -118]; neck = [-66 - 16 * q, -206]; hx, hy = -88 - 18 * q, -250; fL, fR = [-6, 0], [56, 0]; aL = aR = [56, -190]
    elif pose == 'write': aR = [104 + 20 * s_(t * 34), -262 + 26 * s_(t * 23)]; eR = [70, -206]
    elif pose == 'chute': hip = [10 * s_(t * 3), -132]; fL, fR = [-24 + 26 * s_(t * 6), 0], [28 + 26 * s_(t * 6 + 2), 0]; aL, aR = [-54, -330], [54, -330]
    elif pose == 'pinch': aR = [112, -250]; aL = [-60, -150]; neck = [10, -234]; hx = 18
    else: hy += b * .5; aR = [84, -276 + b]; aL = [-86, -140 + b]
    L = lambda P, sd: line_(c, P if len(P) > 2 else curve(*P, n=6), 1, w, h, sd, t, 1.6)
    L([hip] + ([kL] if kL else []) + [fL], 1); L([hip] + ([kR] if kR else []) + [fR], 2); L([neck, hip], 3); sh_ = [neck[0], neck[1] + 26]; L([sh_] + ([eL] if eL else []) + [aL], 4); L([sh_] + ([eR] if eR else []) + [aR], 5)
    c.drawCircle(hx, hy, 46, fill('#0c1512' if not soot else '#08070a', .5 if not soot else .9)); line_(c, circ(hx, hy, 46, n=26), 1, w, h, 6, t, 1.2)
    if chalk and pose not in ('chute', 'cover'): c.save(); c.translate(*aR); c.rotate(-32); shape(c, [(-19, -23), (19, -23), (19, 23), (-19, 23)], h); c.restore()
    ex = hx + (12 if pose in ('run', 'point', 'look', 'pinch') else 0); bl = (t % 1.9) < .09
    for q in (-1, 1): (c.drawCircle(ex + q * 15, hy - 5, 6.5 if face != 'wide' else 9, fill(h)) if not bl else line(c, ex + q * 15 - 8, hy - 5, ex + q * 15 + 8, hy - 5, 4, h))
    m_ = dict(smile=[(-15, 13), (0, 24), (15, 13)], sad=[(-14, 24), (0, 14), (14, 24)], flat=[(-13, 18), (13, 18)], wob=[(-16, 18), (-6, 13), (4, 21), (15, 15)]).get(face)
    if m_: line_(c, [(ex + x, hy + y) for x, y in (curve(*m_, n=5))], 1, 5, h, 8, 0, 0, 0)
    else: c.drawCircle(ex, hy + 19, 7 + 3 * (face == 'wide'), fill(h))
    if soot: [line_(c, [(hx - 20 + i * 14, hy - 44), (hx - 34 + i * 20, hy - 74 - 8 * (i % 2))], 1, 7, h, 20 + i, t) for i in range(4)]
def spark(c, x, y, r, t):
    g = rng(int(t * 24)); q = g.uniform(.8, 1.25); shape(c, [(x + math.cos(i * math.pi / 8 + t * 3) * r * q * (1 if i % 2 == 0 else .42), y + math.sin(i * math.pi / 8 + t * 3) * r * q * (1 if i % 2 == 0 else .42)) for i in range(16)], CREAM); c.drawCircle(x, y, r * .42, fill('#ffd400')); glow(c, x, y, r * 3.4, '#ffb03a', .5)
    for i in range(7): a = g.uniform(0, 6.3); z = g.uniform(1.1, 2.6) * r; line(c, x + math.cos(a) * z, y + math.sin(a) * z, x + math.cos(a) * (z + r * .4), y + math.sin(a) * (z + r * .4), 4, YEL, .9)
def bomb_(c, t, fuse=1., face='grin', h=CREAM, r=78, lit=1, w=13):  # Chaos: centre 0,0
    c.drawCircle(0, 0, r, fill('#08120e', .62)); line_(c, circ(0, 0, r, n=44), 1, w, h, 9, t, 1.4); x0, y0 = r * .5, -r * .86; P = curve((x0, y0), (x0 + r * .22, y0 - r * .42), (x0 + r * .62, y0 - r * .52)); n = max(2, int(len(P) * max(.06, fuse))); line_(c, P[:n], 1, w * .8, h, 10, t, .8); x, y = P[n - 1]
    lit and spark(c, x, y, r * .34, t); c.save(); c.scale(r / 78, r / 78)
    if face == 'grin': [line_(c, [(q * 40, -26), (q * 12, -10)], 1, 8, h, 11 + q, 0, 0, 0) for q in (-1, 1)]; [c.drawCircle(q * 24, 0, 8, fill(h)) for q in (-1, 1)]; line_(c, curve((-36, 20), (0, 46), (36, 20)), 1, 8, h, 13, 0, 0, 0); [line_(c, [(x_, 30 + 6 * (1 - abs(x_) / 20)), (x_, 42 - abs(x_) * .3)], 1, 4, h, 1, 0, 0, 0) for x_ in (-14, 0, 14)]
    elif face == 'oh': [c.drawCircle(q * 24, -6, 10, fill(h)) for q in (-1, 1)]; c.drawCircle(0, 30, 11, fill(h))
    elif face == 'sleep': [line_(c, curve((q * 24 - 13, -4), (q * 24, 5), (q * 24 + 13, -4)), 1, 7, h, 1, 0, 0, 0) for q in (-1, 1)]; line_(c, curve((-14, 24), (0, 32), (14, 24)), 1, 7, h, 1, 0, 0, 0)
    c.restore()
def man(pose, x, y, s=1., x1=None, y1=None, face='dot', flip=1, aim=-.5, say=None, sx=0, sy=-400, ss=84, up=1, chalk=1, snd='pop'):  # pops up from below (up=1) or moves from x to x1
    def f(c, u, d):
        k = cl(u / d); X = x if x1 is None else lerp(x, x1, k); Y = y if y1 is None else lerp(y, y1, k); q = snap(u, 0, .13) if up and x1 is None else 1; sq = 1 + .22 * math.exp(-u * 11) * math.cos(u * 26) if up and x1 is None else 1
        c.save(); c.translate(X, Y); c.scale(s * flip * (2 - sq), s * sq * max(.02, q)); man_(c, pose, u, face=face, aim=aim, chalk=chalk)
        if pose == 'chute': line_(c, curve((-150, -520), (0, -640), (150, -520)), 1, 12, CREAM, 3, u); line_(c, curve((-150, -520), (-76, -545), (0, -520), (76, -545), (150, -520)), 1, 9, CREAM, 4, u); [line_(c, [(a, -522), (b, -330)], 1, 6, CREAM, 5 + a, u) for a, b in ((-150, -54), (0, -54), (0, 54), (150, 54))]
        c.restore()
        if say: word(say, X + sx, Y + sy * s, ss, -3)(c, max(0, u - .1), d)
    f.snd = snd; f.world = 0; return f
def bomb(x, y, r=78, x1=None, face='grin', fuse=1.): 
    def f(c, u, d): k = cl(u / d); X = x if x1 is None else lerp(x, x1, k); q = snap(u, 0, .13) if x1 is None else 1; c.save(); c.translate(X, y - abs(math.sin(u * 7)) * 16); c.scale(max(.02, q), max(.02, q)); c.rotate(math.degrees((X - x) / r) if x1 is not None else 7 * math.sin(u * 12)); bomb_(c, u, fuse * (1 - .6 * k), face, r=r); c.restore()
    f.snd = 'fuse'; f.world = 0; return f
def both(*F):
    def f(c, u, d): [q(c, u, d) for q in F]
    f.world = F[0].world; f.snd = F[0].snd; return f
def lay(c, f, u, d):  # a doodle leaves like a wiped board
    o = ease(u, d - .14, d)
    if o > 0: c.saveLayerAlpha(None, int(255 * (1 - o)))
    f(c, u, d); o > 0 and c.restore()
# ---------- changing the scene ----------
def burst(r, seed, n=17, x=540, y=900): g = rng(seed); return [(x + math.cos(6.283 * i / (2 * n) + .1) * r * (1.16 + g.uniform(-.1, .14) if i % 2 == 0 else .74), y + math.sin(6.283 * i / (2 * n) + .1) * r * (1.16 + g.uniform(-.1, .14) if i % 2 == 0 else .74)) for i in range(2 * n)]
def hole(c, r, seed, h):  # everything outside a star
    p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd); p.addRect(skia.Rect.MakeLTRB(-20, -20, 1100, 1940))
    if r > 2: q = burst(r, seed); p.moveTo(*q[0]); [p.lineTo(*z) for z in q[1:]]; p.close()
    c.drawPath(p, fill(h))
KINDS = ('boom', 'chalk', 'whip', 'wipe'); PRE = dict(boom=.15, chalk=.15, whip=.11, wipe=0., dip=.12); POST = dict(boom=.2, chalk=.19, whip=.17, wipe=.17, dip=.2)
def change(s, v, kind, seed):  # v: seconds from the cut (negative before it)
    c = s.getCanvas()
    if kind == 'boom':
        if v < 0: k = 1 + v / .15; [shape(c, burst(z * k ** 1.4, seed + i), h) for i, (z, h) in enumerate(((2150, '#0d0b14'), (1650, '#e8502a'), (1200, YEL), (700, '#fffbe8')))]
        else: k = (v / .2) ** 1.5; hole(c, 1750 * k, seed, '#ffcf5a'); hole(c, 1500 * k + 110, seed, '#0d0b14') if 0 else None; hole(c, 2050 * k + 1, seed + 1, '#0d0b14')
    elif kind == 'chalk':
        for i in range(8):
            y = -80 + i * 270; a = cl(((v + .15) / .15) * 1.9 - i * .11) if v < 0 else 1; b = cl((v / .19) * 1.9 - i * .11) if v >= 0 else 0; x0, x1 = -200 + 1500 * b, -200 + 1500 * a
            if x1 - x0 > 5: P = [(x0, y + 60 - (x0 + 200) * .06), (x1, y + 60 - (x1 + 200) * .06)]; c.drawPath(_p(P), skia.Paint(AntiAlias=True, Color=col(BOARD), Style=skia.Paint.kStroke_Style, StrokeWidth=322, StrokeCap=skia.Paint.kRound_Cap)); [line_(c, [(x0, P[0][1] + q), (x1, P[1][1] + q)], 1, 9, CREAM, i * 7 + q, v, 5, 0) for q in (-104, 12, 118)]
    elif kind == 'whip':
        im = s.makeImageSnapshot().makeSubset(skia.IRect.MakeWH(W, H)); o = -1150 * ((v + .11) / .11) ** 2 if v < 0 else 1150 * (1 - v / .17) ** 2.2; c.clear(skia.ColorBLACK); m_ = skia.SamplingOptions(skia.FilterMode.kLinear)
        for j in range(7): q = o * (1 + .09 * (j - 3)); [c.drawImage(im, q + z, 0, m_, skia.Paint(Alphaf=1 / (j + 1))) for z in (-W, 0, W)]
    elif kind == 'dip': c.drawColor(col('#07060c', 1 + v / .12 if v < 0 else 1 - v / .2))
    elif v >= 0: x = -300 + 1900 * v / .17; shape(c, [(x, -10), (x + 1500, -10), (x + 1240, 1930), (x - 260, 1930)], '#0d0b14'); shape(c, [(x - 60, -10), (x, -10), (x - 260, 1930), (x - 320, 1930)], '#ffcf5a')
def _p(P): p = skia.Path(); p.moveTo(*P[0]); [p.lineTo(*q) for q in P[1:]]; return p
# ---------- the ending: the logo draws itself, the bomb goes off, and the next episode is behind it ----------
_B = {}
def board():
    if 'b' not in _B:
        n = noise(5, 260, 200) * .6 + noise(6, 700, 60) * .4; v = np.exp(-(((xx - 540 - M) / 900) ** 2 + ((yy - 760 - M) / 1250) ** 2)); rgb = np.array(C('#1a3d2d'), np.float32) * (.55 + .62 * v)[..., None] + (n[..., None] - .5) * 16 + np.array((235, 240, 228), np.float32) * (np.clip(n - .56, 0, 1) * .34)[..., None]; im = to_image(rgb, np.ones((LH, LW), np.float32)); g = rng(8)
        def f(c): [c.drawCircle(g.uniform(0, 1080), g.uniform(0, 1920), g.uniform(1, 2.6), fill(CREAM, g.uniform(.08, .3))) for _ in range(240)]; [line_(c, curve((x, y), (x + 60, y - 24), (x + 150, y + 10)), 1, 26, '#48705c', i, 0, 3, 0) for i, (x, y) in enumerate(((70, 1720), (820, 330), (760, 1790)))]
        _B['b'] = drawn(lambda c: (c.drawImage(im, -M, -M), f(c)))
    return _B['b']
SIX = [0.]; TAIL = [1.75]  # how long the picture of the next episode stays
LASTWORD = ['VIETNAM']
SOFT = [0]  # 1 = a serious series: the bomb goes to sleep and the next part fades in, no explosion and no joke
def outro(c, q, L, name, NEXT, tA, tB, teaser, last=0, t_end=0.):
    """q: seconds into the ending, L: its length, tA / tB: when 'Chalk' and 'Chaos' are spoken. teaser: picture of the next episode."""
    boom = L - TAIL[0]; k6 = 1.12; sx = sy = 0; lk = last or SOFT[0]
    for b, a in ((tA, 9), (tB, 26)):
        if q >= b: e = math.exp(-(q - b) * 9); sx += a * e * math.sin(q * 80); sy += a * e * math.cos(q * 67)
    if last or q < boom:
        c.save(); c.translate(sx, sy); put(c, board()); z = 1 + .035 * q / L; c.translate(540, 700); c.scale(z, z); cx, cy = 0, 0
        line_(c, circ(cx, cy, 300 * k6 * .93, n=80), ease(q, 0, .34), 20, CREAM, 1, q, 2, .2); line_(c, circ(cx, cy, 262 * k6 * .93, a0=1, n=80), ease(q, .12, .44), 7, CREAM, 2, q, 2, 0); f_ = cl(1 - (q - tB) / max(.3, boom - tB)) if q > tB else 1.; run = q > tB + .45
        if q > .22:
            p = snap(q, .22, .14); c.save(); c.translate(-62, 222); c.scale(1.02 * p, 1.02 * p)
            pose = 'stand'; face = 'smile'
            if q > tA - .05: pose = 'cheer' if q < tB else pose
            if q > tB: pose, face = ('look', 'wide') if not run else ('cover', 'wob')
            if lk and q > tB: pose, face = ('pinch', 'flat') if q < tB + 1.1 else ('wave', 'smile')
            man_(c, pose, q, face=face); c.restore()
        if q > .34:
            p = snap(q, .34, .16); gr = 1 + (.32 * ease(q, tB, boom) + .05 * math.sin(q * 38) * ease(q, tB, boom) if not lk else 0); out = lk and q > tB + .75; x = 118 + 260 * (1 - p); c.save(); c.translate(x, 138); c.rotate(-150 * (1 - p)); c.scale(gr, gr); bomb_(c, q, (f_ if not lk else max(.4, 1 - (q - tB) * .6) if q > tB else 1), 'grin' if not out else 'sleep', lit=not out); c.restore()
            if out:
                u = q - tB - .75; [c.drawCircle(176 + 18 * math.sin(u * 3 + i), 30 - 95 * u * (1 + i * .3) - i * 12, 12 + 26 * u, fill('#dfe8e0', max(0, .5 - u * .3))) for i in range(3)]; g_ = snap(u, .35, .3)
                if g_ > 0: line_(c, curve((158, 74), (168, 30), (162, -12)), g_, 9, '#8df0a0', 3, q); [c.drawCircle(162 + 20 * g_ * math.cos(a), -22 + 20 * g_ * math.sin(a), 14 * g_, fill('#ff9ab0')) for a in np.linspace(0, 6.28, 6)[:5]]; c.drawCircle(162, -22, 11 * g_, fill(YEL))
        c.restore(); c.save(); c.translate(sx, sy)
        if last and q < tA: ctext(c, LASTWORD[0], 540, 1240, 210 if LASTWORD[0] == 'VIETNAM' else 180, CREAM, ease(q, .5, .95)); LASTWORD[0] == 'VIETNAM' and [line_(c, [(300 + i * 96 - 26, 1340), (300 + i * 96 - 6, 1366), (300 + i * 96 + 34, 1306)], ease(q, SIX[0] + i * .13, SIX[0] + i * .13 + .1), 15, '#8df0a0', i, q) for i in range(6)]
        for tw, wd, y, hh, a in ((tA, 'CHALK', 1216, '#fff4d6', -2), (tB, '& CHAOS', 1398, '#ffcf5a', 1.5)):
            if q >= tw: e = 1 + 1.1 * math.exp(-(q - tw) * 26); c.save(); c.translate(540, y - 60); c.rotate(a); c.scale(e, e); text(c, wd, 4, 66, 190, '#08070c', track=6, a=.45); text(c, wd, 0, 60, 190, hh, track=6); c.restore()
        if last and q > tB + 1.6: k = ease(q, tB + 1.6, tB + 2.); ctext(c, NEXT[0], 540, 250, 120, YEL, k); ctext(c, NEXT[1], 540, 340, 74, CREAM, ease(q, tB + 1.9, tB + 2.4))
        c.restore()
        if SOFT[0] and not last: q > boom - .3 and c.drawColor(col('#07060c', cl((q - boom + .3) / .3)))
        elif not last and q > boom - .1: change_c(c, q - boom)
    else:
        u = q - boom; e = 0 if SOFT[0] else math.exp(-u * 6); z = 1.06 + .04 * u + .12 * e; c.save(); c.translate(540 + 30 * e * math.sin(u * 70), 900 + 30 * e * math.cos(u * 57)); c.scale(z, z); c.translate(-540, -900); c.drawImage(teaser, 0, 0, S_LIN); c.restore(); g = rng(3)
        SOFT[0] or [c.drawCircle(540 + math.cos(a) * r * (1 - math.exp(-u * 4)), 760 + math.sin(a) * r * (1 - math.exp(-u * 4)) + 160 * u * u, w_, fill(CREAM, max(0, .9 - u * .7))) for a, r, w_ in zip(g.uniform(0, 6.3, 70), g.uniform(200, 1100, 70), g.uniform(3, 11, 70))]
        shape(c, [(-10, 1100), (1090, 1066), (1090, 1930), (-10, 1930)], '#0d0b14', .86); shape(c, [(-10, 1088), (1090, 1054), (1090, 1070), (-10, 1104)], '#ffcf5a'); k = 1 - snap(u, .06, .14); text(c, 'NEXT · ' + NEXT[0], 540 - 1200 * k, 1192, 76, '#f3b8a6', track=6); k = 1 - snap(u, .14, .16); text(c, NEXT[1], 540 + 1300 * k, 1350, 170, '#ffcf5a', track=3, maxw=960)
        if u > .3 and not SOFT[0]: c.save(); c.translate(860, 1080); c.scale(.92, .92 * snap(u, .3, .15)); man_(c, 'shrug', u - .3, face='wob', soot=1); c.restore()
        if SOFT[0]: u < .35 and c.drawColor(col('#07060c', 1 - u / .35))
        elif u < .2: change_c(c, u)
def change_c(c, v):
    if v < 0: k = 1 + v / .1; [shape(c, burst(z * k ** 1.4, 5 + i, y=780), h) for i, (z, h) in enumerate(((2150, '#0d0b14'), (1650, '#e8502a'), (1200, YEL), (800, '#fffbe8')))]
    else: k = (v / .2) ** 1.5; hole(c, 2050 * k + 1, 6, '#fffbe8')
