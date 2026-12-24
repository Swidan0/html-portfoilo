"""Part 6, clear version: the shots in time order, one map of the North closing in on Saigon."""
from scenes6 import *
import clear as cl_
from scenes2 import CUE
from kit import oval
N_ = cl_.low(I2, -2400)
class I2(N_):  # the number on a dark patch, so it can be read
    def draw(s, c, t, d): super().draw(c, t, d); blur(c, 540, 640, 460, 150, '#0c0e14', .88, 50); counter(c, t, 0, 58000, 540, 700, 210, '#fff8e4', suf='+', d=d * .6)
C3 = cl_.low(C3, 110, .9)
class Gone(G3): pass
class MapFall(cl_.Map):  # red comes down the map until it reaches Saigon
    def __init__(s): super().__init__(); s.R, s.B = [drawn(lambda c, h=h: [shape(c, [s.f(p) for p in q], h) for q in json_()], rim=(-3, 3, r)) for h, r in (('#d43c30', '#ffb49a'), ('#3a86d0', '#c4e2ff'))]
    def draw(s, c, t, d):
        z = 1. + .04 * t / d; x, y = s.f((106.7, 10.78)); q = lerp(s.cy, s.f((0, 11.35))[1], ease(t, d * .3, d * .85)); c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900); put(c, s.sea); put(c, s.land); put(c, s.B); c.save(); c.clipRect(skia.Rect.MakeLTRB(-90, -90, 1200, q)); put(c, s.R); c.restore(); k = .5 + .5 * math.sin(t * 6)
        text(c, 'NORTH', 800, 640, 110, '#ff9a86', track=4); text(c, 'SOUTH', 880, 1130, 110, '#8cc4ff', track=4, a=1 - .6 * ease(t, d * .5, d * .9)); glow(c, x, y, 130, '#fff0b0', .5 + .4 * k); c.drawCircle(x, y, 20, fill('#ffffff')); c.drawCircle(x, y, 13, fill('#14121a')); text(c, 'SAIGON', x - 180, y + 30, 84, '#ffffff', track=3); c.restore()
def json_():
    import json; return json.load(open('data/sea.json'))['Vietnam']
SHOTS = [(1, '', A1), (1, 'With one', Gone), (2, '', MapFall), (3, '', B1), (3, 'The radio', A2), (3, 'Then it', A3), (3, 'That means', B2), (4, '', C1), (4, 'So helicopters', C2), (5, '', D1), (5, 'Many of', D2), (5, 'Now, they', D4), (6, '', E1), (6, 'In less', C3), (7, '', E2), (7, 'The ships', E3), (8, '', F1), (8, 'Hundreds', F2), (8, 'No helicopter', F3),
    (9, '', G1), (9, 'One helicopter', Come), (9, 'They climb', G2), (9, 'And it is', G3), (10, '', H1), (10, 'The war', H2), (11, '', I1), (11, 'And more', I2), (11, 'And it all', I3)]
CUTS = {E3: 'push heli', F1: 'only Amer', H1: 'breaks'}; CUES = {}
