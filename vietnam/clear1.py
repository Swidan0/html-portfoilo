"""Part 1, clear version: the shots in time order, two maps, and the day counter moved out of the way."""
from scenes1 import *
import clear as cl_
from scenes2 import MapNS, CUE
from kit import oval
class Burn(F2): pass
class Door(I2): pass
class MapFR(cl_.Map):  # one country, one owner
    def __init__(s): super().__init__(); s.F = drawn(lambda c: [shape(c, q, '#3a86d0') for q in s._v()], rim=(-3, 3, '#c4e2ff'))
    def _v(s): return [[s.f(p) for p in q] for q in json.load(open('data/sea.json'))['Vietnam']]
    def draw(s, c, t, d):
        z = 1. + .03 * t / d; c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900); put(c, s.sea); put(c, s.land); put(c, s.V); put(c, s.F, a=snap(t, .5, .3)) if t > .5 else None; c.restore(); k = snap(t, .6, .2)
        if k: x = 820 + 260 * (1 - k); line(c, x - 150, 560, x - 150, 1010, 12, '#20303a'); cloth(c, x - 144, 570, 320, 210, t, ['#2f5cae', '#f4efe2', '#d03a34'], amp=.1); text(c, 'FRENCH', x + 10, 890, 110, '#8cc4ff', track=4, a=k); text(c, 'COLONY', x + 10, 990, 100, '#ffffff', track=4, a=k)
class MapDBP(cl_.Map):  # where the valley is
    def __init__(s): super().__init__(150, 104.6, 20.1, 900)
    def draw(s, c, t, d):
        z = 1. + .05 * t / d; x, y = s.f((103.02, 21.39)); hx, hy = s.f((105.85, 21.03)); c.save(); c.translate(x, y); c.scale(z, z); c.translate(-x, -y); put(c, s.sea); put(c, s.land); put(c, s.V)
        c.drawCircle(hx, hy, 14, fill('#3a3428')); text(c, 'HANOI', hx, hy + 78, 62, '#3a3428', track=2); text(c, 'VIETNAM', *s.f((105.1, 22.05)), 66, '#8a7a4a', track=5)
        k = snap(t, 1.6, .25)
        for j in range(2): u = (t * .7 + j * .5) % 1; c.drawPath(ringc(x, y, 30 + 130 * u), skia.Paint(AntiAlias=True, Color=col('#1f5fa8', .85 * (1 - u) * min(1, k)), Style=skia.Paint.kStroke_Style, StrokeWidth=9))
        c.restore()
        if k: cl_.tag(c, 'DIEN BIEN PHU', 400, y + 420, 'us', (x, y), k)
class Day(G2):  # the counter sits beside the helmet, under the date
    def draw(s, c, t, d):
        s.cover = 1; super().draw(c, t, d); s.cover = 0; n = int(1 + 55 * cl((t - .1) / (d - .5)))
        for o, h in ((5, '#1c2628'), (0, '#fff4d6')): text(c, f'DAY {n}', 540 + o, 500 + o, 130, h, track=4)
class Vote(I1): pass
SHOTS = [(1, '', Burn), (1, 'And it', Door), (2, '', MapFR), (2, 'France takes', T1), (2, 'and the rubber', B1), (2, 'The people', B2), (3, '', C1), (3, 'Vietnam is', C2), (3, 'France says', C3), (4, '', MapDBP), (4, 'Almost', D1), (5, '', D2), (6, '', E0), (6, 'Thousands', E1), (6, 'At night', E2),
    (7, '', F1), (7, 'Soon', F2), (7, 'No plane', F3), (8, '', Day), (8, 'And every', G1), (9, '', G3), (10, '', H0), (10, 'Vietnam is', MapNS), (11, '', Vote), (11, 'And now', I2)]
CUTS = {B2: 'who do'}
CUES = {'MapNS': (10, ('cut in', 'The North', 'The South'))}
