"""Part 5, clear version: the shots in time order."""
from scenes5 import *
import clear as cl_
from scenes2 import CUE
E2 = cl_.low(E2, 40)
class Cake(Cake): dim = .22
class Draft:  # young men in their own clothes, then one by one in uniform
    def __init__(s):
        s.b = drawn(lambda c: (gshape(c, [(-90, -90), (1170, -90), (1170, 1300), (-90, 1300)], '#4c5c66', '#8a9a90'), rect(c, 250, 595, 830, 725, '#26324a'), text(c, 'U.S. ARMY', 540, 698, 110, '#f4ecd8', track=6), rect(c, -90, 1250, 1170, 1300, '#37444a'), gshape(c, [(-90, 1300), (1170, 1300), (1170, 2010), (-90, 2010)], '#c8a878', '#4a382c'), [line(c, 540 + (x - 540) * .7, 1300, 540 + (x - 540) * 1.9, 2010, 4, '#a08058') for x in range(-300, 1400, 130)]), rim=(0, 4, '#f0e0b8'))
        L = (('#d6a582', '#7a5230', '#c8a050', '#4a5a7a', 'front'), ('#8a5a3c', '#1a1210', '#b8503c', '#3a4050', 'down'), ('#e0b494', '#c89a4a', '#5a8a9a', '#6a5a48', 'hips'), ('#b98560', '#2a1a12', '#e8dcc0', '#40506a', 'front')); G = dict(top='#5a6a48', pants='#4a583c', hat=('steel', '#6a7850', '#4a583c'))
        s.m = [[drawn(lambda c, o=o, a=a, i=i: front(c, 0, 0, 1.12, o, a[4] if j == 0 else 'down', (0, 1, 0, 2)[i], look=(1, -1, 1, -1)[i], seed=i), 560, 1000, 280, 900, tint=('#fff8e8', '#a8a4a0'), rim=(-5, 4, '#fff0cc')) for j, o in enumerate((dict(skin=a[0], hair=a[1], top=a[2], pants=a[3]), dict(G, skin=a[0], hair=a[1])))] for i, a in enumerate(L)]
    def draw(s, c, t, d):
        z = 1.02 + .04 * t / d; m = s.cut or d * .5; c.save(); c.translate(540, 1100); c.scale(z, z); c.translate(-540, -1100); put(c, s.b)
        for i, x in enumerate((150, 410, 670, 930)):
            u = t - m - .1 - i * .28; k = 1 + .09 * math.sin(math.pi * cl(u / .22)) if u > 0 else 1; oval(c, x, 1420, 120, 18, '#3a2a20', .4); at(c, s.m[i][int(u > 0)], x, 1420, k, 280, 900); 0 < u < .3 and burst(c, x, 1000, 260 * (1 - u / .3), i, ['#ffcf5a', '#fff4d6', '#ffffff'])
        c.restore()
SHOTS = [(1, '', Cake), (2, '', Draft), (2, 'It is called', Pack), (3, '', C1), (3, 'Or a doctor', C2), (3, 'Poor men', C3), (4, '', D1), (4, 'He says', D2), (4, 'So they', D3), (5, '', E1), (5, 'In one', E2), (6, '', B1), (6, 'Inside', A1), (6, 'Every', A3), (7, '', B2), (7, 'Last out', Last), (7, 'Those men can', Phew),
    (8, '', Pres), (9, '', F2), (9, 'students', F1), (9, 'Soldiers are', F3), (10, '', G1), (10, 'Four', G2), (10, 'Two of', G3), (11, '', H1), (11, 'Hundreds', H2), (12, '', I1), (12, 'But in', I2)]
CUTS = {Phew: 'breathe', Cake: 'could send', Draft: 'calls up', Pres: 'But now'}; CUES = {}
