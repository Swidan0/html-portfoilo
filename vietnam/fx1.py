# Effects for Vietnam part 1. P(recording, time, length, gain dB, ...) — times come from the same numbers the drawings move by.
import numpy as np
def cues(P, SH, T0, off, st, mo):
    S = {n: (t, d) for n, t, d in SH}; r = np.random.default_rng(2); line = set(round(t + off, 2) for t in T0)
    for i, (n, t, d) in enumerate(SH[1:], 1):  # every cut breathes, new chapters hit
        if n in ('F2', 'G1', 'E0'): continue
        if round(t, 2) not in line: P('whoosh', t - .62, 1.5, -20, pan=(-1) ** i * .35)
    P('impact', 0, 4.5, -7); P('sub', 0, 1.4, -8)
    def bed(k, a, b, g, src=2., **o): t = S[a][0] - .1; P(k, t, S[b][0] + S[b][1] - t + .15, g, src, bed=True, fi=.25, fo=.35, **o)
    bed('dawn', 'A1', 'A2', -12, 26); bed('windy', 'A1', 'A2', -22); t, d = S['A2']; P('riser', t + d - 2.95, 3.3, -13)
    # 2 the colony
    bed('day', 'T1', 'B2', -15, 5); t, d = S['T1']
    for k in range(int(d / .5)): P('mud', t + .1 + k * .5, .42, -14, (0.8, 1.9, 3.0, 4.2, 5.4, 6.5, 7.7)[k % 7] - .05, pan=.1 + .08 * (k % 2))
    P('sea', t, d, -24, 8, bed=True, fi=.3, fo=.3); t, d = S['B1']; [P('mud', t + k * .36, .34, -11, (1.2, 3.7, 8.2, 9.9)[k % 4] - .05, pan=(-.3, .3)[k % 2]) for k in range(int(d / .36) + 1)]; P('rope', t, d, -17, 1.2, pan=.3); P('wagon', t, d, -20, 5); t, d = S['B2']; P('fire', t, 1.4, -24, 4.2)
    # 3 independence
    t, d = S['C1']; P('mic', t + .02, 1.1, -19, .2, fo=.6); bed('crowd', 'C1', 'C1', -23, 5, lpf=900); P('flag', t, d, -16, 9, bed=True, pan=.3, fi=.1, fo=.2); t, d = S['C2']; P('crowd', t - .1, d + .5, -7, .6, bed=True, fi=.12, fo=.6); P('victory', t + .1, 2.4, -13, .1, pan=-.4); P('flag', t, d, -18, 9, bed=True)
    t, d = S['C3']
    for k in range(int((d + .1) / .3333)):
        for j in range(4): P('boots', t + k * .3333 + r.uniform(0, .022), .3, -7 - 3 * j, (.5, 1.1, 1.6, 2.1, 3.2, 4.2)[(k + j) % 6] - .03, pan=(-.6, .5, 0, .8)[j], rate=(1, .92, .85, 1.06)[j])
    P('sub', t, .9, -12)
    # 4 the fortress
    t, d = S['D1']; P('plane', t - .2, d + S['D4'][1] * .35, -6, 9.2, fi=.3, fo=.8, pan=-.1); bed('windy', 'D1', 'D1', -21); [P('chute', t + q, .95, -12 - 2 * (j % 3), pan=(-.7, .5, 0, .8, -.4)[j % 5], rate=(1, .9, 1.1)[j % 3]) for j, q in enumerate((.2, .75, 1.15, 1.7, 2.1, 2.5))]
    t, d = S['D4']; P('plane', t, d, -19, 10.6, bed=True, lpf=520, fi=.05, fo=.15); P('plane', t, d, -17, 12, bed=True, lpf=240, fo=.15); P('windy', t, d, -15, bed=True)
    for k in range(int(d / 1.05) + 1): P('click', t + k * 1.05 + .5, .1, -15, pan=.7); P('boots', t + k * 1.05 + .3, .3, -8, 1.07, pan=.3); P('chute', t + k * 1.05 + .42, .95, -8, pan=.45); [P('boots', t + k * 1.05 + .62 + j * .16, .25, -17, 1.6 + .5 * j, pan=-.3) for j in (0, 1)]
    t, d = S['D2']; P('arty', t, d, -30, 9, bed=True, lpf=220); P('fire', t + .15, 1.2, -24, .8); P('sub', t + d * .5, .9, -12); t, d = S['D3']; P('click', t, .12, -13); bed('windy', 'D3', 'D3', -17); [P('mud', t + d * .4 + k * .3, .3, -20, 1.85 + k, pan=.2) for k in range(4)]; P('riser', t + d - 2.95, 3., -9)
    # 5 by hand
    t, d = S['E0']; P('impact', t + .02, 1.6, -8); P('sub', t + .02, 1.2, -7); bed('night', 'E0', 'E2', -15, 10); P('whoosh', t - .5, 1.4, -17, rate=.8); t, d = S['E1']; P('wagon', t, d + S['E2'][1], -20, 5.2, bed=True, fi=.2, fo=.3, pan=-.4)
    for b in range(int(d) + 1): P('rope', t + b + .2, .75, -11, (1.28, 1.86, 2.86)[b % 3], pan=-.2, rate=.8); P('grunt', t + b + .28, .5, -12, (4.45, 10.65, 12.35)[b % 3], pan=.35); [P('mud', t + b + q, .3, -13, 3.65 + b, pan=p) for q, p in ((.3, .1), (.62, .5))]
    t, d = S['E2']
    for b in range(int(d / .8) + 1): u = t + b * .8 + .1; P('rope', u, .7, -6, (2.16, 3.16, 1.56, 3.6)[b % 4], rate=.7); P('grunt', u + .04, .55, -8, (6.75, 14.35, 15.15, 11.55)[b % 4], pan=(-.3, .3)[b % 2]); P('mud', u + .1, .3, -14, 5.35)
    P('riser', t + d - 2.95, 3.1, -7)
    # 6 March 13
    t, d = S['F1']
    for j, q in enumerate((.55, 1.65, 2.75)):
        if q < d: P('cannon', t + q - .07, 3.2, -1, pan=.25, fo=1.2); P('sub', t + q, 1.2, -5); P('click', t + q + .62, .1, -14, pan=.2); P('blast2', t + q + .45, 1.8, -12, (3.66, 5.66, 9.16)[j], pan=.6, fo=.8, lpf=1800)
    t, d = S['F2']; H = [.15 + i * .24 for i in range(16)]; H[1] = .5; X = np.random.default_rng(6); pos = [(X.uniform(80, 1000), X.uniform(1090, 1560)) for _ in range(16)]; P('fire', t, d + .3, -12, 7, bed=True, fi=.1); P('arty', t, d, -12, .95, fo=.4)
    for j, q in enumerate(H):
        if q < d: P('shell', t + q - .42, .42, -17, pan=(pos[j][0] - 540) / 600); P(('blast', 'blast2', 'blast')[j % 3], t + q - .03, 2.4, -5 if j % 2 == 0 else -9, ((6.2, 5.66, 11.5, 16.2, 1.86, 6.2)[j % 6] if j % 3 != 1 else (5.66, 9.16)[j % 2]), pan=(pos[j][0] - 540) / 700, fo=1.4, rate=(1, .9, 1.12)[j % 3])
    t, d = S['F3']; P('static', t, d, -21, pan=.35, fi=.05, fo=.1); P('fire', t, d, -24, 1, bed=True); [(P('blast', t + q, 1.6, -7, (6.2, 11.5, 16.2)[j], lpf=380, fo=.8), P('sub', t + q, 1., -8), P('fire', t + q + .15, .9, -15, 7.2)) for j, q in enumerate((.25, 1.15, 1.9)) if q < d]
    # 7 the siege
    bed('rain', 'G2', 'G1', -11, 20); t, d = S['G2']; P('thunder', t + .02, 4., -9, .35, pan=-.3, fo=2.); [P('tick', t + .1 + k * d / 18, .05, -15) for k in range(18)]; t, d = S['G1']; [P('mud', t + k * .21, .3, -10, (.75, 1.15, 1.85, 2.95, 3.65, 4.15, 5.35, 6.45, 7.65)[k % 9], pan=(-.5, .5, 0)[k % 3]) for k in range(int(d / .21))]; P('arty', t + .3, d, -14, 8.2, lpf=900, pan=.4)
    t, d = S['G3']; P('impact', t, 2.5, -10); P('victory', t + .1, d + .1, -8, .1, fo=.5); P('crowd', t, d + .2, -14, 3, bed=True, fi=.1, fo=.5); P('flag', t, d, -11, 2, bed=True, pan=.25, fo=.3); P('fire', t, d, -22, 4, bed=True)
    # 8 the line
    t, d = S['H0']; P('crowd', t, d, -29, 6, bed=True, lpf=600, rate=.8); [P('tick', t + k * .5, .05, -13, pan=.5) for k in range(int(d / .5) + 1)]; t, d = S['H1']; b = d and mo_cut(mo, st, T0, off, t); P('pencil', t + .28, max(.4, b - .5), -8, 1.55, pan=.1, rate=min(2.2, 2.6 / max(.4, b - .5))); P('rip', t + b - .08, .7, -7, 7.95); P('sub', t + b + .05, 1.1, -7); P('impact', t + b + .05, 2.2, -13); [P('tick', t + b + 1.2 + k * .5, .05, -18, pan=(-1) ** k * .3) for k in range(int((d - b - 1.2) / .5))]
    # 9 the watchers
    t, d = S['I1']; bed('windy', 'I1', 'I1', -17); P('rip', t + d * .42, .5, -21, 1.2, lpf=3000, pan=.5); P('sub', t, 1.2, -11); t, d = S['I3']; P('sonar', t, d, -10, .4, fo=.2); P('static', t, d, -30, pan=-.4); P('plane', t, d, -30, 2, bed=True, lpf=160); [P('tick', t + k * .1208, .04, -27, pan=.4) for k in range(int(d / .1208))]
    t, d = S['I2']; e = T0[-1] + off; P('sea', t - .1, e - t + 3.4, -11, 30, bed=True, fi=.3, fo=1.4); P('horn', t + .15, 3.6, -12, .3, fo=1.6, pan=-.2); P('sonar', t + 1.4, 3, -20, 4.4, pan=.4); P('riser', e - 2.95, 3.1, -9)
    for b, k, *_ in mo.BE_: P('sub', b + off, 1.1, -16 if k == 'punch' else -11); P('thud', b + off, .4, -20 if k == 'punch' else -15)
def mo_cut(mo, st, T0, off, t):  # when the country splits, seconds into the map shot
    import json; from render import tm; c = next(k for k in mo.SHOTS if k[2].__name__ == 'H1'); i = c[0] - 1; return T0[i] + off + st.LEAD + tm(i, st.LINES[i][0].index('North')) - .08 - .25 + .15 - t
