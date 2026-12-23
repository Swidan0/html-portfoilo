from film import *
import json
# ---------- figures (every pose is its own drawing) ----------
def person_back(c, x, y, s, shirt, pants, skin, hat, hatd, arm='down', load=False, hair='#1b1618'):
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, [(-62, -330), (-4, -330), (-10, -20), (-58, -20)], pants); shape(c, [(4, -330), (62, -330), (58, -20), (10, -20)], pants)
    shape(c, [(-58, -22), (-12, -22), (-10, 0), (-70, 0)], skin); shape(c, [(12, -22), (58, -22), (70, 0), (10, 0)], skin)
    if arm == 'up': limb(c, [(82, -545), (138, -640), (128, -800)], 44, 30, shirt); shape(c, [(108, -850), (150, -850), (148, -796), (110, -796)], skin); limb(c, [(-82, -540), (-112, -430), (-96, -330)], 44, 30, shirt)
    else: limb(c, [(82, -540), (112, -430), (98, -320)], 44, 30, shirt); limb(c, [(-82, -540), (-112, -430), (-98, -320)], 44, 30, shirt)
    shape(c, [(-34, -600), (34, -600), (46, -552), (100, -545), (78, -300), (-78, -300), (-100, -545), (-46, -552)], shirt); shape(c, [(-32, -640), (32, -640), (36, -560), (-36, -560)], skin)
    shape(c, [(-40, -720), (40, -720), (42, -622), (-42, -622)], hair); shape(c, [(0, -800), (70, -720, 165, -640), (0, -612, -165, -640), (-70, -720, 0, -800)], hat); shape(c, [(0, -800), (70, -720, 165, -640), (90, -624, 40, -622), (30, -720, 0, -800)], hatd)
    c.restore()
def carrier(c, x, y, s, p, shirt, pants, skin, hat, hatd, pole, load):  # side walk with a shoulder pole, 4 poses
    A = [((-70, -190), (-150, 0), (60, -190), (120, 0)), ((-20, -190), (-90, -40), (30, -190), (30, 0)), ((60, -190), (120, 0), (-70, -190), (-150, 0)), ((30, -190), (30, 0), (-20, -190), (-90, -40))][p % 4]
    b = [0, -14, 0, -14][p % 4]; c.save(); c.translate(x, y); c.scale(s, s)
    for k, (kn, ft) in enumerate(((A[0], A[1]), (A[2], A[3]))): limb(c, [(0, -340 + b), kn, ft], 74, 40, pants); shape(c, [(ft[0] - 22, ft[1] - 16), (ft[0] + 20, ft[1] - 18), (ft[0] + 58, ft[1]), (ft[0] - 24, ft[1])], skin)
    c.translate(0, b); shape(c, [(-62, -560), (52, -575), (74, -300), (-66, -300)], shirt); shape(c, [(-10, -640), (44, -640), (48, -560), (-22, -555)], skin); shape(c, [(-22, -722), (52, -722), (56, -640), (46, -620), (-20, -630)], skin)
    shape(c, [(-300, -566), (0, -604, 330, -566), (330, -552), (0, -588, -300, -552)], pole)
    for sx in (-290, 318): line(c, sx, -560, sx - 50, -300, 3, pole); line(c, sx, -560, sx + 50, -300, 3, pole); shape(c, [(sx - 78, -305), (sx + 78, -305), (sx + 52, -210), (sx - 52, -210)], load); shape(c, [(sx - 70, -305), (sx, -372, sx + 70, -305)], hatd)
    limb(c, [(10, -540), (70, -470), (96, -576)], 40, 26, shirt); shape(c, [(8, -806), (80, -720, 158, -650), (10, -622, -140, -650), (-60, -720, 8, -806)], hat); shape(c, [(8, -806), (80, -720, 158, -650), (100, -634, 40, -632), (40, -720, 8, -806)], hatd); c.restore()
def puller(c, x, y, s, p, shirt, pants, skin, helm, sash):  # hauling uphill to the right, 3 poses
    P_ = [dict(h=(0, -330), sh=(150, -520), hd=(215, -590), r=((-90, -170), (-230, 0)), f=((120, -250), (110, 0))), dict(h=(20, -290), sh=(200, -440), hd=(275, -495), r=((-110, -150), (-270, 0)), f=((150, -210), (100, 0))), dict(h=(50, -320), sh=(190, -505), hd=(258, -575), r=((-20, -170), (-150, 0)), f=((170, -230), (190, 0)))][p % 3]
    c.save(); c.translate(x, y); c.scale(s, s); h, sh, hd = P_['h'], P_['sh'], P_['hd']
    limb(c, [h, *P_['r']], 80, 38, pants); ft = P_['r'][1]; shape(c, [(ft[0] - 26, -14), (ft[0] + 20, -22), (ft[0] + 52, 0), (ft[0] - 26, 0)], skin)
    limb(c, [h, *P_['f']], 84, 42, pants); ft = P_['f'][1]; shape(c, [(ft[0] - 24, -20), (ft[0] + 24, -20), (ft[0] + 62, 0), (ft[0] - 24, 0)], skin)
    dx, dy = sh[0] - h[0], sh[1] - h[1]; l = math.hypot(dx, dy); nx, ny = -dy / l, dx / l
    shape(c, [(h[0] - nx * 62 - dx * .1, h[1] - ny * 62 - dy * .1), (sh[0] - nx * 74, sh[1] - ny * 74), (sh[0] + nx * 58, sh[1] + ny * 58), (h[0] + nx * 60 - dx * .1, h[1] + ny * 60 - dy * .1)], shirt)
    shape(c, [(h[0] - nx * 62, h[1] - ny * 62), (h[0] + nx * 60, h[1] + ny * 60), (h[0] + nx * 60 + dx * .1, h[1] + ny * 60 + dy * .1), (h[0] - nx * 62 + dx * .1, h[1] - ny * 62 + dy * .1)], sash)
    limb(c, [sh, hd], 62, 58, skin); c.save(); c.translate(*hd); c.rotate(22); shape(c, [(-36, -62), (42, -62), (44, 28), (30, 42), (-22, 38), (-36, 10)], skin); shape(c, [(-62, -46), (-58, -118, 4, -120), (64, -118, 72, -44), (0, -30, -62, -46)], helm); c.restore()
    e = (sh[0] + 60, sh[1] + 110); hnd = (sh[0] - 6, sh[1] + 8); limb(c, [sh, e, (sh[0] + 88, sh[1] + 20)], 42, 28, shirt); shape(c, [(sh[0] + 66, sh[1] - 12), (sh[0] + 112, sh[1] - 12), (sh[0] + 112, sh[1] + 34), (sh[0] + 66, sh[1] + 34)], skin); c.restore()
    return x + (sh[0] + 88) * s, y + (sh[1] + 10) * s
def cannon(c, x, y, s, a, b, w):  # field gun, side view
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(40, -190), (430, -330), (436, -306), (56, -150)], a); shape(c, [(420, -344), (462, -358), (470, -312), (428, -298)], b)
    shape(c, [(20, -215), (200, -276), (208, -240), (40, -170)], b); shape(c, [(110, -330), (150, -342), (176, -70), (128, -64)], a); shape(c, [(60, -170), (90, -120), (-330, 6), (-340, -30)], b)
    c.drawCircle(80, -100, 100, fill(w)); c.drawCircle(80, -100, 78, fill(b))
    for i in range(6): line(c, 80 + math.cos(i * math.pi / 3) * 18, -100 + math.sin(i * math.pi / 3) * 18, 80 + math.cos(i * math.pi / 3) * 84, -100 + math.sin(i * math.pi / 3) * 84, 12, w)
    c.drawCircle(80, -100, 22, fill(w)); c.restore()
def plane(c, x, y, s, a, b, ang=0):  # twin-engine transport, side
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    shape(c, [(-330, -20), (-250, -46), (170, -54), (270, -30, 282, 4), (240, 34, 120, 36), (-140, 26), (-330, -4)], a); shape(c, [(-330, -14), (-372, -130), (-300, -130), (-236, -40)], a); shape(c, [(-350, -26), (-230, -26), (-250, -14), (-360, -14)], b)
    shape(c, [(120, 4), (-10, 60), (-120, 66), (-60, 8)], b); shape(c, [(60, 18), (150, 18), (168, 34), (150, 52), (40, 52)], b); shape(c, [(204, -44), (240, -34), (252, -14), (200, -16)], b)
    for i in range(5): shape(c, [(-90 + i * 48, -30), (-70 + i * 48, -30), (-70 + i * 48, -10), (-90 + i * 48, -10)], b)
    c.restore()
class Scene:
    def camera(s, t, d): return 0, 0, 1
    def layers(s, c, t, d, L):  # L: [(image, depth, enter_time, from_dy)]
        cx, cy, z = s.camera(t, d)
        for im, dep, t0, fy in L: k = 1 - snap(t, t0) if fy else 0; put(c, im, cx * dep, cy * dep + fy * k, 1 + (z - 1) * dep)
# ---------- 1. the valley at dawn : cold teal + pale amber ----------
class S1(Scene):
    def __init__(s):
        s.sky = sky([(0, '#2f5560'), (520, '#6f9a96'), (900, '#e8cf9c'), (1300, '#d9b987')], glow=(760, 860, 300, '#fff0c4', .8), streak=.5, streakcol='#f7e6bd')
        s.L = [ridge(900, 230, 11, '#7fa39b', '#c9c29f', 330, 9, light='#f2dca8', side=-1), ridge(1010, 300, 5, '#4f7f80', '#a9b79f', 330, 8, light='#dccf9f', side=-1), ridge(1150, 230, 23, '#2f6167', '#86a196', 300, 7, light='#a9b88f', side=-1)]
        s.fog = [mistband(1090, 110, '#efdfb6', .75, 4), mistband(1290, 130, '#cfd3b8', .8, 8)]
        def fort(c):
            shape(c, [(-90, 1330), (300, 1296), (820, 1300), (1170, 1340), (1170, 2010), (-90, 2010)], '#4d6f66')
            shape(c, [(430, 1318), (640, 1318), (560, 1420), (300, 1420)], '#8fa08a')
            for x, y, w in ((180, 1348, 80), (300, 1332, 54), (720, 1334, 60), (840, 1352, 84), (960, 1340, 50), (90, 1376, 70)): shape(c, [(x - w / 2, y), (x - w * .3, y - 22), (x + w * .3, y - 22), (x + w / 2, y)], '#2e4f4f'); shape(c, [(x - w * .1, y - 12), (x + w * .1, y - 12), (x + w * .1, y), (x - w * .1, y)], '#e9b867')
        s.fort = drawn(fort, tint=('#ffffff', '#5c7a78'))
        def fg(c):
            shape(c, [(-90, 1560), (120, 1530), (420, 1580), (760, 1566), (1170, 1610), (1170, 2010), (-90, 2010)], '#17302f')
            for i in range(9): x = 470 + i * 78; y = 1600 + (i % 2) * 4; shape(c, [(x, y), (x + 10, y - 40), (x + 70, y - 40), (x + 82, y), (x + 70, y + 12), (x + 6, y + 12)], '#223f3b' if i % 2 else '#1c3836')
            # lone soldier seen from behind, sitting on the sandbags
            shape(c, [(700, 1566), (690, 1470, 742, 1330), (800, 1300), (868, 1300), (930, 1334), (980, 1470, 972, 1566)], '#263a35'); shape(c, [(796, 1316), (872, 1316), (866, 1250), (804, 1250)], '#a8795a')
            shape(c, [(790, 1268), (784, 1190), (884, 1190), (880, 1268), (860, 1286), (812, 1286)], '#8f6349'); shape(c, [(758, 1236), (760, 1140, 834, 1136), (910, 1140, 912, 1236), (834, 1254, 758, 1236)], '#3c564b'); shape(c, [(758, 1228), (834, 1246, 912, 1228), (914, 1242), (834, 1260, 756, 1242)], '#2b4139')
            limb(c, [(742, 1346), (690, 1440), (716, 1540)], 62, 44, '#22342f'); limb(c, [(930, 1346), (992, 1440), (960, 1540)], 62, 44, '#1d2e2a'); line(c, 1010, 1580, 1052, 1170, 13, '#1a2422'); shape(c, [(1000, 1590), (1024, 1590), (1040, 1440), (1018, 1440)], '#4a3427')
        s.fg = drawn(fg, tint=('#ffffff', '#6f8a86'), rim=(5, 4, '#f0c98a')); s.leaf = drawn(lambda c: [blade(c, -60, 560 + i * 60, -.5 + i * .32, 470 - i * 30, 44, '#12282a', .3) for i in range(5)])
    def camera(s, t, d): return -18 * t / d, 10 * t / d, 1 + .06 * t / d
    def draw(s, c, t, d):
        s.layers(c, t, d, [(s.sky, .2, 0, 0), (s.L[0], .5, .0, 700), (s.L[1], .8, .1, 800)]); put(c, s.fog[0], -60 + 14 * t, 0); s.layers(c, t, d, [(s.L[2], 1.1, .2, 900), (s.fort, 1.4, .32, 900)])
        cx = -18 * t / d * 1.4; line(c, 540 + cx, 1322, 540 + cx, 1216, 4, '#23393a') if t > .55 else None
        if t > .55: flag(c, 542 + cx, 1216, 74, 46, t, ['#2f4b7c', '#efe6cf', '#b5423a'])
        put(c, s.fog[1], 40 - 18 * t, 0, a=.8); s.layers(c, t, d, [(s.fg, 2.2, .45, 900), (s.leaf, 3.2, .6, -500)])
# ---------- 2. rubber plantation : burnt ochre ----------
class S2(Scene):
    def __init__(s):
        s.sky = sky([(0, '#a9541f'), (700, '#e39a3d'), (1150, '#f7d27c'), (1400, '#d98f3c')], glow=(540, 1010, 260, '#fff2b8', .9), streak=.45, streakcol='#ffd98a')
        def trees(rows, c1, c2, base, w, seed):
            def f(c):
                r = rng(seed); shape(c, [(-90, base), (1170, base), (1170, 2010), (-90, 2010)], c2)
                for i, x in enumerate(rows):
                    q = r.uniform(-.02, .02); shape(c, [(x - w / 2 + q * 900, -90), (x + w / 2 + q * 900, -90), (x + w * .62, base + 8), (x - w * .62, base + 8)], c1)
                    for k in range(3): y = base - w * (4.2 - k * .7); line(c, x - w * .34, y, x + w * .32, y + w * .3, max(2, w * .05), '#f7dba0')
                    shape(c, [(x - w * .2, base - w * 1.9), (x + w * .24, base - w * 1.9), (x + w * .16, base - w * 1.55), (x - w * .12, base - w * 1.55)], '#f3dfb4')
                for i in range(12): x = r.uniform(-90, 1170); shape(c, [(x - r.uniform(130, 260), -90), (x, r.uniform(120, 330) + w * .6, x + r.uniform(130, 260), -90)], c1)
            return f
        s.far = drawn(trees([90, 230, 370, 500, 640, 770, 900, 1020], '#c97a35', '#c07a33', 1190, 34, 1), haze=('#f3c06a', .28)); s.mid = drawn(trees([20, 260, 820, 1060], '#8a4320', '#97501f', 1330, 74, 2)); s.near = drawn(trees([-20, 1100], '#3d1a14', '#4a2015', 1620, 170, 3), tint=('#ffffff', '#8a6a5a'), rim=(7, 0, '#e98d3c'))
        cols = dict(shirt='#2b2630', pants='#1f1c26', skin='#7c4327', hat='#f0d59a', hatd='#c79650', pole='#2a1713', load='#5b2c18')
        s.walk = [drawn(lambda c, p=p: carrier(c, 420, 830, .95, p, **cols), 860, 880, 0, 0, rim=(5, 3, '#ffcf7a')) for p in range(4)]
        def boss(c):  # colonial overseer, white suit and sun helmet, from behind, very still
            shape(c, [(-46, -420), (-4, -420), (-8, 0), (-44, 0)], '#e9dcbe'); shape(c, [(4, -420), (46, -420), (44, 0), (8, 0)], '#d8c8a4'); shape(c, [(-92, -610), (-40, -640), (40, -640), (92, -610), (74, -360), (-74, -360)], '#f6ecd2')
            limb(c, [(-84, -600), (-120, -500), (-40, -440)], 46, 32, '#eadfc2'); limb(c, [(84, -600), (120, -500), (40, -440)], 46, 32, '#d8c8a4'); shape(c, [(-30, -690), (30, -690), (36, -630), (-36, -630)], '#c98d63'); shape(c, [(-40, -760), (40, -760), (40, -680), (-40, -680)], '#8a5a3c')
            shape(c, [(-84, -734), (-60, -748), (-54, -826, 0, -830), (54, -826, 60, -748), (84, -734), (0, -712, -84, -734)], '#fbf3dc')
        s.boss = drawn(boss, 300, 900, 150, 860, rim=(5, 2, '#fff6d8'))
    def camera(s, t, d): return 30 - 60 * t / d, 0, 1.02 + .03 * t / d
    def draw(s, c, t, d):
        s.layers(c, t, d, [(s.sky, .1, 0, 0), (s.far, .5, .0, 600)]); cx = 30 - 60 * t / d
        di(c, s.boss, 640 + cx, 520 + 1200 * (1 - snap(t, .35)));
        put(c, s.mid, cx, 900 * (1 - snap(t, .12)))
        k = int(t * 7); di(c, s.walk[k % 4], -760 + k * 34, 745); di(c, s.walk[(k + 2) % 4], -1420 + k * 34, 760)
        put(c, s.near, cx * 2.4, 900 * (1 - snap(t, .25)), 1.03)
# ---------- 3. independence : one red ----------
class S3(Scene):
    def __init__(s):
        s.sky = sky([(0, '#7a1420'), (700, '#c22a28'), (1200, '#ef7a45'), (1500, '#f5a562')], glow=(540, 1060, 330, '#ffd38a', .7), streak=.5, streakcol='#f0673f')
        def sq(c):
            for x, w, h in ((-60, 200, 330), (150, 130, 250), (820, 150, 280), (985, 220, 380)): shape(c, [(x, 1240), (x, 1240 - h), (x + w, 1240 - h), (x + w, 1240)], '#a5282a'); shape(c, [(x - 16, 1240 - h), (x + w + 16, 1240 - h), (x + w - 14, 1200 - h), (x + 14, 1200 - h)], '#8c1f26'); [shape(c, [(x + 24 + i * 46, 1240 - h + 50), (x + 46 + i * 46, 1240 - h + 50), (x + 46 + i * 46, 1240 - h + 110), (x + 24 + i * 46, 1240 - h + 110)], '#f0a35a') for i in range(int((w - 30) / 46))]
            shape(c, [(-90, 1236), (1170, 1236), (1170, 1500), (-90, 1500)], '#b2382c'); shape(c, [(400, 1240), (420, 1010), (660, 1010), (680, 1240)], '#5a1019'); shape(c, [(392, 1010), (688, 1010), (688, 992), (392, 992)], '#f2c88a')
            # speaker on the platform, tiny, light suit
            shape(c, [(506, 996), (512, 900), (528, 880), (556, 880), (572, 900), (578, 996)], '#f3dcb0'); shape(c, [(528, 884), (528, 836), (558, 836), (558, 884)], '#9a5a3a'); shape(c, [(526, 846), (526, 828), (560, 828), (560, 846)], '#2a1016'); limb(c, [(570, 900), (612, 870), (636, 820)], 18, 12, '#f3dcb0'); line(c, 494, 996, 500, 900, 4, '#2a1016')
        s.sq = drawn(sq)
        def crowd(seed, y, sc, n, dark, up):
            def f(c):
                r = rng(seed)
                for i in range(n): x = -60 + i * 1200 / (n - 1) + r.uniform(-18, 18); u = up and r.random() < .55; person_back(c, x, y + r.uniform(-18, 18) + 420 * sc, sc, dark, dark, '#7d3524', '#f0c583' if r.random() < .7 else '#d99d5c', '#c27a45', 'up' if u else 'down')
            return f
        s.cr = [[drawn(crowd(4, 1360, .30, 13, '#7a1a20', u)) for u in (0, 1)], [drawn(crowd(7, 1500, .5, 9, '#4c0f18', u), rim=(3, 4, '#ff9a5c')) for u in (0, 1)], [drawn(crowd(12, 1700, .86, 6, '#26080f', u), rim=(4, 5, '#ff8a4c')) for u in (0, 1)]]
    def camera(s, t, d): return 0, 24 * t / d, 1 + .07 * t / d
    def draw(s, c, t, d):
        s.layers(c, t, d, [(s.sky, .2, 0, 0), (s.sq, .7, .05, 700)]); k = 1 - snap(t, .15); line(c, 540, 830 + 900 * k, 540, 330 + 900 * k, 9, '#3a0a12'); flag(c, 544, 334 + 900 * k, 400, 260, t * .8, ['#d5232b'], '#ffd23f', seg=26, amp=.12)
        for i, (t0, b) in enumerate(((.2, 2.6), (.3, 2.75), (.4, 2.9))): s.layers(c, t, d, [(s.cr[i][1 if t > b else 0], 1 + i * .5, t0, 800)])
# ---------- 4. the fortress in the bowl : dusty lilac + khaki ----------
class S4(Scene):
    def __init__(s):
        s.sky = sky([(0, '#5b5478'), (600, '#a58ea0'), (1000, '#ecc9a5'), (1200, '#d9b594')], glow=(300, 930, 280, '#ffe9c0', .7), streak=.4, streakcol='#f3dcc6')
        s.L = [ridge(820, 330, 31, '#87789a', '#c7aaa8', 380, 8, light='#efcfb4', side=1), ridge(980, 420, 37, '#5a5078', '#9b8595', 380, 7, light='#cfa9a0', side=1)]; s.fog = mistband(1080, 100, '#f0d9bd', .7, 5)
        def base(c):
            shape(c, [(-90, 1180), (400, 1150), (800, 1152), (1170, 1190), (1170, 2010), (-90, 2010)], '#a08a63'); shape(c, [(500, 1172), (590, 1172), (820, 1760), (150, 1760)], '#cbb488'); [shape(c, [(541 - i * 3 - 3, 1200 + i * i * 14), (541 - i * 3 + 3 + i, 1200 + i * i * 14), (541 - i * 4 + 5 + i * 2, 1224 + i * i * 15), (541 - i * 4 - 5, 1224 + i * i * 15)], '#efe0b8') for i in range(6)]
            for x, y, s_ in ((210, 1230, .5), (900, 1236, .55), (90, 1330, .85), (1010, 1350, .9), (330, 1200, .35), (770, 1204, .38)):
                c.save(); c.translate(x, y); c.scale(s_, s_); shape(c, [(-170, 60), (-130, -50), (130, -50), (170, 60)], '#6f6047'); shape(c, [(-130, -50), (-100, -80), (100, -80), (130, -50)], '#8a7855'); shape(c, [(-70, 0), (70, 0), (64, 34), (-64, 34)], '#2c2633'); [shape(c, [(-150 + i * 50, 60), (-146 + i * 50, 36), (-108 + i * 50, 36), (-104 + i * 50, 60)], '#b79f73') for i in range(7)]; c.restore()
        s.base = drawn(base, tint=('#ffffff', '#8c7a78'))
        def wire(c):
            shape(c, [(-90, 1600), (300, 1572), (760, 1590), (1170, 1560), (1170, 2010), (-90, 2010)], '#2f2838')
            for i in range(7): x = -40 + i * 195; shape(c, [(x, 1640), (x + 14, 1640), (x + 40, 1400), (x + 28, 1398)], '#241e2d')
            for k in range(3):
                pts = [(x, 1450 + k * 62 + 12 * math.sin(x * .02 + k)) for x in range(-90, 1171, 30)]
                for a, b in zip(pts, pts[1:]): line(c, *a, *b, 3.2, '#241e2d'); line(c, a[0] - 8, a[1] - 9, a[0] + 8, a[1] + 9, 2.6, '#241e2d'); line(c, a[0] - 8, a[1] + 9, a[0] + 8, a[1] - 9, 2.6, '#241e2d')
        s.wire = drawn(wire); s.pl = drawn(lambda c: plane(c, 400, 160, .95, '#5f5a63', '#353040', 5), 800, 320, 0, 0, rim=(3, 5, '#ffe3b8'))
    def camera(s, t, d): return 0, -40 * t / d, 1.0 + .08 * t / d
    def draw(s, c, t, d):
        s.layers(c, t, d, [(s.sky, .2, 0, 0), (s.L[0], .5, .0, 700)]); put(c, s.fog, 10 * t - 40, 0); g = snap(t, d * .62, .25); s.layers(c, t, d, [(s.L[1], .9, .1, 800), (s.base, 1.3, .22, 900)])
        c.save(); u = t / d; x = -420 + 1500 * u; y = 560 + 330 * u; z = 1 - .35 * u; c.translate(x, y); c.scale(z, z); di(c, s.pl, -400, -160); blur = int(t * 24) % 2
        for px in (170,): shape(c, [(px, 20), (px + 8, -44 if blur else -30), (px + 14, 20), (px + 8, 84 if blur else 70)], '#efe0c8', .5)
        c.restore(); s.layers(c, t, d, [(s.wire, 2.4, .35, 700)])
# ---------- 5. by hand, at night : midnight blue ----------
class S5(Scene):
    def __init__(s):
        s.sky = sky([(0, '#0b1734'), (700, '#1f3f6b'), (1300, '#4f7f9c'), (1600, '#3b6888')], glow=(800, 470, 260, '#bfe0e6', .55), streak=.35, streakcol='#7fb0c4')
        s.L = [ridge(980, 380, 41, '#27507a', '#4c7f9a', 420, 7, light='#7fb1c2', side=-1), ridge(0, 0, 45, '#143357', '#2a5a7c', 460, pts=[(-90, 1340), (300, 1150), (520, 1110), (900, 820), (1170, 700)], light='#5f97b0', side=-1)]
        s.fog = mistband(1180, 150, '#9cc6cf', .5, 6); s.bam = drawn(lambda c: [bamboo(c, x, 2010, -90, w, a, b, i, .04) for i, (x, w, a, b) in enumerate(((60, 38, '#1c4668', '#123452'), (180, 26, '#1c4668', '#123452'), (990, 34, '#1c4668', '#123452')))])
        s.g0, s.g1 = (-90, 1640), (1170, 1180)
        s.slope = ridge(0, 0, 49, '#0b2140', '#081630', 300, pts=[(-90, 1640), (250, 1510), (420, 1462), (800, 1310), (1170, 1180)], light='#2f648a', side=-1, speck=.8)
        cols = [dict(shirt='#3f7a86', pants='#25506a', skin='#b98a68', helm='#8fa86f', sash='#d8c48c'), dict(shirt='#356a7c', pants='#1f4660', skin='#a97a5a', helm='#7c9a68', sash='#b86a4a'), dict(shirt='#478590', pants='#2a5770', skin='#c0916e', helm='#98b078', sash='#d8c48c')]
        s.men = [[drawn(lambda c, p=p, q=q: puller(c, 330, 720, 1, p, **q), 760, 780, 0, 0, tint=('#ffffff', '#8fa8c4'), rim=(-6, 4, '#d9f0ee')) for p in range(3)] for q in cols]
        s.gun = drawn(lambda c: cannon(c, 420, 420, .95, '#3c5663', '#253d4d', '#17293a'), 900, 460, 0, 0, rim=(-5, 4, '#cfe9ea'))
        s.fg = drawn(lambda c: [blade(c, 1130, 1500 + i * 60, math.pi + .1 + i * .28, 520 - i * 36, 50, '#050d1e', .15) for i in range(5)] + [blade(c, -70, 300 + i * 50, -.3 + i * .34, 420, 46, '#071227', .3) for i in range(4)])
    def camera(s, t, d): return -30 * t / d, 16 * t / d, 1.0 + .05 * t / d
    def draw(s, c, t, d):
        s.layers(c, t, d, [(s.sky, .2, 0, 0)]); c.drawCircle(800, 470, 92, fill('#eaf6ee')); s.layers(c, t, d, [(s.L[0], .5, .0, 700), (s.bam, .7, .1, -900), (s.L[1], .8, .1, 800)]); put(c, s.fog, 12 * t - 40, 0); s.layers(c, t, d, [(s.slope, 1, .2, 900)])
        n = max(0, t - .7); beat = int(n / .95); u = n - beat * .95; pull = beat + snap(u, .22, .16); p = 0 if u < .22 else 1 if u < .6 else 2; a = math.atan2(-460, 1260); k = 1 - snap(t, .4, .25)
        ox = pull * 13 - 900 * k; g = lambda x: 1640 + (x + 90) * -.3651
        hands = []
        def at(x): return x + ox, g(x + ox) + 8
        gx, gy = at(105); c.save(); c.translate(gx, gy); c.rotate(math.degrees(a)); c.scale(.8, .8); di(c, s.gun, -500, -420); c.restore()
        men = [(300, .6, 0), (455, .6, 1), (610, .6, 2), (765, .6, 0)]
        c.drawPath(_rope([(gx + 60, gy - 150)] + [(at(x)[0] + 150 * sc, at(x)[1] - 512 * sc) for x, sc, _ in men]), skia.Paint(AntiAlias=True, Color=col('#d8c48c'), StrokeWidth=7, Style=skia.Paint.kStroke_Style))
        for i, (x, sc, q) in enumerate(men): mx, my = at(x); c.save(); c.translate(mx, my); c.scale(sc, sc); di(c, s.men[q][(p + (i % 2) * (p == 2)) % 3], -330, -720); c.restore()
        s.layers(c, t, d, [(s.fg, 2.6, .5, 700)])
def _rope(pts):
    p = skia.Path(); p.moveTo(*pts[0])
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): p.quadTo((x0 + x1) / 2, (y0 + y1) / 2 + 14, x1, y1)
    return p
# ---------- 6. the mountains open fire : black + orange ----------
class S6(Scene):
    def __init__(s):
        s.sky = sky([(0, '#1a0f1c'), (600, '#5a1f22'), (1000, '#c8481f'), (1250, '#f08a35')], glow=(540, 1130, 380, '#ffb347', .6), streak=.5, streakcol='#e0622c')
        s.L = [ridge(900, 340, 52, '#5e2226', '#a63f24', 330, 8, light='#e2662f', side=1), ridge(1020, 480, 57, '#1c1018', '#4a1a1e', 420, 7, light='#8a2f22', side=1)]
        s.gr = drawn(lambda c: [shape(c, [(-90, 1210), (500, 1180), (1170, 1220), (1170, 2010), (-90, 2010)], '#6e2a1f'), shape(c, [(470, 1204), (610, 1204), (1000, 1900), (40, 1900)], '#a34a2a'), [shape(c, [(x - 70, y), (x - 40, y - 12), (x + 40, y - 12), (x + 70, y), (x + 40, y + 14), (x - 40, y + 14)], '#4c1a18') for x, y in ((430, 1420), (640, 1520), (520, 1330))]], tint=('#ffffff', '#5a3a3a'))
        s.wreck = drawn(lambda c: (plane(c, 400, 200, .8, '#2a1216', '#160a0f', -9), shape(c, [(120, 300), (680, 250), (700, 300), (120, 330)], '#1a0b0f')), 800, 360, 0, 0, rim=(-5, 5, '#ff9a3c'))
        s.fg = drawn(lambda c: [shape(c, [(-90, 1660), (260, 1600), (620, 1650), (1170, 1590), (1170, 2010), (-90, 2010)], '#120910')] + [shape(c, [(30 + i * 84, 1650), (40 + i * 84, 1608), (100 + i * 84, 1604), (112 + i * 84, 1646), (100 + i * 84, 1660), (36 + i * 84, 1662)], '#1d0f16' if i % 2 else '#241319') for i in range(13)], rim=(0, 5, '#e2662f'))
        s.m = [(130, 700, .5), (930, 640, .9), (390, 860, 1.25), (700, 790, 1.6), (250, 760, 2.1), (1000, 730, 2.4), (560, 840, 2.9), (90, 780, 3.3), (820, 700, 3.8), (330, 720, 4.3), (680, 850, 4.9), (960, 660, 5.4)]
        s.h = [(420, 1400), (720, 1560), (560, 1300), (330, 1540), (800, 1390), (480, 1480), (640, 1350), (250, 1420), (860, 1500), (560, 1560), (400, 1310), (720, 1420)]
    def draw(s, c, t, d):
        sh = 0
        for (_, _, t0) in s.m:
            q = t - t0 - .55
            if 0 <= q < .3: sh = (1 - q / .3) * 13 * (1 if int(q * 30) % 2 else -1)
        c.save(); c.translate(sh, sh * .6); z = 1.02 + .05 * t / d
        put(c, s.sky, 0, 0, z); put(c, s.L[0], 0, 600 * (1 - snap(t, 0)), z); put(c, s.L[1], 0, 700 * (1 - snap(t, .08)), z)
        for i, (x, y, t0) in enumerate(s.m):
            q = t - t0
            if 0 <= q < .2: burst(c, x, y, 78 - 120 * q, int(q * 15) + i, ['#ffcf5a', '#fff6d0'])
            if 0 <= q < .55:
                hx, hy = s.h[i]; u = q / .55
                for k in range(5): v = cl(u - k * .035); px = x + (hx - x) * v; py = y + (hy - y) * v - 330 * math.sin(math.pi * v); c.drawCircle(px, py, 9 - k * 1.5, fill('#ffe9a8', 1 - k * .18))
        put(c, s.gr, 0, 800 * (1 - snap(t, .16)), z); di(c, s.wreck, 230, 1090 + 800 * (1 - snap(t, .2)))
        for i, (x, y, t0) in enumerate(s.m):
            hx, hy = s.h[i]; q = t - t0 - .55
            if q >= 0:
                g = 1 - (1 - cl(q / 1.4)) ** 3
                if q > .1: puff(c, hx, hy - 60 - 190 * g, 40 + 95 * g, i, '#3a1519', 6); puff(c, hx + 14, hy - 30 - 120 * g, 30 + 60 * g, i + 40, '#5a2020', 4)
                if q < .3: burst(c, hx, hy - 40, 90 + 420 * q, int(q * 12) + i * 3, ['#f0641e', '#ffb02e', '#fff3c0'])
        put(c, s.fg, 0, 700 * (1 - snap(t, .3)), 1.04); c.restore()
        for (_, _, t0) in s.m:
            if 0 <= t - t0 - .55 < .06: c.drawColor(skia.Color(255, 220, 150, 70))
# ---------- 7. fifty-six days : rain, grey-green ----------
class S7(Scene):
    def __init__(s):
        s.sky = sky([(0, '#39474a'), (800, '#6c7f7a'), (1400, '#93a08f')], streak=.5, streakcol='#aab5a4'); s.L = ridge(980, 260, 61, '#51625f', '#7d8c80', 400, 8)
        def trench(c): shape(c, [(200, 1300), (900, 1300), (960, 2010), (150, 2010)], '#4a493e'); shape(c, [(-90, 1100), (240, 1070), (300, 1340), (180, 2010), (-90, 2010)], '#3b3a33'); shape(c, [(1170, 1060), (840, 1090), (800, 1360), (900, 2010), (1170, 2010)], '#33332e'); shape(c, [(240, 1070), (840, 1090), (800, 1360), (300, 1340)], '#5b5a4c'); [line(c, 130 + i * 30, 1110 + i * 8, 110 + i * 24, 1900, 5, '#2b2b27') for i in range(4)]; [line(c, 900 + i * 60, 1100, 930 + i * 60, 1900, 5, '#262622') for i in range(4)]
        s.tr = drawn(trench, tint=('#ffffff', '#6a746e'))
        def man(c):  # soldier close: helmet pulled low, poncho as one big shape
            shape(c, [(90, 2010), (130, 1560, 330, 1395), (440, 1330), (640, 1330), (760, 1400), (960, 1560, 990, 2010)], '#4a5742'); shape(c, [(640, 1330), (760, 1400), (960, 1560, 990, 2010), (700, 2010), (720, 1600, 640, 1330)], '#3b4737')
            shape(c, [(440, 1200), (640, 1200), (652, 1370), (540, 1440), (430, 1370)], '#9c7458'); shape(c, [(440, 1250), (640, 1220), (646, 1290), (540, 1330), (436, 1300)], '#6e4e3d'); shape(c, [(400, 1360), (440, 1330), (540, 1440), (640, 1330), (690, 1370), (560, 1520), (520, 1520)], '#56654c')
            shape(c, [(424, 940), (656, 940), (654, 1180), (628, 1262), (462, 1262), (428, 1180)], '#b48866'); shape(c, [(424, 940), (656, 940), (655, 1052), (540, 1074), (425, 1052)], '#5b4336')  # helmet shadow hides the eyes
            line(c, 548, 1066, 562, 1138, 3, '#7c573f'); line(c, 562, 1138, 536, 1144, 3, '#7c573f'); line(c, 498, 1196, 584, 1192, 3.4, '#6e4a37'); [line(c, 470 + i * 24, 1222 + (i % 2) * 10, 473 + i * 24, 1236 + (i % 2) * 10, 2, '#7c5a45') for i in range(7)]
            shape(c, [(372, 984), (366, 730, 540, 720), (716, 730, 708, 984), (540, 1030, 372, 984)], '#5c6b4e'); shape(c, [(540, 720), (716, 730, 708, 984), (650, 1004, 610, 1012), (640, 830, 540, 720)], '#4a583f'); shape(c, [(356, 972), (540, 1024, 724, 972), (728, 996), (540, 1050, 352, 996)], '#3f4b36')
            line(c, 432, 1010, 470, 1256, 5, '#39402f'); line(c, 648, 1010, 618, 1256, 5, '#39402f')
        s.man = [drawn(man, tint=('#ffffff', '#7c8a80'), rim=(-5, 6, '#c8d2bd'), oy=M + k * 10) for k in (0, 1)]
        # the bunker, the winning flag
        s.sky2 = sky([(0, '#6d5a4a'), (700, '#c79a62'), (1200, '#f3d48f')], glow=(540, 1000, 320, '#fff0bf', .8), streak=.5, streakcol='#ffe3a6'); s.h2 = ridge(1020, 230, 66, '#8f7350', '#cda56b', 320, 8, light='#f7dba0', side=1)
        def bunk(c): shape(c, [(-90, 1520), (150, 1440), (250, 1200, 540, 1180), (830, 1200, 930, 1440), (1170, 1520), (1170, 2010), (-90, 2010)], '#4e3a2c'); shape(c, [(400, 1500), (420, 1380), (660, 1380), (680, 1500), (690, 2010), (390, 2010)], '#1e1512'); [shape(c, [(-90 + i * 100, 1540 + (i % 3) * 22), (-76 + i * 100, 1498 + (i % 3) * 22), (0 + i * 100, 1494 + (i % 3) * 22), (14 + i * 100, 1540 + (i % 3) * 22)], '#5f4733' if i % 2 else '#6b513a') for i in range(13) if not 4 <= i <= 6]
        s.bunk = drawn(bunk, tint=('#ffffff', '#7a6455'), rim=(5, 6, '#f5c77c'))
        def vic(c): person_back(c, 200, 620, .78, '#4f5a3a', '#38402c', '#8d5a3c', '#7c7a45', '#5f5d34', 'up')
        s.vic = drawn(vic, 420, 660, 0, 0, rim=(4, 4, '#ffdf9c')); s.cut = .62
    def draw(s, c, t, d):
        tc = d * s.cut
        if t < tc:
            z = 1 + .05 * t / tc; put(c, s.sky, 0, 0, z); put(c, s.L, 0, 0, z); put(c, s.tr, 0, 800 * (1 - snap(t, .02)), z); put(c, s.man[int(t / .9) % 2], 0, 900 * (1 - snap(t, .1)), 1 + .09 * t / tc)
            r = rng(int(t * 30)); [line(c, x, y, x - 16, y + ln, 2.4, '#dfe8dc', .42) for x, y, ln in zip(r.uniform(-20, 1130, 150), r.uniform(-120, 1920, 150), r.uniform(60, 150, 150))]
            if getattr(s, 'cover', 0): return
            n = int(1 + 55 * cl((t - .3) / (tc - .7))); text(c, 'DAY', 540, 372, 62, '#dfe8dc', track=14); text(c, str(n), 540, 610, 250, '#f1f4e6')
        else:
            q = t - tc; put(c, s.sky2, 0, 0); put(c, s.h2, 0, 600 * (1 - snap(q, 0, .15))); put(c, s.bunk, 0, 800 * (1 - snap(q, .05, .18))); k = 900 * (1 - snap(q, .15, .18)); line(c, 566, 1190 + k, 590, 640 + k, 10, '#2b1c14'); flag(c, 594, 640 + k, 330, 214, t, ['#cf2a28'], '#ffd23f', seg=22, amp=.13); di(c, s.vic, 300, 590 + k)
# ---------- 8. the line : bone paper on dark table ----------
class S8(Scene):
    def __init__(s):
        g = json.load(open('data/vnm.json'))['features'][0]['geometry']['coordinates'][0]; f = lambda lon, lat: (540 + (lon - 106.1) * 74 * .96, 920 - (lat - 16) * 74)
        P_ = [f(*p) for p in g]; s.cy = f(0, 17)[1]
        s.table = sky([(0, '#1d2b2a'), (900, '#2f4541'), (1920, '#16211f')], glow=(540, 900, 620, '#5d7a68', .55), streak=.35, streakcol='#46625a')
        def part(top, h, h2):
            def fn(c):
                c.save(); c.clipRect(skia.Rect.MakeLTRB(-90, -90, 1200, s.cy) if top else skia.Rect.MakeLTRB(-90, s.cy, 1200, 2100)); shape(c, P_, h)
                for k in range(8): r = rng(k + 10 * top); pass
                c.restore()
            return fn
        def coast(c): shape(c, [(x + 14, y + 20) for x, y in P_], '#0d1514')
        s.sh = drawn(coast); s.whole = drawn(lambda c: shape(c, P_, '#e9dcb8'), tint=('#ffffff', '#d8c6a0'), rim=(-3, 3, '#fffbe6')); s.N = drawn(part(1, '#c9473a', ''), tint=('#ffffff', '#e8c8c0'), rim=(-3, 3, '#ffb39a')); s.S = drawn(part(0, '#d9b25a', ''), tint=('#ffffff', '#d8c6a0'), rim=(-3, 3, '#fff0b8'))
        def hand(c):  # sleeve and hand holding a pen, coming from the right
            shape(c, [(700, 40), (330, -60), (300, 40), (680, 200)], '#141a22'); shape(c, [(345, -66), (300, -76), (268, 40), (312, 52)], '#efe9da'); shape(c, [(290, -66), (150, -70), (74, -34), (52, 8), (84, 34), (180, 46), (272, 36)], '#c08f6c'); shape(c, [(150, -110), (166, -100), (28, 60), (0, 74), (12, 46)], '#101418'); shape(c, [(28, 60), (0, 74), (12, 46)], '#e6c36a'); shape(c, [(230, -34), (140, -40), (66, -10), (62, 16), (92, 22), (150, 4), (236, 14)], '#cd9c78'); line(c, 92, 22, 150, 4, 3, '#94674a'); line(c, 150, 4, 214, 12, 3, '#94674a')
        s.hand = drawn(hand, 820, 380, 20, 160, rim=(3, 4, '#9ab8a4'))
    def draw(s, c, t, d):
        z = 1 + .04 * t / d; put(c, s.table, 0, 0, z); k = 1000 * (1 - snap(t, .05, .22)); a, b = 1.7, 2.35; u = cl((t - a) / (b - a)); sp = snap(t, b + .35, .16) * 26
        if t < b + .35: put(c, s.sh, 0, k); put(c, s.whole, 0, k)
        else: put(c, s.sh, 0, -sp, a=.8); put(c, s.N, 0, -sp); put(c, s.S, 0, sp); text(c, 'NORTH', 850, s.cy - 270, 74, '#ff9d8a', track=6); text(c, 'SOUTH', 330, s.cy + 300, 74, '#ffd98a', track=6)
        x0, x1 = 420, 760
        if u > 0 and t < b + .35: line(c, x0, s.cy, x0 + (x1 - x0) * u, s.cy, 9, '#141a22')
        hx = 1200 - (1200 - x0) * snap(t, a - .3, .22) if t < a else x0 + (x1 - x0) * u if t < b + .2 else x1 + 900 * snap(t, b + .2, .2)
        if t > a - .3: di(c, s.hand, hx - 20, s.cy - 160 - 74)
        if t > d - 2.2: [line(c, 660 + i * 34, s.cy, 680 + i * 34, s.cy, 5, '#e9dcb8') for i in range(10)], text(c, '17TH PARALLEL', 830, s.cy - 24, 42, '#e9dcb8', track=4)
# ---------- 9. across the ocean : violet night ----------
class S9(Scene):
    def __init__(s):
        s.sky = sky([(0, '#120f2b'), (700, '#3a2c66'), (1150, '#8a5a8e'), (1300, '#c98a94')], glow=(540, 1120, 420, '#f0b3a0', .5), streak=.5, streakcol='#7a5a96')
        s.sea = ridge(0, 0, 71, '#4a3a70', '#0c0a1e', 520, pts=[(-90, 1240), (1170, 1240)])
        def ship(c):
            shape(c, [(40, 330), (0, 250), (760, 262), (900, 206), (868, 330)], '#1b1533'); shape(c, [(300, 254), (310, 180), (560, 180), (590, 256)], '#241c42'); shape(c, [(360, 182), (372, 118), (500, 118), (512, 182)], '#1b1533'); shape(c, [(430, 120), (436, 14), (448, 14), (454, 120)], '#120e26'); [line(c, 404 + i * 6, 40 + i * 26, 482 - i * 6, 40 + i * 26, 6, '#120e26') for i in range(3)]
            shape(c, [(210, 256), (200, 170), (268, 162), (280, 256)], '#2c2350'); shape(c, [(630, 258), (640, 222), (706, 220), (716, 258)], '#241c42'); line(c, 700, 232, 792, 212, 9, '#120e26'); shape(c, [(120, 254), (128, 220), (184, 220), (190, 254)], '#241c42'); line(c, 130, 232, 56, 216, 9, '#120e26'); [shape(c, [(382 + i * 26, 138), (396 + i * 26, 138), (396 + i * 26, 150), (382 + i * 26, 150)], '#ffdf9a') for i in range(5)]
        s.ship = drawn(ship, 920, 350, 0, 0, rim=(-4, 5, '#f3b8a6')); s.wave = [drawn(lambda c, k=k: shape(c, [(-90, 1430 + k * 130)] + [(-90 + i * 105 + 52 + k * 30, 1400 + k * 130 + (i % 2) * 34, -90 + (i + 1) * 105, 1430 + k * 130) for i in range(13)] + [(1290, 2010), (-90, 2010)], ['#2a2150', '#1a1538', '#0d0a20'][k]), rim=(0, 4, ['#8a6aa8', '#54407c', '#2c2350'][k])) for k in range(3)]
    def draw(s, c, t, d):
        z = 1 + .05 * t / d; put(c, s.sky, 0, 0, z); b = snap(t, d * .5, .15)
        if t > .5:
            a = math.radians(-62 + 34 * math.sin(t * .9)); x, y = 555, 940; shape(c, [(x, y), (x + math.cos(a - .09) * 1500, y + math.sin(a - .09) * 1500), (x + math.cos(a + .09) * 1500, y + math.sin(a + .09) * 1500)], '#ffe6b8', .16)
        put(c, s.sea, 0, 500 * (1 - snap(t, .05))); di(c, s.ship, 110 + 6 * t, 930 + int(t * 1.6) % 2 * 5 + 800 * (1 - snap(t, .15)))
        for i in range(9): w = 60 + (i * 37 + int(t * 5) * 23) % 160; line(c, 540 - w + (i % 3) * 40, 1290 + i * 15, 540 + w + (i % 3) * 40, 1290 + i * 15, 4, '#f0b3a0', .35)
        for k in range(3): put(c, s.wave[k], (-1) ** k * (int(t * 4) % 8) * 9, 700 * (1 - snap(t, .2 + k * .07)))
SCENES = [S1, S2, S3, S4, S5, S6, S7, S8, S9]
