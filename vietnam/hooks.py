"""Two-second openings and thumbnails for the Hitler series. Each part has its own idea; no party symbols are drawn."""
from scenes9 import *
from scenes9 import Hook as Torn
AHY = dict(skin='#e2b898', hair='#2a1c16', iris='#4a6a84', chin=146, jaw=.93, face=[sweep('#2a1c16')])
def cue(d): return CUE.get('Hook') or (d * .4, d * .75)
def rays_(c, x, y, h, n=16, a=.5): [shape(c, [(x, y), (x + 1900 * math.cos(q), y + 1900 * math.sin(q)), (x + 1900 * math.cos(q + .13), y + 1900 * math.sin(q + .13))], h, a) for q in np.linspace(0, 6.2832, n + 1)[:-1]]
def tag(c, s, x, y, bg, ink, g=0, w=None, size=108): w = w or 30 * len(s) * size / 108 + 24; c.save(); c.translate(x, y); c.rotate(g); rect(c, -w + 6, -56, w + 6, 66, '#000000', .45); rect(c, -w, -62, w, 58, bg); text(c, s, 0, 40, size, ink, maxw=2 * w - 30, track=2); c.restore()
def band(c, s, y=1370, h=310, size=340, ink='#ffffff', sh='#c01c1c', line_='#ffcf3a', bg='#0a0810'):
    shape(c, [(-10, y), (1090, y - 40), (1090, y + h - 10), (-10, y + h + 26)], bg)
    for q in (y - 16, y + h + 22): shape(c, [(-10, q), (1090, q - 40 if q < y else q - 36), (1090, q - 22 if q < y else q - 18), (-10, q + 18)], line_)
    c.save(); c.translate(540, y + h * .5); c.rotate(-2)
    if isinstance(s, str): text(c, s, 8, size * .36 + 10, size, sh, maxw=960); text(c, s, 0, size * .36, size, ink, maxw=960)
    else:
        for w, x, i, d in s: text(c, w, x + 8, size * .36 + 10, size, d, maxw=470); text(c, w, x, size * .36, size, i, maxw=470)
    c.restore()
def shook(c, t, t0, amp=24): e = math.exp(-max(0, t - t0) * 9) if t >= t0 else 0; c.translate(amp * e * math.sin(t * 70), amp * .8 * e * math.cos(t * 55)); return e
RED_ = dict(coat=('#7a4a2a', '#4e2c1a', '#a06a3a'), li=(-330, 330, '#ffc890', '#2a0404', .5, .4), tint=('#ffe6d0', '#c0604a'), rim=(8, 6, '#ffd060'))
def face(K, coat, li, tint, rim, br, pos=(540, 905), z=2.45, tie=1, more=(), pre=None): return Face({**K, 'face': list(K['face']) + list(more)}, coat, ('btn',), None, pos, z, li, tint, rim, brow=br, pre=pre or (lambda c: shape(c, [(-108, -160), (-84, -214), (0, -236), (84, -214), (108, -160)], K['skin'])), post=tiecoat(*coat[:2]) if tie else None)
def roaring(**k): return face({**AH, 'chin': 176}, RED_['coat'], RED_['li'], RED_['tint'], RED_['rim'], 1.25, more=(Torn.roar,), **k)
# ---------- Part 1: a painted portrait burns through ----------
class Hook1(Pic):
    def __init__(s):
        from scenes8 import town, church
        s.B = L(lambda c: (gshape(c, [(-90, -90), (1170, -90), (1170, 2010), (-90, 2010)], '#6aa0b8', '#ffe0a0'), glow(c, 200, 800, 700, '#fff4c8', .7), [stroke(c, [(-60, 260 + i * 64), (300 + (i * 97) % 300, 240 + i * 62, 1140, 270 + i * 60)], 9, ('#ffffff', '#ffd8a0', '#8ac0d0')[i % 3], .28) for i in range(9)], town(c, 1130, ('#e8c088', '#f0d4a8', '#d8a878')), church(c, 930, 1130, .9, '#f4dcb0', '#d0b088'), ground(c, 1126, '#8aa070', '#4a5a40')))
        s.R = L(lambda c: (P(c, '#1a0c14', '#e8501c'), glow(c, 640, 1200, 900, '#ffb040', .8), [wreck(c, x, 1300, w, h, '#2a1016', i + 2, '#ffb040') for i, (x, w, h) in enumerate(((-90, 260, 560), (760, 180, 460), (900, 280, 700)))], ground(c, 1296, '#2a1014', '#0a0406')))
        dab = lambda c, f: (shape(c, [(-96, 44), (-66, 36), (-58, 50), (-92, 60)], '#3a8ab0'), shape(c, [(-90, 66), (-70, 62), (-68, 72)], '#e0a030'))
        s.b = face(AHY, ('#f0e6d2', '#c8b898', '#ffffff'), (-330, 330, '#fff6dc', '#6a4a3a', .35, .3), ('#fff8ea', '#c09a88'), (-8, 6, '#ffffff'), -.6, tie=0, more=(dab,))
        s.r = face(AH, RED_['coat'], (330, -330, '#ffb870', '#14040a', .6, .6), ('#ffdcc0', '#a04a3a'), (9, 6, '#ffc050'), 1.1)
        s.br = drawn(lambda c: (line(c, -20, 330, 0, 40, 26, '#c8843a'), line(c, -26, 330, -8, 40, 7, '#f0b468'), rect(c, -20, -6, 22, 46, '#b8bcc0'), shape(c, [(-22, -4), (-30, -60, 4, -120), (34, -60, 24, -4)], '#2a2024'), shape(c, [(-20, -50), (-14, -90, 4, -120), (24, -84, 26, -50)], '#3a9ac8'), [oval(c, -8 + (i % 2) * 6, 262 - i * 44, 46, 25, mix('#e2b898', '#b8886a', i * .12)) for i in range(4)], limb(c, [(-20, 280), (-150, 1000)], 120, 230, '#f0e6d2'), limb(c, [(10, 300), (-60, 1000)], 40, 90, '#d0c0a0')), 560, 1240, 340, 160, rim=(-5, 5, '#ffffff'))
    def blue(s, c, t, z): cam(c, s.B, .3, 0, 0, z); cam(c, s.b.im((.5, .2), int(.9 < t < 1.), 0, 0), 1, 0, 0, z); at(c, s.br, 205, 1030 + 16 * math.sin(t * 5), 1.05, 340, 160, -14 + 5 * math.sin(t * 5))
    def red(s, c, t, z): cam(c, s.R, .3, 0, 0, z); [flames(c, x, 1330, q, t, i) for i, (x, q) in enumerate(((40, 1.5), (1010, 1.7)))]; cam(c, s.r.im((0, 0), 0, 0, 0), 1, 0, 0, z); embers(c, t, 34, 3, '#ffc050')
    def burn(s, c, pts, a, b):  # b shows through a hole with a burning edge
        a(); p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); c.save(); c.clipPath(p, True); b(); c.restore(); q = lambda w, h, a_: c.drawPath(p, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=w, Color4f=col(h, a_), StrokeJoin=skia.Paint.kRound_Join)); q(64, '#ff7a1a', .28); q(40, '#1c0c08', 1.); q(12, '#ffb030', 1.); q(4, '#fff4b0', 1.)
    def edge(s, x): return [(x + 26 * math.sin(i * 1.9) + 16 * math.sin(i * 4.3 + 1), -80 + i * 52) for i in range(41)] + [(1400, 2060), (1400, -80)]
    def draw(s, c, t, d):
        T1, T2 = cue(d); z = 1.02 + .05 * t / d; c.save(); shook(c, t, T2)
        if t < T1: s.blue(c, t, z)
        elif t < T2 + .22: k = (t - T1) / (T2 + .22 - T1); R = 60 + 1500 * k ** 2.2; s.burn(c, [(600 + R * (1 + .09 * math.sin(i * 2.7) + .06 * math.sin(i * 5.1 + t * 3)) * math.cos(a), 900 + R * (1 + .09 * math.sin(i * 2.7) + .06 * math.sin(i * 5.1 + t * 3)) * math.sin(a)) for i, a in enumerate(np.linspace(0, 6.2832, 47)[:-1])], lambda: s.blue(c, t, z), lambda: s.red(c, t, z))
        else: s.red(c, t, z + .03 * (t - T2))
        c.restore()
    @classmethod
    def thumb(k, c): s = k(); s.burn(c, s.edge(474), lambda: s.blue(c, .3, 1.), lambda: s.red(c, 1.3, 1.)); tag(c, 'AGE 18', 210, 1262, '#fff4dc', '#2a5a78', -4, 170); tag(c, 'AGE 50', 870, 1262, '#ffcf3a', '#5a0808', 4, 170); band(c, 'REJECTED', sh='#c01c1c')
# ---------- Part 3: one very small man, one very big face ----------
class Hook3(Pic):
    def __init__(s):
        s.D = L(lambda c: (P(c, '#1a222e', '#0a0c12'), shape(c, [(470, -90), (610, -90), (800, 1330), (280, 1330)], '#a8c0d8', .16), oval(c, 540, 1330, 270, 44, '#c8dcf0', .35), ground(c, 1380, '#10141c', '#06080c'), oval(c, 540, 1372, 250, 34, '#8aa4bc', .5), [(rect(c, x, y, x + 60 * q, y + 62 * q, '#2a3442'), rect(c, x, y + 62 * q, x + 60 * q, y + 74 * q, '#3a4656'), rect(c, x + 2, y + 74 * q, x + 10 * q, y + 130 * q, '#1c2430'), rect(c, x + 50 * q, y + 74 * q, x + 58 * q, y + 130 * q, '#1c2430')) for y, q in ((1480, 1.1), (1660, 1.6)) for x in range(int(-20 * q), 1080, int(118 * q))]))
        s.R = L(lambda c: (P(c, '#8a1218', '#140206'), rays_(c, 540, 800, '#d8302a', 18, .5), glow(c, 540, 760, 800, '#ff7a30', .45)))
        s.g = face(AH, ('#4a2018', '#240c0c', '#6a3424'), (-300, 300, '#ff9a5a', '#1c0206', .5, .65), ('#ffcaa8', '#8a2a24'), (0, -7, '#ff8a3a'), 1.2, (540, 800), 2.75); s.sm = [L(lambda c, a=a, l=l: front(c, 540, 1376, .5, {**AHF, 'mood': 'worried'}, a, l), tint=('#eaf2fc', '#6a7a90'), rim=(5, 5, '#ffffff')) for a, l in (('down', 0), ('up', 0))]; s.bk = L(lambda c: front(c, 540, 1376, .5, AHF, 'down', 0, back=1), tint=('#eaf2fc', '#5a6a80'), rim=(6, 5, '#ffffff'))
    def draw(s, c, t, d):
        T1, T2 = cue(d); g = ease(t, T1, T2 - .05); h = snap(t, T2, .1); z = 1 + .04 * t; c.save(); shook(c, t, T2, 30); cam(c, s.D, .6, 0, 0, z)
        if t > T2: cam(c, s.R, .3, 0, 0, z)
        if g > 0 or t > T2: cam(c, s.g.im((0, .9) if t < T2 + .25 else (0, 0), 0, 0, 0), 1, 0, 260 * (1 - g), .8 + .2 * g + .06 * h, a=min(1, .1 + .9 * g))
        c.save(); c.translate(540, 1376); u = 1.7 - .62 * g; c.scale(u, u); c.translate(-540, -1376); put(c, s.sm[int(t * 3) % 2] if t < T1 + .1 else s.bk, 0, 0); c.restore(); c.restore(); e = math.exp(-(t - T2) * 9) if t > T2 else 0; e > .35 and rect(c, -200, -200, 1300, 2200, '#fff0c0', .5 * (e - .35))
    @classmethod
    def thumb(k, c): s = k(); put(c, s.R); put(c, s.g.im((0, .9), 0, 0, 0)); shape(c, [(430, 1390), (510, 1010), (570, 1010), (650, 1390)], '#e8f4ff', .16); put(c, s.bk, 0, 6); tag(c, '1928', 236, 1262, '#d8ecff', '#12263a', -4, 130); tag(c, '1933', 850, 1262, '#ffcf3a', '#5a0808', 4, 130); band(c, '5 YEARS')
# ---------- Part 4: a smiling mask ----------
class Hook4(Pic):
    CR = [(540, -300), (560, -190), (520, -120), (566, -60), (524, 10), (572, 70), (530, 120), (556, 190), (540, 320)]
    def __init__(s):
        def dove(c, x, y, q, f=1): c.save(); c.translate(x, y); c.scale(q * f, q); shape(c, [(-70, 10), (-20, -20, 40, -8), (70, -20, 84, -2), (60, 20, 10, 34), (-40, 40, -70, 10)], '#ffffff'); shape(c, [(-10, -6), (-40, -80, -90, -110), (-50, -30, 30, 2)], '#eaf4fa'); shape(c, [(10, -4), (30, -90, 10, -130), (70, -70, 40, 4)], '#d4e6f0'); shape(c, [(-70, 10), (-120, 0), (-112, 30)], '#e0eef4'); shape(c, [(82, -6), (100, 2), (82, 6)], '#e8a040'); c.restore()
        s.B = L(lambda c: (P(c, '#4a9ac8', '#e8f4e8'), glow(c, 540, 700, 800, '#ffffff', .5), dove(c, 170, 480, 1.2), dove(c, 920, 380, 1., -1), dove(c, 110, 820, .8), dove(c, 990, 800, 1.1, -1)))
        pl = lambda c, x, y, q: (c.save(), c.translate(x, y), c.scale(q, q), shape(c, [(-300, -20), (-120, 20), (0, 6), (120, 20), (300, -20), (304, 0), (124, 50), (0, 36), (-124, 50), (-304, 0)], '#14060a'), oval(c, 0, 10, 36, 50, '#14060a'), [shape(c, [(u - 12, 90 + v), (u + 12, 90 + v), (u + 12, 130 + v), (u, 154 + v), (u - 12, 130 + v)], '#14060a') for u, v in ((-60, 30), (50, 90), (-10, 170))], c.restore())
        s.R = L(lambda c: (P(c, '#7a1016', '#ff7a2a'), glow(c, 540, 1300, 900, '#ffc050', .6), pl(c, 900, 400, .62), pl(c, 160, 360, .5), pl(c, 1000, 760, .5), pl(c, 60, 740, .42), [wreck(c, x, 1330, w, h, '#2a0a10', i, '#ffb040') for i, (x, w, h) in enumerate(((-90, 260, 330), (900, 280, 380)))]))
        s.r = roaring(); X, Y, Z = 540, 890, 2.5
        def mask(c):
            c.translate(X, Y); c.scale(Z, Z); shape(c, [(-122, -120), (-116, -196, 0, -204), (116, -196, 122, -120), (128, 30, 92, 120), (50, 184, 0, 186), (-50, 184, -92, 120), (-128, 30, -122, -120)], '#f8f2e4'); shape(c, [(60, -190), (112, -180, 122, -120), (128, 30, 92, 120), (60, 176, 20, 185), (90, 60, 60, -190)], '#e0d4c0')
            for q in (-1, 1): stroke(c, [(q * 82, -28), (q * 54, -66, q * 24, -28)], 11, '#2a2430'); stroke(c, [(q * 92, -84), (q * 56, -112, q * 24, -88)], 11, '#2a1c18'); oval(c, q * 74, 36, 25, 17, '#f0a090', .75)
            shape(c, [(-17, 54), (17, 53), (20, 80), (-20, 81)], '#2a1c18'); shape(c, [(-62, 92), (0, 118, 62, 92), (40, 150, 0, 152), (-40, 150, -62, 92)], '#a83a3a'); shape(c, [(-52, 98), (0, 120, 52, 98), (44, 116, 0, 128), (-44, 116, -52, 98)], '#ffffff'); line(c, 4, -14, 12, 34, 3.4, '#c8b8a0')
        s.cr = [(X + (x - 540) * 1.5, Y + y * Z * .86) for x, y in s.CR]
        def half(c, q): c.save(); p = skia.Path(); p.moveTo(*s.cr[0]); [p.lineTo(*u) for u in s.cr[1:]]; p.lineTo(540 + q * 900, 1900); p.lineTo(540 + q * 900, 0); p.close(); c.clipPath(p, True); mask(c); c.restore()
        s.m = [L(lambda c, q=q: half(c, q), rim=(-6, 6, '#ffffff')) for q in (-1, 1)]
    def crack(s, c, k): n = max(2, int(2 + 7 * k)); stroke(c, s.cr[:n], 9, '#2a1c18'); stroke(c, [(u + 5, v) for u, v in s.cr[:n]], 3, '#ffffff')
    def fall(s, c, i, k): c.save(); c.translate(540, 900); c.translate((-1, 1)[i] * 560 * k, 900 * k * k); c.rotate((-1, 1)[i] * 50 * k); c.translate(-540, -900); put(c, s.m[i]); c.restore()
    def draw(s, c, t, d):
        T1, T2 = cue(d); z = 1.02 + .03 * t; c.save(); shook(c, t, T2, 30); red = t > T2; cam(c, s.R if red else s.B, .3, 0, 0 if red else 12 * math.sin(t * 2), z); cam(c, s.r.im((0, 0), 0, 0, 0), 1, 0, 0, z); k = max(0, t - T2) * 2.2; c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
        [s.fall(c, i, k) for i in (0, 1) if k < 1.4]; T1 < t < T2 and s.crack(c, ease(t, T1, T2 - .15)); c.restore(); c.restore(); e = math.exp(-(t - T2) * 9) if red else 0; e > .35 and rect(c, -200, -200, 1300, 2200, '#fff0c0', .5 * (e - .35))
    @classmethod
    def thumb(k, c): s = k(); put(c, s.B); c.save(); p = skia.Path(); Q = [(500, -40), (572, 40), (512, 120), (560, 200)] + s.cr; p.moveTo(*Q[0]); [p.lineTo(*q) for q in Q[1:]]; p.lineTo(540, 2000); p.lineTo(1300, 2000); p.lineTo(1300, -40); p.close(); c.clipPath(p, True); put(c, s.R); c.restore(); stroke(c, [(500, -40), (572, 40), (512, 120), (560, 200)] + s.cr[:2], 12, '#fff6dc'); put(c, s.r.im((0, 0), 0, 0, 0)); put(c, s.m[0]); stroke(c, s.cr, 8, '#2a1c18'); tag(c, 'HE SAID', 215, 1262, '#d8ecff', '#12263a', -4, 172); tag(c, 'HE DID', 878, 1262, '#ffcf3a', '#5a0808', 4, 160); band(c, (('PEACE', -262, '#ffffff', '#2a6a9a'), ('WAR', 262, '#ffcf3a', '#c01c1c')), size=300)
# ---------- Part 5: a family photograph; one by one, only the shapes are left ----------
class Hook5(Pic):
    F = ((-318, 1.02, 'short', 0, '#4a5a6a', 'JAKOB', 1), (-120, .98, 'bob', 1, '#8a4a4a', 'ROSA', 0), (92, .72, 'bob', 1, '#c88a4a', 'ANNA', 0), (212, .56, 'short', 0, '#4a7a8a', 'MAX', 0), (344, .98, 'short', 0, '#5a5a42', 'DAVID', 0))
    def __init__(s):
        s.B = L(lambda c: (P(c, '#2e2622', '#0c0908'), glow(c, 540, 860, 760, '#e8b060', .34)))
        K = [f30(4100 + i, hs=hs, skirt=sk, top=tp, tash=0, beard=bd, hat=None, mood='soft') for i, (x, q, hs, sk, tp, nm, bd) in enumerate(s.F)]
        s.ph = drawn(lambda c: (rect(c, -478, -452, 494, 470, '#000000', .4), rect(c, -486, -464, 486, 462, '#f4ead6'), gshape(c, [(-450, -428), (450, -428), (450, 330), (-450, 330)], '#c8a878', '#7a5a40'), glow(c, 0, -120, 420, '#fff0c8', .5), rect(c, -450, 250, 450, 330, '#5a4030')), 1100, 1100, 550, 550, rim=(-3, 4, '#ffffff'))
        s.p = [drawn(lambda c, i=i, x=x, q=q: front(c, x, 330 if q > .9 else 322, 1.12 * q, K[i], 'down' if q > .9 else 'front', 0), 1100, 1100, 550, 550, tint=('#fff0d8', '#a87a5a'), rim=(-3, 5, '#fff4d8')) for i, (x, q, *_) in enumerate(s.F)]
    def photo(s, c, y, z, ang, gone, names):  # gone, names: 0..1 for each person
        c.save(); c.translate(540, y); c.rotate(ang); c.scale(z, z); c.drawImage(s.ph, -550, -550); c.save(); c.clipRect(skia.Rect.MakeLTRB(-450, -428, 450, 330))
        for i in range(5): c.drawImage(s.p[i], -550, -550, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(ColorFilter=skia.ColorFilters.Blend(skia.Color(240, 228, 204), skia.BlendMode.kSrcIn))); c.drawImage(s.p[i], -550, -550, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(Alphaf=float(1 - gone[i])))
        c.restore(); [text(c, f[5], f[0] + (i == 4) * 26 - (i == 2) * 18 - (i == 3) * 4, 412, 50, '#3a2a20', maxw=150, a=names[i]) for i, f in enumerate(s.F) if names[i] > .01]; c.restore()
    def candle(s, c, t, x, y, q=1.): c.save(); c.translate(x, y); c.scale(q, q); rect(c, -26, 0, 26, 230, '#f4ead2'); rect(c, 8, 0, 26, 230, '#d0bc98'); line(c, 0, 0, 0, -18, 5, '#2a2020'); shape(c, [(-15, -14), (-20, -60, 3 * math.sin(t * 9), -104), (20, -60, 15, -14)], '#ffd870'); shape(c, [(-7, -14), (-9, -40, 0, -60), (9, -40, 7, -14)], '#fff8d8'); c.restore(); glow(c, x, y - 50 * q, 360 * q, '#ffc060', .5 + .05 * math.sin(t * 11))
    def draw(s, c, t, d):
        T1, T2 = cue(d); put(c, s.B); s.photo(c, 850, 1.0 + .04 * t / d, -2, [ease(t, T1 + .5 + i * .16, T1 + .95 + i * .16) if i in (0, 1, 3, 4) else 0 for i in range(5)], [ease(t, T1 + i * .13, T1 + .2 + i * .13) for i in range(5)]); s.candle(c, t, 78, 1210, .9)
    @classmethod
    def thumb(k, c): s = k(); put(c, s.B); s.photo(c, 800, 1.06, -2, (0, 0, 0, 1, 1), (1,) * 5); s.candle(c, 1., 74, 1180, .9); band(c, '6 MILLION', y=1380, h=250, size=290, ink='#fff4dc', sh='#5a4020', line_='#c8a050'); c.save(); c.translate(540, 1732); c.rotate(-2); text(c, 'EACH ONE HAD A NAME', 0, 26, 92, '#f0d8a0', maxw=900, track=3); c.restore()
# ---------- Part 6: a playing card: the ruler, and upside down, the bunker ----------
class Hook6(Pic):
    def __init__(s):
        from kit import stubble
        s.R = L(lambda c: (P(c, '#c02420', '#4a0a10'), rays_(c, 540, 700, '#ff8a30', 18, .42), glow(c, 540, 620, 640, '#ffd070', .5), [banner(c, x, 300, 150, 560, .02) for x in (20, 910)])); s.B = L(lambda c: (P(c, '#46525a', '#0c1014'), [rect(c, -90 + (j % 2) * 130 + i * 260, 100 + j * 130, 160 + (j % 2) * 130 + i * 260, 220 + j * 130, mix('#3c464e', '#2c343c', ((i * 5 + j * 3) % 6) / 6)) for j in range(15) for i in range(-1, 5)], [stroke(c, q, 5, '#14181c') for q in ([(100, 200), (170, 330), (120, 430), (210, 560)], [(960, 260), (900, 380), (970, 480)])], glow(c, 540, 300, 560, '#e8e0a0', .35)))
        A = dict(pos=(540, 580), z=1.46); s.r = face(AH, ('#6a5238', '#4a3626', '#8a7050'), (-330, 330, '#ffe0a0', '#3a0a08', .5, .35), ('#fff0dc', '#c8745a'), (-8, 6, '#ffe080'), .7, **A)
        bag = lambda c, f: ([shape(c, [(q * 78, -12), (q * 54, -4, q * 30, -12), (q * 54, 12, q * 78, -12)], '#6a5a62', .7) for q in (-1, 1)], [line(c, q * 40, 60, q * 56, 112, 3, '#5a4a4a') for q in (-1, 1)])
        s.b = face({**AH, 'skin': '#c8b4a4', 'hair': '#4a4640', 'iris': '#6a7a84', 'face': [sweep('#4a4640'), stubble('#5a5450', 26), mark('#3a3632')]}, ('#4a4c48', '#2e302e', '#62645e'), (-330, 330, '#e8f0d8', '#0a1014', .4, .6), ('#dce4dc', '#5a666c'), (-7, 6, '#e8f4e0'), -.9, more=(bag,), **A)
    def up(s, c, t, z=1., y=0): cam(c, s.R, .3, 0, 0, z); cam(c, s.r.im((0, -.3), 0, 0, 0), 1, 0, y, z)
    def dn(s, c, t, z=1., y=0): cam(c, s.B, .3, 0, 0, z); cam(c, s.b.im((0, .8), int(1.9 < t < 2.), 0, 0), 1, 3 * math.sin(t * 31), y, z); [c.drawCircle(90 + i * 100, 100 + (t * 300 + i * 197) % 1200, 4, fill('#c8c8b8', .7)) for i in range(10)]
    def card_(s, c, t, y=985):  # both halves on one card
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, y)); rect(c, -1500, -1500, 2600, y, '#8a1418'); rays_(c, 540, 700, '#c8501e', 18, .42); s.up(c, t); c.restore(); c.save(); c.rotate(180, 540, y); c.clipRect(skia.Rect.MakeLTRB(-1500, -1500, 2600, y)); rect(c, -1500, -1500, 2600, y, '#2a343c'); s.dn(c, t); c.restore(); rect(c, -1500, y - 9, 2600, y + 9, '#ffcf3a')
    def draw(s, c, t, d):
        T1, T2 = cue(d); Y = 960; k = ease(t, T1 - .1, T1 + .42); q = math.sin(math.pi * k)
        if k <= 0: s.up(c, t, 1.42 + .03 * t, 440)
        elif k < 1: c.save(); c.translate(540, 960); c.rotate(180 * k); m = 1.3 - .45 * q; c.scale(m, m); c.translate(-540, -Y); s.card_(c, t, Y); c.restore()
        else: c.save(); shook(c, t, T1 + .42, 26); s.dn(c, t, 1.45 + .05 * (t - T1), 440); c.restore(); f = .5 + .5 * (math.sin(t * 27) > -.5); rect(c, -200, -200, 1300, 2200, '#04070a', .34 * (1 - f))
    @classmethod
    def thumb(k, c): s = k(); s.card_(c, 1., 985); tag(c, '1942', 896, 760, '#ffcf3a', '#5a0808', 4, 128); tag(c, '1945', 190, 1236, '#d8ecff', '#12263a', -4, 128); c.save(); c.translate(0, -510); band(c, 'THE END', h=270, size=300); c.restore()
for k_ in (Hook1, Hook3, Hook4, Hook5, Hook6): k_.__name__ = 'Hook'  # sound cues, headers and timings look the shot up by this name
