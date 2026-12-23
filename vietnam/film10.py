"""V10 engine: jointed characters with faces, faceted lit mountains, jungle, volumetric light, toon explosions, bloom. Built on film.py."""
from film import *
S_LIN = skia.SamplingOptions(skia.FilterMode.kLinear)
def mix(a, b, k): a, b = C(a), C(b); return '#%02x%02x%02x' % tuple(int(round(p + (q - p) * k)) for p, q in zip(a, b))
def ease(t, a, b): p = cl((t - a) / (b - a)); return p * p * (3 - 2 * p)
def lerp(a, b, k): return a + (b - a) * k
def gshape(c, pts, top, bot, y0=None, y1=None, a=1.):
    ys = [p[-1] for p in pts]; y0 = min(ys) if y0 is None else y0; y1 = max(ys) if y1 is None else y1; p = skia.Path(); p.moveTo(*pts[0][-2:])
    for q in pts[1:]: p.lineTo(*q) if len(q) == 2 else p.quadTo(*q)
    p.close(); pt = skia.Paint(AntiAlias=True, Dither=True, Alphaf=a); pt.setShader(skia.GradientShader.MakeLinear([(0, y0), (0, y1)], [col(top), col(bot)])); c.drawPath(p, pt)
def glow(c, x, y, r, h, a=1., mode=skia.BlendMode.kScreen):
    pt = skia.Paint(AntiAlias=True, Dither=True, BlendMode=mode); pt.setShader(skia.GradientShader.MakeRadial((x, y), max(1, r), [col(h, a), col(h, a * .35), col(h, 0)], [0, .4, 1])); c.drawCircle(x, y, r, pt)
def soft(fn, blur, **k):  # out-of-focus layer
    im = drawn(fn, **k); a = im.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType); a = cv2.GaussianBlur(a, (0, 0), blur)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType, copy=True)
def rays(x, y, a0, a1, n, seed, h, ln=2600, blur=16):
    def f(c):
        r = rng(seed)
        for i in range(n): a = a0 + (a1 - a0) * (i + r.uniform(.1, .9)) / n; w = r.uniform(.008, .03); shape(c, [(x, y), (x + math.cos(a - w) * ln, y + math.sin(a - w) * ln), (x + math.cos(a + w) * ln, y + math.sin(a + w) * ln)], h, r.uniform(.25, .7))
    return soft(f, blur)
def putm(c, im, dx=0, dy=0, z=1., a=1., mode=skia.BlendMode.kScreen):
    c.save(); c.translate(W / 2 + dx, H / 2 + dy); c.scale(z, z); c.translate(-W / 2 - M, -H / 2 - M); c.drawImage(im, 0, 0, S_LIN, skia.Paint(Alphaf=a, BlendMode=mode)); c.restore()
def cam(c, im, depth, x=0, y=0, z=1., a=1.): put(c, im, x * depth, y * depth, 1 + (z - 1) * depth, a)  # one camera, many planes
def mountains(peaks, base, lit, dark, seed, sun=-1, fade=None, trees=0, speck=1., cut=None):
    """Faceted range: every peak has a lit and a dark face split by a zigzag spur, sponge texture only where the light turns."""
    r = rng(seed); u = [.1, .24, .42, .62, .8, 1.]; geo = []
    for x, y, w in sorted(peaks, key=lambda p: p[1]):
        h = base - y; e = lambda s: [(x + s * w * (k + r.uniform(-.03, .03)), y + h * (k ** .82 + r.uniform(-.05, .05) * (k < 1))) for k in u]
        L, R = e(-1), e(1); sp = [(x + (1 if i % 2 else -1) * w * .055 * (1 + i * .35) * r.uniform(.7, 1.2) - sun * w * .1 * i * .4, y + h * k) for i, k in enumerate([.13, .27, .45, .66, 1.])]; geo.append((x, y, w, h, L, R, sp))
    def paint(c, l, d, tr=True):
        for x, y, w, h, L, R, sp in geo:
            A, B = (L, R) if sun < 0 else (R, L); shape(c, [(x, y)] + L + R[::-1], d); shape(c, [(x, y)] + A + sp[::-1], l)
            for i in (0, 2, 3):  # small facets that break up both faces
                p, q = sp[i], sp[min(4, i + 1)]; b = B[min(5, i + 1)]; m = (lerp(p[0], b[0], .62), lerp(p[1], b[1], .8) + h * .03); shape(c, [p, m, (lerp(q[0], m[0], .45), lerp(q[1], m[1], .5) + h * .06)], l if l == d else (mix(d, l, .45) if tr else '#808080'))
                b = A[min(5, i + 1)]; m = (lerp(p[0], b[0], .55), lerp(p[1], b[1], .9)); shape(c, [(lerp(p[0], b[0], .15), p[1] + h * .02), m, (lerp(p[0], b[0], .3), m[1] + h * .1)], d if l == d else (mix(l, d, .4) if tr else '#707070'))
            if trees and tr:
                for side, hh in ((A, l), (B, d)):
                    pts = [(x, y)] + side
                    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
                        for k in np.arange(0, 1, trees / max(20, math.hypot(xb - xa, yb - ya))): q = r.uniform(.35, .75) * trees; c.drawCircle(lerp(xa, xb, k), lerp(ya, yb, k) + q * .35, q, fill(hh))
    im = drawn(lambda c: paint(c, lit, dark)).toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32); ms = drawn(lambda c: paint(c, '#ffffff', '#000000', False)).toarray(colorType=skia.kRGBA_8888_ColorType)[..., 0].astype(np.float32) / 255
    a = im[..., 3] / 255; rgb = im[..., :3]; b = cv2.GaussianBlur(ms, (0, 0), 26); n = rng(seed + 5).random((LH, LW)).astype(np.float32); n = cv2.GaussianBlur(n, (3, 3), 0); n = (n - n.mean()) / n.std() * .2 + .5
    k = np.clip((b - n) * 3, 0, 1) * (1 - ms) * .55 * speck; rgb = rgb * (1 - k[..., None]) + np.array(C(lit), np.float32) * k[..., None]; k = np.clip((1 - b - n) * 3, 0, 1) * ms * .5 * speck; rgb = rgb * (1 - k[..., None]) + np.array(C(dark), np.float32) * k[..., None]
    if fade: h_, y0, y1, am = fade; q = (np.clip((yy - y0 - M) / (y1 - y0), 0, 1) * am)[..., None]; rgb = rgb * (1 - q) + np.array(C(h_), np.float32) * q
    return to_image(rgb, a.astype(np.float32))
# ---------- plants ----------
def leaf(c, x, y, ang, ln, h, d, droop=.3, w=.16, cuts=0, seed=0):  # broad banana leaf: two halves and a rib
    ex, ey = x + math.cos(ang) * ln, y + math.sin(ang) * ln + droop * ln; mx, my = x + math.cos(ang) * ln * .55, y + math.sin(ang) * ln * .55 - .06 * ln; nx, ny = -math.sin(ang) * ln * w, math.cos(ang) * ln * w
    shape(c, [(x, y), (mx - nx, my - ny, ex, ey), (mx, my, x, y)], h); shape(c, [(x, y), (mx, my, ex, ey), (mx + nx, my + ny, x, y)], d)
def fern(c, x, y, ang, ln, h, n=9, droop=.35):
    for i in range(1, n + 1):
        k = i / n; px, py = x + math.cos(ang) * ln * k, y + math.sin(ang) * ln * k + droop * ln * k * k; a = ang + droop * k * 1.6; s = ln * .3 * (1 - k * .75)
        for sg in (-1, 1): blade(c, px, py, a + sg * .95, s, s * .16, h, .12)
def tuft(c, x, y, q, g, h, k=1.):  # one mass of foliage: a cut shape whose edge is made of leaves
    n = max(9, min(26, int(q * .32))); p = skia.Path(); a0 = g.uniform(0, 6.28)
    for i in range(n):
        a, b = a0 + i * 2 * math.pi / n, a0 + (i + 1) * 2 * math.pi / n; m = (a + b) / 2 + g.uniform(-.05, .12); R = q * g.uniform(1.0, 1.2); r_ = q * .86; P0 = (x + math.cos(a) * r_, y + math.sin(a) * r_ * .86); P1 = (x + math.cos(b) * r_, y + math.sin(b) * r_ * .86); T = (x + math.cos(m) * R, y + math.sin(m) * R * .86 + q * .05)
        if i == 0: p.moveTo(*P0)
        p.quadTo(x + math.cos(a + .02) * R * 1.0, y + math.sin(a + .02) * R * .9, *T); p.quadTo(x + math.cos(b) * R * .98, y + math.sin(b) * R * .84, *P1)
    p.close(); c.drawPath(p, fill(h))
def clump(c, x, y, r, seed, cols, n=9):  # canopy: overlapping leaf masses in three tones, light on top, loose leaves on the edge
    g = rng(seed); P_ = [(x + g.uniform(-1, 1) * r, y + g.uniform(-.5, .5) * r, r * g.uniform(.34, .58)) for _ in range(n)]
    for k, h in enumerate(cols):
        for px, py, q in P_: tuft(c, px - k * q * .16, py - k * q * .3, q * (1 - k * .26), g, h)
        if r > 40:
            for px, py, q in P_:
                for _ in range(7):
                    a = g.uniform(0, 6.28); R = q * (1 - k * .26) * g.uniform(.7, 1.25); u, v = px - k * q * .16 + math.cos(a) * R, py - k * q * .3 + math.sin(a) * R * .86; z = min(20, q * g.uniform(.07, .13)); b = g.uniform(-.6, 1.4); ca, sa = math.cos(b), math.sin(b); shape(c, [(u - ca * z, v - sa * z), (u - sa * z * .6, v + ca * z * .6, u + ca * z, v + sa * z), (u + sa * z * .6, v - ca * z * .6, u - ca * z, v - sa * z)], h)
def bark(c, x0, x1, y0, y1, h, seed, n=10, lean=0):  # long cut strokes that follow the trunk
    g = rng(seed)
    for _ in range(n): x = g.uniform(x0, x1); y = g.uniform(y0, y1); ln = g.uniform(.08, .24) * (y1 - y0); w = (x1 - x0) * g.uniform(.03, .075); shape(c, [(x, y), (x + w, y + ln * .4), (x + w * .3 + lean, y + ln), (x - w * .5, y + ln * .5)], h, .55)
def tree(c, x, y, h, trunk, cols, seed):
    w = h * .035; shape(c, [(x - w * 3.4, y + 6), (x - w * 1.4, y - h * .05), (x - w, y - h * .16, x - w * .7, y - h * .75), (x + w * .7, y - h * .75), (x + w, y - h * .16, x + w * 1.4, y - h * .05), (x + w * 3.6, y + 8), (x + w * 1.2, y - h * .01), (x + w * .2, y + 10), (x - w, y - h * .01)], trunk)
    for sx, ya, yb, dx in ((1, .52, .8, .15), (-1, .47, .76, .15), (1, .64, .9, .07), (-1, .6, .9, .08)): limb(c, [(x, y - h * ya), (x + sx * h * dx * .6, y - h * (ya + yb) / 2 - h * .02), (x + sx * h * dx, y - h * yb)], w * 1.0, w * .35, trunk)
    bark(c, x - w * .8, x + w * .5, y - h * .72, y, cols[1], seed, 12); clump(c, x, y - h * .84, h * .24, seed, cols)
    g = rng(seed + 3)
    for _ in range(3): vx = x + g.uniform(-.2, .2) * h; vy = y - h * g.uniform(.66, .76); ln = h * g.uniform(.1, .22); [shape(c, [(vx + 5 * math.sin(q * 2.2), vy + q * ln / 7), (vx + 5 * math.sin(q * 2.2) + (9 if q % 2 else -9) * h / 800, vy + (q + .5) * ln / 7), (vx + 5 * math.sin(q * 2.2 + 1), vy + (q + 1) * ln / 7)], cols[0]) for q in range(7)]; line(c, vx, vy, vx, vy + ln, 1.8, cols[0])
def side(c, x0, x1, light, dark, a=.5, b=.5):  # one soft light across everything already on this layer (inside its cut edge)
    p = skia.Paint(Dither=True, BlendMode=skia.BlendMode.kSrcATop); p.setShader(skia.GradientShader.MakeLinear([(x0, 0), (x1, 120)], [col(light, a), col(light, 0), col(dark, 0), col(dark, b)], [0, .42, .55, 1])); c.drawPaint(p)
# ---------- characters ----------
def ik(a, b, l1, l2, s):  # two-bone joint
    dx, dy = b[0] - a[0], b[1] - a[1]; d = min(math.hypot(dx, dy), l1 + l2 - 1); d = max(d, 1); q = math.acos(cl((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)); an = math.atan2(dy, dx) + s * q; return a[0] + math.cos(an) * l1, a[1] + math.sin(an) * l1
def foot(c, x, y, ang, h, sandal=None):
    c.save(); c.translate(x, y); c.rotate(ang); shape(c, [(-17, -34), (15, -34), (18, -16), (50, -6), (54, 6), (-20, 6)], sandal or h); shape(c, [(-22, 3), (55, 3), (55, 9), (-22, 9)], mix(h, '#000000', .45)); c.restore()
def fist(c, x, y, s, ang, sk):
    d = mix(sk, '#2a1010', .35); c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); shape(c, [(-20, -18), (16, -20), (22, -8), (20, 16), (-14, 20), (-22, 6)], sk); [line(c, 20, -10 + i * 9, 3, -9 + i * 9, 1.6, d) for i in range(3)]; shape(c, [(-18, -14), (6, -22), (12, -14), (-8, -4)], mix(sk, '#ffffff', .1)); c.restore()
def hat_side(c, K):
    k, h, d = K['hat']
    if k == 'cone':
        shape(c, [(-112, -112), (0, -92, 112, -120), (0, -128, -112, -112)], mix(d, '#000000', .55)); shape(c, [(-2, -214), (60, -170, 114, -120), (0, -100, -114, -112), (-60, -168, -2, -214)], h); shape(c, [(-2, -214), (-60, -168, -114, -112), (-70, -105, -34, -104), (-26, -160, -2, -214)], d); [line(c, -2, -212, x, -108, 1.4, d, .7) for x in (0, 28, 56, 84)]
    elif k == 'pith':
        shape(c, [(-66, -108), (0, -96, 84, -112), (70, -120), (-60, -118)], mix(d, '#000000', .4)); shape(c, [(-54, -116), (-56, -178, 4, -180), (58, -176, 62, -118), (0, -106, -54, -116)], h); shape(c, [(-54, -116), (-56, -178, 4, -180), (-26, -160, -22, -112)], d); shape(c, [(-72, -106), (0, -98, 92, -114), (64, -126), (0, -114, -56, -120)], mix(h, d, .35))
    elif k == 'steel':
        shape(c, [(-62, -104), (-68, -186, 4, -188), (68, -186, 66, -110), (0, -98, -62, -104)], h); shape(c, [(-62, -104), (-68, -186, 4, -188), (-34, -166, -26, -101)], d); shape(c, [(-68, -110), (0, -100, 78, -114), (74, -102), (0, -90, -68, -100)], mix(d, '#000000', .25)); line(c, 6, -104, 26, -16, 3.5, mix(d, '#000000', .4))
    elif k == 'hair': shape(c, [(-50, -92), (-58, -150, -30, -172), (4, -190, 40, -164), (52, -146, 46, -116), (34, -134, 8, -128), (-2, -108, -14, -96), (-20, -70, -42, -56)], h)
    elif k == 'cap':
        shape(c, [(-50, -118), (-46, -164), (40, -168), (52, -122)], h); shape(c, [(-50, -118), (-46, -164), (-20, -165), (-20, -118)], d); shape(c, [(40, -124), (86, -114), (80, -106), (36, -114)], d)
def head_side(c, K, ang=0, mouth='line', blink=0):  # profile, facing right, origin at the base of the neck
    sk = K['skin']; d = mix(sk, '#2a1010', .38); hr = K.get('hair', '#17120f'); c.save(); c.rotate(ang)
    shape(c, [(-30, 14), (-34, -52), (22, -34), (24, 16)], mix(sk, '#2a1010', .22)); shape(c, [(-42, -140), (28, -148), (44, -116), (46, -98), (66, -70), (62, -64), (48, -62), (55, -52), (51, -46), (53, -38), (48, -30), (48, -12), (28, -7), (-16, -30), (-38, -56)], sk)
    shape(c, [(-46, -152), (30, -156), (42, -122), (8, -118), (-4, -92), (-12, -74), (-22, -60), (-42, -54), (-50, -100)], hr); shape(c, [(-14, -92), (0, -94), (2, -72), (-8, -64)], mix(sk, d, .35))
    shape(c, [(16, -108), (50, -103), (50, -93), (17, -99)], hr)
    if blink: line(c, 26, -88, 46, -86, 2.4, d)
    else: shape(c, [(25, -92), (47, -92), (45, -82), (29, -83)], '#f6efdf'); shape(c, [(36, -93), (46, -93), (45, -82), (38, -82)], '#1a1210'); line(c, 27, -80, 44, -79, 1.6, d)
    if mouth == 'line': line(c, 34, -44, 52, -47, 2.4, d)
    elif mouth == 'grit': shape(c, [(24, -52), (53, -53), (52, -38), (26, -38)], '#3a1614'); shape(c, [(26, -50), (52, -51), (51, -41), (28, -41)], '#f1e6d2'); [line(c, 32 + i * 6, -51, 32 + i * 6, -41, 1, d) for i in range(4)]; line(c, 14, -60, 20, -36, 2, d)
    elif mouth == 'open': shape(c, [(26, -50), (53, -52), (50, -28), (32, -30)], '#3a1614')
    for f in K.get('extra', ()): f(c)
    if K.get('hat'): K['hat'][0] != 'hair' and shape(c, [(-20, -120), (46, -118), (47, -98), (58, -84), (0, -90), (-24, -84)], '#1a0d10', .3); hat_side(c, K)
    c.restore()
def person(c, J, K, mouth='line', blink=0):  # full figure, side view, from joints
    sh, sd, pt = K['shirt'], K.get('shirt2') or mix(K['shirt'], '#000000', .28), K['pants']; pd = mix(pt, '#000000', .3); sk = K['skin']; hip, nk = J['hip'], J['neck']; dx, dy = nk[0] - hip[0], nk[1] - hip[1]; l = math.hypot(dx, dy); ux, uy = dx / l, dy / l; n = (-uy, ux); at = lambda k, s: (hip[0] + dx * k + n[0] * s, hip[1] + dy * k + n[1] * s)
    S0 = at(.88, 0); bt = K.get('boots', '#2a2320'); sn = K.get('sandal')
    def leg(kn, an, fa, col_): limb(c, [hip, kn], 74, 52, col_); limb(c, [kn, an], 54, 34 if not sn else 40, col_); c.drawCircle(*kn, 26, fill(col_)); foot(c, an[0], an[1], fa, bt, sn and mix(sk, '#000000', .1))
    def arm(e, h, c1, sk_): c.drawCircle(*S0, 25, fill(c1)); limb(c, [S0, e], 48, 36, c1); c.drawCircle(*e, 18, fill(c1)); limb(c, [e, (lerp(e[0], h[0], .72), lerp(e[1], h[1], .72))], 36, 28, c1); limb(c, [(lerp(e[0], h[0], .68), lerp(e[1], h[1], .68)), h], 21, 18, sk_); fist(c, h[0], h[1], .85, math.degrees(math.atan2(h[1] - e[1], h[0] - e[0])), sk_)
    arm(J['fe'], J['fh'], sd, mix(sk, '#000000', .25)); leg(J['fk'], J['fa'], J.get('ff', 0), pd)
    if K.get('pack'): a = K['pack']; shape(c, [at(.98, -36), at(.95, -98), at(.4, -104), at(.34, -36)], a); shape(c, [at(.98, -36), at(.95, -98), at(.8, -100), at(.8, -36)], mix(a, '#ffffff', .15)); shape(c, [at(1.06, -28), at(1.08, -92), at(.98, -96), at(.97, -28)], mix(a, '#000000', .25))
    leg(J['nk'], J['na'], J.get('nf', 0), pt)
    shape(c, [at(-.08, -36), at(.3, -38), at(.72, -50), at(.98, -34), at(1.02, 20), at(.8, 48), at(.35, 38), at(-.1, 40)], sh); shape(c, [at(1.02, 20), at(.8, 48), at(.35, 38), at(-.1, 40), at(-.1, 12), at(.5, 10), at(.95, 2)], sd)
    fd = mix(sd, '#000000', .2); shape(c, [at(.5, -46), at(.42, -14), at(.38, -42)], fd, .7); shape(c, [at(.3, 34), at(.22, 0), at(.17, 36)], fd, .6); shape(c, [at(.62, 14), at(.62, 40), at(.46, 36), at(.46, 12)], mix(sh, '#000000', .12)); line(c, *at(.62, 12), *at(.62, 41), 3, mix(sh, '#ffffff', .14)); shape(c, [at(1.05, -20), at(1.06, 24), at(.95, 34), at(.97, -30)], mix(sh, '#ffffff', .12))
    for a_, b_ in ((J['nk'], J['na']),): line(c, a_[0] + 8, a_[1] - 14, a_[0] - 18, a_[1] - 2, 2.6, pd); line(c, a_[0] + 10, a_[1] + 4, a_[0] - 14, a_[1] + 12, 2.2, pd); line(c, lerp(a_[0], b_[0], .82) - 15, lerp(a_[1], b_[1], .82), lerp(a_[0], b_[0], .82) + 15, lerp(a_[1], b_[1], .82) + 2, 3, pd)
    if K.get('belt'): shape(c, [at(.06, -39), at(.06, 41), at(.14, 41), at(.14, -39)], K['belt'])
    if K.get('strap'): shape(c, [at(.96, -20), at(.96, -6), at(.2, 34), at(.14, 26)], K['strap'])
    c.save(); c.translate(nk[0] + ux * 4, nk[1] + uy * 4); head_side(c, K, J.get('ha', 0), mouth, blink); c.restore()
    if J.get('mid'): J['mid'](c)
    arm(J['ne'], J['nh'], sh, sk)
def walk(p, stride=105, lift=46, lean=0, arms='swing', bob=9):  # one drawing of a walk cycle, p in 0..1
    def ft(q):
        q %= 1
        if q < .58: k = q / .58; return lerp(stride, -stride, k), 0, lerp(-14, 0, min(1, k * 6)) if k < .8 else lerp(0, 28, (k - .8) / .2)
        k = (q - .58) / .42; return lerp(-stride, stride, k * k * (3 - 2 * k)), -lift * math.sin(math.pi * k), lerp(34, -14, k)
    hip = (0, -334 - bob * math.cos(4 * math.pi * (p + .02))); neck = (lean, hip[1] - 208); J = dict(hip=hip, neck=neck, ha=lean * .06); S0 = (lerp(0, lean, .88), lerp(hip[1], neck[1], .88))
    for a, q in (('n', p), ('f', p + .5)):
        x, y, r = ft(q); an = (x, y - 9); J[a + 'a'] = an; J[a + 'f'] = r; J[a + 'k'] = ik(hip, an, 172, 168, -1)
        s = -math.cos(2 * math.pi * q) if arms == 'swing' else 0; h = (S0[0] + 78 * s + 20, S0[1] + 172 - 14 * abs(s)); J[a + 'h'] = h; J[a + 'e'] = ik(S0, h, 96, 92, 1)
    return J
def cast(fn, n, w, h, ox, oy, **k): return [drawn(lambda c, i=i: fn(c, i), w, h, ox, oy, **k) for i in range(n)]
def eye(c, x, y, s, K, gaze, blink, flip):
    d = mix(K['skin'], '#2a1010', .45); c.save(); c.translate(x, y); c.scale(-s if flip else s, s); p = skia.Path(); P_ = [(-31, 1), (-14, -13), (20, -12), (31, 0), (14, 10), (-16, 10)]
    if blink: line(c, -30, 2, 30, 3, 4, d); line(c, -24, 9, 22, 10, 2, d, .6)
    else:
        shape(c, P_, '#f4ecdc'); p.addPoly([skia.Point(*q) for q in P_], True); c.save(); c.clipPath(p, True); gx = (-gaze[0] if flip else gaze[0]) * 11; c.drawCircle(gx, gaze[1] * 5 - 2, 12.5, fill(K.get('iris', '#2b1a12'))); c.drawCircle(gx, gaze[1] * 5 - 2, 6, fill('#0d0808')); c.drawCircle(gx + (-4 if flip else 4), gaze[1] * 5 - 7, 2.8, fill('#ffffff')); shape(c, [(-34, -16), (34, -16), (34, -8), (-34, -5)], '#1a0d10', .4); c.restore(); shape(c, [(-33, 0), (-14, -16), (21, -15), (33, 0), (20, -10), (-13, -11)], '#1a0f0e'); line(c, -20, 17, 18, 17, 2, d)
    c.restore()
def portrait(c, K, gaze=(0, 0), blink=0, mouth=0., turn=0., brow=0., kind='line'):  # close-up head, origin at the middle of the face
    sk = K['skin']; d = mix(sk, '#2a1010', .42); hr = K.get('hair', '#17120f'); j = K.get('jaw', 1.); f = turn * 30; ch = K.get('chin', 165)
    if K.get('hairback'): shape(c, K['hairback'], hr)
    for s in (-1, 1):
        if s * turn < .5: shape(c, [(s * 108 - f * .4, -44), (s * 138 - f * .4, -54), (s * 134 - f * .4, 14), (s * 108 - f * .4, 34)], mix(sk, d, .28)); line(c, s * 128 - f * .4, -38, s * 118 - f * .4, 6, 2.4, d); shape(c, [(s * 118 - f * .4, -30), (s * 128 - f * .4, -34), (s * 124 - f * .4, -8), (s * 114 - f * .4, 2)], mix(sk, d, .6))
    shape(c, [(-112, -172), (112, -172), (114 - max(0, -f) * .2, 16), (94 * j + f * .2, 104), (48 * j + f * .5, ch), (-48 * j + f * .5, ch), (-94 * j + f * .2, 104), (-114, 16)], sk)
    if K.get('burn', 1): [shape(c, [(s * 113, -172), (s * 94, -172), (s * 98, -92), (s * 101, -34), (s * 113, -40)], hr, .92) for s in (-1, 1)]
    for s in (-1, 1):
        q = 1 - .16 * max(0, s * turn); ex = s * 53 * q + f; eye(c, ex, -28, .98 * q, K, gaze, blink, s < 0); c.save(); c.translate(ex, -58 + blink * 4); c.scale(s * q, 1); c.rotate(-brow * 14); c.scale(1, K.get('browh', 1)); shape(c, [(-36, -9), (34, -14), (40, -2), (36, 6), (-35, 9)], K.get('browc', hr)); c.restore()
    nx = 3 + f * 1.35; line(c, nx - 2, -20, nx + 13 + turn * 6, 40, 3.4, d); line(c, nx + 13 + turn * 6, 40, nx - 12, 47, 3.4, d); line(c, nx - 24, 40, nx - 19, 48, 2.2, d, .7); [line(c, f + s * 88, 34, f + s * 66, 74, 2, d, .38) for s in (-1, 1)]; my = 96; w = 34
    if kind == 'grit': shape(c, [(f - 40, my - 14), (f + 40, my - 16), (f + 36, my + 14), (f - 36, my + 14)], '#3a1614'); shape(c, [(f - 36, my - 10), (f + 36, my - 12), (f + 33, my + 10), (f - 33, my + 10)], '#f1e6d2'); [line(c, f - 26 + i * 13, my - 11, f - 26 + i * 13, my + 10, 1.6, d) for i in range(5)]; line(c, f - 33, my, f + 33, my - 1, 2, d)
    elif mouth > .08: shape(c, [(f - w, my - 4), (f, my - 10, f + w, my - 5), (f + w * .8, my + 10 + 24 * mouth, f, my + 14 + 30 * mouth), (f - w * .8, my + 10 + 24 * mouth, f - w, my - 4)], '#3a1513'); shape(c, [(f - w * .8, my - 5), (f + w * .8, my - 6), (f + w * .7, my + 3), (f - w * .7, my + 3)], '#f1e6d2')
    elif K.get('lips'): shape(c, [(f - 32, my), (f - 9, my - 11), (f, my - 7), (f + 9, my - 11), (f + 32, my - 1), (f, my + 26, f - 32, my)], K['lips']); line(c, f - 31, my, f + 31, my - 1, 2.6, mix(K['lips'], '#2a1010', .5))
    else: line(c, f - w, my + K.get('smirk', 0), f + w, my - 3 - K.get('smirk', 0), 4, d); line(c, f - 14, my + 17, f + 14, my + 16, 2.4, d, .7)
    for g in K.get('face', ()): g(c, f)
def bust(c, h, d, collar, sk, y=165, w=430, det=()):  # neck and shoulders under a portrait
    shape(c, [(-86, y - 90), (86, y - 90), (112, y + 90), (0, y + 250), (-112, y + 90)], sk); shape(c, [(-88, y - 60), (88, y - 60), (92, y + 4), (30, y + 40), (-40, y + 40), (-92, y + 4)], mix(sk, '#2a1010', .45)); shape(c, [(-w, y + 1400), (-w + 20, y + 330, -w * .72, y + 150), (-100, y + 60), (0, y + 210), (100, y + 60), (w * .72, y + 150), (w - 20, y + 330, w, y + 1400)], h); shape(c, [(100, y + 60), (w * .72, y + 150), (w - 20, y + 330, w, y + 1400), (w * .4, y + 1400), (w * .36, y + 330, 100, y + 60)], d); shape(c, [(-104, y + 50), (-128, y + 96), (-24, y + 260), (0, y + 210)], collar); shape(c, [(104, y + 50), (128, y + 96), (24, y + 260), (0, y + 210)], mix(collar, d, .4))
    f1, f2 = mix(d, '#000000', .22), mix(h, '#ffffff', .1)
    for q, (a0, a1, a2) in enumerate((((-w * .62, y + 190), (-w * .5, y + 300), (-w * .56, y + 430)), ((-w * .3, y + 250), (-w * .22, y + 330), (-w * .3, y + 450)), ((w * .5, y + 180), (w * .6, y + 290), (w * .52, y + 440)))): shape(c, [a0, (a1[0] + 9, a1[1], *a2), (a1[0] - 7, a1[1], *a0)], f1, .7)  # folds
    for sx in (-1, 1): line(c, sx * w * .76, y + 175, sx * w * .7, y + 520, 2.6, f1, .8); line(c, sx * w * .76 - 7, y + 178, sx * w * .7 - 7, y + 520, 1.3, f2, .55)  # sleeve seams
    line(c, 2, y + 214, 6, y + 1400, 2.6, f1); line(c, -22, y + 236, -18, y + 1400, 1.3, f1, .7)
    if 'btn' in det: [(c.drawCircle(-8, y + 262 + i * 84, 8, fill(f1)), c.drawCircle(-9, y + 260 + i * 84, 6, fill(mix(h, '#d8c9a0', .4)))) for i in range(6)]
    if 'pock' in det:
        for sx in (-1, 1):
            X = sx * w * .4; a_ = d if sx > 0 else h; shape(c, [(X - 62, y + 290), (X + 62, y + 286), (X + 60, y + 440), (X - 58, y + 444)], mix(a_, '#000000', .1)); shape(c, [(X - 66, y + 282), (X + 66, y + 278), (X + 62, y + 322), (X, y + 344), (X - 62, y + 326)], mix(a_, '#ffffff', .07)); [line(c, X - 56, y + 432, X + 54, y + 429, 1.5, f1), c.drawCircle(X, y + 326, 6, fill(f1))]
    if 'ep' in det:
        for sx in (-1, 1): shape(c, [(sx * 128, y + 62), (sx * w * .7, y + 134), (sx * w * .72, y + 162), (sx * w * .66, y + 166), (sx * 116, y + 94)], mix(h if sx < 0 else d, '#ffffff', .12)); c.drawCircle(sx * 146, y + 90, 6, fill(f1))
    if 'web' in det:
        for sx in (-1, 1): z = mix('#6b6240', d, .35 if sx > 0 else .1); shape(c, [(sx * 188, y + 104), (sx * 226, y + 118), (sx * 206, y + 1400), (sx * 164, y + 1400)], z); line(c, sx * 194, y + 112, sx * 171, y + 1400, 1.6, mix(z, '#000000', .35)); line(c, sx * 218, y + 120, sx * 199, y + 1400, 1.6, mix(z, '#000000', .35)); shape(c, [(sx * 172, y + 330), (sx * 222, y + 334), (sx * 220, y + 368), (sx * 170, y + 364)], '#8d8a72'); shape(c, [(sx * 180, y + 340), (sx * 213, y + 343), (sx * 212, y + 358), (sx * 179, y + 355)], z)
def steel_front(c, h, d, net=True):
    shape(c, [(-118, -190), (118, -190), (113, -92), (0, -70), (-113, -92)], '#1a0d10', .42); shape(c, [(-164, -128), (-176, -372, 0, -384), (176, -372, 164, -128), (0, -76, -164, -128)], h); shape(c, [(10, -384), (176, -372, 164, -128), (120, -110, 70, -102), (110, -300, 10, -384)], d); shape(c, [(-182, -138), (0, -84, 182, -138), (188, -116), (0, -56, -188, -116)], mix(d, '#000000', .25))
    if net:
        for i in range(-3, 4): line(c, i * 46, -372 + abs(i) * 26, i * 50, -100 - abs(i) * 5, 1.8, mix(d, '#000000', .3), .55)
        for y in (-300, -240, -180): line(c, -158, y + 12, 158, y + 12, 1.8, mix(d, '#000000', .3), .45)
    line(c, -112, -100, -78, 128, 6, mix(d, '#000000', .35)); line(c, 112, -100, 78, 128, 6, mix(d, '#000000', .35))
def cone_front(c, h, d):
    shape(c, [(-118, -190), (118, -190), (113, -80), (0, -52), (-113, -80)], '#1a0d10', .38); shape(c, [(-330, -128), (0, -40, 330, -128), (0, -190, -330, -128)], mix(d, '#000000', .55)); shape(c, [(0, -440), (170, -270, 334, -132), (0, -56, -334, -132), (-170, -270, 0, -440)], h); shape(c, [(0, -440), (170, -270, 334, -132), (230, -108, 130, -98), (90, -280, 0, -440)], d)
    for i in range(-7, 8): line(c, 0, -436, i * 44, -96 - abs(i) * 4.4, 1.8, mix(d, '#000000', .2), .5)
    for k in (.35, .55, .75): p = skia.Path(); p.moveTo(-334 * k, -440 + 308 * k); p.quadTo(0, -440 + 384 * k, 334 * k, -440 + 308 * k); c.drawPath(p, skia.Paint(AntiAlias=True, Color=col(mix(d, '#000000', .2), .5), Style=skia.Paint.kStroke_Style, StrokeWidth=1.8))
# ---------- effects ----------
def toon(c, x, y, r, seed, cols, n=9, sq=.8):  # lobed volume: each tone sits higher and to the light
    g = rng(seed); P_ = [(g.uniform(-1, 1), g.uniform(-1, 1) * sq, g.uniform(.34, .62)) for _ in range(n)]
    for k, h in enumerate(cols):
        for a, b, q in P_: c.drawCircle(x + (a * .75 - k * .09) * r, y + (b * .7 - k * .13) * r, r * q * (1 - k * .2), fill(h))
def explode(c, x, y, s, q, seed, smoke=('#2a1015', '#4a1b1c', '#742a20'), ground=True):  # q = seconds since the hit
    if q < 0 or q > 4: return
    g = rng(seed); q12 = int(q * 12) / 12
    if q < 1: glow(c, x, y - 40 * s, 620 * s * (1 - q * .5), '#ff8a2a', .5 * (1 - q), skia.BlendMode.kPlus)
    if q > .12:
        e = 1 - (1 - cl(q12 / 2.2)) ** 3
        for k in range(4): toon(c, x + (k - 1.5) * 26 * s * e + 30 * s * e * k * .3, y - (40 + 150 * k * e) * s, (70 + 60 * e + 16 * k) * s, seed + k, smoke if q > .5 else (smoke[0], smoke[1], '#c2461f'), 7)
    if q < .55:
        r = (60 + 330 * q12 ** .6) * s; toon(c, x, y - 60 * s - 120 * q12 * s, r, seed + int(q * 12), ('#b5301a', '#f0641e', '#ffae35', '#fff0b8') if q < .3 else ('#6a1f18', '#b5301a', '#f0641e'), 10)
    if q < .1: burst(c, x, y - 40 * s, 300 * s, seed, ['#ffcf5a', '#fffbe6'])
    if q < 1.5:
        for i in range(16):
            vx, vy = g.uniform(-420, 420) * s, g.uniform(-900, -330) * s; px, py = x + vx * q, y + vy * q + 900 * s * q * q
            if py < y + 30: z = g.uniform(5, 15) * s; c.save(); c.translate(px, py); c.rotate(q * 700 + i * 40); shape(c, [(-z, -z * .6), (z, -z * .4), (z * .6, z), (-z * .8, z * .7)], '#ffb04a' if q < .4 and i % 2 else smoke[0]); c.restore()
def embers(c, t, n, seed, h, x0=0, x1=1080, y0=300, y1=1700, up=90, size=4):
    r = rng(seed)
    for i in range(n): a, b, v, w = r.random(4); y = y1 - ((b * (y1 - y0) + t * up * (.5 + v)) % (y1 - y0)); x = x0 + a * (x1 - x0) + math.sin(t * (1 + w) + i) * 26; c.drawCircle(x, y, size * (.4 + v), fill(h, .35 + .5 * abs(math.sin(t * 3 + i))))
def birds(c, t, x, y, n, h, s=1.):
    for i in range(n): bx, by = x + (i % 2 * 2 - 1) * (i + 1) // 2 * 44 * s + t * 34, y + (i + 1) // 2 * 20 * s - t * 9; f = math.sin(t * 9 + i * 1.3) * 11 * s; shape(c, [(bx - 24 * s, by - f), (bx - 8 * s, by - 5 * s, bx, by), (bx + 8 * s, by - 5 * s, bx + 24 * s, by - f), (bx + 9 * s, by, bx, by + 6 * s), (bx - 9 * s, by, bx - 24 * s, by - f)], h)
def rain(c, t, n=170, h='#dfe8dc', a=.4, slant=16):
    r = rng(int(t * 24))
    for x, y, ln, w in zip(r.uniform(-20, 1130, n), r.uniform(-150, 1920, n), r.uniform(60, 190, n), r.uniform(1.4, 3.6, n)): line(c, x, y, x - slant * ln / 110, y + ln, w, h, a)
def cloth(c, x, y, w, h, t, cols, star=None, amp=.1, vertical=True, seg=54):  # flag with folds shaded in flat tones; the star bends with the cloth
    f = lambda u: math.sin(u * 6 - t * 7) * amp * h * (.15 + u) + math.sin(u * 11 - t * 9) * amp * h * .25 * u; X = lambda u: x + w * (u - .03 * u * math.sin(u * 6 - t * 7))
    for i in range(seg):
        u0, u1 = i / seg, (i + 1.3) / seg; u1 = min(1, u1); sl = (f(u0 + .02) - f(u0)) / h * 9; k = -.26 if sl > .13 else -.13 if sl > .03 else 0 if sl > -.1 else .12
        for j, cc in enumerate(cols):
            if vertical and not j <= u0 * len(cols) < j + 1: continue
            v0, v1 = (0, 1) if vertical else (j / len(cols), (j + 1) / len(cols)); hh = mix(cc, '#000000', -k) if k < 0 else mix(cc, '#ffffff', k); shape(c, [(X(u0), y + v0 * h + f(u0)), (X(u1), y + v0 * h + f(u1)), (X(u1), y + v1 * h + f(u1)), (X(u0), y + v1 * h + f(u0))], hh)
    if star:
        P_ = []
        for i in range(10): R = .31 * (1 if i % 2 == 0 else .4); a = i * math.pi / 5; u = .5 + R * math.sin(a) * h / w; P_.append((X(u), y + h * (.5 - R * math.cos(a)) + f(u)))
        shape(c, P_, star)
_V = None; _x = np.linspace(0, 1, 256); _LUT = np.clip((_x * .8 + (_x * _x * (3 - 2 * _x)) * .2) * 255 + .5, 0, 255).astype(np.uint8)
def finish(s, bloom=.2, th=196, vig=.34):  # skia surface -> bgra array with bloom and a soft vignette
    global _V
    a = s.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[..., :3]; sm = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA); hi = cv2.subtract(sm, (th, th, th, 0)); hi = cv2.addWeighted(cv2.GaussianBlur(hi, (0, 0), 7), 1.1, cv2.GaussianBlur(hi, (0, 0), 28), 1.5, 0); a = cv2.addWeighted(np.ascontiguousarray(a), 1, cv2.resize(hi, (W, H), interpolation=cv2.INTER_LINEAR), bloom * 1.6, 0)
    if _V is None: y, x = np.mgrid[0:H, 0:W].astype(np.float32); q = np.clip(np.hypot((x - 540) / 900, (y - 900) / 1350) - .45, 0, 1); _V = cv2.merge([(255 * (1 - vig * q)).astype(np.uint8)] * 3)
    a = cv2.multiply(a, _V, scale=1 / 255); a = cv2.LUT(a, _LUT); g_ = cv2.cvtColor(cv2.cvtColor(a, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); a = cv2.addWeighted(a, 1.1, g_, -.1, 0); return np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
