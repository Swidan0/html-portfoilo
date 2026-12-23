from film10 import *
import json
VM = dict(shirt='#4f6a4a', pants='#3b4f3f', skin='#c08d66', hat=('pith', '#a7a06a', '#7c7748'), belt='#8a6a3a', sandal=1)
FR = dict(shirt='#66704e', pants='#4a5440', skin='#d0a07c', hat=('steel', '#5c6b4e', '#46543c'), belt='#3a3426', pack='#4a4a34', strap='#3a3426')
# ---------- the valley base, drawn in perspective, recoloured for every light ----------
def GP(u, v, hy=1010): return 540 + u * (260 + 1500 * v), hy + 1000 * v ** 1.35
def fort(c, P, hy=1010, smoke=0, seed=2):
    r = rng(seed); g = lambda u, v: GP(u, v, hy); gshape(c, [(-90, hy), (1170, hy), (1170, 2010), (-90, 2010)], P['g1'], P['g2'])
    for i in range(26): v = r.random() ** 1.6; u = r.uniform(-1.3, 1.3); x, y = g(u, v); w = (50 + 260 * v) * r.uniform(.6, 1.5); shape(c, [(x - w, y), (x, y - w * .16, x + w, y), (x, y + w * .16, x - w, y)], mix(P['g1'], P['g3'], r.uniform(.2, .8)), .55)
    riv = [(-.95, .0), (-.6, .05), (-.75, .12), (-.42, .2), (-.6, .32), (-.4, .46), (-.62, .7), (-.5, 1.)]; L = [g(u, v) for u, v in riv]; w = [6 + 95 * v for _, v in riv]
    ys = np.linspace(L[0][1], L[-1][1], 90); xs = np.interp(ys, [p[1] for p in L], [p[0] for p in L]); xs = np.convolve(np.pad(xs, 7, 'edge'), np.ones(15) / 15, 'valid'); ws = np.interp(ys, [p[1] for p in L], w); shape(c, list(zip(xs - ws * 1.12, ys)) + list(zip((xs + ws * 1.12)[::-1], ys[::-1])), P['dark'], .5); shape(c, list(zip(xs - ws, ys)) + list(zip((xs + ws)[::-1], ys[::-1])), mix(P['water'], P['g2'], .3)); [line(c, x - q * .5, y, x + q * .3, y, 1.5 + q * .05, P['light'], .6) for x, y, q in zip(xs[4::6], ys[4::6], ws[4::6])]; [clump(c, x + sg * q * 1.5, y, 6 + q * .5, int(y), (mix(P['g2'], P['dark'], .5), P['g2'], mix(P['g2'], P['g1'], .5)), 6) for x, y, q in zip(xs[3::9], ys[3::9], ws[3::9]) for sg in (-1, 1)]
    a, b, d, e = g(.03, .02), g(.12, .02), g(.13, 1.), g(-.07, 1.); st_ = mix(P['strip'], P['g2'], .22); gshape(c, [(a[0] - 4, a[1]), (b[0] + 4, b[1]), (d[0] + 34, d[1]), (e[0] - 34, e[1])], mix(P['g1'], P['dark'], .3), mix(P['g2'], P['dark'], .4)); gshape(c, [a, b, d, e], st_, mix(st_, P['g2'], .45))
    for i in range(9): v = .04 + .11 * i; x, y = g(lerp(.075, .03, v), v); q = 3 + 20 * v; shape(c, [(x - q * .3, y), (x + q * .3, y), (x + q * .42, y + q * 2.4), (x - q * .42, y + q * 2.4)], P['light'], .7)
    for pts in ([(-.34, .06), (-.24, .09), (-.33, .13), (-.2, .18), (-.3, .25), (-.17, .33), (-.27, .44)], [(.3, .05), (.42, .09), (.31, .14), (.46, .2), (.34, .28), (.52, .37), (.38, .5)]):
        q = [g(*p) for p in pts]
        for (x0, y0), (x1, y1), (u, v) in zip(q, q[1:], pts): w = 3 + 26 * v; line(c, x0, y0 - w * .5, x1, y1 - w * .5, w * .7, P['light'], .55); line(c, x0, y0, x1, y1, w, P['dark'])
    for u, v, s in ((-.18, .03, 1), (.33, .03, 1), (.62, .06, 1), (-.52, .09, 1), (.3, .11, 1.1), (-.16, .13, 1), (.66, .2, 1.1), (-.3, .26, 1.1), (.36, .3, 1.1), (-.36, .52, 1.15), (.45, .56, 1.15)): x, y = g(u, v); bunker(c, x, y, (.13 + 1.15 * v) * s, P)
    for u, v in ((.22, .05), (.5, .12), (-.44, .15), (.24, .19), (.56, .4)): x, y = g(u, v); s = .2 + 1.3 * v; shape(c, [(x - 70 * s, y), (x - 40 * s, y - 62 * s), (x + 50 * s, y - 62 * s), (x + 86 * s, y)], P['tent']); shape(c, [(x - 70 * s, y), (x - 40 * s, y - 62 * s), (x - 14 * s, y)], P['dark'])
def bunker(c, x, y, s, P):
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-190, 14), (0, 40, 230, 14), (0, -6, -190, 14)], '#000000', .22); gshape(c, [(-170, 10), (-128, -92), (120, -92), (166, 10)], P['b1'], P['b2']); shape(c, [(-128, -92), (-96, -122), (98, -122), (120, -92)], P['btop']); shape(c, [(120, -92), (98, -122), (138, -40), (166, 10)], P['dark'], .5)
    for j in range(3):
        for i in range(8 - (j == 2)): bx = -158 + i * 41 + (j % 2) * 18; by = 6 - j * 22; shape(c, [(bx, by), (bx + 3, by - 18, bx + 9, by - 19), (bx + 30, by - 19), (bx + 38, by - 17, bx + 38, by)], P['bag'] if (i + j) % 2 else mix(P['bag'], P['dark'], .22))
    shape(c, [(-78, -72), (72, -72), (66, -46), (-72, -46)], '#140e12'); shape(c, [(-66, -66), (-10, -66), (-10, -52), (-62, -52)], P['lamp'], .85); line(c, 88, -122, 88, -230, 5, P['dark']); c.restore()
def dakota(c, x, y, s, a, b, l, t, ang=0):  # C-47 transport
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); shape(c, [(40, 6), (150, -4), (40, -92), (0, -92)], mix(b, '#000000', .1))
    shape(c, [(-360, -28), (-250, -52), (170, -62), (262, -46, 292, 0), (270, 34, 160, 42), (-120, 34), (-360, -10)], a); shape(c, [(-360, -14), (-120, 14), (180, 18), (290, 4), (270, 34, 160, 42), (-120, 34), (-360, -10)], b); shape(c, [(-352, -22), (-396, -158, -330, -160), (-300, -150), (-236, -48)], a); shape(c, [(-352, -22), (-396, -158, -350, -160), (-318, -30)], b); shape(c, [(-392, -36), (-250, -34), (-268, -18), (-400, -20)], mix(b, '#000000', .15))
    [shape(c, [(-120 + i * 44, -38), (-98 + i * 44, -38), (-98 + i * 44, -18), (-120 + i * 44, -18)], '#1c1a22') for i in range(6)]; shape(c, [(204, -50), (244, -40), (264, -16), (206, -20)], '#1c1a22'); shape(c, [(210, -46), (228, -42), (220, -24), (208, -24)], l)
    shape(c, [(150, 2), (20, 12), (-150, 96), (-96, 100), (150, 34)], mix(a, l, .25)); shape(c, [(40, 14), (176, 8, 190, 34), (176, 60, 40, 54)], b); shape(c, [(40, 14), (176, 8, 190, 34), (40, 30)], a)
    c.drawOval(skia.Rect.MakeXYWH(188, -56, 16, 176), fill(l, .28)); q = t * 60; line(c, 196, 32 - 84 * math.cos(q), 196, 32 + 84 * math.cos(q), 6, b); c.restore()
def chute(c, x, y, s, t, h, d, k):
    a = math.sin(t * 1.7 + k) * 9; c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); [line(c, u, 0, 0, 150, 1.8, d, .9) for u in (-88, -44, 0, 44, 88)]
    shape(c, [(-96, 4), (-92, -96, 0, -100), (92, -96, 96, 4), (72, -16, 48, 4), (24, -16, 0, 4), (-24, -16, -48, 4), (-72, -16, -96, 4)], h); shape(c, [(0, -100), (92, -96, 96, 4), (72, -16, 48, 4), (50, -60, 0, -100)], d); shape(c, [(0, -100), (-50, -60, -48, 4), (-24, -16, 0, 4)], mix(h, d, .4)); shape(c, [(-20, 150), (20, 150), (20, 186), (-20, 186)], '#5a4632'); shape(c, [(4, 150), (20, 150), (20, 186), (4, 186)], '#3d2f24'); c.restore()
# ===================== 1 =====================
class A1:  # over the ridges into the valley at sunrise
    P = dict(g1='#7f9a80', g2='#2c4a44', g3='#b9bd8a', water='#e8d9a6', light='#f6e3ad', strip='#c3b98f', dark='#2b4744', b1='#7d8a6c', b2='#3f5a50', btop='#a5a57c', bag='#8f9a78', lamp='#ffd27a', tent='#8c9a76')
    def __init__(s):
        s.sky = sky([(0, '#2c5a6a'), (430, '#7fae a8'.replace(' ', '')), (760, '#f3d6a0'), (1010, '#f7e3b6')], glow=(720, 700, 380, '#fff6d2', .95), streak=.5, streakcol='#fff0cc')
        s.m0 = mountains([(120, 560, 420), (520, 620, 380), (930, 520, 460)], 1020, '#c9cda6', '#86a89c', 4, 1, ('#f3dfb0', 640, 1010, .85)); s.m1 = mountains([(-40, 520, 420), (300, 760, 300), (820, 780, 300), (1130, 480, 420)], 1050, '#c7c793', '#4f8480', 9, 1, ('#e6d9a8', 760, 1040, .75), trees=9)
        s.fort = drawn(lambda c: fort(c, s.P)); s.f = [mistband(960, 60, '#fdf0cc', .9, 3), mistband(1130, 70, '#e9e4c0', .75, 7), mistband(1500, 130, '#cfd8bc', .5, 9)]; s.ray = rays(760, 640, .5, 2.7, 13, 5, '#ffe9b0')
        s.r1 = mountains([(-60, 1130, 520), (330, 1500, 420)], 2020, '#6c9474', '#1f4a4a', 21, 1, None, trees=30); s.r2 = mountains([(1160, 1060, 560), (760, 1560, 420)], 2020, '#5c8a6c', '#18403f', 25, 1, None, trees=30)
        s.fg = soft(lambda c: [leaf(c, 1180, 1500 + i * 90, math.pi + .5 - i * .25, 560, '#123436', '#0c2729', .25, .13) for i in range(5)] + [fern(c, -90, 1700 - i * 130, -.5 + i * .1, 520, '#0f2e30') for i in range(3)], 7)
    def draw(s, c, t, d):
        k = ease(t, -.6, d + .2); z = 1 + .16 * k; y = -40 + 60 * k; cam(c, s.sky, .3, 0, y * .4, z); cam(c, s.m0, .5, 0, y, z); cam(c, s.f[0], .6, 30 * t - 60, y, z); cam(c, s.m1, .8, 0, y, z); cam(c, s.fort, 1, 0, y, z); cam(c, s.f[1], 1.1, 60 - 26 * t, y, z); flag(c, 0, 0, 0, 0, 0, []) if 0 else None
        putm(c, s.ray, 0, y, 1, .30 + .05 * math.sin(t * 1.5)); birds(c, t, 330, 640, 7, '#2c4a4c'); cam(c, s.f[2], 1.2, 40 * t, y, z); q = 560 * k; cam(c, s.r1, 1, -40 - q * .7, q * .75, 1 + .25 * k); cam(c, s.r2, 1, 40 + q * .7, q * .9, 1 + .25 * k); cam(c, s.fg, 1, 0, 1.6 * q, 1 + .5 * k)
class A2:  # the watchman
    def __init__(s):
        s.sky = sky([(0, '#5d8a8c'), (900, '#e9cf9c'), (1500, '#b9b58c')], glow=(900, 760, 420, '#fff2c8', .9), streak=.4, streakcol='#fff0cc'); s.m = mountains([(60, 700, 420), (560, 840, 330), (1040, 640, 460)], 1300, '#c9c593', '#6f9a90', 14, 1, ('#efdfb0', 900, 1300, .8)); s.f = mistband(1270, 120, '#f6e8c2', .8, 5)
        s.K = dict(skin='#d2a37e', iris='#4d7078', jaw=.95, brow='#3a2a1e', browc='#33241a', face=[lambda c, f: [line(c, f * .6 - 78 + i * 13 + (i % 2) * 5, 118 + (i % 3) * 9, f * .6 - 76 + i * 13 + (i % 2) * 5, 128 + (i % 3) * 9, 2.4, '#8a6a52', .8) for i in range(13)], lambda c, f: line(c, f - 84, 34, f - 58, 58, 3, '#8a4a3c')]); s.c = {}
    def man(s, g, b, tu):
        k = (g, b, tu)
        if k not in s.c:
            def f(c): c.translate(520, 1010); c.scale(1.5, 1.5); shape(c, [(250, 700), (268, 700), (322, -330), (306, -334)], '#1d2624'); shape(c, [(244, 700), (276, 700), (292, 260), (268, 256)], '#5a3c2a'); shape(c, [(296, -40), (322, -40), (316, 60), (288, 60)], '#2b3533'); bust(c, '#4c6351', '#33483f', '#5f7760', s.K['skin'], det=('btn', 'pock', 'ep', 'web')); portrait(c, s.K, g, b, 0, tu, .1); steel_front(c, '#5f7a5e', '#425a4a'); side(c, 330, -330, '#ffdf9a', '#17383c', .42, .5)
            s.c[k] = drawn(f, tint=('#fff6e2', '#8fa8a2'), rim=(-9, 7, '#ffe2a0'))
        return s.c[k]
    def draw(s, c, t, d):
        z = 1.02 + .07 * t / d; cam(c, s.sky, .3, 0, 0, z); cam(c, s.m, .6, 20 - 30 * t / d, 0, z); cam(c, s.f, .8, 24 * t - 40, 0, z); birds(c, t, 160, 700, 5, '#3b5a58'); i = pose(t, [0, .7, 1.7]); g, tu = [((.9, 0), .6), ((-.2, .1), .3), ((-.9, -.4), -.5)][i]; cam(c, s.man(g, any(x < t < x + .1 for x in (.62, 1.62, 2.4)), tu), 1, -10 * t / d, 0, z); embers(c, t, 26, 4, '#fff0c0', y0=500, y1=1800, up=24, size=3.4)
# ===================== 2 =====================
class B1:  # rubber plantation
    def __init__(s):
        s.sky = sky([(0, '#a24d1c'), (600, '#e59a3a'), (1080, '#ffe09a'), (1300, '#e0993f')], glow=(560, 980, 340, '#fff6cc', 1), streak=.3, streakcol='#ffe0a0')
        def rows(n, y, w, a, b, gr, seed, cup):
            def f(c):
                r = rng(seed); gshape(c, [(-90, y), (1170, y), (1170, 2010), (-90, 2010)], gr, mix(gr, '#2a0f0c', .55)); [shape(c, [(q - 120, y + 30 + i * 26), (q, y + 20 + i * 26, q + 130, y + 30 + i * 26), (q, y + 38 + i * 26, q - 120, y + 30 + i * 26)], mix(gr, '#ffd07a', .28), .6) for i in range(7) for q in r.uniform(-90, 1170, 3)]
                for i in range(n):
                    x = -60 + (i + .5) * 1200 / n + r.uniform(-20, 20); q = r.uniform(-26, 26); shape(c, [(x - w * .5 + q, -90), (x + w * .5 + q, -90), (x + w * .5, y - w), (x + w * .95, y + w * .22), (x, y + w * .1), (x - w * .9, y + w * .22), (x - w * .5, y - w)], a); shape(c, [(x + w * .12 + q, -90), (x + w * .5 + q, -90), (x + w * .5, y - w), (x + w * .95, y + w * .22), (x + w * .2, y + w * .1)], b)
                    bark(c, x - w * .4, x + w * .42, 0, y - w * 1.2, mix(a, b, .8) if i % 2 else mix(a, '#ffd9a0', .22), seed * 10 + i, 16)
                    for k in range(5): yy_ = y - w * (5 - k * .55); line(c, x - w * .42, yy_, x + w * .4, yy_ + w * .32, w * .07, cup)
                    shape(c, [(x - w * .26, y - w * 2.1), (x + w * .26, y - w * 2.1), (x + w * .18, y - w * 1.65), (x - w * .18, y - w * 1.65)], cup); shape(c, [(x + w * .05, y - w * 2.1), (x + w * .26, y - w * 2.1), (x + w * .18, y - w * 1.65), (x + w * .04, y - w * 1.65)], mix(cup, b, .4)); line(c, x + w * .02, y - w * 2.5, x + w * .02, y - w * 2.1, w * .05, '#fffbe8')
                    clump(c, x + q, -60 + r.uniform(-20, 40), w * 2.6 + 60, seed + i, (b, a, mix(a, '#ffb04a', .3)), 8)
            return f
        s.a = drawn(rows(11, 1130, 26, '#d58a3e', '#b9702f', '#d08a3a', 1, '#f8dfa8'), haze=('#ffd584', .35)); s.b = drawn(rows(6, 1240, 52, '#a8582a', '#803c1e', '#b06a2c', 2, '#f6dcae')); s.d = drawn(rows(3, 1560, 128, '#5c2a18', '#3a1813', '#7a3d1c', 3, '#f3d8a8')); s.ray = rays(560, 700, .2, 2.95, 15, 8, '#ffd070'); s.fg = soft(lambda c: [leaf(c, -130, 1690 + i * 80, -.75 + i * .22, 430, '#2a100e', '#1c0a0a', .12, .15) for i in range(4)] + [leaf(c, 1190, 1700 + i * 80, math.pi + .75 - i * .22, 430, '#2a100e', '#1c0a0a', .12, .15) for i in range(4)] + [blade(c, x, 1990, -1.57 + .12 * math.sin(x), 150 + (x * 7) % 90, 16, '#1c0a0a', .1) for x in range(-60, 1160, 34)], 9)
        K = dict(shirt='#3a3448', pants='#2a2536', skin='#a86f48', hat=('cone', '#f7dfa6', '#c7924e'), sandal=1); s.w = []
        def carr(c, i):
            J = walk(i / 8, 98, 40, 26, 'hold'); n = J['neck']; J['nh'] = (n[0] + 66, n[1] - 8); J['ne'] = ik((n[0], n[1] + 26), J['nh'], 78, 74, 1); sw = math.sin(i / 8 * 4 * math.pi) * 10
            def load(c):
                for sx in (-270, 290):
                    for u in (-60, 60): line(c, n[0] + sx, n[1] - 4 + sw * .4, n[0] + sx + u, n[1] + 270 + sw, 3, '#5a3418')
                    x, y = n[0] + sx, n[1] + 262 + sw; clump(c, x, y - 4, 58, 5, ('#8a5a30', '#c78f4a', '#edc27a'), 7); shape(c, [(x - 82, y), (x + 82, y), (x + 56, y + 92), (x - 56, y + 92)], '#7a4420'); shape(c, [(x + 20, y), (x + 82, y), (x + 56, y + 92), (x + 16, y + 92)], '#532b16'); [line(c, x - 76 + k * 5, y + 22 + k * 24, x + 76 - k * 5, y + 22 + k * 24, 2.4, '#532b16') for k in range(3)]
            load(c); person(c, J, K); shape(c, [(n[0] - 290, n[1] - 2 + sw * .4), (n[0], n[1] - 44, n[0] + 310, n[1] - 2 + sw * .4), (n[0] + 310, n[1] + 12 + sw * .4), (n[0], n[1] - 28, n[0] - 290, n[1] + 12 + sw * .4)], '#6a3c1c'); fist(c, n[0] + 66, n[1] - 14, .85, 0, K['skin'])
        s.w = cast(carr, 8, 860, 900, 430, 850, tint=('#fff2dc', '#c08a6c'), rim=(6, 4, '#ffd98a'))
    def draw(s, c, t, d):
        x = 50 - 120 * t / d; z = 1.03; cam(c, s.sky, .1, 0, 0, z); cam(c, s.a, .4, x, 0, z); k = int(t * 11)
        for off, sc, y, tint in ((-520, .5, 1190, 0), (260, .5, 1194, 3)): c.save(); c.translate(off + k * 9.5 + x * .5, y); c.scale(sc, sc); c.drawImage(s.w[(k + tint) % 8], -430, -850, S_LIN); c.restore()
        cam(c, s.b, .8, x, 0, z); putm(c, s.ray, x * .4, 0, 1, .38)
        for off, ph in ((90, 0), (-690, 3), (870, 5)): c.save(); c.translate(off + k * 18 + x, 1520); c.drawImage(s.w[(k + ph) % 8], -430, -850, S_LIN); c.restore()
        cam(c, s.d, 1.5, x, 60, 1.06); cam(c, s.fg, 2.4, x, 0, z); embers(c, t, 30, 2, '#ffe9a8', up=30, size=3.6)
class B2:  # the overseer, then the porter who did the work
    def __init__(s):
        s.sky = sky([(0, '#c26a26'), (900, '#ffd27a'), (1500, '#e39a40')], glow=(300, 820, 460, '#fff3c4', .9), streak=.4, streakcol='#ffe6ac'); s.t = soft(lambda c: [shape(c, [(x - w, -90), (x + w, -90), (x + w * 1.2, 2010), (x - w * 1.2, 2010)], h) for x, w, h in ((80, 60, '#a4551f'), (330, 34, '#c9782f'), (820, 44, '#b9672a'), (1030, 80, '#8a4218'))], 10)
        s.boss = dict(skin='#dca784', hair='#8a5a34', browc='#7a4e2c', iris='#5a7a86', smirk=3, chin=172, face=[lambda c, f: shape(c, [(f - 62, 86), (f - 30, 62, f, 66), (f + 30, 62, f + 62, 82), (f + 34, 90, f, 80), (f - 34, 92, f - 62, 86)], '#8a5a34')])
        s.wom = dict(skin='#bd855c', jaw=.8, chin=146, browh=.55, lips='#9c5040', face=[lambda c, f: [(shape(c, [(q * 116, -180), (q * 92, -180), (q * 100, -60, q * 112, 70), (q * 128, 60), (q * 134, -80, q * 116, -180)], '#17120f'), line(c, f + q * 82, -34, f + q * 97, -46, 5, '#1a0f0e')) for q in (-1, 1)]]); s.c = {}
    def b(s, k, g, bl, tu):
        if (k, g, bl) not in s.c:
            def f(c):
                c.translate(540, 1040); c.scale(1.62, 1.62)
                if k: shape(c, [(-128, -150), (128, -150), (156, 60, 170, 300), (120, 420), (-120, 420), (-170, 300), (-156, 60, -128, -150)], '#17120f'); bust(c, '#4a4258', '#332d42', '#5c526c', s.wom['skin'], 150, 360); portrait(c, s.wom, g, bl, 0, tu, -.35); cone_front(c, '#f7dfa6', '#c98f48'); shape(c, [(-104, 100), (-92, 104), (-24, 268), (-34, 276)], '#8a4a3a'); shape(c, [(104, 100), (92, 104), (24, 268), (34, 276)], '#6e3a30'); side(c, -330, 330, '#ffd98a', '#3a1220', .36, .5)
                else:
                    bust(c, '#f7ecd0', '#d9c29a', '#fffaf0', s.boss['skin'], 170, det=('pock',)); shape(c, [(-26, 330), (0, 306), (26, 330), (34, 620), (0, 660), (-34, 620)], '#7a2a22'); portrait(c, s.boss, g, bl, 0, tu, .25); shape(c, [(-118, -190), (118, -190), (113, -84), (0, -60), (-113, -84)], '#1a0d10', .34); shape(c, [(-140, -140), (-150, -350, 0, -362), (150, -350, 140, -140), (0, -104, -140, -140)], '#fff8e4'); shape(c, [(20, -362), (150, -350, 140, -140), (96, -122, 60, -116), (100, -290, 20, -362)], '#dcc79c'); shape(c, [(-232, -126), (-130, -150, 0, -128), (130, -150, 232, -126), (0, -40, -232, -126)], '#f4e6c2'); shape(c, [(-142, -152), (0, -118, 142, -152), (140, -130), (0, -96, -140, -130)], '#b9985e'); side(c, -330, 330, '#ffe49a', '#7a2c14', .4, .5)
            s.c[(k, g, bl)] = drawn(f, tint=('#fff6e6', '#c79a7c'), rim=(9, 6, '#fff0b8') if not k else (9, 6, '#ffd888'))
        return s.c[(k, g, bl)]
    def draw(s, c, t, d):
        k = t > s.cut; q = t - s.cut if k else t; dd = d - s.cut if k else s.cut; z = 1.0 + .08 * q / dd; cam(c, s.sky, .2, 0, 0, z); cam(c, s.t, .7, (60 if k else -60) - 30 * q, 0, z)
        im = s.b(1, (0, .8) if q < .9 else (0, -.3), .82 < q < .92, 0.) if k else s.b(0, (.8, .5) if q < .8 else (-.9, .7), .72 < q < .82, .35); cam(c, im, 1, 0, 26 if k else -20, z)
        if not k:
            for i in range(9): w = (q * .5 + i / 9) % 1; c.drawCircle(770 + math.sin(w * 7 + q) * 30 * w, 1230 - w * 620, 10 + 46 * w, fill('#fff3d8', .2 * (1 - w)))
        embers(c, t, 26, 3, '#fff0bc', up=26, size=3.6)
# ===================== 3 =====================
class C1:  # the declaration
    def __init__(s):
        s.sky = sky([(0, '#7c1420'), (900, '#d8392c'), (1600, '#f59a58')], glow=(540, 820, 520, '#ffb870', .8), streak=.5, streakcol='#ff8a58'); s.bl = soft(lambda c: [(shape(c, [(x, 1500), (x, y), (x + 170, y), (x + 170, 1500)], '#a82a2a'), shape(c, [(x - 20, y), (x + 85, y - 60), (x + 190, y)], '#8a1c24')) for x, y in ((-60, 900), (130, 1010), (800, 960), (960, 860))], 8)
        s.K = dict(skin='#c99a74', hair='#2a2222', browc='#332828', jaw=.78, chin=158, iris='#241510', face=[lambda c, f: shape(c, [(f * .8 - 17, 128), (f * .8 + 17, 128), (f * .8 + 12, 182, f * .8 + 1, 212), (f * .8 - 11, 182, f * .8 - 17, 128)], '#3a3030'), lambda c, f: shape(c, [(f - 42, 86), (f - 20, 74, f, 78), (f + 20, 74, f + 42, 84), (f, 88, f - 42, 86)], '#3a3030'), lambda c, f: (shape(c, [(-112, -168), (-104, -226), (0, -258, 104, -226), (112, -168)], '#c99a74'), shape(c, [(-120, -96), (-124, -200), (-90, -262, 6, -268), (96, -264, 124, -198), (120, -96), (106, -120), (100, -186), (60, -222, 10, -216), (-50, -222, -98, -180), (-106, -120)], '#2a2222')), lambda c, f: [line(c, f + q * 40, 52, f + q * 62, 84, 2.2, '#8a5c44') for q in (-1, 1)]]); s.c = {}
    def man(s, m, bl):
        if (m, bl) not in s.c:
            def f(c):
                c.translate(500, 1110); c.scale(1.5, 1.5); bust(c, '#e9d3a8', '#c2a273', '#f6e6c4', s.K['skin'], 158, 400, det=('pock',)); [c.drawCircle(4, 420 + i * 90, 9, fill('#8a6a44')) for i in range(3)]; portrait(c, s.K, (.3, -.1), bl, m, .3, -.1)
                shape(c, [(176, 620), (192, 620), (170, 190), (158, 190)], '#241018'); shape(c, [(112, 84), (206, 84), (212, 200), (106, 200)], '#3a1c26'); [line(c, 112, 100 + i * 17, 208, 100 + i * 17, 5, '#b9907a') for i in range(6)]; shape(c, [(98, 196), (220, 196), (212, 222), (106, 222)], '#241018'); side(c, -330, 330, '#ffcf8a', '#5a1020', .34, .48)
            s.c[(m, bl)] = drawn(f, tint=('#fff2e4', '#c98a7c'), rim=(9, 7, '#ffd0a0'))
        return s.c[(m, bl)]
    def draw(s, c, t, d):
        z = 1 + .07 * t / d; cam(c, s.sky, .2, 0, 0, z); cam(c, s.bl, .5, -20 * t, 0, z); c.save(); c.translate(0, -30); cloth(c, 90, 290, 960, 520, t * .7, ['#d2262a'], '#ffd23f', amp=.08); c.restore(); line(c, 86, 90, 86, 1500, 16, '#4a0f16'); m = [0, .5, .9, .3, .7, 0, .6, 1., .2, .5][int(t * 9) % 10]; cam(c, s.man(m, 1.4 < t < 1.5), 1, -14 * t / d, 0, z); embers(c, t, 24, 6, '#ffd890', up=50)
def crowd_back(c, x, y, s, up, cols, seed, hat=1):  # seen from behind
    a, b, sk, h1, h2 = cols; r = rng(seed); c.save(); c.translate(x, y); c.scale(s, s)
    if up: q = r.uniform(-14, 14); limb(c, [(84, 20), (134 + q, -90), (120 + q, -230)], 50, 34, a); fist(c, 120 + q, -256, 1.25, -90, sk)
    shape(c, [(-50, -10), (50, -10), (116, 26), (136, 210), (130, 460), (-130, 460), (-136, 210), (-116, 26)], a); shape(c, [(16, -10), (50, -10), (116, 26), (136, 210), (130, 460), (40, 460), (52, 180)], b); shape(c, [(-32, -70), (32, -70), (38, 4), (-38, 4)], sk); shape(c, [(-46, -160), (46, -160), (42, -52), (-42, -52)], '#1b1214')
    if hat: shape(c, [(0, -270), (74, -190, 172, -104), (0, -58, -172, -104), (-74, -190, 0, -270)], h1); shape(c, [(0, -270), (74, -190, 172, -104), (120, -84, 62, -80), (50, -180, 0, -270)], h2); [line(c, 0, -266, i * 36, -78 - abs(i) * 5, 1.8, h2, .6) for i in range(-3, 4)]
    c.restore()
class C2:  # half a million voices
    def __init__(s):
        s.sky = sky([(0, '#6e1019'), (700, '#d23a2a'), (1050, '#ffb56a')], glow=(540, 960, 420, '#ffe0a0', .9), streak=.5, streakcol='#ff8a50'); s.ray = rays(540, 960, 3.3, 6.1, 14, 3, '#ffc070')
        def city(c):
            r = rng(4); x = -90
            while x < 1170:
                w = r.uniform(90, 170); h = r.uniform(120, 330) * (1 + abs(x - 480) / 700); shape(c, [(x, 1200), (x, 1200 - h), (x + w, 1200 - h), (x + w, 1200)], '#a92e28'); shape(c, [(x + w * .6, 1200), (x + w * .6, 1200 - h), (x + w, 1200 - h), (x + w, 1200)], '#8a2022'); shape(c, [(x - 12, 1200 - h), (x + 14, 1160 - h), (x + w - 14, 1160 - h), (x + w + 12, 1200 - h)], '#7a1a20')
                for i in range(int(w / 38)):
                    for j in range(int(h / 74)): shape(c, [(x + 14 + i * 38, 1220 - h + j * 74), (x + 32 + i * 38, 1220 - h + j * 74), (x + 32 + i * 38, 1256 - h + j * 74), (x + 14 + i * 38, 1256 - h + j * 74)], '#ffb866' if r.random() < .6 else '#5a1018')
                x += w + r.uniform(4, 26)
            shape(c, [(360, 1230), (380, 1010), (700, 1010), (720, 1230)], '#5a0f18'); shape(c, [(560, 1010), (700, 1010), (720, 1230), (580, 1230)], '#430a12'); shape(c, [(344, 1010), (736, 1010), (736, 988), (344, 988)], '#ffd89a'); [shape(c, [(384 + i * 40, 1010), (404 + i * 40, 1050, 424 + i * 40, 1010)], '#ffcf4a' if i % 2 else '#d5232b') for i in range(8)]
        s.city = drawn(city); H_ = [('#f6cf90', '#c97f46'), ('#eab974', '#b96e3c'), ('#ffdfa4', '#d8924e')]
        def row(y, sc, n, a, b, sk, seed, up):
            def f(c):
                r = rng(seed)
                for i in range(n): u = r.random(); hh = H_[int(r.integers(0, 3))]; crowd_back(c, -40 + i * 1160 / (n - 1) + r.uniform(-14, 14), y + r.uniform(-22, 22) - (14 if up and u < .62 else 0), sc, up and u < .62, (a, b, sk, *hh), seed * 100 + i, r.random() < .93)
            return f
        s.rows = [[drawn(row(*q, u), rim=(4, 4, rc)) for u in (0, 1)] for q, rc in (((1240, .2, 24, '#8a2426', '#701a20', '#8a4028', 1), '#ffb070'), ((1310, .34, 15, '#701a22', '#56121a', '#8a4028', 2), '#ff9a60'), ((1430, .55, 10, '#4e101a', '#3a0b14', '#8a4028', 3), '#ff8a50'), ((1650, .95, 6, '#2c0a12', '#1e060d', '#7a3422', 4), '#ff7a44'))]
    def draw(s, c, t, d):
        k = ease(t, -.3, d); z = 1.1 - .08 * k; cam(c, s.sky, .3, 0, 0, z); putm(c, s.ray, 0, 0, 1, .3); cam(c, s.city, .6, 0, 10 * k, z); line(c, 410, 1010, 410, 430, 10, '#3a0a12'); cloth(c, 416, 430, 400, 264, t, ['#d5232b'], '#ffd23f', amp=.12)
        c.save(); c.translate(560, 996); c.scale(.5, .5); limb(c, [(24, -190), (90, -250), (130, -330)], 40, 28, '#f3dcb0'); fist(c, 134, -346, 1.1, -70, '#a8693f'); shape(c, [(-60, 0), (-52, -200), (-20, -226), (20, -226), (52, -200), (60, 0)], '#f3dcb0'); shape(c, [(14, -226), (52, -200), (60, 0), (20, 0)], '#c99a68'); shape(c, [(-26, -330), (26, -330), (24, -220), (-24, -220)], '#a8693f'); shape(c, [(-30, -344), (30, -344), (30, -300), (-30, -300)], '#2a1212'); c.restore()
        for i, r in enumerate(s.rows): u = (int(t * 5 + i * 1.7) % 4) < 2; cam(c, r[u], 1 + i * .5, 0, 10 + 16 * k, z)
        embers(c, t, 34, 8, '#ffd070', up=80)
class C3:  # the column marches in
    def __init__(s):
        s.sky = sky([(0, '#2c0c16'), (700, '#8a2220'), (1150, '#f07a3a')], glow=(760, 1080, 380, '#ffd27a', .9), streak=.6, streakcol='#d2502c'); s.m = mountains([(180, 780, 460), (760, 860, 420), (1150, 700, 420)], 1330, '#b8482c', '#5a1820', 31, 1, ('#ff9a50', 1000, 1330, .6)); s.g = drawn(lambda c: (gshape(c, [(-90, 1330), (400, 1300), (1170, 1340), (1170, 2010), (-90, 2010)], '#4a1318', '#14060c'), [line(c, r_, 1340 + (r_ % 7) * 6, r_ + 6, 1310 + (r_ % 5) * 6, 4, '#2c0a12') for r_ in range(-80, 1170, 16)]), rim=(0, 5, '#ffa050'))
        K = dict(shirt='#2a1016', shirt2='#1c0a10', pants='#22090f', skin='#5a2a20', hat=('steel', '#2a1016', '#1a080d'), pack='#1c0a10', boots='#120509')
        def sol(c, i): J = walk(i / 8, 104, 44, 22); n = J['neck']; person(c, J, K); c.save(); c.translate(n[0] - 6, n[1] + 60); c.rotate(-66); shape(c, [(-150, -10), (-60, -14), (40, -8), (250, -4), (250, 4), (40, 6), (-60, 10), (-150, 22)], '#12050a'); c.restore()
        s.w = cast(sol, 8, 560, 900, 260, 860, rim=(6, 4, '#ff9a4c'))
    def draw(s, c, t, d):
        z = 1.02; cam(c, s.sky, .2, 0, 0, z); c.drawCircle(760, 1060, 130, fill('#ffe2a0')); cam(c, s.m, .5, 20 - 14 * t, 0, z); k = int(t * 12)
        for i in range(8): x = -560 + i * 215 + k * 15.5; c.save(); c.translate(x, 1420 + (i % 2) * 14); c.drawImage(s.w[(k + i * 3) % 8], -260, -860, S_LIN); c.restore()
        cam(c, s.g, 1, 0, 90, z); toonmist(c, t, 1500, '#ff9a5a'); embers(c, t, 40, 9, '#ffb050', up=110)
def toonmist(c, t, y, h, a=.1):
    for i in range(7): x = -100 + (i * 210 + t * 46) % 1400; c.drawOval(skia.Rect.MakeXYWH(x - 220, y - 40 + (i % 3) * 30, 440, 90), skia.Paint(AntiAlias=True, Color=col(h, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 26)))
# ===================== 4 =====================
class D1:  # supplies rain on the fortress
    P = dict(g1='#c2a878', g2='#5c4a4a', g3='#dcc48e', water='#e9c9b8', light='#fbe6b8', strip='#dcc595', dark='#4c3c48', b1='#9a855e', b2='#5e4c44', btop='#c4aa78', bag='#b39a6c', lamp='#ffd27a', tent='#8a7a68')
    def __init__(s):
        s.sky = sky([(0, '#5b5482'), (520, '#b596a8'), (960, '#ffd9ac')], glow=(260, 860, 420, '#fff0c8', .9), streak=.45, streakcol='#ffe6cf'); s.m0 = mountains([(200, 560, 440), (640, 600, 400), (1040, 500, 420)], 1030, '#dcb4a8', '#9886ae', 41, -1, ('#ffdcb8', 700, 1020, .8)); s.m1 = mountains([(-30, 430, 420), (330, 770, 300), (760, 800, 300), (1110, 420, 440)], 1050, '#e0b094', '#5e4f7e', 44, -1, ('#ecc4ac', 800, 1050, .7), trees=9); s.fort = drawn(lambda c: fort(c, s.P)); s.f = mistband(1000, 60, '#ffe9cc', .8, 5); s.ray = rays(240, 800, -.4, 1.5, 11, 9, '#ffdcae')
        r = rng(12); s.ch = [(r.uniform(-40, 1120), r.uniform(-900, 900), r.uniform(.28, 1.15), k) for k in range(26)]; s.ch.sort(key=lambda q: q[2])
    def draw(s, c, t, d):
        z = 1 + .08 * t / d; cam(c, s.sky, .2, 0, 0, z); cam(c, s.m0, .5, 0, 0, z); cam(c, s.f, .6, 20 * t, 0, z); cam(c, s.m1, .8, 0, 0, z); cam(c, s.fort, 1, 0, 0, z); putm(c, s.ray, 0, 0, 1, .34)
        line(c, 676, 1100, 676, 1010, 4, '#3a2f3a'); cloth(c, 678, 1010, 66, 42, t, ['#2f4b8c', '#f4ead2', '#c43a36'], seg=18)
        for x, y, q, k in s.ch:
            if q < .75: chute(c, x + 14 * math.sin(t + k), y + t * 90 * q + 160, q, t, '#fff6e2', '#c9a8a0', k)
        dakota(c, -560 + 430 * t, 600 - 14 * t, .5, '#8f8894', '#565066', '#ffe9c8', t + .3, -2); dakota(c, -260 + 540 * t, 440 - 20 * t, 1.02, '#a59ca2', '#5c5468', '#fff0d2', t, -3)
        for x, y, q, k in s.ch:
            if q >= .75: chute(c, x + 20 * math.sin(t + k), y + t * 130 * q - 100, q, t, '#fff6e2', '#c9a8a0', k)
class D2:  # so sure of themselves
    def __init__(s):
        s.sky = sky([(0, '#3a2c36'), (1920, '#1a1218')]); s.map = drawn(lambda c: ([shape(c, [(120, 240), (930, 200), (960, 900), (100, 930)], '#c9b184'), shape(c, [(120, 240), (930, 200), (932, 232), (121, 270)], '#b09768')], [line(c, 180 + i * 130, 260, 170 + i * 136, 900, 2, '#8a7450', .6) for i in range(6)], [line(c, 120, 330 + i * 110, 950, 305 + i * 112, 2, '#8a7450', .6) for i in range(6)], [c.drawPath(ring(420, 520, 60 + k * 42, k), skia.Paint(AntiAlias=True, Color=col('#7a5c3a', .8), Style=skia.Paint.kStroke_Style, StrokeWidth=3)) for k in range(5)], [c.drawPath(ring(780, 660, 40 + k * 36, k + 9), skia.Paint(AntiAlias=True, Color=col('#7a5c3a', .8), Style=skia.Paint.kStroke_Style, StrokeWidth=3)) for k in range(4)], shape(c, [(590, 480), (640, 430), (690, 480), (640, 530)], '#c43a36'), text(c, 'IMPOSSIBLE', 560, 400, 110, '#b03028', track=6)), rim=(0, 0, '#ffffff')); s.map = soft(lambda c: c.drawImage(s.map, -M, -M), 3.2)
        s.K = dict(skin='#d9a682', hair='#5a4a3c', browc='#4a3a2c', iris='#56707c', smirk=4, chin=170, jaw=1.0, face=[lambda c, f: shape(c, [(f - 46, 80), (f, 66, f + 46, 78), (f, 82, f - 46, 80)], '#5a4a3c'), lambda c, f: line(c, f + 48, 78, f + 66, 58, 3, '#8a5c48')]); s.c = {}
    def man(s, g, b, tu):
        if (g, b, tu) not in s.c:
            def f(c):
                c.translate(500, 1090); c.scale(1.5, 1.5); bust(c, '#8a7a56', '#5e5240', '#a08e66', s.K['skin'], 168, 420, det=('btn', 'pock', 'ep')); [shape(c, [(-240 + i * 46, 412), (-200 + i * 46, 412), (-200 + i * 46, 434), (-240 + i * 46, 434)], h) for i, h in enumerate(('#c43a36', '#e9c45a', '#3f5c8c'))]; portrait(c, s.K, g, b, 0, tu, .2)
                shape(c, [(-118, -190), (118, -190), (113, -110), (-113, -110)], '#1a0d10', .3); shape(c, [(-134, -322), (0, -340, 134, -322), (138, -160), (-138, -160)], '#a33a34'); shape(c, [(-134, -322), (0, -340, 134, -322), (0, -304, -134, -322)], '#c25a48'); shape(c, [(50, -312), (134, -322), (138, -160), (52, -160)], '#7c2a2c'); shape(c, [(-142, -204), (0, -190, 142, -204), (142, -154), (-142, -154)], '#2f3852'); [shape(c, [(-142, -198 + k), (0, -184 + k, 142, -198 + k), (142, -190 + k), (0, -176 + k, -142, -190 + k)], '#e9c45a') for k in (0, 16)]; shape(c, [(-20, -268), (0, -286), (20, -268), (16, -238), (0, -226), (-16, -238)], '#e9c45a'); shape(c, [(-10, -264), (0, -274), (10, -264), (8, -244), (0, -238), (-8, -244)], '#8a6420'); shape(c, [(-134, -160), (0, -142, 134, -160), (158, -122, 104, -106), (0, -84, -104, -106), (-158, -122, -134, -160)], '#1d2233'); shape(c, [(-122, -148), (0, -130, 122, -148), (104, -132, 0, -120), (-104, -132, -122, -148)], '#4a5470'); side(c, 330, -330, '#ffca7a', '#1a0c1c', .36, .62)
            s.c[(g, b, tu)] = drawn(f, tint=('#fff0d4', '#8c7470'), rim=(-9, 8, '#ffd08a'))
        return s.c[(g, b, tu)]
    def draw(s, c, t, d):
        z = 1 + .08 * t / d; cam(c, s.sky, .1); cam(c, s.map, .6, -10 * t, 0, z); x = 860 + math.sin(t * 1.3) * 16; line(c, 880, -100, x, 170, 5, '#0f0a0e'); shape(c, [(x - 90, 240), (x - 40, 160), (x + 40, 160), (x + 90, 240)], '#2a1c22'); c.drawOval(skia.Rect.MakeXYWH(x - 78, 226, 156, 28), fill('#fff0b8')); glow(c, x, 250, 900, '#ffb860', .5); g = [((.8, -.3), .4), ((-.6, .1), -.2)][t > d * .5]; cam(c, s.man(g[0], any(q < t < q + .1 for q in (.8, d * .5 - .05)), g[1]), 1, 0, 0, z)
        for i in range(12): w = (t * .33 + i / 12) % 1; c.drawCircle(270 + math.sin(w * 8 + t) * 44 * w, 1330 - w * 900, 12 + 62 * w, fill('#f3dcc0', .15 * (1 - w)))
def ring(x, y, r, s):
    g = rng(s); p = skia.Path(); n = 14; R = [r * g.uniform(.86, 1.14) for _ in range(n)]; q = [(x + math.cos(i * 2 * math.pi / n) * R[i], y + math.sin(i * 2 * math.pi / n) * R[i] * .8) for i in range(n)]; p.moveTo((q[-1][0] + q[0][0]) / 2, (q[-1][1] + q[0][1]) / 2)
    for i in range(n): b = q[(i + 1) % n]; p.quadTo(*q[i], (q[i][0] + b[0]) / 2, (q[i][1] + b[1]) / 2)
    return p
class D3:  # what the binoculars missed
    def __init__(s):
        s.sky = sky([(0, '#6a5e90'), (900, '#e9b8a4')], streak=.4, streakcol='#fff0dc'); s.m = mountains([(150, 520, 560), (620, 420, 620), (1010, 600, 520)], 1500, '#c9a08e', '#6a5684', 52, -1, ('#e9c4ac', 1100, 1500, .6), trees=15); s.j = drawn(lambda c: [tree(c, x, y, h, '#4a3a58', ('#3c3454', '#564a70', '#75658a'), int(x) + 200) for x, y, h in ((-20, 1500, 520), (190, 1540, 460), (400, 1560, 420), (640, 1560, 440), (860, 1540, 480), (1080, 1500, 540))])
        s.K = dict(VM, skin='#b98660'); s.hid = drawn(lambda c: [(c.save(), c.translate(x, y), c.scale(q, q), person(c, dict(walk(ph), ha=6), s.K), c.restore()) for x, y, q, ph in ((470, 1040, .26, .1), (560, 1000, .26, .4), (650, 962, .26, .7), (380, 1078, .26, .9))], haze=('#6a5684', .35)); s.lens = drawn(lens)
    def draw(s, c, t, d):
        x = 160 * math.cos(ease(t, 0, d * .75) * math.pi); y = 20 * math.sin(t * 2.1); z = 1.25 + .5 * ease(t, d * .55, d * .75); cam(c, s.sky, .3, x, y, z); cam(c, s.m, 1, x, y, z)
        if t > d * .4: cam(c, s.hid, 1, x + 8 * t, y - 4 * t, z)
        cam(c, s.j, 1.3, x, y + 90, z); putm(c, s.lens, x * .05, y * .3, 1.0, 1, skia.BlendMode.kSrcOver)
def lens(c):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-90, -90, 1170, 2010)); q = skia.Path(); q.addCircle(330, 900, 440); q2 = skia.Path(); q2.addCircle(750, 900, 440); u = skia.Op(q, q2, skia.PathOp.kUnion_PathOp); p = skia.Op(p, u, skia.PathOp.kDifference_PathOp); c.drawPath(p, fill('#0c080f')); c.drawPath(u, skia.Paint(AntiAlias=True, Color=col('#0c080f', .7), Style=skia.Paint.kStroke_Style, StrokeWidth=46, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22)))
    [line(c, 540 + i * 40, 900 - (20 if i % 2 else 34), 540 + i * 40, 900, 3, '#2a1c30', .8) for i in range(-7, 8)]; line(c, 250, 900, 830, 900, 3, '#2a1c30', .8)
# ===================== 5 =====================
def haul(i, n=6):  # six drawings of one heave: reach, brace, pull, pull, step, recover
    k = [0, .35, 1, 1, .7, .25][i]; hip = (lerp(-6, 34, k), lerp(-318, -282, k)); neck = (hip[0] + lerp(96, 168, k), hip[1] - lerp(186, 128, k)); fx = [150, 150, 150, 128, 190, 176][i]; fy = [0, 0, 0, 0, -36, -8][i]; bx = [-150, -160, -176, -176, -150, -140][i]
    J = dict(hip=hip, neck=neck, ha=lerp(14, 40, k), na=(bx, -9), nf=[10, 6, 24, 26, 30, 20][i], fa=(fx, fy - 9), ff=-6); S0 = (lerp(hip[0], neck[0], .88), lerp(hip[1], neck[1], .88)); J['nk'] = ik(hip, J['na'], 172, 168, -1); J['fk'] = ik(hip, J['fa'], 172, 168, -1); J['nh'] = (S0[0] + 58, S0[1] + 26); J['fh'] = (S0[0] + 96, S0[1] + 14); J['ne'] = ik(S0, J['nh'], 90, 88, 1); J['fe'] = ik(S0, J['fh'], 90, 88, 1); return J
def gun(c, x, y, s, a, b, w, l, ang=0, recoil=0):  # 105 mm howitzer
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(40, -130), (80, -70), (-360, 12), (-392, -10)], b); shape(c, [(-392, -10), (-360, 12), (-400, 40), (-420, 20)], w)
    c.save(); c.translate(60, -190); c.rotate(-20 + ang); c.translate(-recoil, 0); shape(c, [(-120, -34), (60, -34), (60, 30), (-120, 26)], b); shape(c, [(20, -24), (400, -15), (400, 15), (20, 22)], a); shape(c, [(20, 4), (400, 4), (400, 15), (20, 22)], b); shape(c, [(394, -24), (446, -24), (446, 24), (394, 24)], a); shape(c, [(-40, 30), (230, 22), (230, 40), (-40, 50)], w); line(c, 24, -20, 396, -11, 3, l, .8); c.restore()
    shape(c, [(70, -330), (132, -352), (178, -62), (112, -56)], a); shape(c, [(112, -346), (132, -352), (178, -62), (152, -60)], b); c.drawCircle(76, -100, 106, fill(w)); c.drawCircle(76, -100, 84, fill(b)); [line(c, 76 + math.cos(i * math.pi / 4) * 20, -100 + math.sin(i * math.pi / 4) * 20, 76 + math.cos(i * math.pi / 4) * 90, -100 + math.sin(i * math.pi / 4) * 90, 14, a) for i in range(8)]; c.drawCircle(76, -100, 28, fill(a)); c.drawCircle(76, -100, 12, fill(w)); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-26, -202, 204, 204), 200, 80); c.drawPath(p, skia.Paint(AntiAlias=True, Color=col(l, .7), Style=skia.Paint.kStroke_Style, StrokeWidth=5)); c.restore()
class E1:  # the guns go up by hand
    def __init__(s):
        s.sky = sky([(0, '#081230'), (700, '#1b3f70'), (1300, '#5a92ac')], glow=(780, 520, 420, '#cfeaf0', .7), streak=.35, streakcol='#8fc0d4'); s.m = mountains([(120, 700, 480), (600, 820, 380), (1000, 560, 480)], 1400, '#5f97b4', '#1f4470', 61, 1, ('#7fb2c4', 1000, 1400, .7), trees=9); s.f = mistband(1230, 130, '#a9d4de', .6, 6); s.ray = rays(780, 520, 1.0, 2.4, 12, 6, '#a9d8e6')
        s.tr = drawn(lambda c: [tree(c, x, y, h, '#123052', ('#10294a', '#1a3e64', '#2a5a80'), int(x) + 99) for x, y, h in ((60, 1500, 900), (330, 1380, 760), (1010, 1120, 800))]); s.sl = drawn(slope, rim=(-3, 6, '#5fa0bc')); kits = [dict(VM, shirt='#3f7a80', pants='#28506a', skin='#c0906c', hat=('pith', '#9cb078', '#6c8258'), belt='#d8c48c'), dict(VM, shirt='#35687c', pants='#224562', skin='#ad7c5a', hat=('pith', '#86a06c', '#5c7450'), belt='#b86a4a')]
        s.men = [cast(lambda c, i, q=q: person(c, haul(i), q, 'grit' if i in (2, 3) else 'line'), 6, 640, 760, 240, 700, tint=('#ffffff', '#86a4c8'), rim=(-6, 5, '#e2f6f4')) for q in kits]; s.gun = drawn(lambda c: gun(c, 460, 440, 1, '#4a6a78', '#2c4656', '#16283a', '#d8f0f2', 8), 1000, 520, 0, 0, rim=(-5, 5, '#d8f0f2'))
        s.fg = soft(lambda c: [blade(c, x, 2000, -1.57 + .3 * math.sin(x), 200 + (x * 13) % 160, 22, '#030916', .15) for x in range(-60, 1170, 38)] + [clump(c, -40 + i * 60, 60 + i * 20, 170, 40 + i, ('#050e22', '#071430', '#0b1c3e'), 8) for i in range(2)], 8)
    def draw(s, c, t, d):
        z = 1.02 + .05 * t / d; x = -20 * t / d; cam(c, s.sky, .2, x, 0, z); c.drawCircle(780, 520, 104, fill('#f2fbf4')); [c.drawCircle(780 + a, 520 + b, r, fill('#d5e6e2')) for a, b, r in ((-30, -20, 22), (26, 30, 15), (34, -34, 11))]; cam(c, s.m, .5, x, 0, z); cam(c, s.f, .6, 20 * t - 40, 0, z); cam(c, s.tr, .9, x, 0, z); putm(c, s.ray, 0, 0, 1, .3); cam(c, s.sl, 1, 0, 0, z)
        b = int(t / 1.0); u = t - b; i = [0, 1, 2, 3, 4, 5][min(5, int(u * 7))] if u < .86 else 0; pull = b + ease(u, .28, .6); ox = -40 + pull * 26; an = math.atan2(-430, 1260); g = lambda q: 1660 + (q + 90) * math.tan(an)
        gx = 90 + ox; P_ = [(gx + 130, g(gx) - 210)]; men = [(q + ox, .66, j) for j, q in enumerate((370, 510, 650, 790))]; J = haul(i); [P_.append((mx + (J['nh'][0]) * sc, g(mx) + (J['nh'][1] + 4) * sc + 8)) for mx, sc, _ in men]; P_.append((1250, g(1250) - 300))
        for a, e in zip(P_, P_[1:]): line(c, *a, *e, 9, '#e0c98c'); line(c, a[0], a[1] + 3, e[0], e[1] + 3, 3, '#8a7448')
        c.save(); c.translate(gx, g(gx) + 6); c.rotate(math.degrees(an)); c.scale(.84, .84); c.drawImage(s.gun, -460 - 76, -440, S_LIN); c.restore()
        for mx, sc, j in men[::-1]: c.save(); c.translate(mx, g(mx) + 8); c.scale(sc, sc); c.drawImage(s.men[j % 2][(i + (j % 2)) % 6 if i in (0, 5) else i], -240, -700, S_LIN); c.restore()
        cam(c, s.fg, 2, x, 0, z); embers(c, t, 22, 5, '#d8ffb8', y0=700, up=14, size=4)
def slope(c):
    gshape(c, [(-90, 1660), (200, 1555), (620, 1420), (1170, 1230), (1170, 2010), (-90, 2010)], '#1c4468', '#050c1e', 1230, 1950); r = rng(3)
    for i in range(60): x = r.uniform(-90, 1170); y = 1660 - (x + 90) * .3413 + r.uniform(20, 420); w = r.uniform(14, 60); shape(c, [(x - w, y), (x - w * .4, y - w * .5), (x + w * .5, y - w * .45), (x + w, y)], '#2a5a80' if y < 1660 - (x + 90) * .3413 + 160 else '#12304e', .7)
    for i in range(46): x = r.uniform(-90, 1170); y = 1664 - (x + 90) * .3413; [blade(c, x, y + 8, -1.57 + k * .4, r.uniform(30, 70), 5, '#2a6284', .1) for k in (-1, 0, 1)]
class E2:  # faces on the rope
    def __init__(s):
        s.sky = sky([(0, '#0a1838'), (1920, '#1d4468')], glow=(300, 760, 620, '#e8a050', .45)); s.j = soft(lambda c: [tree(c, x, 1700, 1500, '#0c2244', ('#0a1c3a', '#123054', '#1c4670'), x) for x in (120, 620, 1040)], 10)
        ks = [dict(skin='#c6936c', jaw=.92, iris='#241510'), dict(skin='#ab7852', jaw=.98, chin=170), dict(skin='#b98660', jaw=.86)]; s.m = []
        def pull(c, i, K, sh): c.translate(330, 620); c.rotate(12 + 5 * i); bust(c, sh, mix(sh, '#000000', .3), mix(sh, '#ffffff', .12), K['skin'], 160, 320, det=('pock', 'btn')); portrait(c, K, (.6, .5 - i * .5), i == 1 and K['jaw'] > .95, 0, .75, .7, kind='grit'); [shape(c, [(x, y), (x + 7, y + 16, x, y + 24), (x - 7, y + 16, x, y)], '#dff4f4') for x, y in ((-86, -20 + i * 30), (88, 30 + i * 24), (-60, 80))]; shape(c, [(-128, -170), (-138, -300, 0, -312), (138, -300, 128, -170), (0, -136, -128, -170)], '#a4b47c'); shape(c, [(-128, -170), (-138, -300, -20, -312), (-90, -230, -76, -152)], '#6f8458'); shape(c, [(-190, -158), (0, -118, 190, -158), (150, -188), (0, -148, -150, -188)], '#87996a'); [line(c, q * 40, -306 + abs(q) * 14, q * 46, -160 - abs(q) * 5, 1.8, '#5c7048', .7) for q in (-2, -1, 1, 2)]; [shape(c, [(q, -168), (q + 34, -214 - (q % 3) * 14), (q + 52, -160)], '#5f7c4c') for q in (-120, -70, 30, 78)]; side(c, -260, 280, '#ffb45a', '#0a1a3c', .4, .55)
        s.m = [[drawn(lambda c, i=i: pull(c, i, K, sh), 760, 2600, tint=('#fff2e0', '#7f98b8'), rim=(6, 5, '#ffc27a')) for i in (0, 1)] for K, sh in zip(ks, ('#3f7a80', '#35687c', '#4a8488'))]; s.h = [drawn(lambda c, i=i: [fist(c, 160, 160, 5, -24, q) for q in ('#c6936c',)], 330, 330, 0, 0, rim=(6, 5, '#ffc27a')) for i in (0, 1)]
    def draw(s, c, t, d):
        b = int(t / .8); u = t - b * .8; i = int(.2 < u < .62); k = ease(u, .12, .3) * (1 - ease(u, .55, .8)); cam(c, s.sky, .1); cam(c, s.j, .5, -30 * t, 0, 1.1); sh = math.sin(t * 60) * 3 * k
        for (x, y, z), m in zip(((640, -130, .74), (350, 50, .94), (20, 270, 1.16)), s.m): c.save(); c.translate(x - 200 + 36 * k + sh, y + 14 * k); c.scale(z, z); c.drawImage(m[i], 0, 0, S_LIN); c.restore()
        a, e = (-60, 1960 + 14 * k), (1140, 1090 + 6 * k); line(c, *a, *e, 40, '#a88a54'); line(c, a[0], a[1] - 8, e[0], e[1] - 8, 20, '#e0c98c')
        for q in range(44): x = lerp(a[0], e[0], (q + pullf(t)) / 44); y = lerp(a[1], e[1], (q + pullf(t)) / 44); line(c, x - 12, y - 14, x + 14, y + 16, 4, '#7c6238')
        for q in (.3, .47, .68, .84): c.drawImage(s.h[i], lerp(a[0], e[0], q) - 165 + 30 * k, lerp(a[1], e[1], q) - 165 - 18 * k, S_LIN)
        glow(c, 160, 1300, 760, '#ffa040', .3 + .05 * math.sin(t * 13)); embers(c, t, 26, 3, '#ffc870', up=70)
def pullf(t): return -(int(t / .8) + ease(t % .8, .12, .3)) * .9
# ===================== 6 =====================
class F1:  # out of the mountain
    def __init__(s):
        s.sky = sky([(0, '#1c0d1c'), (700, '#6a201f'), (1100, '#e0602c')], glow=(840, 1040, 380, '#ffb04a', .7), streak=.5, streakcol='#e0622c'); s.m = mountains([(560, 760, 380), (1000, 640, 460)], 1300, '#b04a2c', '#4a1820', 71, -1, ('#f08a40', 1000, 1300, .6)); s.v = drawn(lambda c: fort(c, F2.P, 1180))
        def cave(c): p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-90, -90, 1170, 2010)); q = skia.Path(); q.addPoly([skia.Point(*v) for v in ((250, 1500), (300, 1010), (420, 700), (640, 560), (860, 520), (1180, 640), (1180, 1500))], True); c.drawPath(skia.Op(p, q, skia.PathOp.kDifference_PathOp), fill('#1a0c14')); r = rng(5); [shape(c, [(x, y), (x + r.uniform(40, 130), y + r.uniform(-60, 20)), (x + r.uniform(30, 110), y + r.uniform(40, 140))], '#2c121a', .8) for x, y in zip(r.uniform(-90, 1000, 40), np.r_[r.uniform(-90, 480, 24), r.uniform(1540, 1900, 16)])]
        s.cave = drawn(cave, rim=(-7, -5, '#e0622c')); s.gr = drawn(lambda c: (gshape(c, [(-90, 1560), (500, 1530), (1170, 1580), (1170, 2010), (-90, 2010)], '#3a161a', '#0e060c'), [shape(c, [(60 + i * 60, 1640 + (i % 2) * 20), (100 + i * 60, 1626 + (i % 2) * 20), (150 + i * 60, 1640 + (i % 2) * 20)], '#54221f') for i in range(16)]), rim=(-2, 5, '#c8542c'))
        K = dict(VM, shirt='#5a3a34', pants='#3c2226', hat=('pith', '#8a6a48', '#5c4032'), skin='#b07850'); 
        def crew(c, i): h = [(-6, -300), (-20, -250)][i]; n = (h[0] + 40, h[1] - [200, 170][i]); J = dict(hip=h, neck=n, ha=[0, 24][i], na=(-60, -9), fa=(70, -9)); J['nk'] = ik(h, J['na'], 172, 168, -1); J['fk'] = ik(h, J['fa'], 172, 168, -1); e = (n[0] - 10, n[1] - 74); J['nh'] = e; J['fh'] = (n[0] + 10, n[1] - 80); S0 = (n[0], n[1] + 24); J['ne'] = ik(S0, J['nh'], 90, 88, 1); J['fe'] = ik(S0, J['fh'], 90, 88, 1); person(c, J, K, ['line', 'grit'][i], i)
        s.crew = cast(crew, 2, 560, 760, 260, 700, rim=(-6, 4, '#ff9a4c')); s.G = {r: drawn(lambda c, r=r: gun(c, 460, 560, 1.0, '#5c4440', '#38262a', '#1c1016', '#ffb060', 12, r), 1060, 640, 0, 0, rim=(-5, 5, '#ff9a4c')) for r in (0, 60, 110)}; s.shots = [.55, 1.65, 2.75, 3.85]
    def draw(s, c, t, d):
        q = min([t - x for x in s.shots if t >= x] or [9]); sh = 16 * (1 - q / .35) * (1 if int(q * 40) % 2 else -1) if q < .35 else 0; c.save(); c.translate(sh, sh * .5); z = 1.03 + .04 * t / d; cam(c, s.sky, .2, 0, 0, z); cam(c, s.m, .5, 0, 0, z); cam(c, s.v, .7, 60, 60, .9)
        for i, x in enumerate(s.shots): explode(c, 700 + (i * 137) % 330, 1290 + (i * 53) % 70, .26, t - x - .45, i + 3)
        cam(c, s.cave, 1, 0, 0, z); cam(c, s.gr, 1, 0, 0, z); r = 110 if q < .08 else 60 if q < .22 else 0; i = int(q < .5 or any(0 < x - t < .25 for x in s.shots))
        for x, y in ((90, 1610), (330, 1600)): c.drawImage(s.crew[i], x - 260, y - 700, S_LIN)
        c.drawImage(s.G[r], 60, 1640 - 560, S_LIN)
        mx, my = 60 + 60 + 460 + 440, 1640 - 310
        if q < .16: burst(c, mx + 50, my, 330 - 900 * q, int(q * 24), ['#f0641e', '#ffb02e', '#fffbe0']); shape(c, [(mx - 20, my - 26), (mx + 420, my - 150), (mx + 330, my), (mx + 420, my + 90), (mx - 20, my + 26)], '#ffd060')
        if q < .8: glow(c, mx, my, 1300, '#ff8a30', .7 * (1 - q / .8), skia.BlendMode.kPlus); e = 1 - (1 - q / .8) ** 2; toon(c, mx + 60 + 160 * e, my - 40 * e, 60 + 130 * e, 5, ('#4a2020', '#7a3428', '#b85a34'), 8) if q > .1 else None
        c.restore(); embers(c, t, 40, 4, '#ffb050', up=140)
class F2:  # the valley burns
    P = dict(g1='#a8502c', g2='#2c1016', g3='#c8683a', water='#ff9a4a', light='#ffb060', strip='#c26a3a', dark='#2a1016', b1='#6a3226', b2='#32141a', btop='#8a4630', bag='#7a3c2a', lamp='#ffd27a', tent='#5a2a22')
    def __init__(s):
        s.sky = sky([(0, '#170b18'), (600, '#5e1c20'), (980, '#f07a30')], glow=(540, 1000, 480, '#ffb850', .7), streak=.6, streakcol='#e0622c'); s.m = mountains([(180, 520, 440), (620, 620, 380), (1040, 470, 440)], 1040, '#b84c2a', '#5a1a20', 81, 1, ('#f08a3c', 760, 1030, .6), trees=9); s.m2 = mountains([(-60, 420, 380), (1150, 380, 400)], 1060, '#8a2e22', '#28101a', 84, 1, None, trees=13); s.f = drawn(lambda c: fort(c, s.P)); s.wr = drawn(lambda c: dakota(c, 420, 200, .8, '#4a2420', '#1c0c12', '#ff9a4c', 0, 11), 860, 420, 0, 0, rim=(-5, -5, '#ffb050'))
        r = rng(6); s.hits = [(r.uniform(80, 1000), r.uniform(1090, 1560), .15 + i * .24) for i in range(16)]; s.hits[1] = (560, 1330, .5)
    def draw(s, c, t, d):
        n = [t - q for _, _, q in s.hits if 0 <= t - q < .3]; sh = 12 * (1 - n[-1] / .3) * (1 if int(t * 34) % 2 else -1) if n else 0; c.save(); c.translate(sh, sh * .6); z = 1.03 + .06 * t / d; cam(c, s.sky, .2, 0, 0, z); cam(c, s.m, .5, 0, 0, z)
        for i in range(12):
            q = (t * 1.7 + i * .37) % 2.2
            if q < .12: x, y = 90 + (i * 173) % 930, 690 + (i * 71) % 200; burst(c, x, y, 40, i, ['#ffcf5a', '#fffbe0']); glow(c, x, y, 240, '#ff9a3a', .6)
        cam(c, s.m2, .8, 0, 0, z); cam(c, s.f, 1, 0, 0, z); c.drawImage(s.wr, 330, 1220, S_LIN); toon(c, 640 + 10 * math.sin(t * 9), 1330, 54 + 8 * math.sin(t * 17), int(t * 10), ('#b5301a', '#f0641e', '#ffcf5a'), 7)
        for x, y, q in sorted(s.hits, key=lambda h: h[1]):
            u = t - q
            if -.4 < u < 0: v = 1 + u / .4; [c.drawCircle(lerp(x + 420 * (1 if x < 540 else -1), x, v - k * .03), lerp(500, y, (v - k * .03) ** 2), 7 - k, fill('#ffeeb0', 1 - k * .18)) for k in range(5)]
            explode(c, x, y, .3 + .75 * (y - 1050) / 520, u, int(q * 100))
        c.restore(); embers(c, t, 60, 4, '#ffb050', up=170, size=5)
# ===================== 7 =====================
class G1:  # the trenches creep closer
    def __init__(s):
        s.sky = sky([(0, '#5a5f4e'), (1920, '#3c4238')], glow=(540, 700, 620, '#8a8c6c', .7)); r = rng(5); s.g = drawn(lambda c: ([shape(c, [(x - w, y), (x, y - w * .4, x + w, y), (x, y + w * .4, x - w, y)], h, .5) for x, y, w, h in zip(r.uniform(-90, 1170, 60), r.uniform(-90, 2010, 60), r.uniform(40, 200, 60), ['#6c7058', '#474d40', '#7a7a5c'] * 20)], [(c.drawOval(skia.Rect.MakeXYWH(x - w, y - w * .7, 2 * w, 1.4 * w), fill('#2c312b')), c.drawOval(skia.Rect.MakeXYWH(x - w * .8, y - w * .5, 1.6 * w, 1.05 * w), fill('#7f95a0'))) for x, y, w in ((180, 520, 60), (880, 1180, 74), (300, 1500, 90), (820, 380, 46), (560, 1250, 40))]))
        s.ob = drawn(lambda c: ([shape(c, [(540 + math.cos(a) * R, 640 + math.sin(a) * R * .8) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], h) for R, h in ((240, '#2f352c'), (216, '#8a8258'), (180, '#6a6648'))], [c.drawOval(skia.Rect.MakeXYWH(540 + math.cos(a) * 200 - 18, 640 + math.sin(a) * 160 - 12, 36, 24), fill('#a89c6c' if i % 2 else '#8a7e54')) for i, a in enumerate(np.linspace(0, 2 * math.pi, 41)[:-1])], bunker(c, 540, 690, .62, dict(b1='#7a7250', b2='#4a4636', btop='#a09468', bag='#968a5e', dark='#2a2c24', lamp='#ffd27a')))); s.T = [[(60, 2000), (150, 1760), (40, 1590), (210, 1420), (110, 1240), (270, 1100), (220, 960), (350, 860), (380, 780)], [(1040, 2000), (930, 1800), (1060, 1620), (900, 1460), (1010, 1290), (840, 1150), (900, 990), (740, 880), (690, 800)], [(560, 2010), (640, 1880), (500, 1740), (620, 1600), (480, 1470), (600, 1340), (500, 1180), (570, 1040), (540, 900)]]
    def draw(s, c, t, d):
        z = 1.12 - .1 * t / d; c.save(); c.translate(540, 960); c.scale(z, z); c.rotate(-3 + 2 * t / d); c.translate(-540, -960); put(c, s.sky); put(c, s.g); k = ease(t, -.3, d * .9)
        for T in s.T:
            n = k * (len(T) - 1); P_ = T[:int(n) + 1] + ([(lerp(T[int(n)][0], T[int(n) + 1][0], n % 1), lerp(T[int(n)][1], T[int(n) + 1][1], n % 1))] if n < len(T) - 1 else [])
            for w, h, o in ((64, '#8f8a62', -9), (52, '#23271f', 0), (34, '#4c4838', 8)):
                for a, b in zip(P_, P_[1:]): line(c, a[0], a[1] + o, b[0], b[1] + o, w, h); c.drawCircle(b[0], b[1] + o, w / 2, fill(h))
            L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(P_, P_[1:])]
            for j in range(16):
                q = L[-1] - 50 - j * 74 - 20 * math.sin(t * 6 + j)
                if q > 0: i = max(m for m in range(len(L)) if L[m] <= q); f = (q - L[i]) / max(1, L[i + 1] - L[i]) if i + 1 < len(L) else 0; b = P_[min(i + 1, len(P_) - 1)]; x, y = lerp(P_[i][0], b[0], f), lerp(P_[i][1], b[1], f); c.drawCircle(x + 5, y + 9, 15, fill('#14170f')); c.drawCircle(x, y, 15, fill('#a7a06a')); c.drawCircle(x - 3, y - 3, 8, fill('#c4bc84'))
        put(c, s.ob); c.restore(); rain(c, t, 200, a=.45)
class G2:  # day after day
    def __init__(s):
        s.sky = sky([(0, '#2f3e44'), (900, '#7c8f8a'), (1500, '#97a393')], streak=.5, streakcol='#b4c0b0'); s.m = mountains([(200, 800, 420), (840, 760, 460)], 1300, '#8a9a8c', '#5c6f6c', 91, 1, ('#97a393', 900, 1300, .8))
        def tr(c): shape(c, [(-90, 1140), (230, 1110), (330, 1380), (260, 2010), (-90, 2010)], '#3e3d33'); shape(c, [(1170, 1100), (850, 1130), (770, 1390), (860, 2010), (1170, 2010)], '#34342d'); [shape(c, [(-90 + i * 66, 1150 - (i % 2) * 6), (-84 + i * 66, 1102), (-30 + i * 66, 1098), (-22 + i * 66, 1146)], '#8a8462' if i % 2 else '#746f52') for i in range(5)]; [shape(c, [(850 + i * 66, 1140), (856 + i * 66, 1090), (910 + i * 66, 1086), (918 + i * 66, 1134)], '#7c7758' if i % 2 else '#66624a') for i in range(5)]; [shape(c, [(20 + i * 80, 1160), (42 + i * 80, 1158), (60 + i * 66, 2010), (30 + i * 66, 2010)], '#57503c') for i in range(3)]; [shape(c, [(900 + i * 90, 1150), (922 + i * 90, 1150), (930 + i * 90, 2010), (900 + i * 90, 2010)], '#4c4635') for i in range(3)]
        s.t = soft(tr, 3); s.K = dict(skin='#c59876', iris='#5f7a80', jaw=.92, browc='#33261c', face=[lambda c, f: [line(c, f * .6 - 86 + i * 9, 92 + (i * 37 % 50), f * .6 - 85 + i * 9, 106 + (i * 37 % 50), 2.6, '#6a5242', .85) for i in range(20)], lambda c, f: [shape(c, q, '#5a4a38', .75) for q in ([(-104, 20), (-70, 6), (-60, 40), (-92, 60)], [(60, -150), (98, -140), (90, -112), (66, -120)], [(70, 60), (96, 40), (88, 92)])], lambda c, f: [line(c, f + q * 30, 0, f + q * 66, 8, 3, '#7a4a3c') for q in (-1, 1)]]); s.c = {}
    def man(s, g, b):
        if (g, b) not in s.c:
            def f(c):
                c.translate(540, 1190); c.scale(1.4, 1.4); bust(c, '#4d5c46', '#38463a', '#62705a', s.K['skin'], det=('btn', 'pock', 'ep', 'web')); shape(c, [(-300, 330), (-130, 270), (-80, 900), (-330, 900)], '#5c6c54', .7); portrait(c, s.K, g, b, 0, .12, -.25); steel_front(c, '#647358', '#465442'); side(c, 330, -330, '#eef6e6', '#16262a', .26, .55)
            s.c[(g, b)] = drawn(f, tint=('#f4fbf2', '#788a84'), rim=(-8, 8, '#dfe9d8'))
        return s.c[(g, b)]
    def draw(s, c, t, d):
        z = 1 + .12 * t / d; cam(c, s.sky, .2, 0, 0, z); cam(c, s.m, .4, 0, 0, z); q = t % 1.1
        if q < .2: glow(c, 860, 900, 800, '#ffc070', .5 * (1 - q / .2))
        cam(c, s.t, .8, 0, 0, z); cam(c, s.man((.3, .1) if t < .9 else (0, 0), .8 < t < .92 or 1.7 < t < 1.8), 1, 0, 0, z); r = rng(int(t * 12)); [line(c, x, y, x + a, y - 12, 2, '#eef4ea', .8) for x, y in zip(r.uniform(330, 760, 10), r.uniform(690, 740, 10)) for a in (-7, 7)]; rain(c, t, 190)
        if getattr(s, 'cover', 0): return
        n = int(1 + 55 * cl((t - .1) / (d - .5))); text(c, 'DAY', 543, 335, 62, '#1c2628', track=14, a=.5); text(c, 'DAY', 540, 332, 62, '#eef4e6', track=14); text(c, str(n), 545, 545, 220, '#1c2628', a=.5); text(c, str(n), 540, 540, 220, '#fff4d6' if n < 56 else '#ff6a4a')
class G3:  # May 7
    def __init__(s):
        s.sky = sky([(0, '#4a3440'), (600, '#c47a48'), (1080, '#ffe09a')], glow=(560, 1000, 460, '#fff6cc', 1), streak=.6, streakcol='#ffe6ac'); s.ray = rays(560, 1000, 3.3, 6.1, 16, 13, '#ffe0a0'); s.m = mountains([(100, 800, 400), (560, 900, 360), (1010, 780, 420)], 1240, '#e0ac6c', '#94663f', 95, 1, ('#ffe0a4', 950, 1240, .7), trees=8)
        P = dict(b1='#7a5a3c', b2='#3a281f', btop='#a87c4c', bag='#8f6c48', dark='#241712', lamp='#2a1a12')
        s.b = drawn(lambda c: (gshape(c, [(-90, 1560), (120, 1500), (300, 1330, 560, 1320), (820, 1330, 980, 1500), (1170, 1570), (1170, 2010), (-90, 2010)], '#6a4a32', '#1c110e'), [shape(c, [(x, y), (x + 4, y - 30, x + 14, y - 32), (x + 64, y - 32), (x + 76, y - 30, x + 78, y)], '#8a6644' if (i + j) % 2 else '#6e5036') for j in range(4) for i in range(16) for x, y in [(-90 + i * 80 + (j % 2) * 38, 1640 + j * 34)]], shape(c, [(430, 1990), (450, 1560), (680, 1560), (700, 1990)], '#120b0a'), shape(c, [(410, 1560), (424, 1510), (706, 1510), (720, 1560)], '#8a6644')), rim=(4, 7, '#ffd890'))
        K = dict(VM, shirt='#5f6a40', pants='#454e34', skin='#b07850', hat=('pith', '#a8945c', '#7a6a40')); 
        def sol(c, i):
            J = walk(.1, 60, 0, 10); n = J['neck']; S0 = (n[0], n[1] + 26)
            if i == 0: J['nh'] = (52, n[1] + 96); J['fh'] = (52, n[1] + 24)
            elif i == 1: J['nh'] = (n[0] + 20, n[1] - 190); J['fh'] = (n[0] + 60, n[1] + 120); J['ha'] = -14
            else: J['nh'] = (n[0] + 40, n[1] - 170); J['ha'] = -10
            J['ne'] = ik(S0, J['nh'], 96, 92, 1); J['fe'] = ik(S0, J['fh'], 96, 92, 1); person(c, J, K, 'open' if i else 'line')
        s.m3 = cast(sol, 3, 560, 960, 260, 880, rim=(5, 5, '#ffe6a8'))
    def draw(s, c, t, d):
        z = 1.12 - .1 * ease(t, 0, d); y = 40 - 50 * ease(t, 0, d); cam(c, s.sky, .2, 0, y, z); putm(c, s.ray, 0, y, 1, .42); cam(c, s.m, .5, 0, y, z); c.save(); c.translate(540, 960 + y); c.scale(z, z); c.translate(-540, -960); w = math.sin(t * 2) * 1.2; line(c, 456, 1340, 480 + w * 10, 470, 16, '#3a2418'); cloth(c, 484 + w * 10, 472, 420, 280, t, ['#d2262a'], '#ffd23f', amp=.13)
        for i, x, q in ((2, 215, .8), (0, 420, .84), (1, 760, .78)): b = -8 * abs(math.sin(t * 5 + i)) if i else 0; c.save(); c.translate(x, 1345 + abs(x - 540) * .16 + b); c.scale(q, q); c.drawImage(s.m3[i], -260, -880, S_LIN); c.restore()
        c.restore(); cam(c, s.b, 1, 0, y, z); toonmist(c, t, 1480, '#ffd890', .12); embers(c, t, 40, 7, '#ffe6a0', up=70)
# ===================== 8 =====================
class H1:  # Geneva draws a line
    def __init__(s):
        G = json.load(open('data/sea.json')); k = 82; f = lambda p: (540 + (p[0] - 106.3) * k * .955, 960 - (p[1] - 16.) * k); s.f = f; s.cy = f((0, 17))[1]; V = [[f(p) for p in q] for q in G['Vietnam']]; O = [[f(p) for p in q] for n in G if n != 'Vietnam' for q in G[n]]
        s.sea = sky([(0, '#16383f'), (900, '#1f5257'), (1920, '#0f2a32')], glow=(860, 900, 620, '#3f8a86', .6)); s.wv = drawn(lambda c: [shape(c, [(x, y), (x + 24, y - 12, x + 48, y), (x + 24, y - 5, x, y)], '#5aa39c', .5) for i in range(9) for j in range(17) for x, y in [(-60 + i * 150 + (j % 2) * 70, 60 + j * 118)]])
        def land(c): [shape(c, [(x + 10, y + 16) for x, y in q], '#0a1f25', .7) for q in O + V]; [shape(c, q, '#5f7a62') for q in O]; [c.drawPath(_poly(q), skia.Paint(AntiAlias=True, Color=col('#48604f'), Style=skia.Paint.kStroke_Style, StrokeWidth=3)) for q in O]
        def relief(c, a, b, lines=1):
            r = rng(8); [shape(c, q, a) for q in V]; c.save(); p = skia.Path(); [p.addPath(_poly(q)) for q in V]; c.clipPath(p, True)
            for lon, lat in sorted([(103.4, 22.3), (104.2, 22.6), (105, 22.8), (103, 21.6), (103.9, 21.5), (104.5, 21), (104.2, 20.2), (105.6, 22.2), (106.3, 22.4), (104.6, 19.4), (105.1, 18.7), (105.7, 18), (106.2, 17.3), (106.8, 16.7), (107.2, 16), (107.8, 15.6), (107.7, 14.9), (108.2, 14.5), (108.4, 13.7), (108.7, 13), (108.3, 12.2), (108.6, 11.7), (107.7, 12)], key=lambda q: -q[1]): x, y = f((lon, lat)); w = r.uniform(22, 36); shape(c, [(x, y - w * 1.5), (x + w, y + w * .3), (x - w, y + w * .3)], b); shape(c, [(x, y - w * 1.5), (x + w * .2, y - w * .4), (x - w * .1, y + w * .3), (x - w, y + w * .3)], mix(a, '#ffffff', .35))
            for R in ([(103.8, 22.6), (104.6, 21.7), (105.4, 21.3), (105.85, 21), (106.5, 20.3)], [(104.9, 11.2), (105.5, 10.5), (106, 10.1), (106.7, 9.8)]): q = [f(p) for p in R]; [line(c, *u, *v, 6, '#6fb0b0') for u, v in zip(q, q[1:])]
            c.restore()
        s.land = drawn(land); s.v = drawn(lambda c: relief(c, '#ecdcae', '#a88f62'), rim=(-3, 3, '#fffbe6'))
        clip = lambda top, fn: (lambda c: (c.save(), c.clipRect(skia.Rect.MakeLTRB(-90, -90, 1200, s.cy) if top else skia.Rect.MakeLTRB(-90, s.cy, 1200, 2100)), fn(c), c.restore())); s.N = drawn(clip(1, lambda c: relief(c, '#d8503e', '#8a2428')), rim=(-3, 3, '#ffc0a4')); s.S = drawn(clip(0, lambda c: relief(c, '#e6bb58', '#a4762c')), rim=(-3, 3, '#fff0b8')); s.gap = drawn(lambda c: [shape(c, q, '#0a1f25') for q in V])
        def hand(c): shape(c, [(760, 120), (330, -70), (296, 46), (700, 320)], '#1a2030'); shape(c, [(760, 200), (310, 0), (296, 46), (700, 320)], '#10141f'); shape(c, [(352, -72), (302, -84), (264, 44), (316, 62)], '#f4eddc'); shape(c, [(294, -72), (160, -84), (78, -44), (50, 10), (86, 40), (180, 54), (276, 40)], '#cf9d78'); shape(c, [(176, -140), (194, -128), (34, 60), (0, 80), (12, 48)], '#14161c'); shape(c, [(176, -140), (183, -135), (20, 54), (12, 48)], '#4a4e5a'); shape(c, [(34, 60), (0, 80), (12, 48)], '#e6c36a'); shape(c, [(236, -40), (140, -48), (62, -14), (58, 18), (92, 26), (152, 6), (240, 16)], '#dcab86'); [line(c, 96 + i * 34, 30 + i * 5, 150 + i * 26, 12 + i * 6, 2.6, '#94674a') for i in range(3)]
        s.h = drawn(hand, 860, 480, 20, 180, rim=(3, 5, '#ffe6c0'))
    def draw(s, c, t, d):
        a, b = .3, s.cut - .25; k = ease(t, -.6, .5) - ease(t, b + .1, b + 1.1); z = 1.0 + .5 * k; c.save(); c.translate(540, 900); c.scale(z, z); c.translate(-540 - 60 * k, -900 - (s.cy - 900) * k * .55); put(c, s.sea); put(c, s.wv, 14 * math.sin(t), 5 * math.cos(t * 1.4)); put(c, s.land); u = cl((t - a) / (b - a)); sp = ease(t, b + .15, b + .4) * 24
        if sp <= 0: put(c, s.v)
        else: put(c, s.gap); put(c, s.N, 0, -sp); put(c, s.S, 0, sp)
        def dot(p, n, al, h, dy=0): x, y = s.f(p); c.drawCircle(x, y + dy, 11, fill('#1a1414')); c.drawCircle(x, y + dy, 7, fill(h)); text(c, n, x, y + dy - 20, 34, '#2a1410') if n else None
        dot((103.0, 21.38), '', 'l', '#ff5a40', -sp); dot((105.85, 21.03), 'HANOI', 'l', '#ffd23f', -sp); dot((106.7, 10.78), 'SAIGON', 'l', '#ffd23f', sp); x0, x1 = s.f((106.0, 17))[0], s.f((107.9, 17))[0]
        if u > 0: line(c, x0, s.cy, lerp(x0, x1, u), s.cy, 10, '#ff4a34'); 
        if u > 0 and sp <= 0: glow(c, lerp(x0, x1, u), s.cy, 90, '#ffb060', .8)
        if sp: text(c, '17TH PARALLEL', x1 + 14, s.cy + 14, 40, '#ffe9c0', align='l', maxw=230)
        hx = lerp(1250, x0, ease(t, a - .35, a - .05)) if t < a else lerp(x0, x1, u) if t < b + .12 else x1 + 900 * ease(t, b + .12, b + .4)
        if t > a - .4 and hx < 1300: di(c, s.h, hx - 20, s.cy - 260)
        c.restore()
        if sp: q = ease(t, b + .3, b + .5); text(c, 'NORTH', 850 + 500 * (1 - q), 560, 100, '#ffb09a', track=6); text(c, 'SOUTH', 250 - 500 * (1 - q), 1190, 100, '#ffe09a', track=6)
def _poly(q): p = skia.Path(); p.addPoly([skia.Point(*v) for v in q], True); return p
# ===================== 9 =====================
class I1:  # the vote that never came
    def __init__(s):
        s.sky = sky([(0, '#120f24'), (1920, '#1c1734')], glow=(540, 1100, 560, '#5a4a86', .5)); s.ray = soft(lambda c: shape(c, [(430, -90), (650, -90), (960, 1520), (120, 1520)], '#fff0c8', .5), 26)
        def box(c):
            c.drawOval(skia.Rect.MakeXYWH(120, 1440, 840, 170), fill('#4a3f66')); c.drawOval(skia.Rect.MakeXYWH(250, 1470, 640, 90), fill('#0e0b1c', .7)); gshape(c, [(290, 1010), (690, 1010), (690, 1500), (290, 1500)], '#c98a52', '#7a4a30'); gshape(c, [(690, 1010), (820, 950), (820, 1430), (690, 1500)], '#7a4a34', '#432630'); shape(c, [(290, 1010), (420, 950), (820, 950), (690, 1010)], '#e9b478'); shape(c, [(440, 986), (470, 972), (670, 972), (642, 986)], '#1a1018')
            for i in range(1, 4): line(c, 290, 1010 + i * 122, 690, 1010 + i * 122, 4, '#6a3e2a'); line(c, 690, 1010 + i * 122, 820, 950 + i * 120, 4, '#33202a')
            [shape(c, [(x, 1010), (x + 34, 1010), (x + 34, 1500), (x, 1500)], '#8a5634') for x in (290, 656)]; [c.drawCircle(x, y, 6, fill('#e9c890')) for x in (307, 673) for y in (1034, 1160, 1290, 1476)]; c.drawPath(ringp(490, 1200, 30), skia.Paint(AntiAlias=True, Color=col('#d8d0c0'), Style=skia.Paint.kStroke_Style, StrokeWidth=13)); shape(c, [(440, 1210), (540, 1210), (540, 1300), (440, 1300)], '#d9a640'); shape(c, [(500, 1210), (540, 1210), (540, 1300), (500, 1300)], '#a87828'); c.drawCircle(490, 1246, 10, fill('#2a1a14')); line(c, 490, 1246, 490, 1276, 7, '#2a1a14'); shape(c, [(330, 1350), (650, 1350), (650, 1446), (330, 1446)], '#efe2c4'); text(c, 'JULY 1956', 490, 1424, 70, '#8a2a28', maxw=290)
            for i in range(6): a = .1 + i * .28; line(c, 820, 950, 820 + 150 * math.cos(a), 950 + 150 * math.sin(a), 1.6, '#cfc8e0', .5)
            for k in (50, 90, 130):
                p = skia.Path(); p.moveTo(820 + k * math.cos(.1), 950 + k * math.sin(.1)); [p.quadTo(820 + k * .82 * math.cos(.24 + i * .28), 950 + k * .82 * math.sin(.24 + i * .28), 820 + k * math.cos(.38 + i * .28), 950 + k * math.sin(.38 + i * .28)) for i in range(5)]; c.drawPath(p, skia.Paint(AntiAlias=True, Color=col('#cfc8e0', .5), Style=skia.Paint.kStroke_Style, StrokeWidth=1.6))
        s.b = drawn(box, rim=(0, 5, '#fff0c8'))
    def draw(s, c, t, d):
        z = 1 + .1 * t / d; cam(c, s.sky, .2); cam(c, s.b, 1, 0, -110, z); putm(c, s.ray, 0, -110, 1, .5); y = 500 + 70 * math.sin(min(t, 1.2)) + 20 * t; a = 8 * math.sin(t * 2.3); q = ease(t, d * .45, d * .8); c.save(); c.translate(560 + 520 * q, y - 330 * q * q); c.rotate(a + 70 * q); shape(c, [(-90, -120), (90, -120), (90, 120), (-90, 120)], '#fffaf0'); shape(c, [(30, -120), (90, -120), (90, 120), (60, 120)], '#dcd2c8'); line(c, -56, -70, 56, -70, 8, '#8a80a0'); line(c, -56, -36, 30, -36, 8, '#8a80a0'); c.drawRect(skia.Rect.MakeXYWH(-34, 0, 68, 68), skia.Paint(AntiAlias=True, Color=col('#8a2a28'), Style=skia.Paint.kStroke_Style, StrokeWidth=8)); c.restore(); embers(c, t, 40, 5, '#fff0c8', 250, 850, 200, 1450, 16, 3.4)
def ringp(x, y, r): p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 180, 180); return p
class I2:  # across the ocean
    def __init__(s):
        s.sky = sky([(0, '#0c0a24'), (650, '#35286a'), (1120, '#a8648c')], glow=(330, 700, 460, '#d9b8e0', .6), streak=.5, streakcol='#8a68a8'); s.cl = drawn(lambda c: [toon(c, x, y, r, i, ('#4a3a7a', '#6a5296', '#8f70b0'), 11, .32) for i, (x, y, r) in enumerate(((90, 900, 190), (420, 1010, 150), (900, 880, 230), (1100, 1020, 170), (650, 930, 120)))], haze=('#8a5a90', .3))
        def ship(c):
            A, B, L_ = '#3c3462', '#221c40', '#6a5c98'; shape(c, [(-20, 250), (860, 250), (1000, 176), (950, 360), (30, 360)], A); shape(c, [(8, 320), (962, 320), (950, 360), (30, 360)], '#5a2438'); shape(c, [(860, 250), (1000, 176), (950, 360), (850, 360)], B, .6); text(c, '731', 850, 306, 44, '#e9dff4')
            shape(c, [(230, 250), (240, 190), (690, 190), (710, 250)], A); shape(c, [(560, 192), (566, 96), (676, 96), (690, 192)], L_); shape(c, [(630, 96), (676, 96), (690, 192), (640, 192)], A); shape(c, [(556, 98), (686, 98), (690, 82), (552, 82)], B); [shape(c, [(576 + i * 20, 108), (590 + i * 20, 108), (590 + i * 20, 124), (576 + i * 20, 124)], '#ffe09a') for i in range(5)]
            for x in (330, 446): shape(c, [(x, 192), (x + 6, 66), (x + 64, 60), (x + 74, 192)], L_); shape(c, [(x + 40, 62), (x + 64, 60), (x + 74, 192), (x + 46, 192)], A); shape(c, [(x + 3, 66), (x + 67, 60), (x + 67, 80), (x + 3, 88)], B)
            line(c, 606, 84, 606, -110, 9, B); [line(c, 566 + i * 8, -86 + i * 38, 646 - i * 8, -86 + i * 38, 6, B) for i in range(4)]; shape(c, [(588, -60), (640, -72), (640, -40), (588, -44)], L_); line(c, 420, 60, 420, -30, 6, B); line(c, 420, -30, 606, -100, 2, B); line(c, 606, -100, 960, 190, 2, B)
            for x, y in ((760, 218), (120, 218), (200, 176)): s_ = 1 if x > 400 else -1; shape(c, [(x - 36, y + 34), (x - 30, y - 12), (x + 30, y - 16), (x + 38, y + 34)], L_); [line(c, x + s_ * 24, y - 4 + q, x + s_ * 124, y - 26 + q, 8, B) for q in (0, 14)]
        s.sh = drawn(ship, 1120, 560, 60, 160, rim=(5, 5, '#ffd0c0')); s.K = dict(skin='#d0a080', iris='#5a7a90')
        s.wv = [[drawn(lambda c, k=k, p=p: ([gshape(c, [(-90, 1400 + k * 120)] + [(-90 + (i + .5) * 126 + (p * 31 + k * 40) % 63, 1356 + k * 120 + 26 * math.sin(i * 1.7 + p * 1.57 + k), -90 + (i + 1) * 126, 1400 + k * 120 + 16 * math.sin(i * 2.3 + p * 1.57)) for i in range(11)] + [(1300, 2010), (-90, 2010)], ['#4a3a80', '#2c2358', '#15102e'][k], ['#241c48', '#130e2a', '#080614'][k])], [shape(c, [(x, 1430 + k * 120), (x + 40, 1420 + k * 120, x + 84, 1430 + k * 120), (x + 40, 1427 + k * 120, x, 1430 + k * 120)], '#e9b8c8', .4) for x in range(-60 + p * 30, 1170, 230)]), rim=(0, 5, ['#d8a0c0', '#7a5ca0', '#3c2f66'][k])) for p in range(4)] for k in range(3)]
        s.sea = drawn(lambda c: gshape(c, [(-90, 1230), (1170, 1230), (1170, 2010), (-90, 2010)], '#7a5490', '#1c163a'))
    def draw(s, c, t, d):
        z = 1 + .1 * t / d; cam(c, s.sky, .2, 0, 0, z); c.drawCircle(330, 700, 96, fill('#fff0e4')); [c.drawCircle(330 + a, 700 + b, r, fill('#e9cfd4')) for a, b, r in ((-26, -24, 20), (30, 22, 14), (20, -40, 9))]; r = rng(3); [c.drawCircle(x, y, q, fill('#fff4e0', .5 + .5 * math.sin(t * 3 + x))) for x, y, q in zip(r.uniform(0, 1080, 40), r.uniform(20, 700, 40), r.uniform(1, 3.4, 40))]; cam(c, s.cl, .4, -26 * t, 0, z); cam(c, s.sea, .8, 0, 0, z)
        for i in range(16): w = 14 + i * 9 + 14 * math.sin(t * 4 + i * 2); line(c, 330 - w, 1244 + i * 13, 330 + w, 1244 + i * 13, 4, '#ffe0dc', .55)
        x, y = -40 + 20 * t, 925 + 7 * math.sin(t * 1.6); a = math.radians(-26 + 22 * math.sin(t * 1.1)); lx, ly = x + 586, y + 50; shape(c, [(lx, ly), (lx + math.cos(a - .07) * 1500, ly + math.sin(a - .07) * 1500), (lx + math.cos(a + .07) * 1500, ly + math.sin(a + .07) * 1500)], '#ffe9c0', .2); glow(c, lx, ly, 160, '#fff0c8', .8); c.save(); c.translate(x, y); c.rotate(math.sin(t * 1.6) * .8); c.scale(.88, .88); di(c, s.sh, 0, 0); c.restore()
        for i in range(8): w = (t * .4 + i / 8) % 1; c.drawCircle(x + 380 - 260 * w, y + 180 - 150 * w, 16 + 60 * w, fill('#1a1434', .34 * (1 - w)))
        for k in range(3): cam(c, s.wv[k][int(t * 5 + k) % 4], 1 + k * .3, (-1) ** k * 16 * math.sin(t * .9 + k), 0, z)
# ===================== added shots =====================
def buffalo(c, i, a='#4a2c3c', b='#331e2e', l='#7a4a50'):
    s = math.sin(i / 8 * 2 * math.pi)
    for x, q, h in ((-108, s, b), (96, -s, b), (-78, -s, a), (124, s, a)): limb(c, [(x, -96), (x + 14 * q - 4, -48), (x + 26 * q, 0)], 44, 22, h); shape(c, [(x + 26 * q - 15, -8), (x + 26 * q + 15, -8), (x + 26 * q + 20, 5), (x + 26 * q - 16, 5)], '#1c0f18')
    shape(c, [(-176, -176), (-150, -226, -60, -214), (20, -226, 90, -236), (160, -232, 176, -180), (176, -110, 120, -82), (0, -58, -110, -84), (-170, -100, -176, -176)], a); shape(c, [(-176, -160), (-60, -120, 60, -118), (150, -120, 176, -170), (176, -110, 120, -82), (0, -58, -110, -84), (-170, -100, -176, -160)], b); line(c, -174, -190, -196 - 8 * s, -92, 9, b); shape(c, [(-204 - 8 * s, -98), (-188 - 8 * s, -98), (-190 - 8 * s, -62), (-206 - 8 * s, -66)], b)
    c.save(); c.translate(168, -192); c.rotate(10 + 3 * s); shape(c, [(-40, -30), (14, -46), (62, -34), (96, 26), (90, 50), (58, 54), (20, 30), (-40, 50)], a); shape(c, [(20, 30), (58, 54), (90, 50), (96, 26), (60, 24)], b); shape(c, [(6, -40), (-30, -66, -92, -64), (-40, -48, 0, -24)], '#d9b98a'); shape(c, [(24, -42), (40, -92, 6, -112), (62, -92, 50, -36)], '#f0d6a2'); c.drawCircle(48, -10, 5, fill('#170c12')); shape(c, [(-10, -24), (-44, -16), (-40, 0), (-8, -8)], b); c.restore()
class T1:  # rice: terraces at sundown
    def __init__(s):
        s.sky = sky([(0, '#7a3a5a'), (420, '#e0705a'), (760, '#ffc47a'), (900, '#ffe6b0')], glow=(700, 800, 420, '#fff2c4', 1), streak=.6, streakcol='#ffd0a0'); s.m = mountains([(80, 520, 420), (460, 620, 360), (980, 500, 460)], 960, '#d98a72', '#8a4a68', 111, 1, ('#ffcf94', 700, 960, .7), trees=8); s.ray = rays(700, 800, .3, 2.9, 14, 4, '#ffd490')
        def ter(c):
            r = rng(8); gshape(c, [(-90, 900), (1170, 880), (1170, 2010), (-90, 2010)], '#a85a50', '#2a1426')
            for i in range(11):
                k = i / 10; y = 905 + 1000 * k ** 1.45; h = 16 + 120 * k; ph = i * 1.9; A = 10 + 44 * k; f = lambda x: y + A * math.sin(x / 260 + ph) + .06 * (x - 540) * (1 if i % 2 else -1); X = np.linspace(-90, 1170, 40); top = [(x, f(x)) for x in X]; bot = [(x, f(x) + h * (.72 + .2 * math.sin(x / 190 + ph))) for x in X]
                gshape(c, top + bot[::-1], mix('#ffe2a4', '#e8785a', k * .8), mix('#ffb070', '#7a3a5c', k)); shape(c, bot + [(x, yy_ + 9 + 26 * k) for x, yy_ in bot[::-1]], mix('#8a4650', '#2c1428', k)); [line(c, a[0], a[1], b[0], b[1], 2 + 3 * k, '#ffe9b8', .7) for a, b in zip(bot, bot[1:])]
                for x in np.arange(-80, 1160, 16 + 34 * k): x += r.uniform(-4, 4); y0 = f(x) + h * r.uniform(.25, .6); [blade(c, x, y0, -1.57 + q * .35, (12 + 36 * k) * r.uniform(.7, 1.1), 2 + 5 * k, mix('#a86a3c', '#4a2038', k), .12) for q in (-1, 0, 1)]
                for _ in range(5): x = r.uniform(0, 1080); w = 20 + 100 * k; yy_ = f(x) + h * r.uniform(.2, .6); line(c, x - w, yy_, x + w, yy_, 1.5 + 3 * k, '#fff2cc', .55)
        s.t = drawn(ter); K = dict(shirt='#5a2c48', pants='#3c1c34', skin='#8a4e3c', hat=('cone', '#ffe0a0', '#c97a48'), sandal=1)
        def plant(c, i): u = [0, .5, 1, .5][i]; h = (-26, -300); n = (118, -330 + 66 * u); J = dict(hip=h, neck=n, ha=34 + 10 * u, na=(-46, -9), fa=(46, -9)); J['nk'] = ik(h, J['na'], 172, 168, -1); J['fk'] = ik(h, J['fa'], 172, 168, -1); S0 = (lerp(h[0], n[0], .88), lerp(h[1], n[1], .88)); J['nh'] = (S0[0] + 40, -110 + 80 * u); J['fh'] = (S0[0] + 74, -120 + 80 * u); J['ne'] = ik(S0, J['nh'], 96, 92, 1); J['fe'] = ik(S0, J['fh'], 96, 92, 1); person(c, J, K); [blade(c, J['fh'][0], J['fh'][1], -1.2 + q * .3, 74, 7, '#8a9a4a', .2) for q in (-1, 0, 1)]
        s.p = cast(plant, 4, 620, 620, 240, 560, rim=(5, 5, '#ffdc98')); s.b = cast(buffalo, 8, 700, 420, 330, 370, rim=(5, 5, '#ffcf90')); s.lead = cast(lambda c, i: person(c, walk(i / 8, 80, 34, 14), K), 8, 560, 860, 260, 800, rim=(5, 5, '#ffdc98'))
    def draw(s, c, t, d):
        z = 1.1 - .07 * ease(t, 0, d); x = 26 - 40 * t / d; cam(c, s.sky, .2, x, 0, z); c.drawCircle(700 + x * .2, 800, 92, fill('#fff6d8')); birds(c, t, 260, 560, 6, '#7a3a50'); cam(c, s.m, .5, x, 0, z); putm(c, s.ray, x * .3, 0, 1, .3); c.save(); c.translate(540 + x, 960); c.scale(z, z); c.translate(-540, -960); put(c, s.t); k = int(t * 8)
        def refl(im, ox, oy, X, Y, q, w): c.save(); c.translate(X, Y); c.scale(q, -q * .55); c.drawImage(im, -ox, -oy, S_LIN, skia.Paint(Alphaf=.22)); c.restore(); c.save(); c.translate(X, Y); c.scale(q, q); c.drawImage(im, -ox, -oy, S_LIN); c.restore(); [line(c, X - w * (1 + .3 * j), Y + 4 + j * 9 * q * 2, X + w * (1 + .3 * j), Y + 4 + j * 9 * q * 2, 3, '#fff0c4', .5 - j * .15) for j in range(3)]
        for i, (a, b, q) in enumerate(((180, 1012, .3), (330, 1020, .3), (900, 1090, .42), (150, 1210, .56))): refl(s.p[(int(t * 3 + i * 1.3)) % 4], 240, 560, a, b, q, 90 * q)
        refl(s.b[k % 8], 330, 370, 520 + 26 * t, 1392, 1.0, 190); refl(s.lead[k % 8], 260, 800, 790 + 26 * t, 1400, .62, 60); c.restore(); embers(c, t, 26, 5, '#fff0bc', up=18, size=3.6)
class D4:  # men and guns fall out of the sky
    def __init__(s):
        s.sky = sky([(0, '#6a5e98'), (900, '#d9a6b4'), (1500, '#ffdcae')], glow=(760, 1200, 520, '#fff0cc', .8), streak=.6, streakcol='#ffe6d4'); s.m = mountains([(520, 1420, 300), (820, 1480, 260), (1080, 1400, 320)], 1760, '#d9ac9e', '#8a789e', 121, -1, ('#ffdcb8', 1500, 1760, .8))
        def hull(c):
            p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-90, -90, 1170, 2010)); q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(500, 470, 985, 1500), 74, 74); c.drawPath(skia.Op(p, q, skia.PathOp.kDifference_PathOp), fill('#2a2440')); 
            for x in (-40, 150, 340): shape(c, [(x, -90), (x + 34, -90), (x + 34, 1520), (x, 1520)], '#383154'); shape(c, [(x + 34, -90), (x + 46, -90), (x + 46, 1520), (x + 34, 1520)], '#1c182c'); [c.drawCircle(x + 17, y, 4, fill('#5a5078')) for y in range(0, 1500, 74)]
            shape(c, [(-90, 330), (1170, 330), (1170, 352), (-90, 352)], '#383154'); shape(c, [(-90, 1520), (1170, 1520), (1170, 2010), (-90, 2010)], '#1c182c'); [line(c, -90 + i * 90, 1520, -240 + i * 116, 2010, 3, '#2e2846') for i in range(15)]; p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(488, 458, 997, 1512), 84, 84); c.drawPath(p, skia.Paint(AntiAlias=True, Color=col('#6a5e88'), Style=skia.Paint.kStroke_Style, StrokeWidth=24)); line(c, -90, 420, 1170, 420, 8, '#a89ab8')
        s.h = drawn(hull); K = dict(FR, shirt='#5c6350', pants='#454c42', pack='#6a6a48')
        def std(c, i): J = walk([.02, .3][i], [40, 80][i], 20, [16, 30][i]); n = J['neck']; J['nh'] = (n[0] + 104, n[1] - 112); S0 = (n[0], n[1] + 26); J['ne'] = ik(S0, J['nh'], 96, 92, 1); J['ha'] = 0; person(c, J, K, 'line')
        def leap(c, i): h = (0, -300); n = (96, -470); J = dict(hip=h, neck=n, ha=10, na=(-150, -190), fa=(20, -80), nf=40, ff=20); J['nk'] = ik(h, J['na'], 172, 168, -1); J['fk'] = ik(h, J['fa'], 172, 168, -1); S0 = (84, -450); J['nh'] = (140, -350); J['fh'] = (170, -370); J['ne'] = ik(S0, J['nh'], 90, 88, 1); J['fe'] = ik(S0, J['fh'], 90, 88, 1); person(c, J, K, 'grit')
        s.s = cast(std, 2, 560, 960, 260, 900, tint=('#d8cce8', '#7a7098'), rim=(-7, 4, '#ffe0c0')); s.l = cast(leap, 1, 700, 860, 330, 780, rim=(-7, 5, '#ffe9cc'))[0]
        r = rng(4); s.ch = [(r.uniform(520, 980), r.uniform(700, 1400), r.uniform(.14, .34), k) for k in range(9)]
    def draw(s, c, t, d):
        j = math.sin(t * 31) * 2.4; cam(c, s.sky, .2, 0, 14 * t); cam(c, s.m, .5, -26 * t, 10 * math.sin(t)); [c.drawOval(skia.Rect.MakeXYWH(420 + (i * 260 - t * 620) % 900, 760 + i * 170, 330, 60), skia.Paint(AntiAlias=True, Color=col('#fff2e4', .5), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))) for i in range(4)]
        [chute(c, x - 60 * t * q * 3, y + 50 * t * q * 3, q, t, '#fff6e2', '#c9a8a0', k) for x, y, q, k in s.ch]; c.save(); c.translate(j, j * .7); P_ = 1.05; n = int(t / P_); u = t / P_ - n
        if u > .3: v = (u - .3) / .7; c.save(); c.translate(720 + 260 * v, 1430 + 1000 * v * v); c.rotate(60 * v); c.scale(.95, .95); c.drawImage(s.l, -330, -780, S_LIN); c.restore()
        put(c, s.h)
        for i in range(4):
            x = 690 - 235 * i + 235 * (ease(u, .5, .95) - 0)
            if i == 0: x = 690 + 40 * ease(u, 0, .3); 
            if i == 0 and u > .3: continue
            line(c, x + 118, 420, x + 118, 890, 6, '#c9b98a'); c.save(); c.translate(x, 1530); c.scale(.98, .98); c.drawImage(s.s[int(.5 < u < .95 or (i == 0 and u > .1))], -260, -900, S_LIN); c.restore()
        g = '#4aff8a' if u < .5 else '#ff4a3a'; c.drawCircle(1040, 640, 20, fill(g)); glow(c, 1040, 640, 170, g, .8); c.restore(); r = rng(int(t * 24)); [line(c, x, y, x - 150, y + 8, 3, '#fff6ea', .5) for x, y in zip(r.uniform(560, 980, 6), r.uniform(520, 1460, 6))]
class E0:  # they were wrong
    def __init__(s):
        s.sky = sky([(0, '#06122a'), (1920, '#0e2c50')], glow=(540, 900, 700, '#2c7a94', .5)); s.K = dict(skin='#b88660', iris='#241510', jaw=.9, smirk=-3); s.c = {}
        s.bk = soft(lambda c: [clump(c, x, y, 230, x, ('#0a1e3c', '#113356', '#1c4c70'), 9) for x, y in ((60, 420), (900, 360), (1060, 1000), (0, 1100))], 12); L = ('#1c5a6c', '#103e54')
        s.a = drawn(lambda c: [leaf(c, -120, 900 + i * 210, -.35 + i * .1, 760, *L, .1, .17) for i in range(5)] + [leaf(c, -100, 500 - i * 170, .35 + i * .1, 640, *L, .15, .17) for i in range(3)], rim=(-3, 5, '#5fb4c0')); s.b = drawn(lambda c: [leaf(c, 1200, 960 + i * 200, math.pi + .3 - i * .08, 760, *L, .1, .17) for i in range(5)] + [leaf(c, 1190, 560 - i * 180, math.pi - .3 - i * .1, 640, *L, .15, .17) for i in range(3)], rim=(3, 5, '#5fb4c0')); s.fg = soft(lambda c: [fern(c, -80, 1960, -.9 + i * .3, 620, '#030a1a') for i in range(3)] + [fern(c, 1160, 1960, -2.2 - i * .3, 620, '#030a1a') for i in range(3)], 9)
    def man(s, b, g):
        if (b, g) not in s.c:
            def f(c): c.translate(540, 940); c.scale(1.72, 1.72); bust(c, '#3f6a64', '#284a50', '#4f7c74', s.K['skin'], det=('btn', 'pock')); portrait(c, s.K, g, b, 0, 0, .55); [shape(c, q, '#24423c', .8) for q in ([(-104, 14), (-62, 26), (-66, 40), (-102, 32)], [(104, 14), (62, 26), (66, 40), (102, 32)])]; shape(c, [(-118, -190), (118, -190), (113, -108), (0, -94), (-113, -108)], '#0a1020', .4); shape(c, [(-134, -160), (-144, -310, 0, -322), (144, -310, 134, -160), (0, -124, -134, -160)], '#86986a'); shape(c, [(-196, -148), (0, -104, 196, -148), (156, -180), (0, -138, -156, -180)], '#6c8056'); [leaf(c, q, -190 + abs(q) * .16, -1.57 + q * .011, 150, '#3c7c5c', '#28584c', .1, .22) for q in (-120, -78, -36, 10, 54, 100)]; side(c, -300, 300, '#8fd8dc', '#040c20', .34, .62)
            s.c[(b, g)] = drawn(f, tint=('#e6f6f4', '#5c84a0'), rim=(5, 6, '#a4e4e4'))
        return s.c[(b, g)]
    def draw(s, c, t, d):
        z = 1.02 + .1 * ease(t, 0, d); o = 150 * snap(t, .1, .3); cam(c, s.sky, .1); cam(c, s.bk, .5, 0, 0, z); cam(c, s.man(t < .3 or .74 < t < .82, (0, .1)), 1, 0, 0, z); cam(c, s.a, 1.2, -o + 6 * math.sin(t * 2), 0, z); cam(c, s.b, 1.2, o - 6 * math.sin(t * 2.2), 0, z); cam(c, s.fg, 1.6, 0, 40, z); embers(c, t, 16, 3, '#d8ffb8', up=14, size=4)
class F3:  # inside the bunker: nobody can land, nobody can leave
    def __init__(s):
        s.sky = sky([(0, '#1a0f12'), (1920, '#0e080c')]); s.K = dict(skin='#cf9c78', iris='#5a7a80', jaw=.94, hair='#4a3220', browc='#33221a', face=[lambda c, f: shape(c, [(-116, -170), (-112, -232), (-40, -262, 30, -256), (110, -246, 116, -170), (104, -130), (70, -160, 40, -150), (10, -138), (-20, -156), (-60, -142), (-104, -128), (-116, -170)], '#4a3220'), lambda c, f: [line(c, f * .6 - 84 + i * 9, 96 + (i * 37 % 46), f * .6 - 83 + i * 9, 109 + (i * 37 % 46), 2.6, '#6a4a34', .85) for i in range(20)], lambda c, f: shape(c, [(52, 54), (92, 38), (86, 82)], '#5a3a28', .7)]); s.c = {}
        def wall(c):
            for j in range(16):
                for i in range(9): x = -110 + i * 150 + (j % 2) * 74; y = 60 + j * 92; h = ['#5c4330', '#523a2b', '#664b35'][(i * 7 + j * 3) % 3]; shape(c, [(x, y), (x + 8, y - 74, x + 40, y - 80), (x + 104, y - 80), (x + 138, y - 74, x + 142, y)], h); shape(c, [(x, y), (x + 142, y), (x + 138, y - 16), (x + 4, y - 14)], '#37261d')
            [shape(c, [(x, -90), (x + 66, -90), (x + 60, 2010), (x - 4, 2010)], h) for x, h in ((-50, '#3c2a1e'), (1010, '#33231b'))]; shape(c, [(-90, -90), (1170, -90), (1170, 60), (-90, 84)], '#3c2a1e'); shape(c, [(660, 520), (980, 500), (984, 600), (664, 616)], '#140c0e'); shape(c, [(674, 532), (968, 514), (970, 590), (676, 602)], '#c2401e'); shape(c, [(674, 570), (770, 552), (860, 572), (970, 556), (970, 590), (676, 602)], '#5a1a18')
        s.w = soft(wall, 3); s.radio = drawn(lambda c: (shape(c, [(690, 1180), (1060, 1160), (1066, 1560), (694, 1590)], '#4a5040'), shape(c, [(1000, 1164), (1060, 1160), (1066, 1560), (1006, 1566)], '#30352c'), [(c.drawCircle(760 + i * 86, 1262, 34, fill('#1c1c18')), c.drawCircle(760 + i * 86, 1262, 27, fill('#e8c98a')), line(c, 760 + i * 86, 1272, 772 + i * 80, 1244, 3, '#8a2a1c')) for i in range(3)], [(c.drawCircle(748 + i * 64, 1370, 20, fill('#1c1c18')), line(c, 748 + i * 64, 1370, 756 + i * 64, 1354, 4, '#c9b98a')) for i in range(4)], [line(c, 730, 1436 + i * 22, 970, 1424 + i * 22, 7, '#1c1c18') for i in range(5)], line(c, 1030, 1160, 1044, 640, 5, '#1c1c18')), rim=(4, 5, '#ffb45a'))
    def man(s, m, b, br):
        if (m, b, br) not in s.c:
            def f(c): c.translate(430, 1010); c.scale(1.42, 1.42); bust(c, '#5c6248', '#3c4234', '#6e7458', s.K['skin'], det=('btn', 'pock', 'web')); portrait(c, s.K, (.7, .2), b, m, .35, br); p = skia.Path(); p.addArc(skia.Rect.MakeXYWH(-138, -278, 276, 300), 180, 180); c.drawPath(p, skia.Paint(AntiAlias=True, Color=col('#1c1a18'), Style=skia.Paint.kStroke_Style, StrokeWidth=15)); shape(c, [(-156, -74), (-116, -84), (-108, 24), (-150, 32)], '#26231f'); shape(c, [(112, -84), (140, -76), (136, 26), (108, 20)], '#1c1a18'); shape(c, [(60, 146), (190, 86), (204, 116), (76, 178)], '#26231f'); shape(c, [(40, 120), (76, 104), (92, 170), (54, 186)], '#1c1a18'); fist(c, 158, 126, 2.5, -24, s.K['skin']); limb(c, [(180, 150), (270, 330), (300, 620)], 84, 110, '#4c5240'); side(c, 300, -300, '#ffb050', '#14080c', .42, .72)
            s.c[(m, b, br)] = drawn(f, tint=('#ffeedc', '#8a6a5c'), rim=(-7, 7, '#ffc070'))
        return s.c[(m, b, br)]
    def draw(s, c, t, d):
        q = min([t - x for x in (.25, 1.15, 1.9) if t >= x] or [9]); sh = 14 * max(0, 1 - q / .4) * (1 if int(q * 40) % 2 else -1); a = .22 * math.sin(t * 3.1) + .1 * math.sin(t * 7); lx, ly = 600 + 420 * math.sin(a), 60 + 420 * math.cos(a); z = 1.03 + .06 * t / d; c.save(); c.translate(sh, sh * .6); cam(c, s.sky, .1); cam(c, s.w, .7, 0, 0, z)
        if q < .3: glow(c, 820, 560, 460, '#ffb04a', .9 * (1 - q / .3))
        glow(c, lx, ly, 1000, '#ffa040', .5); cam(c, s.radio, 1, 0, 0, z); cam(c, s.man([0, .5, .9, .3, .7, 0][int(t * 9) % 6], .05 < q < .25, round(-.2 + .5 * (q < .3), 1)), 1, 0, 14 * max(0, 1 - q / .3), z); line(c, 600, -20, lx, ly - 30, 5, '#120a0c'); shape(c, [(lx - 70, ly + 20), (lx - 26, ly - 34), (lx + 26, ly - 34), (lx + 70, ly + 20)], '#2c2018'); c.drawOval(skia.Rect.MakeXYWH(lx - 62, ly + 6, 124, 28), fill('#ffe9b0')); glow(c, lx, ly + 24, 260, '#ffd07a', .8); r = rng(9)
        for i in range(90):
            x, b, w = r.uniform(0, 1080), r.uniform(0, 1), r.uniform(2, 6); f = min([t - k for k in (.25, 1.15, 1.9) if t >= k] or [9]) - b * .3
            if f > 0: c.drawCircle(x + 10 * math.sin(f * 5 + i), 70 + 900 * f * (.4 + b), w, fill('#d9b98a', max(0, .75 - f * .6)))
        c.restore()
def delegate(c, x, y, s, K, suit, tie, g, bl, tu, br, hair):
    c.save(); c.translate(x, y); c.scale(s, s); bust(c, suit, mix(suit, '#000000', .35), mix(suit, '#ffffff', .12), K['skin'], 165, 330); shape(c, [(-70, 236), (0, 300), (70, 236), (36, 640), (-36, 640)], '#f2ead8'); shape(c, [(-20, 300), (0, 284), (20, 300), (28, 620), (0, 650), (-28, 620)], tie); shape(c, [(-108, 214), (-140, 250), (-40, 420), (0, 640), (-20, 420)], mix(suit, '#ffffff', .16)); shape(c, [(108, 214), (140, 250), (40, 420), (0, 640), (20, 420)], mix(suit, '#000000', .2)); portrait(c, K, g, bl, 0, tu, br); hair(c, tu * 30); c.restore()
class H0:  # the conference room
    def __init__(s):
        s.sky = sky([(0, '#22304e'), (1100, '#3f5474'), (1920, '#1a2238')])
        def room(c):
            for x in (90, 420, 750):
                gshape(c, [(x, 1120), (x, 420), (x + 120, 270, x + 240, 420), (x + 240, 1120)], '#fff2c8', '#c9d2d0'); [line(c, x + 120 * k, 330 if k == 1 else 420, x + 120 * k, 1120, 12, '#34486a') for k in (0, 1, 2)]; [line(c, x, y, x + 240, y, 9, '#34486a') for y in (560, 740, 920)]; shape(c, [(x - 60, 300), (x + 40, 330), (x + 4, 700, x - 20, 1140), (x - 74, 1140)], '#8a3038'); shape(c, [(x + 300, 300), (x + 200, 330), (x + 236, 700, x + 260, 1140), (x + 314, 1140)], '#6e2430'); [line(c, x - 50 + i * 16, 330, x - 62 + i * 14, 1130, 3, '#5a1c28', .7) for i in range(1, 4)]
            shape(c, [(-90, 236), (1170, 236), (1170, 300), (-90, 300)], '#d9b872'); shape(c, [(-90, 280), (1170, 280), (1170, 300), (-90, 300)], '#9a7a44')
        s.r = soft(room, 4); s.ray = rays(300, 100, .5, 1.6, 8, 5, '#ffeec4')
        slick = lambda h: (lambda c, f: shape(c, [(-116, -110), (-122, -210), (-60, -262, 20, -258), (116, -248, 118, -110), (106, -138), (30, -176, -50, -152), (-98, -146), (-108, -110)], h)); bald = lambda h: (lambda c, f: (shape(c, [(-112, -168), (-104, -232), (0, -262, 104, -232), (112, -168)], '#d8a684'), [shape(c, [(q * 120, -60), (q * 124, -170), (q * 100, -176), (q * 104, -60)], h) for q in (-1, 1)])); spec = lambda h: (lambda c, f: (slick(h)(c, f), [c.drawPath(ringc(f + q * 53, -26, 36), skia.Paint(AntiAlias=True, Color=col('#1c1a20'), Style=skia.Paint.kStroke_Style, StrokeWidth=5)) for q in (-1, 1)], line(c, f - 18, -28, f + 18, -28, 5, '#1c1a20')))
        s.D = [(96, 1040, .66, dict(skin='#d8a684', chin=172), '#2c3448', '#8a2a30', bald('#c9c2b8')), (318, 1010, .65, dict(skin='#cf9c78', jaw=.88), '#3a3a44', '#c9a24a', slick('#3a2a1e')), (540, 1000, .67, dict(skin='#d0a07a', jaw=.82, chin=156), '#23283c', '#3a5c8a', spec('#17120f')), (762, 1010, .65, dict(skin='#c99a70', jaw=.9), '#4a4650', '#7a2a34', slick('#17120f')), (984, 1040, .66, dict(skin='#dcaa88', chin=176, jaw=1.02), '#28303f', '#3c6a5a', slick('#8a8078'))]
        def men(k): return drawn(lambda c: [delegate(c, x, y, q, K, su, ti, ((.8, .3), (-.8, .3), (0, .8))[(i + k) % 3], (i + k) % 4 == 3, (-.4, 0, .4)[(i + k) % 3], .1 if i % 2 else -.1, h) for i, (x, y, q, K, su, ti, h) in enumerate(s.D)], tint=('#f6ecd8', '#6a7890'), rim=(0, 6, '#ffeec0'))
        s.m = [men(k) for k in range(3)]
        def table(c):
            gshape(c, [(-90, 1340), (1170, 1340), (1170, 2010), (-90, 2010)], '#3f7060', '#16302e'); shape(c, [(-90, 1326), (1170, 1326), (1170, 1354), (-90, 1354)], '#6ea08a')
            for i, (x, n) in enumerate(((120, 'U.S.A.'), (332, 'FRANCE'), (548, 'VIET MINH'), (764, 'CHINA'), (968, 'U.K.'))): shape(c, [(x - 84, 1612), (x + 84, 1612), (x + 92, 1672), (x - 92, 1672)], '#f4ead0'); shape(c, [(x - 92, 1672), (x + 92, 1672), (x + 88, 1684), (x - 88, 1684)], '#9a8a68'); text(c, n, x, 1660, 40, '#2a2430', maxw=150)
            shape(c, [(320, 1740), (770, 1724), (850, 1960), (240, 1990)], '#efe2c0'); G = json.load(open('data/sea.json'))['Vietnam']; f = lambda p: (560 + (p[0] - 106.3) * 30, 1850 - (p[1] - 16) * 13); [shape(c, [f(p) for p in q], '#b06a4a') for q in G]
        s.t = drawn(table, rim=(0, 5, '#a4d0b4'))
    def draw(s, c, t, d):
        z = 1.03 + .1 * ease(t, 0, d); cam(c, s.sky, .1); cam(c, s.r, .6, 0, 0, z); putm(c, s.ray, 0, 0, 1, .34); k = int(t / .62) % 3; cam(c, s.m[k], 1, 0, 0, z); cam(c, s.t, 1.1, 0, 0, z); [c.drawCircle(1010 + 30 * math.sin(w * 7 + t) * w, 1290 - 700 * w, 12 + 50 * w, fill('#f4ead8', .13 * (1 - w))) for w in [((t * .35 + i / 9) % 1) for i in range(9)]]; embers(c, t, 22, 6, '#fff2cc', up=12, size=3)
def ringc(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p
class I3:  # America is watching
    def __init__(s):
        s.sky = sky([(0, '#03100f'), (1920, '#06201c')]); s.bk = soft(lambda c: [(shape(c, [(x, y), (x + 150, y), (x + 150, y + 210), (x, y + 210)], '#0c2c28'), [c.drawCircle(x + 30 + i * 44, y + 40 + j * 60, 9, fill(['#3affa0', '#ff5a3a', '#ffcf5a', '#1c5a4c'][(i * 5 + j * 3 + x) % 4])) for i in range(3) for j in range(3)]) for x in (-30, 150, 780, 950) for y in (330, 580, 830)], 9); s.K = dict(skin='#c99878', iris='#5a8a90', jaw=1.0, chin=172, hair='#4a3a2a', browc='#3a2a20'); s.c = {}
        def scope(c): c.drawCircle(540, 1840, 560, fill('#0a1614')); c.drawCircle(540, 1840, 520, fill('#1c3430')); c.drawCircle(540, 1840, 490, fill('#04241c')); [c.drawPath(ringc(540, 1840, q), skia.Paint(AntiAlias=True, Color=col('#2ee08a', .45), Style=skia.Paint.kStroke_Style, StrokeWidth=3)) for q in (120, 245, 370, 484)]; [line(c, 540, 1840, 540 + math.cos(a) * 486, 1840 + math.sin(a) * 486, 2.4, '#2ee08a', .32) for a in np.linspace(0, 2 * math.pi, 13)]; [line(c, 540 + math.cos(a) * 486, 1840 + math.sin(a) * 486, 540 + math.cos(a) * 508, 1840 + math.sin(a) * 508, 4, '#8affc0', .8) for a in np.linspace(0, 2 * math.pi, 73)]
        s.sc = drawn(scope, rim=(0, 6, '#6affc0'))
    def man(s, g, b):
        if (g, b) not in s.c:
            def f(c): c.translate(540, 830); c.scale(1.5, 1.5); bust(c, '#c9c4a8', '#8f8c78', '#dcd8bc', s.K['skin'], det=('btn', 'pock', 'ep')); portrait(c, s.K, g, b, 0, 0, .2); shape(c, [(-118, -190), (118, -190), (113, -104), (-113, -104)], '#02100e', .4); shape(c, [(-150, -196), (-196, -290, -120, -322), (0, -366, 120, -322), (196, -290, 150, -196)], '#e4e0c8'); shape(c, [(40, -350), (120, -322), (196, -290, 150, -196), (60, -196)], '#b4b09a'); shape(c, [(-138, -206), (138, -206), (134, -152), (-134, -152)], '#1c2230'); shape(c, [(-128, -156), (0, -136, 128, -156), (120, -104, 0, -92), (-120, -104, -128, -156)], '#12161f'); shape(c, [(-34, -216), (0, -268), (34, -216), (22, -178), (-22, -178)], '#e6c25a'); shape(c, [(-12, -206), (0, -236), (12, -206), (0, -188)], '#8a6420'); p = skia.Paint(Dither=True, BlendMode=skia.BlendMode.kSrcATop); p.setShader(skia.GradientShader.MakeLinear([(0, 420), (0, -260)], [col('#3affa4', .62), col('#1c8a6a', .4), col('#04140f', .72)], [0, .5, 1])); c.drawPaint(p)
            s.c[(g, b)] = drawn(f, rim=(0, -6, '#8affc4'))
        return s.c[(g, b)]
    def draw(s, c, t, d):
        z = 1.02 + .08 * t / d; a = t * 2.6 - 2.6; cam(c, s.sky, .1); cam(c, s.bk, .5, 0, 0, z); g = [(-.8, .7), (0, .8), (.8, .7)][min(2, int(t / d * 3))]; cam(c, s.man(g, any(x < t < x + .1 for x in (.62, 1.5))), 1, 0, 0, z); cam(c, s.sc, 1, 0, 0, z); c.save(); c.translate(540, 960); c.scale(z, z); c.translate(-540, -960)
        for i in range(26): b = a - i * .035; shape(c, [(540, 1840), (540 + math.cos(b) * 488, 1840 + math.sin(b) * 488), (540 + math.cos(b - .04) * 488, 1840 + math.sin(b - .04) * 488)], '#5affa8', .34 * (1 - i / 26))
        for i, (q, r_) in enumerate(((-1.2, 300), (-1.9, 400), (-.7, 420), (-2.3, 230))): u = ((a - q) % (2 * math.pi)) / 2.6; x, y = 540 + math.cos(q) * r_, 1840 + math.sin(q) * r_; e = max(.12, 1 - u * .7); c.drawCircle(x, y, 13, fill('#d8ffe4', e)); glow(c, x, y, 70, '#6affb0', e)
        c.restore(); glow(c, 540, 1500, 900, '#2ee08a', .16 + .03 * math.sin(t * 11))
SHOTS = [(1, '', A1), (1, 'an empire', A2), (2, '', T1), (2, 'rubber', B1), (2, 'was rich', B2), (3, '', C1), (3, 'independence', C2), (3, 'And a long', C3), (4, '', D1), (4, 'Almost', D4), (4, 'They believed', D2), (4, 'get big guns', D3), (5, '', E0), (5, 'Thousands', E1), (5, 'Through jungle', E2), (6, '', F1), (6, 'The runway', F2), (6, 'The fortress', F3), (7, 'x', G2), (7, 'and trenches', G1), (7, 'On May', G3), (8, '', H0), (8, 'was drawn', H1), (9, '', I1), (9, 'And across', I3), (9, 'Part two', I2)]
CUTS = {B2: 'The people', H1: 'North'}
