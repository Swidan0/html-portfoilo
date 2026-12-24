"""Part 3, clear version: the shots in time order, a map of where Cu Chi is."""
from scenes3 import *
import clear as cl_
from scenes2 import CUE
from kit import oval
class Under(C1): pass
class Dog(F1):  # only the dog; the gas has its own picture
    def draw(s, c, t, d): super().draw(c, t % .5714, d)
_G = G3
class G3(_G):  # the light stays on to the end of the shot
    def draw(s, c, t, d): super().draw(c, t, d + 1.6)
class Dark(_G):  # still searching in the dark
    def draw(s, c, t, d): super().draw(c, t + .6, d + 2)
class Enemy(H2):
    def draw(s, c, t, d): s.cut = 0; super().draw(c, t, d)
class MapCu(cl_.Map):  # Cu Chi is right beside Saigon
    def __init__(s): super().__init__(200, 106.9, 11.2, 900)
    def draw(s, c, t, d):
        z = 1. + .05 * t / d; x, y = s.f((106.49, 11.05)); X, Y = s.f((106.7, 10.78)); c.save(); c.translate(x, y); c.scale(z, z); c.translate(-x, -y); put(c, s.sea); put(c, s.land); put(c, s.S); text(c, 'SOUTH VIETNAM', *s.f((107.95, 12.6)), 66, '#d8ecff', track=3, maxw=440)
        c.drawCircle(X, Y, 20, fill('#ffffff')); c.drawCircle(X, Y, 13, fill('#14121a')); text(c, 'SAIGON', X + 170, Y + 34, 84, '#ffffff', track=3)
        for j in range(2): u = (t * .7 + j * .5) % 1; c.drawPath(ringc(x, y, 26 + 110 * u), skia.Paint(AntiAlias=True, Color=col('#ffcf5a', .9 * (1 - u)), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
        c.restore(); k = snap(t, .5, .25); k and cl_.tag(c, 'CU CHI', x - 210, y - 300, 'nv', (x, y), k)
class Miles(C2):
    def draw(s, c, t, d):
        k = ease(t, 0, d * .85); n = int(k * len(s.E)); z = 1.3 - .3 * k; c.save(); c.translate(540, 1000); c.scale(z, z); c.translate(-540, -1000); put(c, s.tx)
        for w, h, a in ((40, '#0c0403', 1), (22, '#c4702c', .5), (9, '#ffd48a', 1)): [line(c, *p, *q, w, h, a) for p, q in s.E[:n]]
        c.restore(); blur(c, 540, 740, 430, 190, '#120605', .85, 60); counter(c, t, 0, 100, 540, 800, 300, '#fff4d6', suf='+', d=d * .6); text(c, 'MILES OF TUNNELS', 540, 890, 88, '#ffcf5a', track=4)
SHOTS = [(1, '', Trees), (1, 'The enemy was', Under), (2, '', MapCu), (2, 'Eight', A1), (3, '', A2), (3, 'But when', A3), (4, '', B3), (4, 'It leads', E3), (5, '', C1), (5, 'There are kitchens', D1), (5, 'There is a', D2), (5, 'There are workshops', D3), (5, 'And there', D4), (6, '', Miles), (6, 'All of', C3),
    (7, '', Dog), (7, 'Then gas', Gas), (7, 'Then water', Flood), (7, 'Then bombs', F2), (7, 'But people', Still), (8, '', F3), (8, 'He gets', G2), (8, 'They call', G1), (9, '', G3), (9, 'There are snakes', E2), (9, 'There are traps', H1), (9, 'And sometimes', Dark), (9, 'an enemy', Enemy), (10, '', D5), (10, 'And now', I2)]
CUTS = {}; CUES = {}
