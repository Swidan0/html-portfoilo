"""Shared drawing kit for Vietnam parts 2-6: hats and hair, full front figures, crowds, sea, ships, jets, helicopters, tank, television. Same rules as film10: no outlines, flat cut shapes."""
from film10 import *
from scenes1 import crowd_back, toonmist, ringc, ring, _poly, delegate, buffalo, explode
BK = '#000000'; WH = '#ffffff'
def dk(h, k=.3): return mix(h, BK, k)
def lt(h, k=.2): return mix(h, WH, k)
def oval(c, x, y, rx, ry, h, a=1.): c.drawOval(skia.Rect.MakeXYWH(x - rx, y - ry, 2 * rx, 2 * ry), fill(h, a))
def rect(c, x0, y0, x1, y1, h, a=1.): shape(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], h, a)
def stroke(c, pts, w, h, a=1.):
    p = skia.Path(); p.moveTo(*pts[0][-2:]); [p.lineTo(*q) if len(q) == 2 else p.quadTo(*q) for q in pts[1:]]; c.drawPath(p, skia.Paint(AntiAlias=True, Color=col(h, a), Style=skia.Paint.kStroke_Style, StrokeWidth=w, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join))
def blur(c, x, y, rx, ry, h, a, s): c.drawOval(skia.Rect.MakeXYWH(x - rx, y - ry, 2 * rx, 2 * ry), skia.Paint(AntiAlias=True, Color=col(h, a), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, s)))
def at(c, im, x, y, s=1., ox=0, oy=0, ang=0, a=1., sx=1): c.save(); c.translate(x, y); c.rotate(ang); c.scale(s * sx, s); c.drawImage(im, -ox, -oy, S_LIN, skia.Paint(Alphaf=a)); c.restore()
def grid(fn, x0, x1, n): [fn(x0 + (x1 - x0) * i / (n - 1), i) for i in range(n)]
def shake(t, hits, amp=14, dur=.35):
    q = min([t - h for h in hits if t >= h] or [9]); return amp * (1 - q / dur) * (1 if int(q * 40) % 2 else -1) if q < dur else 0
# ---------- hair and hats for portrait() (face origin; top of the head is y=-172) ----------
def slick(h, part=1): return lambda c, f: (shape(c, [(-116, -96), (-122, -206), (-64, -258, 16, -256), (114, -248, 119, -100), (106, -138), (34 * part, -182, -52 * part, -156), (-100, -146), (-107, -98)], h), [line(c, q, -238 + abs(q) * .1, q * 1.12 + 10, -176, 2, dk(h, .3), .5) for q in (-70, -36, 0, 36, 70)])
def receding(h): return lambda c, f: (shape(c, [(-112, -168), (-106, -222), (0, -258, 106, -222), (112, -168)], '#d0a07c'), shape(c, [(-122, -60), (-126, -190), (-100, -240, -40, -262), (30, -270, 80, -248), (122, -212, 124, -60), (110, -84), (106, -170), (70, -222, 6, -226), (-56, -222, -104, -168), (-110, -84)], h))
def crew(h): return lambda c, f: shape(c, [(-116, -88), (-120, -196), (-70, -232, 0, -234), (74, -232, 120, -196), (116, -88), (106, -150), (0, -166, -106, -150)], h)
def mop(h, band=None): return lambda c, f: (shape(c, [(-126, 30), (-146, -120), (-120, -250, 0, -262), (120, -250, 146, -120), (126, 30), (110, -30), (104, -120), (46, -170), (20, -128), (-30, -176), (-60, -124), (-104, -140), (-110, -30)], h), band and shape(c, [(-134, -178), (0, -158, 134, -178), (132, -146), (0, -124, -132, -146)], band))
def longhair(h): return [(-120, -190), (0, -262, 120, -190), (168, -60, 172, 330), (90, 372), (60, 250), (-60, 250), (-90, 372), (-172, 330), (-168, -60, -120, -190)]
def curtain(h): return lambda c, f: [shape(c, [(q * 4, -254), (q * 128, -236, q * 142, -60), (q * 150, 90, q * 128, 250), (q * 104, 120), (q * 104, -40), (q * 96, -130, q * 4, -214)], h if q < 0 else dk(h, .12)) for q in (-1, 1)]
def afro(h): return lambda c, f: ([c.drawCircle(math.cos(a) * 112, -150 + math.sin(a) * 92, 44, fill(h)) for a in np.linspace(math.pi * .93, 2.07 * math.pi, 10)], shape(c, [(-118, -70), (-120, -210), (0, -250, 120, -210), (118, -70), (106, -140), (0, -168, -106, -140)], h))
def bob(h): return lambda c, f: shape(c, [(-132, 74), (-150, -120), (-118, -250, 0, -258), (118, -250, 150, -120), (132, 74), (104, 40), (106, -96), (50, -166, -10, -164), (-70, -150, -106, -100), (-104, 40)], h)
def tash(h, w=48, d=0): return lambda c, f: shape(c, [(f - w, 86 + d), (f - w * .5, 66, f, 70), (f + w * .5, 66, f + w, 84 + d), (f + w * .5, 90, f, 84), (f - w * .5, 92, f - w, 86 + d)], h)
def glasses(h='#1c1a20', r=38): return lambda c, f: ([c.drawPath(ringc(f + q * 53, -26, r), skia.Paint(AntiAlias=True, Color=col(h), Style=skia.Paint.kStroke_Style, StrokeWidth=6)) for q in (-1, 1)], line(c, f - 16, -28, f + 16, -28, 6, h), [line(c, f + q * 90, -34, q * 120 - f * .3, -42, 6, h) for q in (-1, 1)])
def stubble(h, n=20): return lambda c, f: [line(c, f * .6 - 86 + i * 172 / n, 92 + (i * 37 % 50), f * .6 - 85 + i * 172 / n, 105 + (i * 37 % 50), 2.6, h, .8) for i in range(n)]
def sweat(h='#dff4f4', pts=((-86, -60), (88, 10), (-66, 60), (70, -120))): return lambda c, f: [shape(c, [(x, y), (x + 8, y + 18, x, y + 28), (x - 8, y + 18, x, y)], h, .85) for x, y in pts]
def dirt(h, pts=None): return lambda c, f: [shape(c, q, h, .7) for q in (pts or ([(-104, 20), (-70, 6), (-60, 40), (-92, 60)], [(60, -150), (98, -140), (90, -112), (66, -120)], [(70, 60), (96, 40), (88, 92)]))]
def cap_navy(c, h='#e4e0c8', d='#b4b09a', band='#1c2230', gold='#e6c25a'):
    shape(c, [(-118, -190), (118, -190), (113, -104), (-113, -104)], '#140c10', .32); shape(c, [(-150, -196), (-196, -290, -120, -322), (0, -366, 120, -322), (196, -290, 150, -196)], h); shape(c, [(40, -350), (120, -322), (196, -290, 150, -196), (60, -196)], d); shape(c, [(-138, -206), (138, -206), (134, -152), (-134, -152)], band); shape(c, [(-128, -156), (0, -136, 128, -156), (120, -104, 0, -92), (-120, -104, -128, -156)], '#12161f'); shape(c, [(-104, -146), (0, -128, 104, -146), (90, -136, 0, -120), (-90, -136, -104, -146)], '#4a5262'); shape(c, [(-34, -216), (0, -268), (34, -216), (22, -178), (-22, -178)], gold); shape(c, [(-12, -206), (0, -236), (12, -206), (0, -188)], dk(gold, .4))
def cap_sailor(c, h='#f4efe2', d='#c9c4ba'):
    shape(c, [(-118, -190), (118, -190), (113, -126), (0, -104), (-113, -126)], '#140c10', .3); shape(c, [(-118, -200), (-104, -276, 0, -284), (104, -276, 118, -200)], h); shape(c, [(20, -284), (104, -276, 118, -200), (60, -200)], d); shape(c, [(-138, -150), (-146, -226), (0, -252, 146, -226), (138, -150), (0, -124, -138, -150)], h); shape(c, [(50, -240), (146, -226), (138, -150), (60, -132)], d); [line(c, -136, -170 - i * 20, 134, -170 - i * 20, 1.6, dk(d, .2), .6) for i in range(3)]
def phones(c, h='#26231f', l='#5a544a', mic=1): stroke(c, [(-140, -60), (-150, -280, 0, -284), (150, -280, 140, -60)], 17, h); stroke(c, [(-134, -110), (-140, -268, 0, -272)], 4, l); [(shape(c, [(q * 108, -92), (q * 156, -80), (q * 160, 18), (q * 112, 34)], h), shape(c, [(q * 126, -70), (q * 150, -64), (q * 152, 4), (q * 128, 12)], l)) for q in (-1, 1)]
def boonie(c, h, d): shape(c, [(-118, -190), (118, -190), (113, -100), (0, -76), (-113, -100)], '#140c10', .36); shape(c, [(-124, -160), (-116, -286, 0, -290), (116, -286, 124, -160)], h); shape(c, [(16, -290), (116, -286, 124, -160), (50, -160)], d); shape(c, [(-126, -196), (0, -176, 126, -196), (126, -164), (0, -142, -126, -164)], dk(d, .3)); shape(c, [(-216, -124), (-150, -186, 0, -180), (150, -186, 216, -124), (110, -104, 0, -106), (-110, -104, -216, -124)], mix(h, d, .4))
def flight(c, h='#d8d6cc', d='#9a9a98', visor='#1a2836', lit='#6fd0e0'):  # jet helmet, visor down, mask on
    shape(c, [(-160, 40), (-178, -240, 0, -300), (178, -240, 160, 40), (120, 80), (-120, 80)], h); shape(c, [(30, -296), (178, -240, 160, 40), (120, 80), (80, 60)], d); shape(c, [(-128, -120), (0, -160, 128, -120), (134, 6), (60, 34), (0, 14), (-60, 34), (-134, 6)], visor); shape(c, [(-116, -108), (-30, -136), (-70, 10), (-122, 0)], lit, .55); shape(c, [(20, -138), (50, -134), (20, 6), (0, 6)], lit, .35)
    shape(c, [(-72, 26), (0, 4), (72, 26), (84, 120), (46, 180), (-46, 180), (-84, 120)], '#33383c'); shape(c, [(20, 12), (72, 26), (84, 120), (46, 180), (10, 180)], '#22262a'); oval(c, 0, 96, 34, 36, '#14181c'); [line(c, -22, 82 + i * 14, 22, 82 + i * 14, 4, '#5a6468') for i in range(3)]; [shape(c, [(q * 70, 60), (q * 150, 20), (q * 152, 46), (q * 76, 92)], '#22262a') for q in (-1, 1)]; stroke(c, [(0, 176), (10, 300, 120, 420)], 30, '#2a2f33')
class Face:
    """A held close-up that is redrawn for every look: put(kind of clothes) + portrait + hat, lit from one side."""
    def __init__(s, K, coat=('#4d5c46', '#38463a', '#62705a'), det=(), hat=None, pos=(540, 1040), z=1.55, light=(330, -330, '#ffdf9a', '#17383c', .42, .5), tint=('#fff6e2', '#8fa8a2'), rim=(-9, 7, '#ffe2a0'), w=420, y=165, pre=None, post=None, kind='line', brow=0.):
        s.a = (K, coat, det, hat, pos, z, light, tint, rim, w, y, pre, post, kind); s.b0 = brow; s.c = {}
    def im(s, g=(0, 0), b=0, m=0., tu=0., br=None):
        br = s.b0 if br is None else br; k = (g, b, m, tu, br)
        if k not in s.c:
            K, coat, det, hat, pos, z, li, tint, rim, w, y, pre, post, kind = s.a
            def f(c):
                c.translate(*pos); c.scale(z, z); pre and pre(c); K.get('hb') and shape(c, K['hb'], K.get('hair', '#17120f')); coat and bust(c, *coat, K['skin'], y, w, det=det); portrait(c, K, g, b, m, tu, br, kind=kind); hat and hat(c); post and post(c); li and side(c, *li)
            s.c[k] = drawn(f, tint=tint, rim=rim)
        return s.c[k]
    def play(s, t, seq, blinks=(), talk=None):  # seq: [(from second, gaze, turn, brow)]
        q = [x for x in seq if t >= x[0]][-1]; m = (0, .5, .9, .3, .7, 0, .6, 1., .2, .5)[int(t * 9) % 10] if talk and talk[0] < t < talk[1] else 0; return s.im(q[1], int(any(x < t < x + .1 for x in blinks)), m, q[2], q[3] if len(q) > 3 else None)
# ---------- full figures seen from the front (or the back); feet at 0,0, about 560 tall ----------
def front(c, x, y, s, K, arm='down', leg=0, back=0, mouth=0, seed=0, item=None, look=0):
    g = rng(seed); sk, t1, p1 = K['skin'], K['top'], K['pants']; t2, p2, sd = K.get('top2') or dk(t1, .26), dk(p1, .28), dk(sk, .25); hr = K.get('hair', '#1a1310'); bt = K.get('boots', '#2a2320'); st = K.get('hs', 'short'); hr = '#1a1210' if sum(C(sk)) < 330 and st != 'bald' else hr; c.save(); c.translate(x, y); c.scale(s, s)
    L = {0: ((-34, -10), (34, -10)), 1: ((-40, -4), (30, -44)), 2: ((-30, -44), (40, -4)), 3: ((-66, -6), (62, -6))}[leg]
    if K.get('skirt'):
        for (ax, ay), q in zip(L, (-1, 1)): limb(c, [(q * 26, -210), (ax, ay)], 34, 22, sk if q < 0 else sd); shape(c, [(ax - 18, ay - 12), (ax + 18, ay - 12), (ax + 22, ay + 10), (ax - 22, ay + 10)], bt)
        shape(c, [(-42, -270), (42, -270), (64, -150), (-64, -150)], p1); shape(c, [(10, -270), (42, -270), (64, -150), (16, -150)], p2)
    else:
        for (ax, ay), q in zip(L, (-1, 1)): h = p1 if q < 0 else p2; kx = q * 32 + (ax - q * 34) * .4; limb(c, [(q * 24, -262), (kx, -140), (ax, ay - 12)], 54, 34 if not K.get('flare') else 50, h); shape(c, [(ax - 22, ay - 20), (ax + 22, ay - 20), (ax + 26 + 4 * (q > 0), ay + 10), (ax - 26 - 4 * (q < 0), ay + 10)], bt); line(c, kx - 14, -138, kx + 12, -130, 2, dk(h, .2), .7)
    def ar(q, e, h, cc):
        S_ = (q * 58, -418); limb(c, [S_, e], 40, 32, cc); c.drawCircle(*e, 16, fill(cc)); w = (lerp(e[0], h[0], .72), lerp(e[1], h[1], .72)); sl = K.get('short'); limb(c, [e, w], 30, 24, sk if sl else cc); limb(c, [w, h], 20, 18, sk if q < 0 else sd); c.drawCircle(*h, 15, fill(sk if q < 0 else sd))
    A = dict(down=((-84, -330), (-80, -240), (84, -330), (80, -240)), up=((-84, -330), (-80, -240), (102, -470), (92, -588)), upl=((-102, -470), (-92, -588), (84, -330), (80, -240)), both=((-104, -480), (-84, -600), (104, -480), (84, -600)), hold=((-90, -350), (-26, -420), (90, -350), (26, -430)), reach=((-110, -440), (-150, -540), (110, -440), (150, -550)), front=((-88, -340), (-30, -330), (88, -340), (34, -336)), hips=((-116, -340), (-52, -272), (116, -340), (52, -272)))[arm]
    lh = st in ('long', 'band'); lh and not back and shape(c, [(-36, -530), (0, -572, 36, -530), (52, -470, 50, -396), (-50, -396), (-52, -470, -36, -530)], hr); bh = arm in ('down', 'hips') or back; (ar(-1, A[0], A[1], t1), ar(1, A[2], A[3], t2)) if bh else None
    shape(c, [(-24, -450), (24, -450), (68, -430), (74, -390), (50, -330), (50, -250), (-50, -250), (-50, -330), (-74, -390), (-68, -430)], t1); shape(c, [(14, -450), (24, -450), (68, -430), (74, -390), (50, -330), (50, -250), (16, -250), (24, -340)], t2)
    if back: shape(c, [(-16, -470), (16, -470), (20, -440), (-20, -440)], sd)
    else:
        shape(c, [(-17, -474), (17, -474), (24, -446), (0, -420), (-24, -446)], sd); kc = K.get('col')
        if kc: shape(c, [(-24, -450), (-34, -440), (-6, -402), (0, -422)], kc); shape(c, [(24, -450), (34, -440), (6, -402), (0, -422)], dk(kc, .15))
        if K.get('tie'): shape(c, [(-20, -444), (0, -424), (20, -444), (12, -300), (-12, -300)], '#f0e8d8'); shape(c, [(-5, -424), (5, -424), (8, -330), (0, -316), (-8, -330)], K['tie'])
        elif not K.get('plain'): line(c, 1, -418, 2, -254, 2, dk(t1, .3), .8)
    line(c, -46, -262, 48, -262, 9, K.get('belt', dk(p1, .4))) if not K.get('skirt') else None; K.get('gear') and K['gear'](c)
    (ar(-1, A[0], A[1], t1), ar(1, A[2], A[3], t2)) if not bh else None
    c.save(); c.translate(look * 5, 0); lh and back and shape(c, [(-36, -530), (0, -572, 36, -530), (52, -470, 48, -396), (-48, -396), (-52, -470, -36, -530)], hr)
    if st == 'afro': [c.drawCircle(math.cos(a) * 32, -528 + math.sin(a) * 28, 20, fill(hr)) for a in np.linspace(0, 6.28, 11)]
    if back: shape(c, [(-36, -520), (-38, -574, 0, -574), (38, -574, 36, -520), (34, -486), (18, -464), (-18, -464), (-34, -486)], hr if st not in ('bald',) else sk)
    else:
        shape(c, [(-32, -548), (32, -548), (33, -498), (22, -468), (12, -460), (-12, -460), (-22, -468), (-33, -498)], sk); [shape(c, [(q * 32, -522), (q * 39, -524), (q * 37, -500), (q * 31, -498)], sd) for q in (-1, 1)] if not lh else None; f = look * 5; br = K.get('browc', hr)
        md = K.get('mood')
        for q in (-1, 1): shape(c, [(f + q * 6, -521), (f + q * 24, -524), (f + q * 24, -518), (f + q * 6, -516)] if not md else [(f + q * 7, -527), (f + q * 24, -523), (f + q * 24, -518), (f + q * 7, -522)], br); shape(c, [(f + q * 7, -513), (f + q * 22, -514), (f + q * 21, -505), (f + q * 8, -505)], '#f2e9d8'); c.drawCircle(f + q * 14 + look * 3, -509, 4, fill('#1a1210'))
        stroke(c, [(f, -508), (f + 5, -492), (f - 2, -490)], 1.8, dk(sk, .4)); shape(c, [(f - 13, -481), (f, -478, f + 13, -481), (f + 9, -464, f, -463), (f - 9, -464, f - 13, -481)], '#5a1c1a') or shape(c, [(f - 10, -479), (f, -477, f + 10, -479), (f, -472, f - 10, -479)], '#fff6e8') if md == 'smile' else (oval(c, f, -475 + 4 * (K.get('tash') == 2), 9, 4 + 5 * mouth, '#3a1614') if mouth else stroke(c, [(f - 10, -479), (f, -471, f + 10, -479)], 2.6, dk(sk, .55)) if md == 'soft' else line(c, f - 9, -476, f + 9, -477, 2.2, dk(sk, .5)))
        if K.get('beard'): shape(c, [(-31, -500), (-14, -484), (14, -484), (31, -500), (24, -464), (10, -450), (-10, -450), (-24, -464)], hr); line(c, f - 7, -476, f + 7, -477, 3, sd)
        if K.get('tash') == 2: rect(c, f - 6, -488, f + 6, -479, hr)
        elif K.get('tash'): shape(c, [(f - 11, -482), (f, -487), (f + 11, -482), (f, -479)], hr)
        if K.get('specs'): [c.drawPath(ringc(f + q * 14, -509, 10), skia.Paint(AntiAlias=True, Color=col('#1c1a20'), Style=skia.Paint.kStroke_Style, StrokeWidth=2.4)) for q in (-1, 1)]; line(c, f - 4, -510, f + 4, -510, 2.4, '#1c1a20')
        if st == 'short': shape(c, [(-36, -510), (-38, -550), (-20, -572, 4, -570), (36, -566, 37, -510), (31, -532), (8, -546), (-28, -536)], hr)
        elif st == 'bald': [shape(c, [(q * 36, -506), (q * 37, -540), (q * 29, -544), (q * 30, -510)], hr) for q in (-1, 1)]; shape(c, [(-32, -546), (-26, -564, 0, -566), (26, -564, 32, -546)], sk)
        elif lh: shape(c, [(-38, -470), (-42, -540), (-20, -574, 0, -572), (20, -574, 42, -540), (38, -470), (31, -500), (28, -534), (2, -558), (-26, -534), (-31, -500)], hr)
        elif st == 'bob': shape(c, [(-40, -474), (-44, -540), (-22, -574, 0, -574), (22, -574, 44, -540), (40, -474), (30, -484), (30, -526), (0, -546), (-30, -526), (-30, -484)], hr)
        elif st == 'afro': shape(c, [(-34, -520), (-34, -550), (34, -550), (34, -520), (26, -540), (-26, -540)], hr)
    if st == 'band' or K.get('hband'): shape(c, [(-36, -546), (0, -540, 36, -546), (36, -534), (0, -528, -36, -534)], K.get('hband', '#c43a36'))
    ht = K.get('hat')
    if ht:
        k, h, d = ht
        if k == 'steel': shape(c, [(-42, -528), (-46, -584, 0, -590), (46, -584, 42, -528), (0, -516, -42, -528)], h); shape(c, [(8, -590), (46, -584, 42, -528), (24, -522)], d); shape(c, [(-48, -532), (0, -518, 48, -532), (48, -524), (0, -508, -48, -524)], dk(d, .25))
        elif k == 'cone': shape(c, [(0, -612), (44, -568, 92, -524), (0, -502, -92, -524), (-44, -568, 0, -612)], h); shape(c, [(0, -612), (44, -568, 92, -524), (60, -512, 34, -510), (26, -560, 0, -612)], d)
        elif k == 'peak': shape(c, [(-40, -546), (-52, -574, -30, -584), (0, -596, 30, -584), (52, -574, 40, -546)], h); shape(c, [(8, -592), (30, -584), (52, -574, 40, -546), (14, -546)], d); rect(c, -37, -550, 37, -537, '#1c2230'); shape(c, [(-34, -538), (0, -532, 34, -538), (30, -526, 0, -522), (-30, -526, -34, -538)], '#12161f') if not back else None; c.drawCircle(0, -560, 6, fill('#e6c25a')) if not back else None
        elif k == 'sail': shape(c, [(-38, -544), (-42, -568), (0, -580, 42, -568), (38, -544), (0, -536, -38, -544)], h); shape(c, [(12, -578), (42, -568), (38, -544), (16, -539)], d)
        elif k == 'pith': shape(c, [(-36, -540), (-38, -584, 0, -588), (38, -584, 36, -540)], h); shape(c, [(8, -588), (38, -584, 36, -540), (16, -540)], d); shape(c, [(-58, -534), (0, -554, 58, -534), (0, -518, -58, -534)], mix(h, d, .4))
        elif k == 'fedora': shape(c, [(-32, -548), (-34, -592, 0, -584), (34, -592, 32, -548)], h); rect(c, -33, -560, 33, -548, dk(d, .4)); shape(c, [(-56, -540), (0, -560, 56, -540), (0, -530, -56, -540)], d)
    c.restore(); item and item(c); c.restore()
def placard(words, w=190, h=150, card='#f4ead2', ink='#1c1620', x=26, y=-430, ang=0, pole=170):
    def f(c):
        c.save(); c.translate(x, y); c.rotate(ang); shape(c, [(-6, 60), (6, 60), (6, -pole), (-6, -pole)], '#7a5634'); shape(c, [(-w / 2, -pole - h), (w / 2, -pole - h + 6), (w / 2 - 3, -pole), (-w / 2 + 2, -pole - 4)], card); shape(c, [(w * .2, -pole - h + 5), (w / 2, -pole - h + 6), (w / 2 - 3, -pole), (w * .3, -pole)], dk(card, .1))
        for i, q in enumerate(words): n = len(words); text(c, q, 0, -pole - h + (i + .84) * (h - 16) / n + 6, (h - 20) / n, ink, maxw=w - 24)
        c.restore()
    return f
def rifle_across(c): c.save(); c.translate(0, -350); c.rotate(-34); shape(c, [(-104, -8), (-58, -12), (-52, 8), (-104, 18)], '#2a2622'); rect(c, -58, -9, 30, 7, '#33302c'); rect(c, 26, -5, 128, 1, '#22201e'); shape(c, [(-20, 6), (-4, 6), (-10, 40), (-26, 38)], '#22201e'); c.restore()
def webgear(z='#6b6240'): return lambda c: ([shape(c, [(q * 40, -440), (q * 54, -436), (q * 34, -262), (q * 22, -262)], z) for q in (-1, 1)], [shape(c, [(x, -276), (x + 26, -276), (x + 26, -242), (x, -242)], dk(z, .12)) for x in (-50, 24)])
def row(fn, seedbase, n, x0, x1, y, s, jy=10, js=.05): g = rng(seedbase); return [(x0 + (x1 - x0) * (i + .5) / n + g.uniform(-.2, .2) * (x1 - x0) / n, y + g.uniform(-jy, jy), s * (1 + g.uniform(-js, js)), i) for i in range(n)]
SKINS = ('#d6a582', '#c98f6a', '#e0b494', '#8a5a40', '#a8704e', '#d9ab88')
HAIRS = ('#2a1c14', '#4a3020', '#7a5230', '#1a1310', '#a87a44', '#3a2618')
def folk(seed, tops=('#b8453a', '#3f6a8a', '#d9a640', '#5a7a4a', '#8a5a8a', '#e0d2b0', '#34405a'), hs=('long', 'short', 'band', 'afro', 'bob', 'long'), asia=0, **k):  # one random civilian
    g = rng(seed); q = lambda a: a[int(g.integers(0, len(a)))]; h = q(hs); sk = q(SKINS if not asia else ('#c99a72', '#bd8a62', '#b07c56', '#d2a680')); hr = q(HAIRS) if not asia else '#17120f'
    if h == 'afro': sk = q(('#8a5a40', '#75492f', '#9a6848')); hr = '#17110f'
    return dict(dict(skin=sk, top=q(tops), pants=q(('#3a4a6a', '#5a4634', '#2c3448', '#4a3a4a')), hair=hr, hs=h, col=q((None, '#f0e6cc', None)), flare=1, beard=(g.random() < .2 and h in ('long', 'band') and not asia), specs=g.random() < .13, short=g.random() < .4), **k)
# ---------- sea ----------
class Sea:
    """Layers of cut waves, four drawings each. cols = [(top, bottom, rim), ...] from far to near."""
    def __init__(s, cols, y=1400, gap=120, amp=26, deep=None, w=126):
        s.n = len(cols); s.L = [[drawn(lambda c, k=k, p=p: ([gshape(c, [(-90, y + k * gap)] + [(-90 + (i + .5) * w + (p * 31 + k * 40) % 63, y + k * gap - amp * 1.6 + amp * math.sin(i * 1.7 + p * 1.57 + k), -90 + (i + 1) * w, y + k * gap + amp * .6 * math.sin(i * 2.3 + p * 1.57)) for i in range(int(1390 / w))] + [(1300, 2010), (-90, 2010)], cols[k][0], cols[k][1])], [shape(c, [(x, y + 34 + k * gap), (x + 44, y + 22 + k * gap, x + 92, y + 34 + k * gap), (x + 44, y + 31 + k * gap, x, y + 34 + k * gap)], cols[k][2], .4) for x in range(-60 + p * 30 + k * 50, 1170, 230)]), rim=(0, 5, cols[k][2])) for p in range(4)] for k in range(s.n)]
    def draw(s, c, t, k, z=1., x=0, y=0, a=16): cam(c, s.L[k][int(t * 5 + k) % 4], 1 + k * .3, x + (-1) ** k * a * math.sin(t * .9 + k), y, z)
def glitter(c, t, x, y0, y1, n, w0, w1, h, a=.6):
    for i in range(n): k = i / n; w = lerp(w0, w1, k) * (.7 + .3 * math.sin(t * 4 + i * 2.1)); yy_ = lerp(y0, y1, k); line(c, x - w + 10 * math.sin(i * 3 + t), yy_, x + w + 10 * math.sin(i * 3 + t), yy_, 2.5 + 3.5 * k, h, a)
# ---------- machines ----------
def destroyer(c, A, B, D, L, no='731', lamp='#ffe09a', elev=(6, 6), bottom='#6a2a2e'):  # bow to the right; deck at y=250, 1000 long
    def turret(x, y, s, d, e): c.save(); c.translate(x, y); c.scale(s * d, s); [(c.save(), c.translate(30, -30 + q), c.rotate(-e), rect(c, 0, -4, 118, 4, D), rect(c, 0, -4, 118, -1, A), rect(c, 104, -6, 120, 6, D), c.restore()) for q in (0, 12)]; shape(c, [(-46, 0), (-44, -44), (14, -52), (42, -30), (46, 0)], A); shape(c, [(10, -50), (14, -52), (42, -30), (46, 0), (12, 0)], B); rect(c, -40, -40, 8, -36, L, .7); rect(c, -50, 0, 50, 10, D); c.restore()
    shape(c, [(-20, 252), (120, 250), (720, 246), (860, 226), (1012, 170), (958, 352), (26, 352)], A); shape(c, [(-20, 252), (120, 250), (720, 246), (860, 226), (1012, 170), (1006, 190), (860, 244), (720, 262), (-16, 268)], L); shape(c, [(6, 318), (970, 314), (956, 358), (28, 358)], bottom); shape(c, [(860, 226), (1012, 170), (956, 358), (842, 356)], B, .55); text(c, no, 846, 304, 48, '#f4f0e4'); [oval(c, x, 284, 5, 5, D) for x in range(90, 780, 46)]; stroke(c, [(930, 226), (924, 262), (908, 268)], 6, D)
    [line(c, x, 250 - max(0, x - 700) * .16, x, 232 - max(0, x - 700) * .16, 2, D) for x in range(0, 900, 22)]; line(c, 0, 233, 700, 229, 2, D); line(c, 700, 229, 900, 198, 2, D)
    turret(812, 226, .92, 1, elev[0]); shape(c, [(690, 246), (694, 206), (764, 204), (770, 240)], B); turret(732, 206, .92, 1, elev[1]); turret(90, 250, .92, -1, elev[0])
    shape(c, [(210, 250), (216, 196), (690, 192), (694, 248)], A); shape(c, [(210, 250), (212, 232), (693, 228), (694, 248)], B); [rect(c, x, 206, x + 12, 226, D) for x in range(236, 560, 54)]; [oval(c, x, 214, 5, 5, lamp) for x in (258, 312, 420, 474)]
    shape(c, [(560, 194), (562, 132), (680, 128), (690, 192)], L); shape(c, [(650, 130), (680, 128), (690, 192), (662, 192)], A); shape(c, [(574, 132), (580, 74), (664, 70), (672, 130)], L); shape(c, [(640, 72), (664, 70), (672, 130), (650, 130)], A); shape(c, [(566, 76), (676, 70), (680, 56), (562, 62)], D); [rect(c, 590 + i * 17, 84, 602 + i * 17, 100, lamp) for i in range(5)]; rect(c, 590, 34, 626, 62, A); oval(c, 608, 34, 24, 12, B)
    for x in (318, 440):
        shape(c, [(x, 196), (x + 8, 66), (x + 66, 58), (x + 80, 194)], L); shape(c, [(x + 44, 60), (x + 66, 58), (x + 80, 194), (x + 52, 195)], A); shape(c, [(x + 5, 64), (x + 70, 56), (x + 71, 78), (x + 6, 88)], D); line(c, x + 12, 130, x + 58, 126, 3, B)
    line(c, 616, 40, 616, -150, 9, D); [line(c, 580 + i * 8, -120 + i * 44, 652 - i * 8, -120 + i * 44, 6, D) for i in range(4)]; shape(c, [(596, -96), (654, -110), (654, -74), (596, -78)], L); oval(c, 616, -154, 16, 6, B); line(c, 410, 60, 410, -50, 6, D); [line(c, *p, *q, 2, D) for p, q in (((410, -50), (616, -140)), ((616, -146), (930, 196)), ((410, -50), (150, 246)))]; [(shape(c, [(x, 196), (x + 4, 168), (x + 50, 166), (x + 56, 196)], B), line(c, x + 40, 172, x + 84, 156, 5, D)) for x in (236, 520)]
    rect(c, 170, 222, 206, 250, B); shape(c, [(140, 226), (196, 214), (204, 224), (146, 238)], L)
def ptboat(c, A, B, D, L, n='333', fire=0):  # torpedo boat at speed, nose up, to the right; waterline 0
    shape(c, [(-250, -6), (-236, -58), (120, -70), (292, -104), (250, -30), (170, 10), (-240, 14)], A); shape(c, [(-246, -20), (120, -32), (270, -66), (250, -30), (170, 10), (-240, 14)], B); shape(c, [(-236, -58), (120, -70), (292, -104), (286, -94), (120, -58), (-238, -46)], L); text(c, n, 176, -44, 34, '#f4efe0'); shape(c, [(-30, -66), (-20, -128), (60, -132), (92, -72)], A); shape(c, [(40, -131), (60, -132), (92, -72), (56, -70)], B); shape(c, [(-10, -120), (58, -123), (66, -106), (-12, -103)], D); line(c, -30, -128, -44, -210, 6, D); shape(c, [(-44, -210), (-110, -196), (-46, -176)], '#d2262a'); [shape(c, [(x, -52), (x + 190, -62), (x + 196, -44), (x, -34)], D) for x in (-190,)]; rect(c, -188, -50, -20, -44, L, .6)
    for x, d in ((112, 1), (-140, 1)): shape(c, [(x - 22, -66), (x - 16, -92), (x + 14, -92), (x + 20, -66)], D); [line(c, x, -86 - q, x + 84 * d, -98 - q, 5, D) for q in (0, 9)]; oval(c, x - 24, -108, 12, 13, '#8a5a3c'); shape(c, [(x - 40, -112), (x - 24, -128, x - 8, -112)], '#7a7a4c'); shape(c, [(x - 38, -98), (x - 10, -98), (x - 6, -66), (x - 42, -66)], '#5a6a44')
def spray(c, x, y, s, t, h='#ffffff', n=16, seed=1, up=1.):
    g = rng(seed + int(t * 12)); 
    for _ in range(n): a = g.uniform(math.pi * .95, math.pi * 1.6); r = g.uniform(.2, 1) * 190 * s * up; z = g.uniform(6, 22) * s; c.drawCircle(x + math.cos(a) * r, y + math.sin(a) * r * .7, z, fill(h, g.uniform(.4, .95)))
def plume(c, x, y, s, q, h='#f4fbff', d='#a9c9d4', seed=1):  # water column where a shell lands; q seconds since the hit
    if q < 0 or q > 1.6: return
    k = 1 - (1 - min(1, q / .35)) ** 2; f = max(0, (q - .5) / 1.1); H_ = 330 * s * k * (1 - f * f); g = rng(seed); a = 1 - f
    for j, hh in enumerate((d, h)): w = (62 - 26 * j) * s * (1 + .5 * f); shape(c, [(x - w, y), (x - w * .5, y - H_ * .5, x - w * .55, y - H_ * (.94 - .1 * j)), (x - w * .1, y - H_ * (1.1 - .1 * j)), (x + w * .5, y - H_ * (.9 - .1 * j)), (x + w * .5, y - H_ * .5, x + w, y)], hh, a)
    [c.drawCircle(x + g.uniform(-1, 1) * 100 * s * k, y - H_ * g.uniform(.4, 1.2) + 60 * s * f, g.uniform(4, 13) * s, fill(h, a)) for _ in range(14)]; oval(c, x, y, 110 * s * (.4 + k * .6 + f), 16 * s, h, .6 * a)
def jet(c, A, B, D, L, burn=0, gear=0, bombs=3, star=1):  # carrier attack jet in profile, nose right, 640 long
    if burn: [shape(c, [(-300, -22 + 8 * i), (-300 - (190 - 60 * i) * burn, 2), (-300, 24 - 8 * i)], h) for i, h in enumerate(('#ff7a2a', '#ffc24a', '#fff6d0'))]
    shape(c, [(-300, -26), (-214, -60), (-20, -74), (120, -72), (230, -44), (344, -2), (330, 10), (200, 34), (-60, 40), (-280, 26)], A); shape(c, [(-300, 0), (-60, 8), (200, 6), (344, -2), (330, 10), (200, 34), (-60, 40), (-280, 26)], B); shape(c, [(-306, -28), (-286, -30), (-284, 28), (-306, 26)], D)
    shape(c, [(-230, -58), (-306, -206), (-250, -206), (-120, -68)], A); shape(c, [(-266, -130), (-306, -206), (-250, -206), (-206, -140)], '#c43a36'); shape(c, [(-300, -40), (-190, -36), (-220, -20), (-330, -28)], D); shape(c, [(60, -72), (80, -122, 148, -118), (196, -104, 214, -54), (120, -60)], '#1e3a4a'); shape(c, [(84, -78), (100, -112, 140, -110), (128, -74)], '#8fd0dc', .75); line(c, 158, -116, 164, -62, 5, A); oval(c, 146, -92, 12, 14, '#d8d2c2')
    shape(c, [(20, -40), (60, -44), (66, 4), (20, 10)], D); shape(c, [(60, 2), (100, 6), (-120, 74), (-196, 78), (-150, 40)], L); shape(c, [(-150, 40), (60, 8), (-120, 74), (-196, 78)], B, .4)
    if star: c.drawCircle(-90, -24, 22, fill('#f4efe4')); shape(c, [(-90 + 20 * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), -24 - 20 * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5)) for i in range(10)], '#2c3f6a')
    for i in range(bombs): x = 30 - i * 74; shape(c, [(x - 46, 60 + i * 5), (x + 20, 52 + i * 5), (x + 44, 62 + i * 5), (x + 20, 72 + i * 5), (x - 46, 70 + i * 5)], '#4a5238'); shape(c, [(x - 46, 65 + i * 5), (x - 66, 52 + i * 5), (x - 66, 78 + i * 5)], '#33391f')
    if gear: [(line(c, x, 30, x - 6, 112, 9, D), c.drawCircle(x - 6, 116, 20, fill('#17161a')), c.drawCircle(x - 6, 116, 8, fill(L))) for x in (-90, 190)]
def huey(c, A, B, D, L, t=0, inside='#1c1a1a', people=None, glass='#2c4450', gl='#8fc0c4', rotor='#201c1c', door=1):  # nose right; skids at y=0; 700 long
    shape(c, [(-90, -150), (-430, -176), (-520, -300), (-476, -306), (-420, -210), (-80, -230)], A); shape(c, [(-90, -150), (-430, -176), (-440, -190), (-90, -180)], B); shape(c, [(-430, -196), (-350, -206), (-330, -188), (-420, -180)], D); [line(c, -500, -280, -500 + 74 * math.cos(t * 40 + k * math.pi), -280 + 74 * math.sin(t * 40 + k * math.pi), 7, rotor, .7) for k in (0, 1)]; c.drawCircle(-500, -280, 9, fill(D))
    shape(c, [(-130, -250), (-60, -300), (90, -304), (130, -262)], B); shape(c, [(-60, -300), (90, -304), (100, -290), (-70, -286)], L); shape(c, [(-150, -60), (-140, -250), (120, -262), (196, -240, 236, -160), (262, -120, 240, -80), (200, -40, 120, -40), (-120, -40)], A); shape(c, [(-150, -76), (246, -96), (240, -80), (200, -40, 120, -40), (-120, -40)], B)
    if door: rect(c, -96, -238, 72, -58, inside); people and people(c); line(c, -98, -240, -98, -56, 6, D); line(c, 74, -240, 74, -56, 6, D); rect(c, -96, -64, 72, -54, D)
    shape(c, [(92, -240), (120, -244), (188, -224, 226, -160), (92, -150)], glass); shape(c, [(100, -232), (122, -236), (160, -220), (120, -158), (100, -156)], gl, .6); line(c, 146, -236, 150, -152, 5, A); shape(c, [(180, -130), (244, -124), (240, -96), (190, -96)], glass)
    shape(c, [(-18, -304), (-10, -350), (26, -350), (34, -304)], D); [stroke(c, [(x, -42), (x + 14 * q, -8)], 9, D) for x, q in ((-90, -1), (110, 1))]; stroke(c, [(-170, -4), (190, -4), (236, -8, 250, -34)], 11, D)
    a = t * 34; w = 520; oval(c, 8, -352, w, 18, rotor, .16); [line(c, 8, -352, 8 + w * math.cos(a + k * math.pi), -352 + 14 * math.sin(a + k * math.pi), 11, rotor, .85) for k in (0, 1)]; oval(c, 8, -354, 22, 10, D)
def knight(c, A, B, D, L, t=0, light=0, word='MARINES', ramp=0, inside='#241c18'):  # tandem-rotor transport, nose right; wheels at 0; 860 long
    shape(c, [(-330, -250), (-360, -420), (-340, -452), (-210, -452), (-150, -280)], A); shape(c, [(-330, -250), (-360, -420), (-340, -452), (-320, -452), (-300, -250)], L); shape(c, [(-240, -452), (-210, -452), (-150, -280), (-200, -280)], B)
    shape(c, [(-380, -110), (-360, -270), (-280, -290), (240, -300), (300, -330), (370, -320), (420, -250, 440, -170), (446, -110, 400, -80), (330, -52), (-250, -48)], A); shape(c, [(-380, -110), (-376, -140), (442, -160), (446, -110, 400, -80), (330, -52), (-250, -48)], B); shape(c, [(-360, -270), (-280, -290), (240, -300), (300, -330), (370, -320), (372, -308), (300, -316), (240, -286), (-276, -276)], L)
    shape(c, [(330, -312), (372, -316), (420, -250, 434, -186), (340, -190)], '#22343c'); shape(c, [(340, -304), (368, -306), (396, -250), (350, -200)], '#8fb4b4', .55); line(c, 384, -300, 392, -190, 6, A); [(oval(c, x, -206, 20, 20, D), oval(c, x, -206, 14, 14, '#ffcf8a' if light else '#22343c')) for x in range(-220, 240, 84)]; rect(c, 246, -260, 312, -70, inside if light else D); word and text(c, word, 16, -120, 54, L if not light else '#f4ead2', maxw=330)
    [(line(c, x, -56, x, -20, 12, D), c.drawCircle(x, -18, 22, fill('#141214')), c.drawCircle(x, -18, 9, fill(L))) for x in (-190, -240, 300)]; shape(c, [(-260, -60), (-90, -60), (-70, -96), (-250, -110)], mix(A, B, .5)); ramp and shape(c, [(-372, -120), (-250, -52), (-420, -4), (-440, -10)], D)
    for x, y, ph in ((-276, -470, 0), (330, -352, .8)): a = t * 30 + ph; rect(c, x - 14, y - 6, x + 14, y + 24, D); oval(c, x, y, 430, 17, '#201c1c', .15); [line(c, x, y, x + 430 * math.cos(a + k * 2.094), y + 13 * math.sin(a + k * 2.094), 10, '#201c1c', .8) for k in range(3)]
def tank(c, A, B, D, L, t=0, no='843', flagc=None, aim=0, roll=0):  # T-54 style, nose right; ground at 0; hull 560 long
    shape(c, [(-300, -60), (-280, -118), (262, -122), (330, -76), (290, -40), (-270, -36)], B); [(c.drawCircle(x, -44, 42, fill(D)), c.drawCircle(x, -44, 33, fill(A)), c.drawCircle(x, -44, 14, fill(D)), [line(c, x, -44, x + 30 * math.cos(roll + k * 1.256), -44 + 30 * math.sin(roll + k * 1.256), 4, B) for k in range(5)]) for x in (-226, -122, -28, 66, 160)]; [(c.drawCircle(x, y, 27, fill(D)), c.drawCircle(x, y, 17, fill(B))) for x, y in ((-292, -70), (268, -72))]
    P_ = [(-296, -100), (268, -104), (302, -72), (268, -34), (170, 2), (-232, 2), (-318, -66)]; stroke(c, P_ + [P_[0]], 15, dk(D, .3)); L_ = [math.dist(a, b) for a, b in zip(P_, P_[1:] + P_[:1])]; T_ = sum(L_)
    for i in range(int(T_ / 26)):
        q = (i * 26 + roll * 34) % T_; k = 0
        while q > L_[k]: q -= L_[k]; k += 1
        a, b = P_[k], (P_ + P_[:1])[k + 1]; f = q / L_[k]; c.drawCircle(lerp(a[0], b[0], f), lerp(a[1], b[1], f), 6, fill(mix(D, L, .35)))
    shape(c, [(-310, -112), (-290, -132), (268, -136), (334, -92), (316, -84), (262, -112)], A); shape(c, [(-290, -132), (268, -136), (300, -114), (-292, -120)], L); [rect(c, x, -152, x + 70, -132, B) for x in (-280, -200)]; shape(c, [(200, -134), (262, -134), (326, -92), (300, -96)], B)
    c.save(); c.translate(118, -186); c.rotate(-aim); rect(c, 0, -10, 380, 8, A); rect(c, 0, 0, 380, 8, B); rect(c, 330, -15, 384, 13, D); rect(c, 0, -10, 380, -7, L); c.restore(); shape(c, [(-140, -132), (-130, -196, -60, -224), (20, -240, 90, -218), (140, -196, 146, -136)], A); shape(c, [(20, -234), (90, -218), (140, -196, 146, -136), (60, -134)], B); shape(c, [(-126, -180), (-60, -224), (20, -240, 90, -218), (84, -212), (0, -228, -60, -210), (-120, -170)], L); shape(c, [(-70, -222), (-64, -248), (6, -252), (14, -230)], B); text(c, no, -10, -156, 48, '#f4ead2')
    if flagc: line(c, -100, -200, -112, -420, 7, D); cloth(c, -110, -420, 210, 130, t, flagc, '#ffd23f', vertical=len(flagc) == 1, amp=.14, seg=22)
def tv(c, x, y, s, screen, t=0, wood=('#7a4a2c', '#4a2a1c', '#a8703f'), on=1):  # wooden set; screen(c) draws in a 520x400 box centred on 0,0
    A, B, L = wood; c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-300, 280), (-330, 420), (-306, 420), (-262, 280)], B); shape(c, [(300, 280), (430, 420), (406, 420), (262, 280)], B); shape(c, [(-360, -270), (430, -270), (430, 290), (-360, 290)], A); shape(c, [(-360, -270), (430, -270), (418, -252), (-348, -252)], L); shape(c, [(418, -252), (430, -270), (430, 290), (418, 274)], B); [line(c, -350, -200 + i * 70 + 9 * math.sin(i * 3), 420, -204 + i * 70, 2, B, .5) for i in range(7)]
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(-322, -232, 246, 252), 60, 60); c.drawPath(p, fill('#17120f')); q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(-296, -206, 220, 226), 74, 74); c.save(); c.clipPath(q, True); c.translate(-38, 10); rect(c, -300, -240, 300, 240, '#0c1418'); on and screen(c)
    if on: [line(c, -290, -220 + i * 9 + (t * 40) % 9, 290, -220 + i * 9 + (t * 40) % 9, 2, '#000000', .2) for i in range(50)]; yb = -240 + (t * 130) % 560; rect(c, -290, yb, 290, yb + 50, WH, .07)
    shape(c, [(-290, -230), (-120, -230), (-210, 40), (-290, 90)], WH, .08); c.restore(); [(c.drawCircle(338, yy_, 38, fill(B)), c.drawCircle(338, yy_, 30, fill('#d8c9a4')), line(c, 338, yy_, 338 + 24 * math.cos(yy_), yy_ + 24 * math.sin(yy_), 6, B)) for yy_ in (-160, -62)]; [line(c, 290, 40 + i * 24, 390, 40 + i * 24, 9, B) for i in range(8)]; [stroke(c, [(20, -270), (20 + q * 190, -520)], 5, '#b8b0a4') for q in (-1, .8)]; oval(c, 20, -272, 44, 14, B); c.restore()
def dome(c, x, y, s, A, B, D, L, lit=None):  # the Capitol; base line at y
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-520, 0), (-520, -130), (520, -130), (520, 0)], A); rect(c, -536, -146, 536, -128, L); rect(c, -230, -176, 230, -128, A); shape(c, [(-210, -176), (0, -240), (210, -176)], L); shape(c, [(-170, -180), (0, -228), (170, -180)], B); [rect(c, u, -126, u + 13, -8, L) for u in range(-506, 510, 34)]; [rect(c, u + 15, -112, u + 30, -20, lit or D, .85) for u in range(-506, 500, 68)]; rect(c, -520, -8, 520, 24, B)
    shape(c, [(-150, -210), (-150, -300), (150, -300), (150, -210)], A); shape(c, [(60, -210), (60, -300), (150, -300), (150, -210)], B); [rect(c, u, -296, u + 9, -214, L if u < 60 else A) for u in range(-146, 148, 26)]; rect(c, -160, -314, 160, -298, L); shape(c, [(-128, -314), (-124, -350), (124, -350), (128, -314)], B); shape(c, [(-124, -350), (-112, -470, -34, -520), (34, -520), (112, -470, 124, -350)], A); shape(c, [(34, -520), (112, -470, 124, -350), (56, -350), (54, -450, 20, -520)], B); [stroke(c, [(u, -350), (u * .84, -450, u * .28, -518)], 3, B, .7) for u in (-90, -56, -20, 20)]; rect(c, -36, -560, 36, -518, L); [rect(c, u, -556, u + 6, -520, D) for u in (-26, -10, 6, 22)]; shape(c, [(-36, -560), (0, -596, 36, -560)], A); line(c, 0, -640, 0, -580, 9, A); c.drawCircle(0, -644, 8, fill(L)); c.restore()

def penhand(c, sl='#1a2030', sl2='#10141f', sk='#cf9d78'):  # a suited hand with a pen; the nib is at 0,80
    shape(c, [(760, 120), (330, -70), (296, 46), (700, 320)], sl); shape(c, [(760, 200), (310, 0), (296, 46), (700, 320)], sl2); shape(c, [(352, -72), (302, -84), (264, 44), (316, 62)], '#f4eddc'); shape(c, [(294, -72), (160, -84), (78, -44), (50, 10), (86, 40), (180, 54), (276, 40)], sk); shape(c, [(176, -140), (194, -128), (34, 60), (0, 80), (12, 48)], '#14161c'); shape(c, [(176, -140), (183, -135), (20, 54), (12, 48)], '#4a4e5a'); shape(c, [(34, 60), (0, 80), (12, 48)], '#e6c36a'); shape(c, [(236, -40), (140, -48), (62, -14), (58, 18), (92, 26), (152, 6), (240, 16)], lt(sk, .1)); [line(c, 96 + i * 34, 30 + i * 5, 150 + i * 26, 12 + i * 6, 2.6, dk(sk, .3)) for i in range(3)]
def karst(pk, base, lit, dark, seed, fade=None, tuftcol=None):  # steep limestone islands: (x, top, half width)
    r = rng(seed); w_ = lambda a, b: r.uniform(a, b)
    def f(c):
        for x, y, w in pk:
            h = base - y; L = [(x - w * 1.02, base), (x - w * .9, y + h * .62), (x - w * .98, y + h * .4, x - w * .7, y + h * .2), (x - w * .5, y, x - w * .08, y)]; R = [(x + w * .3, y - h * .02, x + w * .5, y + h * .16), (x + w * .74, y + h * .3, x + w * .8, y + h * .58), (x + w * 1.04, base)]; gshape(c, L + R, lit, mix(lit, fade, .75) if fade else dk(lit, .2), y, base)
            sp = [(x + w * .02, y), (x + w * .16, y + h * .2), (x + w * .02, y + h * .36), (x + w * .22, y + h * .6), (x + w * .1, base)]; gshape(c, [(x - w * .08, y)] + sp + R[::-1][:1] + [(x + w * .8, y + h * .58), (x + w * .74, y + h * .3, x + w * .5, y + h * .16), (x + w * .3, y - h * .02, x - w * .08, y)], dark, mix(dark, fade, .75) if fade else dk(dark, .2), y, base)
            for _ in range(7): u = w_(-.75, .55); v = w_(.18, .8); q = w_(.05, .13) * w; shape(c, [(x + u * w, y + v * h), (x + u * w + q, y + v * h + q * .6), (x + u * w + q * .4, y + v * h + q * 3.4), (x + u * w - q * .4, y + v * h + q * 2.6)], mix(lit, dark, .5) if u < 0 else mix(dark, lit, .3), .7)
            if tuftcol: [tuft(c, x + w_(-.6, .5) * w, y + w_(.02, .3) * h, w * w_(.1, .2), r, tuftcol) for _ in range(6)]; clump(c, x - w * .1, y + h * .03, w * .42, int(x) + 9, (dk(tuftcol, .15), tuftcol, lt(tuftcol, .12)), 7)
    return drawn(f)
def bolt(c, x, y0, y1, seed, h='#f4f0ff', w=9):  # lightning
    g = rng(seed); P_ = [(x, y0)]; n = 9
    for i in range(1, n + 1): P_.append((P_[-1][0] + g.uniform(-60, 60), y0 + (y1 - y0) * i / n))
    for i, (a, b) in enumerate(zip(P_, P_[1:])): line(c, *a, *b, w * (1 - .07 * i), h); 
    for i in (2, 4, 6): q = P_[i]; b = (q[0] + g.uniform(-170, 170), q[1] + 130); line(c, *q, *b, w * .45, h); line(c, *b, b[0] + g.uniform(-60, 60), b[1] + 90, w * .3, h)
def counter(c, t, a, b, x, y, size, h, pre='', suf='', d=1., fmt='{:,}'): k = ease(t, 0, d); s = pre + fmt.format(int(round(a + (b - a) * k))) + suf; text(c, s, x + 5, y + 6, size, '#0d0b14', a=.55); text(c, s, x, y, size, h)
def fig(hip, neck, nh, fh, na, fa, ha=0, el=1, kn=-1, nf=0, ff=0, mid=None):  # any side-view pose from hands and feet
    S = (lerp(hip[0], neck[0], .88), lerp(hip[1], neck[1], .88)); J = dict(hip=hip, neck=neck, ha=ha, nh=nh, fh=fh, na=na, fa=fa, nf=nf, ff=ff, ne=ik(S, nh, 96, 92, el), fe=ik(S, fh, 96, 92, el), nk=ik(hip, na, 172, 168, kn), fk=ik(hip, fa, 172, 168, kn))
    if mid: J['mid'] = mid
    return J
GI = dict(shirt='#5c6b46', pants='#4c5a3c', skin='#c48f6c', hat=('steel', '#5f7048', '#46543a'), pack='#55553a', strap='#454028', belt='#454028', boots='#26221e')
VC = dict(shirt='#2a262e', pants='#221f28', skin='#b88660', hat=('cone', '#d9b56c', '#a87c40'), belt='#6a5238', sandal=1, hair='#17120f')
def rifle(c, x, y, a, s=1.): c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); shape(c, [(-130, -8), (-60, -12), (30, -8), (170, -5), (170, 3), (30, 6), (-60, 10), (-130, 20)], '#1e1c1a'); shape(c, [(-30, 6), (-6, 6), (-16, 48), (-40, 44)], '#1e1c1a'); rect(c, -40, -20, 10, -13, '#1e1c1a'); c.restore()
def rock(c, pts, top, bot, seed, n=40, lit=None):  # carved earth with cut chips
    ys = [p[-1] for p in pts]; xs = [p[-2] for p in pts]; gshape(c, pts, top, bot, min(ys), max(ys)); r = rng(seed); c.save(); q = skia.Path(); q.moveTo(*pts[0][-2:]); [q.lineTo(*v) if len(v) == 2 else q.quadTo(*v) for v in pts[1:]]; q.close(); c.clipPath(q, True)
    for _ in range(n): x, y, w = r.uniform(min(xs), max(xs)), r.uniform(min(ys), max(ys)), r.uniform(12, 52); k = r.random(); shape(c, [(x, y), (x + w, y - w * .3), (x + w * 1.3, y + w * .25), (x + w * .3, y + w * .5)], (lit or lt(top, .16)) if k > .55 else dk(bot, .25), .5)
    c.restore()
def lamp(c, x, y, s=1., on=1): c.save(); c.translate(x, y); c.scale(s, s); shape(c, [(-20, 0), (20, 0), (26, 26), (-26, 26)], '#6a4a2a'); shape(c, [(-14, 0), (-22, -34, -8, -56), (8, -56), (22, -34, 14, 0)], '#ffe6a4', .55); shape(c, [(-7, -4), (-12, -22, 0, -46), (12, -22, 7, -4)], '#ffb03a'); shape(c, [(-4, -4), (-6, -14, 0, -28), (6, -14, 4, -4)], '#fff6d8'); c.restore()
