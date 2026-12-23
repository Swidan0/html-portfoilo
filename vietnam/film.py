"""Outline-free film cartoon engine: flat cut shapes, painted misty worlds, crisp rim light. skia + numpy."""
import skia, numpy as np, cv2, math
W, H, M = 1080, 1920, 90
LW, LH = W + 2 * M, H + 2 * M
yy, xx = np.mgrid[0:LH, 0:LW].astype(np.float32)
def C(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def col(h, a=1.): r, g, b = C(h); return skia.Color(r, g, b, int(255 * a))
def rng(s): return np.random.default_rng(abs(int(s)))
def noise(s, cx, cy):  # smooth 0..1 noise with cell sizes cx, cy (px)
    n = rng(s).random((int(LH / cy) + 3, int(LW / cx) + 3)).astype(np.float32)
    return cv2.resize(n, (LW, LH), interpolation=cv2.INTER_CUBIC)
def to_image(rgb, a):  # float rgb 0..255, alpha 0..1 -> premultiplied, dithered
    d = rng(1).random(a.shape).astype(np.float32) - .5
    out = np.dstack([rgb * a[..., None] + d[..., None] * (a[..., None] > .02), a * 255]); out = np.clip(out + .5, 0, 255)
    out[..., :3] = np.minimum(out[..., :3], out[..., 3:]); return skia.Image.fromarray(np.ascontiguousarray(out.astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
def vgrad(stops):  # [(screen_y, '#hex'), ...]
    ys = [s[0] + M for s in stops]; cs = np.array([C(s[1]) for s in stops], np.float32)
    return np.dstack([np.interp(yy[:, 0], ys, cs[:, k]) for k in range(3)]).astype(np.float32).repeat(LW, 1).reshape(LH, LW, 3)
def sky(stops, glow=None, streak=.0, streakcol='#ffffff', seed=3):
    rgb = vgrad(stops)
    if glow: x, y, r, c, s = glow; q = np.exp(-(((xx - x - M) ** 2 + (yy - y - M) ** 2) / (r * r)))[..., None] * s; rgb = rgb * (1 - q) + np.array(C(c), np.float32) * q
    if streak:  # dry-brush: long thin horizontal scratches gathered in soft patches
        n = np.clip((noise(seed, 420, 5) - .62) * 5, 0, 1) * np.clip((noise(seed + 1, 500, 210) - .45) * 3, 0, 1) * streak
        rgb = rgb * (1 - n[..., None]) + np.array(C(streakcol), np.float32) * n[..., None]
    return to_image(rgb, np.ones((LH, LW), np.float32))
def ridge(y, amp, seed, top, base, fade, n=9, mist=None, mist_y=None, light=None, side=1, jag=1., speck=.5, pts=None):
    """A cut-paper hill: straight-ish cut top edge, airbrush gradient inside, sponge speckle only where the light turns."""
    r = rng(seed); x = np.arange(LW, dtype=np.float32)
    if pts is None:
        px = np.linspace(-40, LW + 40, n) + r.uniform(-.3, .3, n) * LW / n; py = y + M - amp * r.random(n) * np.where(np.arange(n) % 2, 1, .25)
    else: px = np.array([p[0] for p in pts], np.float32) + M; py = np.array([p[1] for p in pts], np.float32) + M
    top_y = np.interp(x, px, py).astype(np.float32)
    if jag < 1: k = int(120 * (1 - jag)) | 1; top_y = cv2.GaussianBlur(np.pad(top_y, 200, 'edge')[None], (k * 2 + 1, 1), 0)[0][200:-200]
    dep = yy - top_y[None]; a = np.clip(dep + .5, 0, 1); q = np.clip(dep / fade, 0, 1)[..., None] ** .8
    rgb = np.array(C(top), np.float32) * (1 - q) + np.array(C(base), np.float32) * q
    if light:
        slope = np.gradient(cv2.GaussianBlur(top_y[None], (41, 1), 0)[0]) * side
        face = np.clip(-slope * 2.2, 0, 1)[None] * np.exp(-np.clip(dep, 0, None) / (fade * .35))
        sp = (rng(seed + 9).random((LH, LW)) < face * speck).astype(np.float32); sp = cv2.GaussianBlur(sp, (3, 3), 0)
        k = np.clip(face * .55 + sp * .5 * (face > .03), 0, 1)[..., None]; rgb = rgb * (1 - k) + np.array(C(light), np.float32) * k
    if mist: k = np.clip((yy - (mist_y + M)) / 260, 0, 1)[..., None]; rgb = rgb * (1 - k) + np.array(C(mist), np.float32) * k
    return to_image(rgb, a)
def mistband(y, h, c, s, seed): # soft drifting band of fog
    n = noise(seed, 380, 90) * .7 + noise(seed + 1, 160, 40) * .3
    a = np.exp(-(((yy - y - M) / h) ** 2)) * np.clip((n - .22) * 1.7, 0, 1) * s
    return to_image(np.broadcast_to(np.array(C(c), np.float32), (LH, LW, 3)), a.astype(np.float32))
def drawn(fn, w=LW, h=LH, ox=M, oy=M, tint=None, rim=None, haze=None):
    """Bake a drawing. tint=(top_mult,bottom_mult) hexes, rim=(dx,dy,hex), haze=(hex,amount)."""
    s = skia.Surface.MakeRasterN32Premul(w, h); c = s.getCanvas(); c.translate(ox, oy); fn(c)
    im = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); a = im[..., 3] / 255; rgb = im[..., :3]  # toarray gives unpremultiplied
    if tint:
        rows = np.where(a.max(1) > 0)[0]; y0, y1 = (rows[0], rows[-1] + 1) if len(rows) else (0, h)
        q = np.clip((np.arange(h) - y0) / max(1, y1 - y0), 0, 1)[:, None, None]; m = (np.array(C(tint[0]), np.float32) * (1 - q) + np.array(C(tint[1]), np.float32) * q) / 255; rgb = rgb * m
    if haze: rgb = rgb * (1 - haze[1]) + np.array(C(haze[0]), np.float32) * haze[1]
    if rim:
        dx, dy, rc = rim; sh = cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h)); e = np.clip(a - sh, 0, 1)[..., None]; rgb = rgb * (1 - e) + np.array(C(rc), np.float32) * e
    d = rng(2).random(a.shape).astype(np.float32) - .5
    out = np.clip(np.dstack([rgb * a[..., None] + d[..., None] * (a[..., None] > .02), im[..., 3]]) + .5, 0, 255); out[..., :3] = np.minimum(out[..., :3], out[..., 3:])
    return skia.Image.fromarray(np.ascontiguousarray(out.astype(np.uint8)), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
# ---- shapes ----
def fill(h, a=1.): return skia.Paint(AntiAlias=True, Color=col(h, a))
def shape(c, pts, h, a=1.):  # (x,y) = straight cut, (cx,cy,x,y) = curve
    p = skia.Path(); p.moveTo(*pts[0][-2:])
    for q in pts[1:]: p.lineTo(*q) if len(q) == 2 else p.quadTo(*q)
    p.close(); c.drawPath(p, fill(h, a)); return p
def line(c, x0, y0, x1, y1, w, h, a=1.): c.drawLine(x0, y0, x1, y1, skia.Paint(AntiAlias=True, Color=col(h, a), StrokeWidth=w, Style=skia.Paint.kStroke_Style))
def limb(c, pts, w0, w1, h):  # tapered straight-cut limb through points
    n = len(pts); L, R = [], []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        L.append((x - dy / l * w, y + dx / l * w)); R.append((x + dy / l * w, y - dx / l * w))
    shape(c, L + R[::-1], h)
def blade(c, x, y, ang, ln, w, h, droop=.35):  # long leaf
    ex, ey = x + math.cos(ang) * ln, y + math.sin(ang) * ln + droop * ln; mx, my = x + math.cos(ang) * ln * .55, y + math.sin(ang) * ln * .55 - .05 * ln
    nx, ny = -math.sin(ang) * w, math.cos(ang) * w; shape(c, [(x, y), (mx - nx, my - ny, ex, ey), (mx + nx, my + ny, x, y)], h)
def palm(c, x, y, ht, h, seed=0, lean=.1, n=9):
    r = rng(seed); tx, ty = x + ht * lean, y - ht; w = ht * .035
    shape(c, [(x - w, y), (x - w * .4 + ht * lean * .2, y - ht * .5, tx - w * .45, ty), (tx + w * .45, ty), (x + w * 1.2 + ht * lean * .2, y - ht * .5, x + w, y)], h)
    for i in range(n): blade(c, tx, ty, -math.pi + math.pi * (i + r.uniform(-.25, .25) + .3) / (n - .4), ht * r.uniform(.34, .46), ht * .035, h, r.uniform(.3, .5))
def bamboo(c, x, y0, y1, w, h, dark, seed=0, lean=0):
    r = rng(seed); n = 7; yy_ = np.linspace(y1, y0, n + 1)
    for i in range(n):
        a, b = yy_[i], yy_[i + 1]; xa, xb = x + lean * (y1 - a), x + lean * (y1 - b)
        shape(c, [(xa - w / 2, a - 3), (xb - w / 2, b + 3), (xb + w / 2, b + 3), (xa + w / 2, a - 3)], h); shape(c, [(xa - w / 2, a - 3), (xb - w / 2, b + 3), (xb - w / 6, b + 3), (xa - w / 6, a - 3)], dark)
        if i > 1:
            for k in range(3): s = r.choice([-1, 1]); blade(c, xb, b, (0 if s > 0 else math.pi) + r.uniform(-.5, .5), r.uniform(120, 220), w * .32, dark if k % 2 else h, .35)
def flag(c, x, y, w, h, t, cols, star=None, vertical=True, seg=14, amp=.09):  # waving cloth cut into flat bands
    def top(u): return math.sin(u * 5.2 - t * 6) * amp * h * u
    for k, cc in enumerate(cols):
        if vertical: u0, u1, v0, v1 = k / len(cols), (k + 1) / len(cols), 0, 1
        else: u0, u1, v0, v1 = 0, 1, k / len(cols), (k + 1) / len(cols)
        us = np.linspace(u0, u1, seg); shape(c, [(x + u * w, y + v0 * h + top(u)) for u in us] + [(x + u * w, y + v1 * h + top(u)) for u in us[::-1]], cc)
    if star:
        cx, cy, R = x + w * .5, y + h * .5 + top(.5), h * .3
        shape(c, [(cx + R * (1 if i % 2 == 0 else .4) * math.sin(i * math.pi / 5), cy - R * (1 if i % 2 == 0 else .4) * math.cos(i * math.pi / 5)) for i in range(10)], star)
def burst(c, x, y, r, seed, cols):  # one explosion drawing: hard star cuts
    g = rng(seed)
    for k, cc in enumerate(cols):
        R = r * (1 - k * .3); n = 11; shape(c, [(x + math.cos(i * math.pi / n + seed) * R * (g.uniform(.85, 1.15) if i % 2 == 0 else g.uniform(.45, .6)), y + math.sin(i * math.pi / n + seed) * R * (g.uniform(.85, 1.15) if i % 2 == 0 else g.uniform(.45, .6))) for i in range(2 * n)], cc)
def puff(c, x, y, r, seed, h, n=5):  # smoke: a few overlapping cut discs with one flat edge
    g = rng(seed)
    for i in range(n): c.drawCircle(x + g.uniform(-.7, .7) * r, y + g.uniform(-.5, .4) * r, r * g.uniform(.45, .75), fill(h))
# ---- motion ----
def cl(v, a=0., b=1.): return max(a, min(b, v))
def snap(t, t0, d=.2): p = cl((t - t0) / d); return p * p * (3 - 2 * p) if p < 1 else 1.   # fast clipped move, hard stop
def pose(t, beats): # index of the pose held at time t
    i = 0
    for k, b in enumerate(beats):
        if t >= b: i = k
    return i
# ---- text ----
_tf = {}
def tf(n): _tf.setdefault(n, skia.Typeface.MakeFromFile(f'../fight-night/fonts/{n}.ttf')); return _tf[n]
def text(c, s, x, y, size, h, font='Anton-Regular', align='c', maxw=980, a=1., track=0):
    f = skia.Font(tf(font), size); adv = lambda: f.measureText(s) + track * (len(s) - 1)
    while adv() > maxw: size -= 2; f.setSize(size)
    w = adv(); x0 = x - w / 2 if align == 'c' else x
    if track:
        for ch in s: c.drawString(ch, x0, y, f, fill(h, a)); x0 += f.measureText(ch) + track
    else: c.drawString(s, x0, y, f, fill(h, a))
    return w
def put(c, im, dx=0, dy=0, z=1., a=1.): # draw a full layer with parallax offset/zoom around screen centre
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.scale(z, z); c.translate(-W / 2 - M, -H / 2 - M); c.drawImage(im, 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=a)); c.restore()
def di(c, im, x, y): c.drawImage(im, x, y, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kNone))
