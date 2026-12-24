"""The clear look: one idea a picture. A date that stays, one name tag for who we see (blue = America, red = North Vietnam), big white captions. Nothing else on screen."""
from film10 import *
from kit import *
from scenes1 import _poly
import json
SIDE = dict(us=('#1f5fa8', '#ffffff'), nv=('#c4302a', '#ffffff'), q=('#fff4d6', '#14121a'))
def tag(c, s, x, y, side, to=None, k=1.):  # a name tag with a pointer to the thing it names
    a, b = SIDE[side]; f = skia.Font(tf('Anton-Regular'), 62); w = f.measureText(s) / 2 + 30 + len(s)
    if to: tx, ty = to; n = 1 if ty > y else -1; e = lerp(y, ty, k); [line(c, x, y, lerp(x, tx, k), e, w_, h_) for w_, h_ in ((16, '#ffffff'), (8, a))]; [c.drawCircle(tx, ty, r_, fill(h_)) for r_, h_ in ((20, '#ffffff'), (13, a)) if k > .9]
    c.save(); c.translate(x, y); c.scale(k, k); c.drawRoundRect(skia.Rect.MakeLTRB(-w + 5, -46 + 7, w + 5, 46 + 7), 14, 14, fill('#07060c', .45)); c.drawRoundRect(skia.Rect.MakeLTRB(-w, -46, w, 46), 14, 14, fill(a)); text(c, s, 0, 23, 62, b, track=2); c.restore()
def header(c, s, k):  # the date: stays as long as the date is the same
    f = skia.Font(tf('Anton-Regular'), 84); w = (f.measureText(s) + 4 * len(s)) / 2 + 34; c.save(); c.translate(540, 306); c.scale(1, k); c.drawRoundRect(skia.Rect.MakeLTRB(-w, -60, w, 60), 16, 16, fill('#0d0b14', .9)); rect(c, -w + 24, 46, w - 24, 52, '#ffcf5a'); text(c, s, 0, 30, 84, '#fff4d6', track=4, maxw=960); c.restore()
def caption(c, ws, t):  # whole phrase in white, the spoken word in yellow, no jumping
    s = ' '.join(w for w, _ in ws).upper(); z = 82; f = skia.Font(tf('Anton-Regular'), z); gap = 8
    while f.measureText(s) + gap * len(ws) > 900: z -= 2; f.setSize(z)
    tw = f.measureText(s) + gap * (len(ws) - 1); x = 520; c.drawRoundRect(skia.Rect.MakeLTRB(x - tw / 2 - 32, 1452, x + tw / 2 + 32, 1576), 18, 18, fill('#0d0b14', .88)); q = x - tw / 2; k = max([i for i, (_, a) in enumerate(ws) if t >= a - .02] or [0])
    for i, (wd, _) in enumerate(ws): c.drawString(wd.upper(), q, 1544, f, fill('#ffcf5a' if i == k else '#ffffff')); q += f.measureText(wd.upper() + ' ') + gap
class Map:  # Vietnam in one look; at() turns longitude and latitude into the picture
    def __init__(s, k=70, lon=107.9, lat=16., cy=900):
        G = json.load(open('data/sea.json')); s.f = f = lambda p: (540 + (p[0] - lon) * k * .955, cy - (p[1] - lat) * k); s.cy = f((0, 17))[1]; V = [[f(p) for p in q] for q in G['Vietnam']]; O = [[f(p) for p in q] for n in G if n != 'Vietnam' for q in G[n]]
        s.sea = sky([(0, '#17343f'), (1920, '#102833')], glow=(760, 900, 700, '#2f6a74', .6)); s.land = drawn(lambda c: ([shape(c, [(x + 10, y + 14) for x, y in q], '#0a1f25', .6) for q in O + V], [shape(c, q, '#43574f') for q in O], [c.drawPath(_poly(q), skia.Paint(AntiAlias=True, Color=col('#384a44'), Style=skia.Paint.kStroke_Style, StrokeWidth=3)) for q in O]))
        clip = lambda top, h: (lambda c: (c.save(), c.clipRect(skia.Rect.MakeLTRB(-90, -90, 1200, s.cy) if top else skia.Rect.MakeLTRB(-90, s.cy, 1200, 2100)), [shape(c, q, h) for q in V], c.restore())); s.V = drawn(lambda c: [shape(c, q, '#ecdcae') for q in V], rim=(-3, 3, '#fffbe6')); s.N = drawn(clip(1, '#d43c30'), rim=(-3, 3, '#ffb49a')); s.S = drawn(clip(0, '#3a86d0'), rim=(-3, 3, '#c4e2ff'))

def low(cls, dy, sc=1.):  # the same drawing with its number moved down, clear of the date
    import sys; M_ = sys.modules[cls.__module__]
    def draw(s, c, t, d):
        T, K = M_.text, getattr(M_, 'counter', None); M_.text = lambda c, w, x, y, z, *a, **k: T(c, w, x, y + dy, z * sc, *a, **k)
        if K: M_.counter = lambda c, t, a, b, x, y, z, *r, **k: K(c, t, a, b, x, y + dy, z * sc, *r, **k)
        try: cls.draw(s, c, t, d)
        finally:
            M_.text = T
            if K: M_.counter = K
    return type(cls.__name__, (cls,), dict(draw=draw))
