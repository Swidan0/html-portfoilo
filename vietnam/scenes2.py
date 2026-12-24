from kit import *
from kit import _poly
GR = ('#7f929c', '#566874', '#27343f', '#c4d2d0'); SUB_ = '#8a3a34'
def ship_im(rim, P=GR, tint=None, no='731', elev=(6, 6), lamp='#ffe09a'): return drawn(lambda c: destroyer(c, *P, no=no, elev=elev, lamp=lamp), 1140, 600, 60, 200, tint=tint, rim=rim)
class A1:  # alone in the gulf
    def __init__(s):
        s.sky = sky([(0, '#1f6f80'), (560, '#8cc9b8'), (980, '#ffe2ad'), (1130, '#ffd39a')], glow=(800, 980, 420, '#fff6da', .95), streak=.45, streakcol='#e8f4dc'); s.k0 = karst([(90, 760, 120), (270, 850, 90), (930, 800, 130), (1080, 720, 110)], 1150, '#b9d3b4', '#7fb0a6', 3, '#ffdcaa'); s.k1 = karst([(-20, 560, 150), (170, 720, 110), (330, 900, 80), (1090, 640, 150)], 1175, '#8fb79a', '#3f8380', 5, '#f0d3a2', '#4a8f7c')
        s.sea = Sea([('#6fb5a8', '#2f7f86', '#fff0cc'), ('#3f9390', '#1c5c6c', '#cfe8d0'), ('#1f6474', '#0c3646', '#8fc8bc')], 1330, 130, 24); s.flat = drawn(lambda c: gshape(c, [(-90, 1140), (1170, 1140), (1170, 2010), (-90, 2010)], '#ffd9a2', '#4a9c98', 1140, 1400)); s.sh = ship_im((-4, 5, '#fff0c8'), tint=('#fff4e4', '#a8bcc0')); s.ray = rays(800, 960, 3.4, 6.0, 13, 5, '#fff0c4')
        s.fg = soft(lambda c: [leaf(c, 1190, -40 + i * 90, math.pi - .1 - i * .22, 560, '#0f3640', '#0a2830', .3, .13) for i in range(5)] + [blade(c, -60, 40 + i * 50, .1 + i * .2, 420, 26, '#0f3640', .4) for i in range(4)], 8)
    def draw(s, c, t, d):
        k = ease(t, -.4, d + .3); z = 1.02 + .1 * k; cam(c, s.sky, .3, 0, 0, z); cam(c, s.k0, .5, 30 - 40 * k, 0, z); putm(c, s.ray, 0, 0, 1, .3); cam(c, s.k1, .8, 60 - 90 * k, 0, z); cam(c, s.flat, 1, 0, 0, z); glitter(c, t, 800, 1160, 1330, 14, 30, 210, '#fffbe6'); s.sea.draw(c, t, 0, z)
        x, y = 40 + 60 * k, 1075 + 5 * math.sin(t * 1.5); at(c, s.sh, x, y, .86, 60, 200, .5 * math.sin(t * 1.3)); [oval(c, x + 790 - i * 100, y + 304 + 4 * math.sin(t * 5 + i), 90 - i * 6, 9, '#fffaf0', .7 - i * .08) for i in range(9)]; spray(c, x + 830, y + 300, .4, t, '#fffaf0', 9, 2)
        s.sea.draw(c, t, 1, z); s.sea.draw(c, t, 2, z); birds(c, t, 420, 640, 7, '#fffaf0', 1.1); cam(c, s.fg, 1.4, 40 * k, -30 * k, z); embers(c, t, 18, 4, '#fff6dc', up=16, size=3)
class A2:  # the captain's glasses
    def __init__(s):
        s.sky = sky([(0, '#3f8f98'), (900, '#ffe2ad'), (1500, '#7fc0b0')], glow=(180, 820, 460, '#fff6da', .9)); s.k = soft(lambda c: [shape(c, [(x - w, 1300), (x - w * .7, y + 90), (x - w * .3, y, x + w * .2, y + 20), (x + w * .8, y + 160), (x + w, 1300)], h) for x, y, w, h in ((120, 860, 170, '#9cc7ae'), (420, 940, 120, '#b4d2b0'), (960, 800, 190, '#86b8a6'))], 9)
        s.win = drawn(lambda c: ([rect(c, x, -90, x + 44, 2010, '#33454f') for x in (-70, 505, 1060)], [rect(c, x + 34, -90, x + 44, 2010, '#1f2d36') for x in (-70, 505, 1060)], rect(c, -90, -90, 1170, 420, '#2a3a44'), rect(c, -90, 396, 1170, 420, '#4f646e'), [oval(c, x, 340, 9, 9, '#6a7f88') for x in range(-60, 1170, 90)], text(c, 'BRIDGE', 880, 300, 60, '#5a6e78')))
        def glasses_(c):
            [(fist(c, q * 104, 26, 2.3, -90 + q * 12, '#d0a07c'), shape(c, [(q * 92, 70), (q * 150, 60), (q * 330, 560), (q * 200, 640)], '#b9b48f' if q < 0 else '#97926f')) for q in (-1, 1)]
            for q in (-1, 1): shape(c, [(q * 14, -86), (q * 92, -92), (q * 100, 20), (q * 14, 26)], '#20262a'); c.drawCircle(q * 56, -26, 64, fill('#171b1f')); c.drawCircle(q * 56, -26, 50, fill('#2f6a74')); shape(c, [(q * 56 - 44, -18), (q * 56 - 20, -34), (q * 56, -20), (q * 56 + 24, -40), (q * 56 + 44, -16), (q * 56 + 34, 8), (q * 56, 20), (q * 56 - 34, 8)], '#ffe2ad'); shape(c, [(q * 56 - 40, -52), (q * 56 - 12, -72), (q * 56 - 30, -20)], '#e4f8f0', .8)
            rect(c, -20, -60, 20, -20, '#171b1f')
        K = dict(skin='#d0a07c', hair='#5a4a3c', browc='#4a3a2c', chin=170, face=[stubble('#8a6a52', 14)]); s.F = Face(K, ('#c9c4a0', '#97926f', '#dcd8bc'), ('btn', 'pock', 'ep'), cap_navy, (560, 1010), 1.6, (-330, 330, '#fff0c8', '#17383c', .4, .5), ('#fff8ea', '#8fa8a8'), (8, 6, '#fff0c8'), post=glasses_)
    def draw(s, c, t, d):
        z = 1.02 + .08 * t / d; cam(c, s.sky, .2, 0, 0, z); cam(c, s.k, .5, 60 - 70 * t, 0, z); glitter(c, t, 260, 1300, 1500, 8, 80, 200, '#fffbe6'); cam(c, s.win, .8, 10 * math.sin(t * .9), 6 * math.sin(t * 1.2), z); cam(c, s.F.im((0, 0), 0, .0, (-.25, .25)[t > d * .5]), 1, (-20, 24)[t > d * .5], 6 * math.sin(t * 1.2), z)
class A3:  # how close is close
    def __init__(s):
        G = json_sea(); k = 215; f = lambda p: (560 + (p[0] - 107.0) * k * .94, 1010 - (p[1] - 19.4) * k); s.f = f; s.sea = sky([(0, '#123a46'), (1000, '#2a6a70'), (1920, '#0f2e3a')], glow=(760, 900, 520, '#4f9c92', .6)); s.wv = drawn(lambda c: [shape(c, [(x, y), (x + 24, y - 12, x + 48, y), (x + 24, y - 5, x, y)], '#6fb0a4', .4) for i in range(9) for j in range(17) for x, y in [(-60 + i * 150 + (j % 2) * 70, 60 + j * 118)]])
        def land(c):
            Q = [(n, [f(p) for p in q]) for n in G for q in G[n]]; [shape(c, [(x + 14, y + 20) for x, y in q], '#08222a', .7) for _, q in Q]; [shape(c, q, '#e2cf9c' if n == 'Vietnam' else '#8fa184') for n, q in Q]; c.save(); p = skia.Path(); [p.addPath(_poly(q)) for n, q in Q if n == 'Vietnam']; c.clipPath(p, True); r = rng(3); [shape(c, [(x, y - w), (x + w * .8, y + w * .2), (x - w * .8, y + w * .2)], '#a88f62') or shape(c, [(x, y - w), (x + w * .1, y + w * .2), (x - w * .8, y + w * .2)], '#f4e6ba') for x, y, w in sorted([(*f((r.uniform(103, 106.4), r.uniform(18, 23))), r.uniform(26, 50)) for _ in range(46)], key=lambda q: q[1])]; c.restore()
        s.land = drawn(land, rim=(-3, 4, '#fff6d8')); s.path = [(107.5, 17.4), (107.0, 18.2), (106.6, 18.9), (106.75, 19.5), (107.2, 20.0), (107.6, 20.35)]; s.top = drawn(lambda c: topship(c, *GR), 420, 160, 210, 80, rim=(-3, 3, '#ffffff'))
    def draw(s, c, t, d):
        z = 1.05 + .3 * ease(t, 0, d); c.save(); c.translate(600, 960); c.scale(z, z); c.translate(-600, -960); put(c, s.sea); put(c, s.wv, 14 * math.sin(t), 5 * math.cos(t * 1.4)); put(c, s.land); P_ = [s.f(p) for p in s.path]; u = ease(t, -.3, d + .4) * (len(P_) - 1); i = min(len(P_) - 2, int(u)); x, y = lerp(P_[i][0], P_[i + 1][0], u - i), lerp(P_[i][1], P_[i + 1][1], u - i)
        for a in np.arange(0, u, .11): j = int(a); oval(c, lerp(P_[j][0], P_[min(j + 1, len(P_) - 1)][0], a - j), lerp(P_[j][1], P_[min(j + 1, len(P_) - 1)][1], a - j), 6, 6, '#fff6d8')
        for r_ in (0, .5): w = (t * .8 + r_) % 1; c.drawPath(ringc(x, y, 40 + 150 * w), skia.Paint(AntiAlias=True, Color=col('#ffcf5a', 1 - w), Style=skia.Paint.kStroke_Style, StrokeWidth=6))
        at(c, s.top, x, y, .42, 210, 80, math.degrees(math.atan2(P_[i + 1][1] - P_[i][1], P_[i + 1][0] - P_[i][0]))); q = s.f((105.85, 21.03)); c.drawCircle(*q, 15, fill('#2a1410')); c.drawCircle(*q, 9, fill('#ffcf5a')); text(c, 'HANOI', q[0], q[1] - 28, 52, '#2a1410'); text(c, 'NORTH', 262, 850, 44, '#7a4a2c'); text(c, 'VIETNAM', 262, 896, 44, '#7a4a2c'); text(c, 'GULF OF', 800, 1060, 50, '#cfe8dc', track=4); text(c, 'TONKIN', 800, 1112, 50, '#cfe8dc', track=4); c.restore()
def json_sea(): import json; return json.load(open('data/sea.json'))
def topship(c, A, B, D, L, fl=0):  # destroyer from straight above, bow to the right, 400 long
    shape(c, [(-190, -22), (60, -30), (150, -20, 200, 0), (150, 20, 60, 30), (-190, 22), (-200, 0)], A); shape(c, [(-190, 4), (196, 2), (150, 20, 60, 30), (-190, 22)], B); shape(c, [(-90, -18), (70, -20), (84, 0), (70, 20), (-90, 18)], L); shape(c, [(-90, 2), (84, 2), (70, 20), (-90, 18)], A); [(oval(c, x, 0, 13, 13, D), rect(c, x + 6 * q, -6, x + 40 * q, -2, D), rect(c, x + 6 * q, 2, x + 40 * q, 6, D)) for x, q in ((120, 1), (96, 1), (-140, -1))]; [oval(c, x, 0, 15, 10, D) for x in (-50, -8)]; shape(c, [(24, -14), (58, -12), (58, 12), (24, 14)], WH, .5)
class B1:  # three boats at full speed
    def __init__(s):
        s.sky = sky([(0, '#c4552c'), (620, '#f2a24a'), (1010, '#ffe9b4')], glow=(300, 940, 400, '#fffbe6', 1), streak=.6, streakcol='#ffd998'); s.k = karst([(120, 800, 110), (300, 900, 80), (760, 860, 100), (930, 760, 120)], 1080, '#e9a866', '#c4763f', 13, '#ffe0a4'); s.sea = Sea([('#e9a45c', '#a8543a', '#fff4d0'), ('#b4603c', '#5a2430', '#ffdca0'), ('#6a2a32', '#260e1a', '#f0a870')], 1170, 150, 34); s.fl = drawn(lambda c: gshape(c, [(-90, 1070), (1170, 1070), (1170, 2010), (-90, 2010)], '#ffe0a4', '#d88a4c', 1070, 1400)); s.ray = rays(300, 940, -.9, 1.2, 12, 4, '#fff0c0')
        P = ('#5c4a3c', '#3a2a2a', '#1a1014', '#c98a5a'); s.b = [drawn(lambda c, n=n: ptboat(c, *P, n=n), 700, 340, 320, 240, rim=(4, 5, '#ffe2a0')) for n in ('333', '336', '339')]
    def draw(s, c, t, d):
        z = 1.04; cam(c, s.sky, .2, 0, 0, z); cam(c, s.k, .4, 40 - 26 * t, 0, z); cam(c, s.fl, .8, 0, 0, z); putm(c, s.ray, 0, 0, 1, .3); glitter(c, t, 300, 1090, 1260, 12, 40, 240, '#fffbe6')
        for i, (x0, v, y, q) in enumerate(((560, 60, 1130, .5), (150, 130, 1240, .86), (-420, 300, 1420, 1.3))):
            if i: s.sea.draw(c, t * 2, i - 1, z, a=40)
            b = math.sin(t * 7 + i * 2); x = x0 + v * t; yy_ = y + 16 * q * b; [shape(c, [(x - 200 * q - k * 90 * q, yy_ + 16 * q), (x - 250 * q - k * 90 * q, yy_ - (60 - 12 * k) * q - 20 * q * abs(math.sin(t * 13 + k)), x - 320 * q - k * 90 * q, yy_ + 18 * q)], '#fff6e0', .9 - .16 * k) for k in range(5)]
            at(c, s.b[i], x, yy_, q, 320, 240, -5 - 4 * b); [shape(c, [(x + (150 + 50 * k) * q, yy_ + 18 * q), (x + (90 - 90 * k) * q, yy_ - (110 + 40 * k * abs(math.sin(t * 9))) * q, x + (-60 - 150 * k) * q, yy_ - (20 + 30 * k) * q), (x + (0 - 60 * k) * q, yy_ + 6 * q, x - 60 * q, yy_ + 26 * q)], h, .95) for k, h in ((1, '#f6d9b0'), (.5, '#fffdf4'))]; spray(c, x + 60 * q, yy_, q * 1.1, t + i, '#fffdf4', 16, i)
        s.sea.draw(c, t * 2, 2, z, y=60, a=50); embers(c, t, 30, 3, '#fff6dc', up=60, size=4)
class B2:  # the five-inch guns
    def __init__(s):
        s.sky = sky([(0, '#a83f28'), (700, '#ee9a48'), (1200, '#ffe7b0')], glow=(860, 900, 440, '#fffbe6', .9), streak=.5, streakcol='#ffd998'); s.sea = Sea([('#d99252', '#7a3a34', '#fff0c4')], 1230, 100, 20); s.sh = [2.6, .45, 1.35]; s.shots = [.3, 1.05, 1.8, 2.55, 3.3]
        A, B, D, L = '#8a8f90', '#5a6068', '#24282f', '#e4dcc4'
        def tur(c, rc):
            shape(c, [(1160, 1441), (1470, 1411), (1470, 2010), (1160, 2010)], '#6a6c6e')
            shape(c, [(-90, 1560), (1460, 1412), (1460, 2010), (-90, 2010)], '#6a6c6e'); [line(c, -90, 1600 + i * 60, 1460, 1452 + i * 67, 3, '#4c4e54') for i in range(7)]; shape(c, [(-90, 1560), (1170, 1440), (1170, 1462), (-90, 1584)], L)
            for q, y in ((0, 0), (1, 86)): c.save(); c.translate(520, 1130 + y); c.rotate(-17); gshape(c, [(-rc, -34), (520 - rc, -26), (520 - rc, 26), (-rc, 34)], L if not q else A, D, -34, 34); shape(c, [(500 - rc, -36), (560 - rc, -36), (560 - rc, 36), (500 - rc, 36)], D); shape(c, [(500 - rc, -36), (560 - rc, -36), (560 - rc, -20), (500 - rc, -20)], A); shape(c, [(0, -60), (90, -50), (90, 50), (0, 60)], B); c.restore()
            shape(c, [(-40, 1580), (-20, 960), (90, 880), (440, 900), (600, 1040), (620, 1500)], A); shape(c, [(440, 900), (600, 1040), (620, 1500), (500, 1512)], B); shape(c, [(-20, 960), (90, 880), (440, 900), (500, 950), (60, 940)], L); [line(c, *a, *b, 4, B) for a, b in (((60, 940), (50, 1570)), ((60, 1240), (500, 1230)), ((280, 945), (280, 1550)))]; [oval(c, x, y, 8, 8, D) for x in (90, 250, 310, 470) for y in (980, 1200, 1270, 1500)]; shape(c, [(110, 1010), (230, 1006), (230, 1120), (110, 1124)], D); text(c, '51', 385, 1180, 150, D); shape(c, [(-70, 1580), (660, 1500), (680, 1570), (-70, 1660)], D)
        s.t = {r: drawn(lambda c, r=r: tur(c, r), 1560, LH, tint=('#fff2de', '#a08c8c'), rim=(-7, 6, '#ffe6b0')) for r in (0, 40, 80)}
    def draw(s, c, t, d):
        qs = [t - x for x in s.shots if t >= x]; q = min(qs or [9]); h = shake(t, s.shots, 22); c.save(); c.translate(h, h * .6); z = 1.03; cam(c, s.sky, .2, 0, 0, z); s.sea.draw(c, t, 0, z)
        for i, x in enumerate(s.shots): plume(c, 760 + (i * 151) % 300, 1250 + (i * 37) % 50, .5, t - x - .5, '#fffbea', '#f0c890', i)
        at(c, s.b, 0, 0) if 0 else None; bx = 900 - 90 * t; c.save(); c.translate(bx, 1255); c.scale(-.26, .26); ptboat(c, '#5c4a3c', '#3a2a2a', '#1a1014', '#c98a5a'); c.restore()
        r = 80 if q < .08 else 40 if q < .22 else 0; c.translate(-190, 20); cam(c, s.t[r], 1, 0, 0, z)
        for j in (0, 1):
            mx, my = 1066 + 20 * j, 960 + 84 * j
            if q < .14: burst(c, mx + 10, my, 260 - 900 * q, int(q * 24) + j, ['#f0641e', '#ffb02e', '#fffbe0']); shape(c, [(mx - 30, my - 20), (mx + 330, my - 190), (mx + 240, my - 40), (mx + 330, my + 50), (mx - 30, my + 26)], '#ffe08a')
        if q < .8: glow(c, 1060, 980, 1300, '#ffa040', .6 * (1 - q / .8), skia.BlendMode.kPlus); e = 1 - (1 - q / .8) ** 2; q > .08 and toon(c, 1040 - 70 * e, 930 - 170 * e, 90 + 150 * e, 5, ('#8a5a4a', '#c08a68', '#f0c898'), 9)
        for i, x in enumerate(s.shots):
            u = t - x
            if 0 < u < 1.4: X, Y = 210 - 190 * u, 1240 - 520 * u + 900 * u * u; c.save(); c.translate(X, Y); c.rotate(u * 500); rect(c, -44, -14, 44, 14, '#d9a640'); rect(c, -44, -14, 44, -6, '#fff0b0'); rect(c, 34, -16, 46, 16, '#8a6420'); c.restore()
        c.restore(); embers(c, t, 40, 4, '#ffd890', up=130)
class B3:  # one bullet
    def __init__(s):
        def pl(c):
            gshape(c, [(-90, -90), (1170, -90), (1170, 2010), (-90, 2010)], '#9aa4a4', '#4c5a62'); [(line(c, -90, y, 1170, y, 6, '#55636a'), line(c, -90, y + 6, 1170, y + 6, 3, '#c4cac4', .6), [(oval(c, x, y - 34, 11, 11, '#5a686e'), oval(c, x - 3, y - 37, 7, 7, '#c9cfc8')) for x in range(-40, 1170, 96)]) for y in (330, 1510)]; [shape(c, [(x, y), (x + 8, y), (x + 14, y + h), (x + 3, y + h * .8)], '#8a5a44', .5) for x, y, h in ((190, 336, 120), (760, 336, 200), (930, 1516, 160), (420, 1516, 90))]
            c.drawPath(_poly([(560 + math.cos(a) * r, 860 + math.sin(a) * r) for a, r in zip(np.linspace(0, 6.28, 19)[:-1], [150, 96, 134, 100, 160, 104, 128, 92, 150, 98, 140, 104, 156, 92, 130, 100, 146, 96])]), fill('#d8dcd2')); oval(c, 560, 860, 92, 92, '#6c7a80'); [shape(c, [(560 + math.cos(a) * 60, 860 + math.sin(a) * 60), (560 + math.cos(a + .16) * 118, 860 + math.sin(a + .16) * 118), (560 + math.cos(a + .3) * 60, 860 + math.sin(a + .3) * 60)], '#eef0e4' if i % 2 else '#8a969a') for i, a in enumerate(np.linspace(0, 6.28, 12)[:-1])]; oval(c, 560, 860, 62, 62, '#0c1014'); shape(c, [(520, 820), (560, 796, 606, 820), (560, 812, 520, 820)], '#ffcf8a')
        s.p = drawn(pl); s.beam = soft(lambda c: shape(c, [(530, 830), (590, 830), (1240, 1560), (900, 1980)], '#fff0c4', .55), 22)
        def hand(c, k): sk = '#d0a07c'; d_ = dk(sk, .25); limb(c, [(0, 40), (330, 460), (420, 900)], 150, 210, '#33507a'); shape(c, [(-70, -20), (80, -60), (170, 90), (60, 190), (-60, 120)], sk); shape(c, [(-60, 0), (-84, -30), (-190 - k, -150), (-160 - k, -180), (-20, -60)], sk); shape(c, [(-190 - k, -150), (-160 - k, -180), (-166 - k, -166), (-182 - k, -152)], lt(sk, .3)); [shape(c, [(-20 + i * 34, -50 + i * 8), (20 + i * 34, -60 + i * 10), (30 + i * 30, 30 + i * 12), (-6 + i * 30, 40 + i * 10)], mix(sk, d_, .25 * i)) for i in range(3)]; [line(c, 14 + i * 34, -50 + i * 8, 20 + i * 32, 30 + i * 12, 3, d_) for i in range(3)]; shape(c, [(40, 150), (150, 60), (220, 160), (110, 240)], '#e9e4d4')
        s.h = [drawn(lambda c, k=k: hand(c, k), 900, 1200, 300, 240, tint=('#fff6e6', '#8f98a4'), rim=(5, 5, '#fff4d4')) for k in (0, 26)]
    def draw(s, c, t, d):
        z = 1.0 + .22 * ease(t, 0, d); c.save(); c.translate(560, 860); c.scale(z, z); c.translate(-560, -860); put(c, s.p); k = snap(t, .45, .22); putm(c, s.beam, 0, 0, 1, .5 + .06 * math.sin(t * 9)); at(c, s.h[int(1.2 < t < 1.36 or 1.55 < t < 1.7)], 850 + 560 * (1 - k), 1050 + 480 * (1 - k), 1, 300, 240); c.restore(); k > .9 and (text(c, '1', 215, 1240, 330, '#0d0b14', a=.4), text(c, '1', 208, 1232, 330, '#fff4d6'), text(c, 'BULLET', 208, 1345, 92, '#cf2a28')); embers(c, t, 24, 5, '#fff6dc', up=14, size=3)
class C1:  # two ships, black storm
    def __init__(s):
        s.sky = sky([(0, '#05060f'), (700, '#141632'), (1150, '#2f2c56')], glow=(560, 1080, 520, '#4a4680', .6), streak=.5, streakcol='#3a3a6a'); s.cl = [drawn(lambda c, q=q: [toon(c, x, y, r, i + 9, q, 11, .34) for i, (x, y, r) in enumerate(((60, 330, 260), (420, 220, 230), (800, 350, 280), (1090, 220, 240), (260, 640, 170), (930, 690, 190)))]) for q in (('#0a0b1c', '#15173a', '#22244e'), ('#1c1e48', '#4a4a94', '#a4a2e4'))]
        s.sea = Sea([('#2a2a58', '#0d0f28', '#8a86c8'), ('#181a3e', '#070818', '#5a588e'), ('#0c0d24', '#020309', '#34345e')], 1260, 180, 60, w=210); P = ('#2a2f4e', '#181b34', '#0a0b18', '#5a5c8c'); s.a = ship_im((4, 5, '#b4b0ee'), P, no='731'); s.b = ship_im((4, 5, '#b4b0ee'), P, no='951')
    def draw(s, c, t, d):
        fl = [(.35, .5), (.58, .66), (2.05, 2.25)]; on = any(a < t < b for a, b in fl); cam(c, s.sky, .2); cam(c, s.cl[on], .4, -20 * t); on and (bolt(c, 760 if t < 1 else 300, 420, 1180, 5 if t < 1 else 8), glow(c, 760 if t < 1 else 300, 800, 900, '#8a86ff', .5)); z = 1.04
        for im, x, y, q, ph, k in ((s.b, 520, 1010, .5, 1, 0), (s.a, -10, 1090, .94, 0, 1)):
            b = math.sin(t * 1.5 + ph); s.sea.draw(c, t, 0, z) if k == 0 else None; at(c, im, x + 30 * t, y + 34 * q * b, q, 60, 200, -5.5 * math.cos(t * 1.5 + ph)); 
            if k == 0: s.sea.draw(c, t, 0, z, y=60)
        spray(c, 880 + 30 * t, 1370, 1.3 * abs(math.sin(t * 1.5)) + .2, t, '#c4c2f0', 22, 3, 1.2); s.sea.draw(c, t, 1, z, a=50); s.sea.draw(c, t, 2, z, a=70); rain(c, t, 260, '#b8b8ee', .42, 60)
        on and c.drawColor(col('#d8d6ff', .14))
class C2:  # the lookout sees nothing
    def __init__(s):
        s.sky = sky([(0, '#04050d'), (900, '#10122c'), (1500, '#0a0b1c')], glow=(300, 900, 480, '#2a2c5c', .5)); s.sea = Sea([('#15173a', '#06071a', '#5a588e')], 1240, 100, 60, w=210); K = dict(skin='#c0927a', iris='#5a6a90', face=[sweat('#c8ccff', ((-86, -40), (60, -10), (-40, 80), (92, 40), (-100, 60)))])
        def hood(c): shape(c, [(-150, 60), (-176, -200), (-110, -330, 0, -340), (110, -330, 176, -200), (150, 60), (112, 100), (118, -120), (0, -190, -118, -120), (-112, 100)], '#3a3f6a'); shape(c, [(40, -336), (110, -330, 176, -200), (150, 60), (112, 100), (118, -120), (60, -160)], '#23264a'); [line(c, q * 150, -160, q * 132, 40, 2.4, '#1c1e3c') for q in (-1, 1)]
        s.F = Face(K, ('#363b64', '#20234444'[:7], '#484e80'), (), hood, (520, 1000), 1.6, (-330, 330, '#9a98e8', '#05060f', .34, .66), ('#dcdcff', '#5a5c8c'), (7, 7, '#b8b6f4')); s.rail = soft(lambda c: ([stroke(c, [(-90, y), (1170, y - 40)], 26, '#090a1a') for y in (1560, 1720)], [rect(c, x, 1500, x + 30, 2010, '#0c0d20') for x in (90, 520, 950)]), 3)
    def draw(s, c, t, d):
        a = 4.5 * math.sin(t * 1.5); c.save(); c.translate(540, 960); c.rotate(a); c.scale(1.12, 1.12); c.translate(-540, -960); put(c, s.sky); s.sea.draw(c, t, 0, y=60 * math.sin(t * 1.5)); c.restore(); im = s.F.play(t, [(0, (-.9, 0), -.5), (.75, (.9, -.1), .55)], (.68,)); z = 1.02 + .06 * t / d; cam(c, im, 1, 0, 14 * math.sin(t * 1.5), z); cam(c, s.rail, 1.2, 0, 24 * math.sin(t * 1.5), z); q = (t + .35) % 1.6
        if q < .7: [c.drawCircle(200 + i * 47 % 900, 1600 - 900 * q + 1500 * q * q - (i * 83) % 420, 8 + i % 5 * 7, fill('#c4c4f4', .7)) for i in range(26)]
        rain(c, t, 330, '#c4c6ff', .5, 90)
class C3:  # the sonar man
    def __init__(s):
        s.sky = sky([(0, '#020c0a'), (1920, '#04140f')]); s.bk = soft(lambda c: [(rect(c, x, y, x + 170, y + 230, '#0b2a22'), [oval(c, x + 30 + i * 52, y + 40 + j * 66, 10, 10, ['#3affa0', '#ff5a3a', '#ffcf5a', '#1c5a4c'][(i * 5 + j * 3 + x) % 4]) for i in range(3) for j in range(3)]) for x in (-50, 130, 790, 970) for y in (260, 520, 780, 1040)], 8)
        K = dict(skin='#c99878', iris='#5a9a90', hair='#5a3c26', browc='#3a2618', chin=158, face=[crew('#5a3c26'), sweat('#a8ffd8', ((-88, -70), (92, -20)))]); s.F = Face(K, ('#4a6a86', '#2c445c', '#5f82a0'), ('btn', 'pock'), phones, (540, 860), 1.62, None, ('#8fffd0', '#1c5a48'), (0, -8, '#8affc8'), brow=-.2)
        def pan(c): gshape(c, [(-90, 1400), (1170, 1400), (1170, 2010), (-90, 2010)], '#123a30', '#041410'); rect(c, -90, 1396, 1170, 1410, '#6affb8'); rect(c, 130, 1440, 950, 1900, '#03140f'); [line(c, 130, 1440 + i * 58, 950, 1440 + i * 58, 1.5, '#1c6a4c', .6) for i in range(9)]; [line(c, 130 + i * 82, 1440, 130 + i * 82, 1900, 1.5, '#1c6a4c', .6) for i in range(11)]; [oval(c, x, 1660, 40, 40, '#0c2a22') or line(c, x, 1660, x + 24, 1636, 7, '#6affb8') for x in (30, 1040)]
        s.p = drawn(pan)
    def draw(s, c, t, d):
        z = 1.02 + .12 * ease(t, d * .3, d); hit = s.cut or d * .62; cam(c, s.sky, .1); cam(c, s.bk, .5, 0, 0, z); im = s.F.play(t, [(0, (-.3, .6), -.2, -.1), (hit - .2, (0, .2), 0, -.5)], (.5,)); cam(c, im, 1, 0, 0, z); cam(c, s.p, 1, 0, 0, 1); P_ = []
        for i in range(140): x = 130 + i * 820 / 139; u = i / 139 * 3 + t * 1.6; a = 12 * math.sin(u * 9) + 6 * math.sin(u * 23 + t * 20) + (150 * math.exp(-((x - 700) / 26) ** 2) * math.sin(t * 34 + i) if t > hit else 0) + 60 * math.exp(-(((x - 130 - (t * 700) % 900)) / 18) ** 2); P_.append((x, 1670 - a))
        stroke(c, P_, 12, '#2ee08a', .3); stroke(c, P_, 5, '#b4ffd8'); glow(c, 540, 1560, 1000, '#2ee08a', .2 + (.18 if t > hit else 0) + .03 * math.sin(t * 13))
class C4:  # what he thinks he hears: a torpedo made of echoes
    def __init__(s): s.sky = sky([(0, '#010807'), (900, '#063026'), (1920, '#010605')], glow=(540, 900, 620, '#0f6a50', .6)); s.ray = rays(540, -200, 1.1, 2.05, 12, 3, '#3affa8')
    def draw(s, c, t, d):
        cam(c, s.sky, .1); putm(c, s.ray, 0, 0, 1, .14); k = (t / d) ** 2; z = .16 + 1.5 * k; dis = ease(t, d * .8, d); x, y = 540 + 40 * math.sin(t * 2), 900
        for i in range(7): w = ((t * 1.1 + i / 7) % 1); c.drawPath(ringc(x, y, 60 + 900 * w * w), skia.Paint(AntiAlias=True, Color=col('#5affb4', .45 * (1 - w)), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
        c.save(); c.translate(x, y); c.scale(z, z); r = rng(4); a = 1 - .8 * dis
        for i in range(9): q = 1 - i * .085; o = i * 26; oval(c, o * .5, -o * .32, 250 * q, 250 * q, mix('#0a4a38', '#031a14', i / 9), .55 * a)
        [c.drawPath(ringc(i * 13, -i * 8, 250 - i * 20), skia.Paint(AntiAlias=True, Color=col('#8affcc', (.9 - i * .08) * a), Style=skia.Paint.kStroke_Style, StrokeWidth=5, PathEffect=skia.DashPathEffect.Make([16 + i, 12 + 30 * dis], t * 60))) for i in range(9)]
        oval(c, 0, 0, 200, 200, '#0f6a4e', .7 * a); oval(c, -60, -70, 70, 56, '#b4ffe0', .5 * a); oval(c, 0, 0, 46, 46, '#04201a', a); [shape(c, [(0, 0), (math.cos(b) * 90, math.sin(b) * 90), (math.cos(b + .3) * 90, math.sin(b + .3) * 90)], '#8affcc', .5 * a) for b in np.arange(4) * 1.571 + t * 9]; c.restore()
        [c.drawCircle(x + math.cos(p) * u * z * 330 * (1 + dis), y + math.sin(p) * u * z * 330 * (1 + dis), v * (3 + 5 * dis), fill('#c8ffe6', .8)) for p, u, v in zip(r.uniform(0, 6.28, 90), r.uniform(.3, 1.3, 90), r.uniform(.6, 1.6, 90))]; glow(c, x, y, 700 * z, '#3affa8', .22)
class D1:  # from straight above: firing at nothing
    def __init__(s):
        s.sky = sky([(0, '#04050f'), (1920, '#0b0e26')], glow=(540, 960, 800, '#1c2350', .7)); s.wv = [drawn(lambda c, p=p: [shape(c, [(x, y), (x + 60, y - 26, x + 130, y), (x + 60, y - 12, x, y)], '#2f3a74', .6) for i in range(9) for j in range(22) for x, y in [(-90 + i * 150 + (j * 53 + p * 40) % 150, -40 + j * 92)]]) for p in range(3)]; P = ('#4a5480', '#2c335a', '#12152c', '#8a94c4'); s.a = drawn(lambda c: topship(c, *P), 460, 160, 230, 80, rim=(-3, 3, '#ffd890')); r = rng(8); s.f = [(i * .11, i % 2, r.uniform(0, 6.28), r.uniform(330, 760), r.uniform(.35, .6)) for i in range(60)]
    def draw(s, c, t, d):
        z = .96 + .2 * ease(t, 0, d); c.save(); c.translate(540, 960); c.scale(z, z); c.rotate(-10 + 8 * t / d); c.translate(-540, -960); put(c, s.sky); put(c, s.wv[int(t * 5) % 3], 0, 20 * t)
        S_ = [(330 + 26 * t, 720 - 20 * t, -38, 1.25), (690 + 22 * t, 1240 - 16 * t, -34, 1.25)]
        for x, y, a, q in S_: c.save(); c.translate(x, y); c.rotate(a); [shape(c, [(-190 * q, -8), (-190 * q - 560, -70 - 30 * k), (-190 * q - 520, -40 - 20 * k), (-190 * q, 0)] if k < 2 else [(-190 * q, 8), (-190 * q - 560, 70 + 30 * (k - 2)), (-190 * q - 520, 40 + 20 * (k - 2)), (-190 * q, 0)], '#aab4ec', .28) for k in range(4)]; c.restore()
        for t0, i, a, R, v in s.f:
            u = t - t0; x, y = S_[i][0], S_[i][1]
            if 0 < u < v: k = u / v; [c.drawCircle(x + math.cos(a) * R * (k - j * .03), y + math.sin(a) * R * (k - j * .03), 8 - j, fill('#ffd98a', 1 - j * .16)) for j in range(6) if k > j * .03]
            if v < u < v + .8: k = (u - v) / .8; X, Y = x + math.cos(a) * R, y + math.sin(a) * R; c.drawPath(ringc(X, Y, 20 + 90 * k), skia.Paint(AntiAlias=True, Color=col('#dfe6ff', 1 - k), Style=skia.Paint.kStroke_Style, StrokeWidth=9 * (1 - k) + 1)); oval(c, X, Y, 40 * (1 - k), 40 * (1 - k), '#ffffff', .9)
        for i, (x, y, a, q) in enumerate(S_):
            at(c, s.a, x, y, q, 230, 80, a)
            for t0, j, b, R, v in s.f:
                if j == i and 0 < t - t0 < .1: X, Y = x + math.cos(b) * 90, y + math.sin(b) * 90; burst(c, X, Y, 90, int(t0 * 90), ['#ff7a2a', '#ffcf5a', '#fffbe0']); glow(c, X, Y, 420, '#ff9a40', .7)
        c.restore(); rain(c, t, 120, '#aab4ec', .25, 20)
class D2:  # flares and a jet over an empty sea
    def __init__(s):
        s.sky = sky([(0, '#070818'), (800, '#241c44'), (1200, '#5a3a6a')], glow=(720, 620, 560, '#c87a9a', .5), streak=.4, streakcol='#5a4a84'); s.cl = drawn(lambda c: [toon(c, x, y, r, i, ('#1c1838', '#33285a', '#5c4480'), 11, .3) for i, (x, y, r) in enumerate(((60, 980, 200), (420, 1060, 150), (1000, 960, 230)))]); s.sea = Sea([('#6a4478', '#2a1c46', '#ffb8c4'), ('#33254e', '#0f0a22', '#a4749c'), ('#160f2c', '#05030e', '#5a4070')], 1230, 150, 24); P = ('#6a6488', '#3c3860', '#181430', '#d8c4dc'); s.j = drawn(lambda c: jet(c, *P), 860, 420, 480, 250, rim=(5, -5, '#ffd0c4'))
    def draw(s, c, t, d):
        z = 1.03; cam(c, s.sky, .2, 0, 0, z); cam(c, s.cl, .4, -40 * t, 0, z); [s.sea.draw(c, t, i, z) for i in (0,)]
        for i, (x, y) in enumerate(((720, 520), (330, 380), (980, 300))): Y = y + 46 * t; X = x + 12 * math.sin(t + i); q = (1, .6, .45)[i]; glow(c, X, Y, 700 * q, '#ffb8a0', .6 + .06 * math.sin(t * 20 + i)); c.drawCircle(X, Y, 17 * q, fill('#fffbe8')); chute(c, X, Y - 190 * q, q, t, '#e9c4c4', '#8a5a7a', i); glitter(c, t, X, 1250, 1500, 12, 20, 140 * q, '#ffe0d0', .6 * q)
        s.sea.draw(c, t, 1, z); s.sea.draw(c, t, 2, z); u = t / d; at(c, s.j, -320 + 1500 * u ** 1.15, 1080 - 330 * u, .86 + .3 * u, 480, 250, -14); glow(c, -320 + 1500 * u ** 1.15 - 330, 1080 - 330 * u + 80, 160, '#ff9a5a', .9); embers(c, t, 20, 4, '#ffd8c8', up=-40, size=3)
from scenes1 import chute
class D3:  # the pilot looks down
    def __init__(s):
        s.sky = sky([(0, '#0a0a1e'), (1000, '#33265a'), (1920, '#160f2c')], glow=(840, 500, 520, '#c87a9a', .5)); K = dict(skin='#c99878')
        def vis(c): flight(c, '#e4dcd8', '#9a90a8', '#140f26', '#4a3a7a'); [line(c, -104 + i * 6, -30 + i * 10, 104 - i * 6, -30 + i * 10, 3, '#8a78c4', .55) for i in range(4)]; shape(c, [(-128, -36), (128, -36), (130, -30), (-130, -30)], '#ffc4b8', .8)
        s.F = Face(K, ('#5a6048', '#3a4034', '#727a5c'), ('web',), vis, (540, 1020), 1.5, (330, -330, '#ffc4b4', '#0a0820', .34, .55), ('#ffeef0', '#8078a8'), (-7, 6, '#ffd0c0')); s.can = drawn(lambda c: (stroke(c, [(-60, 2010), (-60, 500, 540, 210), (1140, 500, 1140, 2010)], 46, '#231c3c'), stroke(c, [(-60, 2010), (-60, 500, 540, 210), (1140, 500, 1140, 2010)], 10, '#5a4a84'), rect(c, 520, -90, 560, 230, '#231c3c')))
        s.dash = soft(lambda c: (shape(c, [(-90, 1640), (300, 1560), (780, 1560), (1170, 1640), (1170, 2010), (-90, 2010)], '#0c0818'), [(oval(c, x, 1720, 62, 62, '#1c1630'), oval(c, x, 1720, 50, 50, '#3a8a7a'), line(c, x, 1720, x + 30, 1690, 6, '#e8fff0')) for x in (250, 420, 660, 830)]), 3)
    def draw(s, c, t, d):
        b = 9 * math.sin(t * .9) - 6; c.save(); c.translate(540, 960); c.rotate(b); c.scale(1.2, 1.2); c.translate(-540, -960); put(c, s.sky); rect(c, -200, 1080, 1300, 2300, '#1a1232'); [line(c, -100, 1100 + i * 26, 1200, 1100 + i * 26, 2, '#5a4680', .5) for i in range(16)]; c.restore(); q = [(0, 0, .3), (.55, 0, -.45), (1.4, 0, .45)]; tu = [x[2] for x in q if t >= x[0]][-1]; cam(c, s.F.im((0, 0), 0, 0, tu), 1, tu * 50, 8 * math.sin(t * 9) * .4, 1.03 + .05 * t / d); cam(c, s.can, 1, 0, 0, 1.04); cam(c, s.dash, 1.1, 0, 0, 1.02)
class E1:  # the captain starts to doubt it
    def __init__(s):
        s.sky = sky([(0, '#1a0508'), (1920, '#0a0204')], glow=(560, 500, 760, '#7a1c1c', .7)); s.bk = soft(lambda c: ([rect(c, x, -90, x + 60, 1500, '#2c0a0e') for x in (60, 900)], [rect(c, 180, 300 + i * 190, 860, 320 + i * 190, '#3a0e12') for i in range(4)], [oval(c, 210 + i * 90, 280 + (i % 2) * 190, 24, 24, '#5a1a18') for i in range(8)]), 9)
        K = dict(skin='#d09a78', hair='#6a5a4c', browc='#4a3a2c', iris='#5a5048', chin=172, face=[stubble('#7a4a3a', 18), sweat('#ffd8c8', ((-90, -50), (86, 40), (-70, 70), (96, -30))), lambda c, f: [line(c, f + q * 30, -2, f + q * 70, 8, 3, '#7a4434') for q in (-1, 1)]]); s.F = Face(K, ('#b8a88a', '#7a6a58', '#cfc2a4'), ('btn', 'pock', 'ep'), lambda c: cap_navy(c, '#d8cdb0', '#a4967c'), (540, 930), 1.62, (0, 0, '#ff5a3a', '#0a0204', .1, .6), ('#ffb49a', '#7a2a24'), (-8, -6, '#ff8a5a'), brow=-.35)
        s.tb = drawn(lambda c: (shape(c, [(-90, 1500), (1170, 1440), (1170, 2010), (-90, 2010)], '#8a3a2c'), shape(c, [(40, 1540), (960, 1490), (1040, 1960), (-40, 2000)], '#e0a080'), [line(c, 60 + i * 110, 1540, 0 + i * 126, 1990, 2, '#a85a44') for i in range(9)], [line(c, 20, 1590 + i * 80, 1010, 1550 + i * 82, 2, '#a85a44') for i in range(5)], stroke(c, [(200, 1880), (430, 1720), (560, 1760), (760, 1590)], 7, '#4a0f12'), [stroke(c, [(x - 16, y - 16), (x + 16, y + 16)], 7, '#4a0f12') or stroke(c, [(x - 16, y + 16), (x + 16, y - 16)], 7, '#4a0f12') for x, y in ((560, 1760), (430, 1720))], text(c, '?', 830, 1700, 190, '#4a0f12')), rim=(0, 5, '#ff9a6a'))
    def draw(s, c, t, d):
        z = 1.02 + .1 * t / d; a = 3 * math.sin(t * 1.4); c.save(); c.translate(540, 960); c.rotate(a * .4); c.translate(-540, -960); cam(c, s.sky, .1); cam(c, s.bk, .5, 10 * a, 0, z); im = s.F.play(t, [(0, (-.2, .9), -.15), (1.2, (.6, .7), .3), (2.4, (0, 0), 0)], (1.1, 2.3, 2.75)); cam(c, im, 1, 0, 0, z); cam(c, s.tb, 1.1, 0, 0, z); c.restore(); lx = 540 + 60 * math.sin(t * 1.4); line(c, 540, -40, lx, 170, 6, '#0a0204'); oval(c, lx, 186, 60, 26, '#ff6a4a'); glow(c, lx, 200, 900, '#ff3a24', .42 + .03 * math.sin(t * 17)); [c.drawCircle(430 + i * 60, 1130 + ((t * 700 + i * 190) % 420), 6, fill('#ffd0bc', .8)) for i in range(5)]
class E2:  # his cable comes out of the machine
    L = ['FROM: MADDOX', 'AUG 4, 1964', '', 'FREAK WEATHER EFFECTS', 'OVEREAGER SONARMEN', 'NO ACTUAL VISUAL SIGHTINGS', '', 'SUGGEST COMPLETE EVALUATION', 'BEFORE ANY FURTHER ACTION']
    def __init__(s):
        s.sky = sky([(0, '#23303a'), (1920, '#0f161c')], glow=(420, 500, 760, '#d9b070', .5)); s.bk = soft(lambda c: [(rect(c, x, 200, x + 200, 900, h), [rect(c, x + 20, 230 + i * 90, x + 180, 300 + i * 90, dk(h, .25)) for i in range(7)]) for x, h in ((-60, '#33434e'), (170, '#2c3a44'), (760, '#33434e'), (980, '#2a3740'))], 9)
        def mach(c): shape(c, [(-90, 1300), (60, 1160), (1020, 1160), (1170, 1300), (1170, 2010), (-90, 2010)], '#4a5a52'); shape(c, [(60, 1160), (1020, 1160), (1040, 1210), (40, 1210)], '#8a9a86'); shape(c, [(130, 1190), (950, 1190), (960, 1270), (120, 1270)], '#12181a'); [rect(c, 160 + i * 62, 1400 + j * 76, 206 + i * 62, 1448 + j * 76, '#d8ceb0' if (i + j) % 7 else '#c43a36') for i in range(12) for j in range(3)]; [rect(c, 160 + i * 62, 1440 + j * 76, 206 + i * 62, 1456 + j * 76, '#6a6450') for i in range(12) for j in range(3)]; rect(c, 330, 1640, 780, 1690, '#d8ceb0'); shape(c, [(900, 1190), (1020, 1160), (1170, 1300), (1170, 2010), (1000, 2010)], '#33403c', .7)
        s.m = drawn(mach, rim=(0, 6, '#ffe0a4'))
    def draw(s, c, t, d):
        n = sum(len(x) for x in s.L); k = min(1, t / (d * .86)) * n; cam(c, s.sky, .1); cam(c, s.bk, .4, -8 * t); ln = 0; q = k
        for i, x in enumerate(s.L):
            if q > len(x): q -= len(x); ln = i + 1
            else: ln = i + q / max(1, len(x)); break
        H_ = 120 + ln * 92; y0 = 1220 - H_; wob = 5 * math.sin(t * 9); shape(c, [(170, 1230), (178 + wob, y0), (902 + wob, y0 + 8), (910, 1230)], '#f4ead0'); shape(c, [(840, 1230), (846 + wob, y0 + 7), (902 + wob, y0 + 8), (910, 1230)], '#d8caa8'); rect(c, 190, 1130, 890, 1228, '#b8a888', .35); q = k
        for i, x in enumerate(s.L):
            if q <= 0 and x: break
            sh = x[:int(max(0, q))]; q -= len(x); y = y0 + 96 + i * 92; hot = i in (3, 4, 7, 8); 
            if sh and y < 1200: text(c, sh, 214 + wob * .6, y, 62, '#8a1c1c' if hot else '#2a2622', align='l', maxw=650)
        cam(c, s.m, 1, 0, 3 * (int(t * 22) % 2)); hx = 190 + 700 * ((k * 17) % 24) / 24; rect(c, hx, 1196, hx + 46, 1262, '#c9a24a'); glow(c, 420, 700, 900, '#ffd890', .16)
class F1:  # Washington is already moving
    def __init__(s):
        s.sky = sky([(0, '#0c0a22'), (700, '#3a2458'), (1080, '#b0607a')], glow=(540, 1020, 460, '#f0a07c', .7), streak=.5, streakcol='#6a4a80')
        def wh(c):
            A, B, L, G_ = '#c9b4bc', '#8f7a90', '#f4e4dc', '#ffd27a'; rect(c, 60, 860, 1020, 1180, A); rect(c, 60, 842, 1020, 866, L); shape(c, [(60, 842), (130, 806), (950, 806), (1020, 842)], B); [(rect(c, x, y, x + 46, y + h, G_), rect(c, x, y, x + 46, y + 8, L), line(c, x + 23, y, x + 23, y + h, 4, '#8a5a4a')) for x in (96, 186, 276, 760, 850, 940) for y, h in ((896, 90), (1046, 100))]
            shape(c, [(350, 1180), (350, 860), (730, 860), (730, 1180)], '#e0ccc8'); [(rect(c, x, 866, x + 26, 1160, L), rect(c, x + 17, 866, x + 26, 1160, B)) for x in (362, 440, 518, 596, 674)]; shape(c, [(336, 864), (540, 770), (744, 864)], L); shape(c, [(380, 852), (540, 784), (700, 852)], B); rect(c, 500, 1010, 580, 1160, G_); line(c, 540, 1010, 540, 1160, 5, '#8a5a4a'); [line(c, 330, 1164 + i * 12, 750, 1164 + i * 12, 7, L if i % 2 else B) for i in range(3)]; line(c, 540, 770, 540, 560, 7, B)
        s.w = drawn(wh, rim=(0, 5, '#ffe0c4')); s.g = drawn(lambda c: (gshape(c, [(-90, 1180), (1170, 1180), (1170, 2010), (-90, 2010)], '#3a2850', '#0e0a1e'), shape(c, [(420, 1200), (660, 1200), (1180, 2010), (-100, 2010)], '#5a4468'), [clump(c, x, y, r, int(x) + 40, ('#1a1434', '#2a1f4a', '#3c2c60'), 9) for x, y, r in ((-10, 1130, 150), (150, 1220, 90), (1080, 1120, 160), (930, 1220, 90))]))
        s.fence = drawn(lambda c: ([rect(c, x, 1400, x + 15, 2010, '#0a0818') or shape(c, [(x - 7, 1402), (x + 7, 1350), (x + 22, 1402)], '#0a0818') for x in range(-80, 1170, 66)], [rect(c, -90, y, 1170, y + 16, '#0a0818') for y in (1450, 1840)]), rim=(-3, 4, '#c87a8a'))
        def car(c): shape(c, [(-300, -40), (-290, -96), (-170, -110), (-110, -176), (110, -180), (180, -112), (290, -98), (306, -36)], '#120e22'); shape(c, [(-290, -96), (-170, -110), (180, -112), (290, -98), (290, -88), (-290, -86)], '#6a5a84'); shape(c, [(-150, -112), (-100, -164), (-8, -166), (-8, -112)], '#4a3a64'); shape(c, [(10, -112), (10, -166), (100, -168), (160, -112)], '#4a3a64'); [(c.drawCircle(x, -32, 40, fill('#07060e')), c.drawCircle(x, -32, 20, fill('#8a7a94'))) for x in (-190, 190)]; oval(c, 292, -76, 14, 14, '#fff6d8')
        s.car = drawn(car, 660, 240, 330, 200, rim=(0, 4, '#e8a49a'))
    def draw(s, c, t, d):
        z = 1.02 + .16 * ease(t, 0, d); r = rng(3); cam(c, s.sky, .2, 0, 0, z); [c.drawCircle(x, y, q, fill('#fff0e0', .4 + .4 * math.sin(t * 3 + x))) for x, y, q in zip(r.uniform(0, 1080, 40), r.uniform(20, 640, 40), r.uniform(1, 3.2, 40))]; cam(c, s.w, .8, 0, 0, z); c.save(); c.translate(540, 960); c.scale(1 + (z - 1) * .8, 1 + (z - 1) * .8); c.translate(-540, -960); cloth(c, 544, 566, 130, 78, t, ['#c43a36', '#f4ead2', '#c43a36', '#f4ead2', '#c43a36'], vertical=False, seg=18); rect(c, 544, 566 + 4 * math.sin(t * 3), 596, 606 + 4 * math.sin(t * 3), '#2c3f6a'); c.restore(); cam(c, s.g, 1, 0, 0, z)
        for i, v in enumerate((-300, -1050)): x = v + 640 * t; at(c, s.car, x, 1420, .72, 330, 200); shape(c, [(x + 200, 1362), (x + 760, 1290), (x + 760, 1470), (x + 200, 1374)], '#fff0c0', .28); glow(c, x + 212, 1366, 150, '#fff0c0', .9)
        cam(c, s.fence, 1.5, 0, 20, z)
class F2:  # the president on television
    def __init__(s):
        s.sky = sky([(0, '#0e1c26'), (1920, '#071018')], glow=(540, 760, 620, '#2f5a6a', .7)); s.bk = drawn(lambda c: ([rect(c, x, 180, x + 26, 1500, '#16303c') for x in range(-60, 1170, 86)], shape(c, [(60, 330), (150, 330), (190, 1200), (30, 1200)], '#c43a36'), shape(c, [(110, 330), (150, 330), (190, 1200), (130, 1200)], '#8f2628'), [shape(c, [(64 + i * 30, 330), (76 + i * 30, 330), (66 + i * 46, 1200), (46 + i * 46, 1200)], '#f0e4d0') for i in range(3)], shape(c, [(930, 330), (1020, 330), (1060, 1200), (890, 1200)], '#2c4f8a'), oval(c, 975, 640, 50, 50, '#e6c25a')))
        K = dict(skin='#d8a888', hair='#8a8078', browc='#5a5048', iris='#5a4a3c', chin=184, jaw=1.02, smirk=-2, face=[slick('#8a8078'), lambda c, f: [shape(c, [(f + q * 40, 52), (f + q * 62, 100), (f + q * 58, 104), (f + q * 35, 58)], '#a87458', .8) for q in (-1, 1)], lambda c, f: [line(c, f - 60, -110 + i * 17, f + 62, -112 + i * 17, 2.4, '#a87458', .7) for i in range(2)], lambda c, f: shape(c, [(f - 14, 20), (f + 10, 14), (f + 22, 44), (f + 4, 56), (f - 18, 48)], '#c08a6c', .5)])
        def suit(c): shape(c, [(-70, 220), (0, 300), (70, 220), (40, 700), (-40, 700)], '#e8ecec'); shape(c, [(-20, 296), (0, 282), (20, 296), (30, 700), (-30, 700)], '#2c3a5a'); [line(c, -24, 340 + i * 60, 24, 320 + i * 60, 7, '#8aa0c0') for i in range(6)]; shape(c, [(-108, 214), (-146, 250), (-40, 440), (0, 700), (-22, 440)], '#34424e'); shape(c, [(108, 214), (146, 250), (40, 440), (0, 700), (22, 440)], '#202c36'); shape(c, [(170, 330), (250, 326), (252, 340), (170, 346)], '#f4f0e4'); [(stroke(c, [(x, 760), (x * .6, 560, x * .5, 470)], 12, '#0c1216'), oval(c, x * .5, 452, 26, 36, '#1a2226'), oval(c, x * .5 - 6, 444, 10, 20, '#4a5a60')) for x in (-120, 120)]
        s.F = Face(K, ('#26323c', '#1a242c', '#34424e'), (), None, (540, 760), 1.3, (-300, 330, '#d8f0f0', '#081018', .3, .5), ('#f0fafa', '#8098a4'), (6, 6, '#d8f4f4'), post=suit, w=400, brow=-.05)
        def cams(c):
            for x, q in ((90, 1), (1000, -1)): c.save(); c.translate(x, 1560); c.scale(q, 1); shape(c, [(-190, -210), (120, -210), (120, 40), (-190, 40)], '#080d12'); shape(c, [(-150, -330), (-60, -330), (-60, -210), (-150, -210)], '#0c141a'); shape(c, [(20, -330), (110, -330), (110, -210), (20, -210)], '#0c141a'); shape(c, [(120, -150), (260, -180), (260, 0), (120, -30)], '#0c141a'); oval(c, 262, -90, 22, 88, '#2f5a6a'); shape(c, [(-60, 40), (0, 40), (40, 500), (-100, 500)], '#080d12'); oval(c, -150, -170, 13, 13, '#ff3a2a'); c.restore()
        s.cm = drawn(cams, rim=(0, 5, '#5a8a98'))
    def draw(s, c, t, d):
        z = 1.02 + .12 * ease(t, 0, d); cam(c, s.sky, .1); cam(c, s.bk, .5, 0, 0, z); [shape(c, [(x, -90), (x + 60, -90), (x + 60 + q * 620, 1500), (x + q * 260, 1500)], '#d8f4f4', .07) for x, q in ((120, 1), (860, -1))]; m = (0, .5, .8, .3, .6, 0, .4, .9, .2, .5)[int(t * 9) % 10]; cam(c, s.F.im((0, 0), int(1.2 < t < 1.3), m, 0), 1, 0, 0, z); cam(c, s.cm, 1.4, 0, 30, z); glow(c, 0, 1390, 120, '#ff3a2a', .7) if int(t * 2) % 2 else None
        rect(c, 330, 1330, 750, 1420, '#0d0b14', .8) if 0 else None
class F3:  # off the carrier
    def __init__(s):
        s.sky = sky([(0, '#2a1440'), (600, '#a83a5a'), (1040, '#ffb070')], glow=(820, 1040, 380, '#ffe6b0', 1), streak=.6, streakcol='#ff8a70'); s.sea = drawn(lambda c: gshape(c, [(-90, 1080), (1170, 1080), (1170, 2010), (-90, 2010)], '#e88a68', '#4a1c4a', 1080, 1400))
        def deck(c):
            gshape(c, [(-90, 1330), (980, 1240), (1080, 1300), (1170, 2010), (-90, 2010)], '#4a2c48', '#160c1e'); shape(c, [(-90, 1330), (980, 1240), (990, 1252), (-90, 1350)], '#ff9a78'); [shape(c, [(-90 + i * 170, 1560 - i * 13), (10 + i * 170, 1552 - i * 13), (20 + i * 170, 1574 - i * 13), (-80 + i * 170, 1582 - i * 13)], '#f0c49a', .8) for i in range(7)]; shape(c, [(980, 1240), (1080, 1300), (1060, 1420), (960, 1340)], '#241230')
            shape(c, [(-90, 1310), (-90, 560), (110, 540), (150, 700), (230, 710), (240, 1300)], '#33203c'); shape(c, [(150, 700), (230, 710), (240, 1300), (170, 1306)], '#1e1228'); [rect(c, x, 760, x + 34, 800, '#ffcf8a') for x in (-60, 0, 60)]; line(c, 40, 540, 40, 260, 14, '#1e1228'); [line(c, -30 + i * 10, 300 + i * 60, 110 - i * 10, 300 + i * 60, 9, '#1e1228') for i in range(4)]; text(c, '14', 60, 980, 190, '#e8a88a')
        s.dk = drawn(deck, rim=(-4, 5, '#ffb890')); P = ('#6a4a68', '#3c2648', '#180c20', '#ffc4a4'); s.j = drawn(lambda c: jet(c, *P, gear=1), 900, 460, 480, 250, rim=(-5, 5, '#ffd4a8')); s.jf = drawn(lambda c: jet(c, *P), 900, 460, 480, 250, rim=(-5, 5, '#ffd4a8')); G = dict(skin='#7a4038', top='#d9a640', pants='#6a4a68', hat=('sail', '#d9a640', '#a87828')); s.m = drawn(lambda c: front(c, 0, 0, 1, G, 'reach', 3, back=1), 420, 720, 210, 650, rim=(-4, 4, '#ffd4a8'))
    def draw(s, c, t, d):
        go = [.5, 2.0]; h = shake(t, go, 9, .6); c.save(); c.translate(h, h); z = 1.03; cam(c, s.sky, .2, 0, 0, z); c.drawCircle(820, 1050, 110, fill('#fff4d0')); cam(c, s.sea, .7, 0, 0, z); glitter(c, t, 820, 1095, 1300, 10, 40, 200, '#fff0cc')
        for i in range(3): x, y = 500 + 190 * i + 160 * t, 560 - 70 * i - 60 * t; at(c, s.jf, x, y, .2, 480, 250, -10)
        cam(c, s.dk, 1, 0, 0, z)
        for g in go:
            u = t - g; k = max(0, u) ** 2; x = 300 + 900 * k; y = 1330 - 90 * k - (0 if x < 860 else (x - 860) * .3)
            if u > -1.5 and (g == .5 or t > 1.3) and x < 1800:
                x -= 0 if u > 0 or g == .5 else 700 * ease(-u, 0, .7); u > 0 and [c.drawCircle(x - 250 - j * 70, y + 60 - j * 6 + 10 * math.sin(j * 3 + t * 20), 40 + j * 17, fill('#ffd8c0', .4 - .04 * j)) for j in range(8)]; 
                if u > -.2: c.save(); c.translate(x - 255, y - 14); [shape(c, [(0, -20 + 6 * i), (-(240 - 70 * i) * (1 + .1 * math.sin(t * 50)), 0), (0, 20 - 6 * i)], hh) for i, hh in enumerate(('#ff7a2a', '#ffc24a', '#fff6d0'))]; c.restore(); glow(c, x - 300, y, 460, '#ff9a4a', .7)
                at(c, s.j, x, y - 10, .92, 480, 250, -4 - 10 * cl(k * 1.3))
        at(c, s.m, 960, 1890, 1.05, 210, 650, -14 if any(0 < g - t < .5 for g in go) else 12); c.restore(); embers(c, t, 34, 3, '#ffd0a0', up=60)
class G1:  # the Capitol
    def __init__(s):
        s.sky = sky([(0, '#5a4a6a'), (600, '#d99a7c'), (1100, '#ffe6b8')], glow=(540, 900, 520, '#fff4d4', .95), streak=.5, streakcol='#ffe0bc'); s.ray = rays(540, 900, 3.2, 6.2, 15, 4, '#fff0cc'); s.d = drawn(lambda c: dome(c, 540, 1230, 1.02, '#e8d0ac', '#b08a78', '#6a4a50', '#fff6e0'), rim=(-5, 5, '#fffbea'))
        s.g = drawn(lambda c: ([shape(c, [(540 - w, y), (540 + w, y), (540 + w + 30, y + 40), (540 - w - 30, y + 40)], h) for w, y, h in ((330, 1250, '#d8bc9c'), (380, 1290, '#c4a48a'), (430, 1330, '#b09078'), (480, 1370, '#9a7c6c'))], gshape(c, [(-90, 1410), (1170, 1410), (1170, 2010), (-90, 2010)], '#8a6a64', '#2a1c2a'), [clump(c, x, y, r, int(x) + 7, ('#4a3444', '#6a4c54', '#8a6660'), 9) for x, y, r in ((-20, 1300, 170), (190, 1380, 90), (1100, 1300, 170), (900, 1380, 90))]), rim=(0, 4, '#fff0cc')); M_ = dict(skin='#7a4a40', top='#33283c', pants='#241c2c', tie='#8a2a2a', hair='#1c1420'); s.m = [drawn(lambda c, i=i: (front(c, 0, 0, 1, M_, 'down', 1 + i, back=1), rect(c, 66, -240, 130, -186, '#4a2c24')), 420, 700, 210, 640, rim=(0, 4, '#ffe6bc')) for i in (0, 1)]
    def draw(s, c, t, d):
        k = ease(t, -.2, d); z = 1.12 - .08 * k; y = 60 - 60 * k; cam(c, s.sky, .2, 0, y, z); putm(c, s.ray, 0, y, 1, .36); birds(c, t, 200, 560, 9, '#6a4a5a'); cam(c, s.d, .8, 0, y, z); cam(c, s.g, 1, 0, y, z)
        for i, (x, yy_, q) in enumerate(((430, 1420, .34), (640, 1450, .38), (300, 1560, .56), (760, 1620, .66), (520, 1760, .92))): at(c, s.m[int(t * 4 + i) % 2], x, yy_ - 34 * t * q, q, 210, 640)
        cloth(c, 548, 520 + y, 90, 54, t, ['#c43a36', '#f4ead2', '#c43a36'], vertical=False, seg=14); embers(c, t, 26, 4, '#fff4d8', up=20, size=3.4)
def chamber(c, A='#8a5a3a', B='#5a3626', L='#e6b878'):
    gshape(c, [(-90, -90), (1170, -90), (1170, 1100), (-90, 1100)], '#3a2420', '#7a4c34'); [(rect(c, x, 300, x + 46, 1000, L), rect(c, x + 30, 300, x + 46, 1000, A), rect(c, x - 14, 270, x + 60, 304, L), rect(c, x - 14, 990, x + 60, 1020, A)) for x in (20, 220, 814, 1014)]; rect(c, -90, 220, 1170, 270, A); rect(c, -90, 216, 1170, 228, L); shape(c, [(350, 1000), (350, 480), (540, 330, 730, 480), (730, 1000)], '#2c1a1c'); [(shape(c, [(400 + i * 40, 480), (440 + i * 40, 480), (440 + i * 40, 940), (400 + i * 40, 940)], '#b8332f' if i % 2 == 0 else '#efe0c4')) for i in range(7)]; rect(c, 400, 480, 520, 700, '#2c3f6a'); [oval(c, 420 + i % 4 * 27, 510 + i // 4 * 42, 6, 6, '#f4ead2') for i in range(16)]
def pols(seed, n, up, no=(), y=0, s=1., w=1200, tint=None, rim=(0, 5, '#ffe0b0')):
    def f(c):
        g = rng(seed)
        for x, yy_, q, i in row(None, seed, n, 540 - w / 2, 540 + w / 2, y, s, 8, .04): K = dict(skin=('#d6a582', '#cf9a78', '#e0b494')[int(g.integers(0, 3))], top=('#3a3040', '#4a3a34', '#2c3440', '#5a4a48')[int(g.integers(0, 4))], pants='#2a2228', tie=('#a8322e', '#3a5a8a', '#c9963a')[int(g.integers(0, 3))], hair=('#d8d0c4', '#8a8078', '#3a2a20', '#5a4030')[int(g.integers(0, 4))], hs=('short', 'bald', 'short')[int(g.integers(0, 3))], specs=g.random() < .3); front(c, x, yy_, q, K, 'up' if up and i not in no else 'down', look=int(g.integers(-1, 2)), mouth=int(up and g.random() < .4))
    return drawn(f, tint=tint, rim=rim)
def desks(y, h, A='#7a4a2c', L='#d89a5c'): return drawn(lambda c: (gshape(c, [(-90, y), (540, y - 26, 1170, y), (1170, y + h), (540, y + h - 26, -90, y + h)], A, dk(A, .5), y, y + h), stroke(c, [(-90, y), (540, y - 26, 1170, y)], 9, L), [rect(c, x, y - 34, x + 60, y - 14, '#f4ead2') for x in range(-40, 1170, 170)]))
class G2:  # 416 to 0
    def __init__(s):
        s.b = drawn(chamber); s.R = [((pols(i + 3, n, 0, (), y, q), pols(i + 3, n, 1, (), y, q)), desks(y - 190 * q, 330 * q + 90, '#6a3e28' if i % 2 else '#7a4a2c')) for i, (n, y, q) in enumerate(((13, 1260, .46), (10, 1480, .64), (7, 1800, .94)))]; s.ray = rays(540, -100, .9, 2.2, 9, 4, '#ffe6b0')
    def draw(s, c, t, d):
        k = ease(t, 0, d); z = 1.12 - .1 * k; cam(c, s.b, .5, 0, 0, z); putm(c, s.ray, 0, 0, 1, .3)
        for i, (im, dq) in enumerate(s.R): u = int(t > .35 + .22 * i); cam(c, im[u], .8 + .2 * i, 0, 30 * (1 - snap(t, .35 + .22 * i, .12)) if u else 0, z); cam(c, dq, .8 + .2 * i, 0, 0, z)
        counter(c, t - .3, 0, 416, 205, 700, 215, '#fff4d6', d=1.1); q = snap(t, d * .66, .18); q and (text(c, '0', 860 + 5, 706 - 200 * (1 - q), 215, '#0d0b14', a=.5), text(c, '0', 860, 700 - 200 * (1 - q), 215, '#ff6a4a')); text(c, 'YES', 205, 800, 70, '#ffcf5a', track=6); text(c, 'NO', 860, 800, 70, '#ffcf5a', track=6); embers(c, t, 24, 5, '#ffe6bc', up=12, size=3)
class G3:  # and two who said no
    def __init__(s):
        s.b = drawn(chamber); s.r = [pols(i + 21, n, 1, (), y, q, tint=('#a08a94', '#5a4a5c'), rim=(0, 5, '#c49a90')) for i, (n, y, q) in enumerate(((12, 1230, .46), (9, 1420, .62)))]; s.dq = desks(1300, 160, '#4a2c28', '#a87058')
        A = dict(skin='#d8a888', top='#3f4a5a', pants='#2a323c', tie='#c43a36', hair='#4a3a30', hs='short', tash=1); B_ = dict(skin='#dcae90', top='#5a4636', pants='#3a2e28', tie='#3a5a8a', hair='#d8d0c4', hs='bald', specs=1); s.two = [drawn(lambda c, i=i: (front(c, 330, 1900, 1.55, A, 'hips' if i else 'down', mouth=0, look=i), front(c, 760, 1910, 1.5, B_, 'hips', look=-i, mouth=i)), rim=(5, 6, '#fff0c8')) for i in (0, 1)]; s.lt = soft(lambda c: shape(c, [(440, -90), (640, -90), (1090, 1900), (-10, 1900)], '#fff0c8', .5), 24)
    def draw(s, c, t, d):
        z = 1.02 + .14 * ease(t, 0, d); cam(c, s.b, .4, 0, 0, z); c.drawColor(col('#140a14', .45)); [cam(c, r, .6 + .1 * i, 0, 0, z) for i, r in enumerate(s.r)]; cam(c, s.dq, .75, 0, 0, z); putm(c, s.lt, 0, 0, 1, .42); cam(c, s.two[int(t > d * .5)], 1, 0, 0, z); counter(c, t, 0, 88, 235, 640, 215, '#fff4d6', d=.8); q = snap(t, d * .55, .16); q and (text(c, '2', 855, 646, 230 + 60 * (1 - q), '#0d0b14', a=.5), text(c, '2', 850, 640, 230 + 60 * (1 - q), '#ff6a4a')); text(c, 'YES', 235, 730, 62, '#ffcf5a', track=6); text(c, 'NO', 850, 730, 62, '#ffcf5a', track=6)
class H1:  # the blank check
    def __init__(s):
        s.sky = drawn(lambda c: (gshape(c, [(-90, -90), (1170, -90), (1170, 2010), (-90, 2010)], '#5a3424', '#2a1612'), [line(c, -90, 80 + i * 170, 1170, 40 + i * 176, 4, '#3a2018') for i in range(12)]))
        def ck(c):
            shape(c, [(-440, -250), (440, -250), (440, 250), (-440, 250)], '#000000', .3); shape(c, [(-450, -262), (430, -262), (430, 238), (-450, 238)], '#dfe8c8'); [c.drawPath(ringc(-10 + math.cos(a) * 60, -10 + math.sin(a) * 40, 130), skia.Paint(AntiAlias=True, Color=col('#a4c08c', .5), Style=skia.Paint.kStroke_Style, StrokeWidth=2)) for a in np.linspace(0, 6.28, 25)]; c.drawRect(skia.Rect.MakeLTRB(-430, -242, 410, 218), skia.Paint(AntiAlias=True, Color=col('#4a7a4c'), Style=skia.Paint.kStroke_Style, StrokeWidth=7)); c.drawRect(skia.Rect.MakeLTRB(-418, -230, 398, 206), skia.Paint(AntiAlias=True, Color=col('#4a7a4c'), Style=skia.Paint.kStroke_Style, StrokeWidth=2))
            text(c, 'CONGRESS OF THE UNITED STATES', -400, -168, 50, '#2c4a34', align='l', maxw=560); text(c, 'AUG 7, 1964', 380 - 190, -172, 40, '#2a2430', align='l'); text(c, 'PAY TO', -400, -76, 34, '#4a7a4c', align='l'); text(c, 'THE PRESIDENT', -290, -74, 62, '#2a2430', align='l'); line(c, -300, -60, 390, -60, 3, '#4a7a4c'); text(c, 'AMOUNT', -400, 32, 34, '#4a7a4c', align='l'); line(c, -270, 44, 390, 44, 3, '#4a7a4c'); text(c, 'SIGNED', -40, 160, 34, '#4a7a4c', align='l'); line(c, 60, 170, 390, 170, 3, '#4a7a4c')
        s.ck = drawn(ck, 960, 580, 480, 290); s.h = drawn(penhand, 860, 480, 20, 180, rim=(-3, 5, '#ffe6c0')); g = rng(4); s.sg = [(80 + i * 15, 150 + 30 * math.sin(i * 1.9) * (1 - i / 30) - 10) for i in range(20)]
    def draw(s, c, t, d):
        z = 1.05 + .1 * t / d; c.save(); c.translate(540, 960); c.scale(z, z); c.rotate(-7 + 2 * t / d); c.translate(0, -70); put_ = None; c.save(); c.translate(-540, -890); put(c, s.sky); c.restore(); c.save(); c.scale(1.0, 1.0); c.drawImage(s.ck, -480, -290, S_LIN); n = int(cl((t - .35) / .9) * 19); n > 0 and stroke(c, s.sg[:n + 1], 7, '#1c2a6a'); b = snap(t, d * .5, .16); b and (c.save(), c.translate(60, 8), c.scale(1 + .8 * (1 - b), 1 + .8 * (1 - b)), text(c, 'WHATEVER IT TAKES', 0, 28, 76, '#b8282a', maxw=600, a=b), c.restore())
        px, py = s.sg[max(0, n)]; o = 700 * (1 - snap(t, .05, .25)) + 800 * snap(t, 1.4, .3); c.drawImage(s.h, px - 20 + o, py - 260 + o * .3, S_LIN); c.restore(); c.restore(); glow(c, 300, 400, 900, '#ffd890', .2)
class H2:  # Da Nang: the Marines wade in
    def __init__(s):
        s.sky = sky([(0, '#7a9a94'), (600, '#d9d0a4'), (1010, '#fff0c4')], glow=(260, 900, 460, '#fffbe6', .9), streak=.5, streakcol='#fff4d8'); s.m = mountains([(120, 760, 380), (560, 830, 330), (1000, 700, 420)], 1090, '#c4c49a', '#86a08c', 33, -1, ('#f0e4b8', 860, 1090, .8), trees=7)
        def craft(c): shape(c, [(-330, -10), (-340, -210), (240, -230), (330, -250), (300, 10)], '#6a7a74'); shape(c, [(-330, -60), (320, -90), (300, 10), (-330, -10)], '#48564f'); shape(c, [(240, -230), (330, -250), (330, -60), (250, -40)], '#2c3834'); shape(c, [(-330, -210), (-200, -214), (-200, -330), (-310, -326)], '#7f9088'); rect(c, -290, -310, -220, -270, '#23302e'); text(c, 'LCU', 0, -120, 80, '#d8dcc4'); line(c, -260, -330, -260, -430, 6, '#2c3834')
        s.cr = drawn(craft, 760, 520, 380, 460, rim=(-4, 5, '#fff4d0')); s.sea = Sea([('#b9c49a', '#6a9488', '#fffbe6'), ('#86a890', '#3c6a68', '#f0f4d8')], 1180, 200, 16); K = dict(shirt='#6a7450', pants='#565e44', skin='#c48f6c', hat=('steel', '#6c7850', '#4f5a3c'), pack='#5a5a3c', strap='#4a4430', belt='#4a4430', boots='#2a2822')
        def mar(c, i): J = walk(i / 8, 92, 60, 24); n = J['neck']; J['nh'] = (n[0] + 74, n[1] + 60); J['ne'] = ik((n[0], n[1] + 26), J['nh'], 90, 86, 1); J['fh'] = (n[0] + 120, n[1] + 40); J['fe'] = ik((n[0], n[1] + 26), J['fh'], 90, 86, 1); J['mid'] = lambda c: (c.save(), c.translate(n[0] + 90, n[1] + 52), c.rotate(-24), shape(c, [(-130, -8), (-60, -12), (30, -8), (170, -5), (170, 3), (30, 6), (-60, 10), (-130, 20)], '#23211d'), c.restore()); person(c, J, K)
        s.w = cast(mar, 8, 620, 900, 290, 860, tint=('#fffaec', '#a8a890'), rim=(-6, 5, '#fff6d4')); s.bch = drawn(lambda c: (gshape(c, [(-90, 1760), (300, 1700, 700, 1730), (1000, 1750, 1170, 1690), (1170, 2010), (-90, 2010)], '#f0d8a0', '#b8905c'), stroke(c, [(-90, 1758), (300, 1698, 700, 1728), (1000, 1748, 1170, 1688)], 12, '#fffdf0', .9)))
    def draw(s, c, t, d):
        z = 1.03; cam(c, s.sky, .2, 0, 0, z); cam(c, s.m, .4, 20 - 10 * t, 0, z); rect(c, -90, 1085, 1170, 1300, '#d8dcb0'); [at(c, s.cr, x, y + 5 * math.sin(t * 1.4 + i), q, 380, 460) for i, (x, y, q) in enumerate(((820, 1150, .3), (520, 1165, .36)))]; s.sea.draw(c, t, 0, z); at(c, s.cr, 160, 1330 + 6 * math.sin(t * 1.4), .86, 380, 460, -1); k = int(t * 9)
        for i, (x, y, q) in enumerate(((330, 1420, .5), (520, 1430, .52), (710, 1424, .5), (900, 1434, .54))): x += 60 * t; at(c, s.w[(k + i * 3) % 8], x, y, q, 290, 860); oval(c, x, y - 20, 70 * q * 1.6, 12, '#fffdf0', .7)
        s.sea.draw(c, t, 1, z)
        for i, (x, y, q) in enumerate(((-120, 1740, .98), (240, 1770, 1.06), (620, 1752, 1.0), (1010, 1790, 1.1))): x += 105 * t; at(c, s.w[(k + i * 3 + 1) % 8], x, y, q, 290, 860); [oval(c, x + u, y - 14, 60 + 20 * math.sin(t * 9 + u), 13, '#fffdf0', .75) for u in (-50, 60)]
        cam(c, s.bch, 1, 0, 60 + 14 * math.sin(t * 1.6), z); embers(c, t, 26, 4, '#fffbe8', up=30, size=3.6)
class H3:  # half a million
    def __init__(s):
        g = json_sea(); k = 172; f = lambda p: (560 + (p[0] - 107.1) * k * .97, 960 - (p[1] - 13.1) * k); s.f = f; V = [[f(p) for p in q] for q in g['Vietnam']]; s.sea = sky([(0, '#1a2a30'), (1920, '#0c1418')], glow=(560, 900, 760, '#3a5a58', .7)); O = [[f(p) for p in q] for n in g if n != 'Vietnam' for q in g[n]]; cut = f((0, 17))[1]; s.land = drawn(lambda c: ([shape(c, [(x + 14, y + 20) for x, y in q], '#050c0e', .7) for q in V + O], [shape(c, q, '#3a4a44') for q in O], [shape(c, q, '#6a4a40') for q in V], c.save(), c.clipRect(skia.Rect.MakeLTRB(-90, cut, 1200, 2100)), [shape(c, q, '#d9b868') for q in V], c.restore()), rim=(-3, 4, '#ffe9b0'))
        s.V = _poly(max(V, key=len)); r = rng(5); P_ = []
        while len(P_) < 150:
            x, y = r.uniform(100, 1000), r.uniform(cut + 30, 1720)
            if s.V.contains(x, y) and s.V.contains(x, y + 24): P_.append((x, y))
        dn = f((108.2, 16.05)); s.P = sorted(P_, key=lambda p: math.dist(p, dn) + r.uniform(-60, 60)); s.t0 = {i: i for i in range(150)}
        def pin(c): shape(c, [(-17, 0), (-20, -34), (20, -34), (17, 0)], '#4a5c3a'); shape(c, [(2, 0), (4, -34), (20, -34), (17, 0)], '#33422a'); oval(c, 0, -44, 12, 13, '#c48f6c'); shape(c, [(-18, -44), (-18, -68, 0, -68), (18, -68, 18, -44), (0, -40, -18, -44)], '#5f7448'); shape(c, [(3, -68), (18, -68, 18, -44), (6, -42)], '#465636')
        s.pin = drawn(pin, 60, 90, 30, 80, rim=(-2, 2, '#ffe9b0'))
    def draw(s, c, t, d):
        z = 1.16 - .13 * ease(t, 0, d); c.save(); c.translate(560, 960); c.scale(z, z); c.translate(-560, -960); put(c, s.sea); put(c, s.land); n = cl(t / (d * .82)) ** 1.7 * 150
        for x, y, i in sorted([(x, y, i) for i, (x, y) in enumerate(s.P[:int(n) + 1])], key=lambda q: q[1]): u = snap(n - i, 0, 4); at(c, s.pin, x, y - 40 * (1 - u), 1.05, 30, 80)
        c.restore(); y = 1965 if 0 else None; text(c, str(1965 + min(3, int(4 * cl(t / (d * .82))))), 250, 560, 120, '#ffcf5a', track=4); counter(c, t, 3500, 500000, 290, 730, 130, '#fff4d6', d=d * .8); text(c, 'AMERICAN SOLDIERS', 290, 800, 46, '#ffcf5a', maxw=420)
class I1:  # the file opens, forty years later
    def __init__(s):
        def rm(c):
            gshape(c, [(-90, -90), (1170, -90), (1170, 2010), (-90, 2010)], '#1c2a2c', '#0a1214')
            for x0, x1, q in ((-90, 330, 1), (750, 1170, -1)):
                for j in range(9): y = 60 + j * 170; vy = lambda x: lerp(y, 900 + (y - 900) * .4, (x - x0) / (x1 - x0) if q > 0 else (x1 - x) / (x1 - x0)); shape(c, [(x0, vy(x0)), (x1, vy(x1)), (x1, vy(x1) + (10 if q > 0 else 24)), (x0, vy(x0) + (24 if q > 0 else 10))], '#4a5c5a'); g = rng(j + (q > 0) * 20); [shape(c, [(x, vy(x) - h), (x + w * .9, vy(x + w) - h), (x + w * .9, vy(x + w)), (x, vy(x))], ['#8a7a58', '#6a5c44', '#a08e64', '#5a4c3c'][int(g.integers(0, 4))]) for x, w, h in [(x0 + 4 + i * 42, 42, g.uniform(60, 96) * (1 - .5 * ((i / 10) if q > 0 else 1 - i / 10))) for i in range(10)]]
            shape(c, [(330, 540), (750, 540), (750, 1240), (330, 1240)], '#101a1c'); [shape(c, [(400 + i * 20, 560 + i * 60), (680 - i * 20, 560 + i * 60), (670 - i * 20, 580 + i * 60), (410 + i * 20, 580 + i * 60)], '#cfe8dc', .7 - i * .12) for i in range(4)]
        s.r = soft(rm, 4); s.tb = drawn(lambda c: (gshape(c, [(-90, 1180), (1170, 1180), (1170, 2010), (-90, 2010)], '#5a4634', '#1c1410'), rect(c, -90, 1176, 1170, 1192, '#b8946a')), rim=(0, 4, '#ffe6b0'))
        def fo(c, op):
            shape(c, [(-300, -190), (300, -220), (330, 230), (-320, 260)], '#000000', .3)
            if op: shape(c, [(-300, -210), (-330, 240), (-860, 200), (-800, -230)], '#c49a5c'); shape(c, [(-290, -200), (290, -226), (320, 210), (-310, 240)], '#f4ecd8'); text(c, 'AUGUST 4, 1964', -240, -120, 66, '#2a2622', align='l', maxw=480); [rect(c, -240, -80 + i * 38, 220 - (i * 97) % 160, -62 + i * 38, '#2a2622' if i in (2, 5) else '#b0a890') for i in range(7)]
            else: shape(c, [(-300, -210), (300, -236), (330, 220), (-320, 250)], '#d8ae6c'); shape(c, [(-300, -210), (-150, -216), (-140, -260), (-290, -254)], '#d8ae6c'); text(c, 'GULF OF TONKIN', -230, -60, 80, '#4a3420', align='l', maxw=480); text(c, 'TOP SECRET', -230, 70, 100, '#b8282a', align='l', maxw=480)
        s.f = [drawn(lambda c, o=o: fo(c, o), 1300, 620, 900, 310, rim=(-3, 4, '#fff4d4')) for o in (0, 1)]; s.st = drawn(lambda c: (c.rotate(-9), c.drawRect(skia.Rect.MakeLTRB(-300, -80, 300, 80), skia.Paint(AntiAlias=True, Color=col('#c42a28'), Style=skia.Paint.kStroke_Style, StrokeWidth=14)), text(c, 'NO ATTACK', 0, 50, 140, '#c42a28', maxw=560)), 760, 360, 380, 180)
    def draw(s, c, t, d):
        z = 1.02 + .1 * ease(t, 0, d); o = t > .9; h = shake(t, [s.cut or d * .62], 12); c.save(); c.translate(h, h); cam(c, s.r, .5, 0, 0, z); cam(c, s.tb, 1, 0, 0, z); c.save(); c.translate(560 + (60 if o else 0), 1330 - 40 * (1 - snap(t, 0, .2))); c.rotate(-4); c.scale(1.02, .86); c.drawImage(s.f[o], -900, -310, S_LIN); q = snap(t, s.cut or d * .62 - .12, .12); q and (c.save(), c.translate(10, 60), c.scale(1 + 1.2 * (1 - q), 1 + 1.2 * (1 - q)), c.drawImage(s.st, -380, -180, S_LIN, skia.Paint(Alphaf=q)), c.restore()); c.restore(); shape(c, [(430, -60), (650, -60), (1080, 1420), (0, 1420)], '#fff0c8', .1); glow(c, 540, 1250, 900, '#ffe0a0', .3); c.restore(); embers(c, t, 40, 6, '#fff4d8', up=10, size=3)
class I2:  # it never happened: an empty sea
    def __init__(s):
        s.sky = sky([(0, '#8aa8b0'), (600, '#e4cdbc'), (1000, '#fff0dc')], glow=(540, 960, 460, '#ffffff', .95), streak=.35, streakcol='#fffaf0'); s.fl = drawn(lambda c: (gshape(c, [(-90, 1010), (1170, 1010), (1170, 2010), (-90, 2010)], '#fbe8d4', '#5f8a94', 1010, 1800), [line(c, x - w, y, x + w, y, 2.5, '#ffffff', .6) for x, y, w in zip(rng(3).uniform(0, 1080, 60), 1030 + rng(4).random(60) ** 1.6 * 800, rng(5).uniform(20, 150, 60))])); s.sh = ship_im((0, 5, '#ffffff'), ('#8a9aa0', '#6a7c86', '#44545e', '#c4ccca')); s.gull = [(0, 0)]
    def draw(s, c, t, d):
        z = 1.1 - .08 * ease(t, 0, d); cam(c, s.sky, .3, 0, 0, z); c.drawCircle(540, 900, 74, fill('#fffdf4')); cam(c, s.fl, 1, 0, 0, z); glitter(c, t, 540, 1030, 1500, 20, 20, 190, '#ffffff', .7); at(c, s.sh, 610 + 12 * t, 965, .17, 60, 200); y = 1360 + 4 * math.sin(t * 2); [c.drawPath((lambda p: (p.addOval(skia.Rect.MakeXYWH(330 - r_, y - r_ * .16, 2 * r_, r_ * .32)), p)[1])(skia.Path()), skia.Paint(AntiAlias=True, Color=col('#ffffff', .7 * (1 - r_ / 330)), Style=skia.Paint.kStroke_Style, StrokeWidth=4)) for r_ in ((60 + 90 * (t + k)) % 330 for k in range(3))]
        shape(c, [(270, y - 4), (300, y - 44, 350, y - 40), (392, y - 32, 410, y - 6), (350, y + 12, 270, y - 4)], '#fffaf4'); shape(c, [(300, y - 26), (350, y - 36, 420, y - 20), (360, y - 4, 300, y - 26)], '#b8c0c4'); shape(c, [(286, y - 10), (262, y - 70), (278, y - 92, 296, y - 78), (306, y - 40, 316, y - 20)], '#fffaf4'); shape(c, [(268, y - 78), (236, y - 68), (268, y - 66)], '#e8a030'); c.drawCircle(278, y - 78, 4, fill('#1a1a20')); birds(c, t, 760, 640, 5, '#8a9aa0')
class I3:  # and under the ground, somebody waits
    def __init__(s):
        s.sky = sky([(0, '#2c4a2c'), (500, '#8aa04a'), (800, '#d8d078')], glow=(700, 560, 420, '#f4f0b0', .8)); s.j = soft(lambda c: [tree(c, x, 860, h, '#33502c', ('#2f4c2a', '#4a6c34', '#6c8c40'), int(x) + 5) for x, h in ((60, 700), (330, 560), (820, 640), (1060, 760))], 5)
        def ground(c):
            r = rng(4); gshape(c, [(-90, 850), (1170, 830), (1170, 2010), (-90, 2010)], '#7a4a2a', '#1a0c0a', 850, 1500); [shape(c, [(x, y), (x + w, y - w * .3), (x + w * 1.4, y + w * .3), (x + w * .3, y + w * .5)], '#9a6238' if y < 1150 else '#3a1e16', .6) for x, y, w in zip(r.uniform(-90, 1170, 60), r.uniform(890, 1950, 60), r.uniform(14, 50, 60))]; [stroke(c, [(x, 850), (x + a, 960), (x + b, 1080)], 9, '#4a2a1a') for x, a, b in ((120, 30, -10), (260, -20, 30), (900, 20, -30), (1000, -10, 40))]
            shape(c, [(430, 862), (650, 856), (690, 1010), (790, 1130, 900, 1180), (900, 1480), (560, 1530, 210, 1480), (200, 1190), (320, 1130, 400, 1010)], '#0c0607'); shape(c, [(418, 846), (664, 840), (664, 876), (418, 882)], '#5a4a2a'); [blade(c, x, 850, -1.57 + .3 * math.sin(x), 50 + x % 30, 8, '#6c8c40', .2) for x in range(-80, 1170, 16)]
        s.g = drawn(ground); s.K = dict(skin='#b88660', jaw=.9, face=[lambda c, f: shape(c, [(-122, -60), (-126, -200), (0, -262, 126, -200), (122, -60), (106, -140), (0, -176, -106, -140)], '#17120f')]); s.F = Face(s.K, ('#1c1a1c', '#121012', '#2a2628'), (), None, (550, 1290), .82, None, ('#ffc890', '#4a2418'), (0, 5, '#ffb060'))
        s.bt = drawn(lambda c: [(shape(c, [(x - 60, -900), (x + 70, -900), (x + 56, -120), (x - 50, -120)], '#4a5638'), shape(c, [(x + 10, -900), (x + 70, -900), (x + 56, -120), (x + 10, -120)], '#333c28'), shape(c, [(x - 56, -190), (x + 60, -190), (x + 70, -70), (x + 170, -40), (x + 178, 0), (x - 64, 0)], '#1c1814'), rect(c, x - 64, -14, x + 178, 4, '#0c0a08'), [line(c, x + 60, -170 + i * 26, x + 92, -160 + i * 26, 5, '#8a7a5a') for i in range(4)]) for x in (0, 210)], 640, 940, 120, 920, rim=(-4, 4, '#e8e49a'))
    def draw(s, c, t, d):
        z = 1.0 + .3 * ease(t, .5, d + 1); c.save(); c.translate(550, 1240); c.scale(z, z); c.translate(-550, -1240); put(c, s.sky); put(c, s.j); put(c, s.g); st = int(t > .55); x = 330 + 150 * st; at(c, s.bt, x, 850 - (22 if .4 < t < .55 else 0), .8, 120, 920); [c.drawCircle(500 + (i * 37) % 130, 890 + ((t - .55) * 420 + i * 61) % 380, 3 + i % 3, fill('#b07a4a', .8)) for i in range(12)] if t > .55 else None; put(c, s.F.im((0, -1), int(.9 < t < 1.0 or 2.2 < t < 2.3), 0, 0)); glow(c, 550, 1470, 420, '#ff9a4a', .3 + .04 * math.sin(t * 15)); c.restore()
from scenes3 import A1 as Hueys
class Scope:  # the green screen: one sweep, and maybe nothing at all
    n = 0
    def __init__(s): s.sky = sky([(0, '#010b09'), (1920, '#02100d')], glow=(540, 880, 700, '#0b4a38', .7)); r = rng(9); s.p = [(a, q) for a, q in zip(r.uniform(0, 6.28, 40), r.uniform(.25, .95, 40))]; s.hd = drawn(lambda c: ([c.drawPath(ringc(540, 880, R), skia.Paint(AntiAlias=True, Color=col('#2ee08a', .5), Style=skia.Paint.kStroke_Style, StrokeWidth=4)) for R in (110, 230, 350, 470)], line(c, 70, 880, 1010, 880, 3, '#2ee08a', .4), line(c, 540, 410, 540, 1350, 3, '#2ee08a', .4), [line(c, 540 + math.cos(a) * 470, 880 + math.sin(a) * 470, 540 + math.cos(a) * 500, 880 + math.sin(a) * 500, 6, '#8affcc', .8) for a in np.arange(36) * .1745]))
    def draw(s, c, t, d):
        cam(c, s.sky, .1); put(c, s.hd); a = t * 2.6 - 1.2
        for i in range(26): b = a - i * .035; shape(c, [(540, 880), (540 + 470 * math.cos(b), 880 + 470 * math.sin(b)), (540 + 470 * math.cos(b - .04), 880 + 470 * math.sin(b - .04))], '#3affa0', .5 * (1 - i / 26) ** 2)
        k = int(s.n * min(1, t / (d * .85)) ** 1.5 + .5)
        for i, (b, q) in enumerate(s.p[:k]): w = (t * 1.3 + i * .37) % 1; x, y = 540 + 470 * q * math.cos(b), 880 + 470 * q * math.sin(b); glow(c, x, y, 90, '#ff6a4a', .7); oval(c, x, y, 15, 15, '#ffd0b0'); c.drawPath(ringc(x, y, 18 + 60 * w), skia.Paint(AntiAlias=True, Color=col('#ff6a4a', .8 * (1 - w)), Style=skia.Paint.kStroke_Style, StrokeWidth=5))
        if not s.n: text(c, '?', 540, 1010, 380, '#8affcc', a=.25 + .75 * snap(t, .15, .12))
class Many(Scope): n = 24
class C3b(C3): pass
class Rew:  # the tape runs backwards
    word = ('AUG 4', 'AUG 3', 'AUG 2')
    def __init__(s): s.sky = sky([(0, '#0d1420'), (1920, '#1c2c40')], glow=(540, 860, 640, '#3a6a8a', .7))
    def draw(s, c, t, d):
        cam(c, s.sky, .1); u = t / d * len(s.word); i = min(len(s.word) - 1, int(u)); f = u - i; r = rng(int(t * 24)); X = 34 * math.sin(t * 60) * (1 - ease(f, .2, .6))
        c.save(); c.translate(540 + X, 880); c.rotate(-3); [shape(c, [(-330 + j * 9, -300 + j * 9), (330 + j * 9, -300 + j * 9), (330 + j * 9, 300 + j * 9), (-330 + j * 9, 300 + j * 9)], h) for j, h in ((2, '#8a7a64'), (1, '#c4b498'), (0, '#f4ead2'))]; rect(c, -330, -300, 330, -150, '#c4382c'); text(c, getattr(s, 'year', '1964' if 'AUG' in s.word[0] else '1968'), 0, -186, 110, '#fff4d6'); text(c, s.word[i], 0, 130, 230, '#1c1620', maxw=600); [oval(c, x, -300, 16, 26, '#2a2430') for x in (-220, 220)]; c.restore()
        [rect(c, 0, y, 1080, y + h, '#ffffff', .16) for y, h in zip(r.uniform(250, 1600, 7), r.uniform(4, 40, 7))]; b = int(t * 6) % 2; [shape(c, [(400 + q * 130, 1320), (520 + q * 130, 1250), (520 + q * 130, 1390)], '#fff4d6', 1 - .5 * b) for q in (0, 1)]
class Black:  # the most wanted enemy in the world: one fish
    def __init__(s):
        s.sky = sky([(0, '#04050f'), (1100, '#1a1c42'), (1920, '#05060f')], glow=(800, 460, 300, '#9aa0d8', .5)); s.sea = Sea([('#1c1f4c', '#0a0c22', '#7a7cc4'), ('#12143a', '#05061a', '#5a5ca0')], 1080, 190, 50, w=230)
        def fish(c, k): shape(c, [(-90, 0), (-20, -58, 70, -40), (110, -6), (70, 40, -20, 46)], '#8a9ad8'); shape(c, [(-80, 0), (-150, -52), (-136, 0), (-150, 50)], '#5c6cb0'); shape(c, [(-20, -46), (10, -88), (44, -44)], '#5c6cb0'); oval(c, 62, -12, 17, 18, '#fffdf0'); oval(c, 66 if k else 58, -10, 8, 9, '#0a0a18'); stroke(c, [(108, 6), (84, 12), (72, 22 if k else 6)], 5, '#2c3468')
        s.f = [drawn(lambda c, k=k: fish(c, k), 320, 200, 170, 110, rim=(-4, 5, '#dce2ff')) for k in (0, 1)]
    def draw(s, c, t, d):
        cam(c, s.sky, .1); c.drawCircle(800, 460, 60, fill('#e4e6ff')); s.sea.draw(c, t, 0, 1.03); u = (t - .35) / 1.15
        if 0 < u < 1: at(c, s.f[int(u > .4)], 360 + 330 * u, 1270 - 560 * 4 * u * (1 - u) * .8, 1.25, 170, 110, -50 + 100 * u)
        for q in (.35, 1.5):
            v = t - q
            if 0 < v < .7: [c.drawCircle(360 + 330 * (q > 1) + (i - 6) * 22 * (1 + v * 2), 1270 - 420 * v * (1 + i % 3 * .4) + 900 * v * v, 11 - i % 4 * 2, fill('#c4caff', .8)) for i in range(13)]
        s.sea.draw(c, t, 1, 1.03, a=30); glitter(c, t, 800, 1180, 1500, 16, 20, 140, '#c4caff', .5)
class Away(B1):  # the same boats, running home
    def __init__(s): global ptboat; o = ptboat; ptboat = lambda c, A, B, D, L, n='', **k: o(c, A, B, D, L, '808', **k); super().__init__(); ptboat = o
    def draw(s, c, t, d): c.save(); c.translate(1080, 0); c.scale(-1, 1); super().draw(c, t, d); c.restore()
class War(Hueys): pass
SHOTS = [(1, '', C3), (1, 'Because', C4), (1, 'That might', Scope), (2, '', Rew), (2, 'August second', A1), (2, 'The destroyer', A2), (2, 'when three', B1), (3, '', B2), (3, 'The boats', Away), (3, 'And the damage', B3), (4, '', C1), (4, 'No moon', C2), (4, 'And the sonar', C3b), (4, 'Then another', Many), (5, '', D1), (5, 'Planes fly', D2), (5, 'And the pilots', D3), (5, 'No boats', Black), (6, '', E1), (6, 'He cables', E2), (7, '', F1), (7, 'That night', F2), (7, 'And the jets', F3), (8, '', G1), (8, 'a blank check', H1), (8, 'The House', G2), (8, 'The Senate', G3), (9, '', H2), (9, 'Then more', H3), (10, '', I1), (10, 'But there was', War), (10, 'Part three', I3)]
CUTS = {C3b: 'torpedoes', I1: 'There was no', C3: 'start a war'}
# ---------- the clear version: one idea a picture ----------
import clear as cl_
class MapNS(cl_.Map):  # one country, cut in two: red North, blue South. mo.W_ holds the seconds at which each half is named
    def draw(s, c, t, d):
        w = CUE.get('MapNS', [2.4, 4.2, 6.]); z = 1.0 + .03 * t / d; c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900); put(c, s.sea); put(c, s.land); put(c, s.V); n, q = snap(t, w[1] - .1, .2), snap(t, w[2] - .1, .2); put(c, s.N, a=n) if n else None; put(c, s.S, a=q) if q else None
        k = ease(t, w[0] - .1, w[0] + .5); x0, x1 = s.f((105.2, 17))[0], s.f((107.9, 17))[0]; k and line(c, x0, s.cy, lerp(x0, x1, k), s.cy, 14, '#ffffff'); c.restore()
        for g, a, b, y, h in ((n, 'NORTH', 'COMMUNIST', 640, '#ff8a70'), (q, 'SOUTH', 'BACKED BY AMERICA', 1110, '#8cc4ff')):
            if g: x = 850 + 260 * (1 - g); text(c, a, x, y, 130, h, track=4, a=g); text(c, b, x, y + 74, 58, '#ffffff', maxw=380, a=g)
class MapShip(cl_.Map):  # where the ship is: in the sea beside the North
    def __init__(s): super().__init__(150, 107.3, 18.6, 900); s.sh = ship_im((3, 4, '#ffffff'), ('#8fb4d8', '#5a86b4', '#24405c', '#dcecfa'))
    def draw(s, c, t, d):
        z = 1.0 + .04 * t / d; c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540, -900); put(c, s.sea); put(c, s.land); put(c, s.V); put(c, s.N); put(c, s.S); x, y = s.f((107.7, 19.2)); x += 60 - 40 * ease(t, 0, d)
        for k in range(2): u = (t * .7 + k * .5) % 1; c.drawPath(ringc(x + 60, y + 6, 40 + 150 * u), skia.Paint(AntiAlias=True, Color=col('#8cc4ff', .8 * (1 - u)), Style=skia.Paint.kStroke_Style, StrokeWidth=7))
        at(c, s.sh, x - 70, y - 66, .27, 60, 200); text(c, 'NORTH', *s.f((105.3, 20.2)), 100, '#ffffff', track=4); text(c, 'VIETNAM', *s.f((105.3, 19.72)), 60, '#ffffff', track=4); c.restore()
class Torps(Scope):  # every dot is a sound he takes for a torpedo
    n = 22
class Calm2(C2):  # the lookout, rain only, nothing across his face
    def draw(s, c, t, d): z = 1.02 + .05 * t / d; put(c, s.sky); s.sea.draw(c, t, 0, y=30 * math.sin(t * 1.5)); im = s.F.play(t, [(0, (-.9, 0), -.5), (.9, (.9, -.1), .55)], (.8,)); cam(c, im, 1, 0, 60 + 8 * math.sin(t * 1.5), z); cam(c, s.rail, 1.2, 0, 14 * math.sin(t * 1.5), z); rain(c, t, 140, '#c4c6ff', .35, 90)
class Dark(Black):  # what the pilots see: moon, water, nothing
    def draw(s, c, t, d): z = 1.12 - .08 * t / d; cam(c, s.sky, .1); c.drawCircle(800, 560, 60, fill('#e4e6ff')); s.sea.draw(c, t, 0, z); s.sea.draw(c, t, 1, z, a=20); glitter(c, t, 800, 1120, 1500, 16, 20, 140, '#c4caff', .5)
class Cable(E2): L = ['FROM: MADDOX', 'TO: WASHINGTON', '', 'FREAK WEATHER EFFECTS', 'NO ACTUAL VISUAL SIGHTINGS']; draw = lambda s, c, t, d: E2.draw(s, c, t, d * .55)
class Yes(G2):
    def draw(s, c, t, d):
        z = 1.1 - .06 * ease(t, 0, d); cam(c, s.b, .5, 0, 0, z); putm(c, s.ray, 0, 0, 1, .3)
        for i, (im, dq) in enumerate(s.R): u = int(t > .2 + .15 * i); cam(c, im[u], .8 + .2 * i, 0, 0, z); cam(c, dq, .8 + .2 * i, 0, 0, z)
        c.drawRoundRect(skia.Rect.MakeLTRB(200, 520, 880, 880), 24, 24, fill('#1f5fa8', .95)); counter(c, t, 0, 504, 540, 745, 230, '#ffffff', d=1.); text(c, 'YES', 540, 850, 90, '#ffffff', track=8)
class No(G3):
    def draw(s, c, t, d):
        z = 1.02 + .06 * ease(t, 0, d); cam(c, s.b, .4, 0, 0, z); c.drawColor(col('#140a14', .45)); [cam(c, r, .6 + .1 * i, 0, 0, z) for i, r in enumerate(s.r)]; cam(c, s.dq, .75, 0, 0, z); putm(c, s.lt, 0, 0, 1, .42); cam(c, s.two[int(t > d * .5)], 1, 0, 0, z)
        c.drawRoundRect(skia.Rect.MakeLTRB(330, 430, 750, 780), 24, 24, fill('#c4302a', .95)); text(c, '2', 540, 652, 230, '#ffffff'); text(c, 'NO', 540, 752, 90, '#ffffff', track=8)
class Truth(I1):  # the report fills the picture, clear of the caption
    def draw(s, c, t, d): z = 1.05 + .4 * ease(t, .9, 1.8); y = -330 * ease(t, .9, 1.8); c.save(); c.translate(540, 1300 + y); c.scale(z, z); c.translate(-(540 + 60 * ease(t, .9, 1.8)), -1300); super().draw(c, t, d); c.restore()
class Open(War): pass
CUE = {}  # filled by the renderer: spoken moments inside a shot
SHOTS = [(1, '', Scope), (1, 'helped', Open), (2, '', MapNS), (3, '', A1), (3, 'sails near', MapShip), (3, 'Then three', B1), (4, '', B2), (4, 'and the boats', Away), (4, 'The damage', B3), (5, '', C1), (5, 'the crew', Calm2), (6, '', C3), (6, 'He hears', Torps), (7, '', D1), (7, 'Pilots fly', D2), (7, 'and see', D3), (7, 'Only black', Dark), (8, '', E1), (8, 'He tells', Cable), (9, '', F2), (9, 'he orders', F3), (10, '', G1), (10, 'Five hundred', Yes), (10, 'Only two', No), (11, '', H2), (11, 'Three years', H3), (12, '', Truth), (12, 'But the war', War)]
CUTS = {Truth: 'there was no', C3: 'torpedoes'}
CUES = {'MapNS': (2, ('split', 'The North', 'The South'))}
