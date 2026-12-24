"""Shared pieces for the six-part Hitler series (story8 to story13). Plain red banners only; no party symbols are drawn anywhere."""
from scenes7 import *
from scenes7 import _poly
import json
BRICK = ('#9a6450', '#6a3c36')
def wall(c, a, b, seed=0, y0=380, y1=1500, tones=None):  # a wall lit from above; tones = bricks
    gshape(c, [(-90, -90), (1170, -90), (1170, 2010), (-90, 2010)], a, b)
    if tones: [rect(c, -90 + (j % 2) * 60 + i * 130, y0 + j * 64, 30 + (j % 2) * 60 + i * 130, y0 + 56 + j * 64, mix(*tones, ((i * 7 + j * 5 + seed) % 10) / 10)) for j in range(int((y1 - y0) / 64)) for i in range(10)]
def window(c, x, y, w, h, light, frame='#4a3a30', cross=1): rect(c, x - 16, y - 16, x + w + 16, y + h + 16, frame); rect(c, x, y, x + w, y + h, light); cross and (rect(c, x + w / 2 - 6, y, x + w / 2 + 6, y + h, frame), rect(c, x, y + h * .42 - 6, x + w, y + h * .42 + 6, frame))
def table(c, x0, x1, y, h, a='#7a4c2c', legs=230): rect(c, x0, y, x1, y + h, a); rect(c, x0, y, x1, y + 8, lt(a, .25)); [rect(c, x, y + h, x + 26, y + h + legs, dk(a, .3)) for x in (x0 + 26, x1 - 52)]
def sheet(c, x, y, w, h, ang=0, col_='#f2e8d0', lines=0, head=None, hc='#2a2024'):  # one piece of paper
    c.save(); c.translate(x, y); c.rotate(ang); rect(c, -w / 2 + 8, -h / 2 + 12, w / 2 + 8, h / 2 + 12, '#000000', .25); rect(c, -w / 2, -h / 2, w / 2, h / 2, col_); [rect(c, -w * .38, -h * .1 + i * h * .11, w * (.38 - .1 * (i % 3 == 2)), -h * .1 + i * h * .11 + max(3, h * .022), dk(col_, .3)) for i in range(lines)]
    if head: [text(c, q, 0, -h * .5 + h * .17 * (i + 1) + h * .03, h * .15, hc, maxw=w * .84) for i, q in enumerate(head)]
    c.restore()
def book(c, x, y, s, h, d): c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-90, -60), (70, -70), (90, 50), (-70, 62)], h); shape(c, [(-70, 62), (90, 50), (90, 66), (-70, 78)], '#ece2c8'); shape(c, [(-90, -60), (-74, -61), (-54, 61), (-70, 62)], d); c.restore()
def cross(c, x, y, s, h='#4a3a34'): rect(c, x - 9 * s, y - 170 * s, x + 9 * s, y, h); rect(c, x - 56 * s, y - 128 * s, x + 56 * s, y - 110 * s, h)
def train(c, x, y, s, A='#2a2c34', R='#8a2f2c'):  # steam engine, nose right, rails at y
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -420, -330, -200, -70, A); rect(c, -440, -350, -180, -326, dk(A, .3)); rect(c, -390, -290, -240, -190, '#ffd890'); rect(c, -200, -260, 220, -90, A); oval(c, 220, -175, 34, 85, dk(A, .3)); rect(c, -200, -250, 220, -226, lt(A, .2)); [rect(c, q, -260, q + 12, -90, dk(A, .35)) for q in (-120, 0, 120)]; shape(c, [(130, -260), (120, -350), (108, -372), (196, -372), (184, -350), (174, -260)], A); rect(c, -430, -90, 260, -58, R); shape(c, [(250, -90), (330, -8), (250, -8)], R)
    [(c.drawCircle(q, -48, r_, fill('#14151a')), c.drawCircle(q, -48, r_ - 10, fill(R)), c.drawCircle(q, -48, 10, fill('#d8c8a0'))) for q, r_ in ((-370, 48), (-250, 48), (-90, 62), (50, 62), (180, 40))]; c.drawCircle(240, -210, 20, fill('#fff4c8')); c.restore()
def wagon(c, x, y, s, A='#5a6a5a', win='#ffe0a0'): c.save(); c.translate(x, y); c.scale(s, s); rect(c, -330, -300, 330, -70, A); rect(c, -346, -322, 346, -298, dk(A, .35)); [rect(c, q, -260, q + 78, -160, win) for q in range(-300, 280, 100)]; rect(c, -330, -140, 330, -126, lt(A, .2)); [(c.drawCircle(q, -44, 44, fill('#14151a')), c.drawCircle(q, -44, 16, fill('#8a8a88'))) for q in (-240, -130, 130, 240)]; c.restore()
def staff(c, x, y, s, sk='#dcb090', sl='#3a3a44', ang=0, pen='#2a2024'):  # a hand that writes; the tip of the pen is at x, y
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); limb(c, [(260, 210), (560, 470)], 120, 170, sl); limb(c, [(230, 186), (290, 236)], 92, 110, '#ece6d6'); line(c, 0, 0, 120, 60, 15, pen); shape(c, [(0, 0), (22, 4), (12, 18)], '#c8a050'); shape(c, [(70, 6), (130, -8), (230, 90), (270, 190), (190, 230), (96, 130)], sk); [shape(c, [(52 + i * 12, 34 + i * 26), (76 + i * 12, 18 + i * 26), (150 + i * 12, 70 + i * 22), (136 + i * 12, 94 + i * 22)], mix(sk, '#a8705a', .12 + i * .14)) for i in range(4)]; c.restore()
def crowd(seed, rows, arm='down', back=1, tint=None, rim=(0, 6, '#ffb870'), frames=2, **k): return [lines_(seed + j * 23, n, -40, 1120, y, q, arm, back, tint=tint, rim=rim, frames=frames, **k) for j, (n, y, q) in enumerate(rows)]
def show(c, R, t, v=3, sway=5): [put(c, r[int(t * v + j) % len(r)], 0, sway * math.sin(t * 7 + j)) for j, r in enumerate(R)]
def walker(K, stride=100, lift=46, lean=20, rim=(5, 5, '#fff0cc'), tint=('#fff8e8', '#a8908a'), mid=None, n=8): return cast(lambda c, i: (lambda J: person(c, {**J, **({'mid': mid(J)} if mid else {})}, K))(walk(i / n, stride, lift, lean)), n, 700, 860, 330, 800, tint=tint, rim=rim)
def dust(c, t, n=26, h='#fff0c8', a=.5, seed=8): g = rng(seed); [c.drawCircle((x + 24 * math.sin(t + p)) % 1080, (y - t * v) % 1500, r_, fill(h, a * (.5 + .5 * math.sin(t * 2 + p)))) for x, y, v, r_, p in zip(g.uniform(0, 1080, n), g.uniform(400, 1500, n), g.uniform(8, 30, n), g.uniform(2, 5, n), g.uniform(0, 6, n))]
def ghost(h): return dict(skin=h, top=h, pants=h, hair=h, browc=h, boots=h, belt=h)
def bang(c, t, at_, s, x, y, ang=0, **k):  # a word card stamped on at second at_
    q = snap(t, at_, .13)
    if q: c.save(); c.translate(x + shake(t, [at_], 10, .2), y); c.rotate(ang); c.scale(1.8 - .8 * q, 1.8 - .8 * q); card(c, s, **k); c.restore()
def card(c, s, size=130, a='#c4282a', b='#f4ecd8', ink='#c4282a', w=None): w = w or min(440, 34 * len(s) * size / 130 + 60); h = size * .62; rect(c, -w, -h, w, h, a); rect(c, -w + 14, -h + 14, w - 14, h - 14, b); text(c, s, 0, size * .43, size, ink, maxw=2 * w - 60, track=3)
class Head(Pic):  # a held close-up in front of a painted place
    K = AH; coat = ('#5a4632', '#3e3024', '#7a6248'); det = ('btn',); pos = (540, 1010); z = 1.45; li = (-330, 330, '#ffe0b0', '#120810', .45, .6); tint = ('#fff0e0', '#8a6a64'); rim = (-8, 6, '#ffd8a0'); br = .3; tie = 1; hat = None; seq = ((0, (0, 0), 0),); bl = (.8,); talk = None; dz = .1
    def __init__(s): s.b = L(s.back); s.F = Face(s.K, s.coat, s.det, s.hat, s.pos, s.z, s.li, s.tint, s.rim, brow=s.br, post=tiecoat(*s.coat[:2]) if s.tie else None); s.more()
    def back(s, c): wall(c, '#5a4a44', '#1c1418')
    def more(s): pass
    def draw(s, c, t, d): z = s.z0 + s.dz * t / d; cam(c, s.b, .4, 0, 0, z); c.save(); s.mid_(c, t, d); c.restore(); cam(c, s.F.play(t, s.seq, s.bl, s.talk and (s.talk[0], min(s.talk[1], d - .1))), 1, 0, 3 * math.sin(t * 2), z); s.over(c, t, d)
    def mid_(s, c, t, d): pass
