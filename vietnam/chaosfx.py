"""Sounds of the chalk layer: every mark scratches, every character pops in, each chapter change has its own sound, and the logo ending burns, hisses and explodes."""
def run(P, mo, off, G=0., old=False):
    from chaos import TAIL
    g = lambda x: x + G; last = -9
    for i, (b, snd, d) in enumerate(sorted(mo.DO_, key=lambda q: q[0])):
        t = b + off; r = (1, 1.12, .9, 1.05, .95)[i % 5]; p = (-.25, .3, 0, .15, -.1)[i % 5]
        if snd == 'pop': P('pop', t, .16, g(-9), pan=p, rate=r); P('chalk', t + .03, .16, g(-16), pan=p, rate=r)
        elif snd == 'chalk2': P('chalk', t, .14, g(-7), pan=-.2, rate=.9); P('chalk', t + .15, .14, g(-6), pan=.2); P('thud', t + .25, .25, g(-14))
        elif snd == 'fuse': P('pop', t, .16, g(-9)); P('fuse', t, max(.3, d), g(-13), pan=p, fi=.05, fo=.1)
        else: P('chalk', t, .27, g(-11), pan=p, rate=r)
    for i, b in enumerate(mo.ZO_):  # a close-up lands: quiet, but the ear notices the cut
        t = b + off
        if t - last > .5: P('whoosh', t - .13, .26, g(-22), pan=(-1) ** i * .3); P('thud', t, .22, g(-19)); last = t
    for i, (b, k) in enumerate(mo.TR_[:-1]):
        t = b + off
        if k == 'boom': P('boom', t - .05, 1.6, g(-6), 'h0'); P('sub', t - .03, 1.1, g(-6)); P('whoosh', t - .34, .4, g(-15))
        elif k == 'chalk': P('smear', t - .17, .4, g(-9)); P('pop', t + .2, .14, g(-17))
        elif k == 'whip': P('whoosh', t - .2, .42, g(-10), rate=1.15, pan=(-1) ** i * .4); P('thud', t + .15, .25, g(-14))
        elif k == 'wipe': P('swoosh', t - .06, .5, g(-12), 'h0', lpf=6500)
        else: P('sub', t - .02, 1.2, g(-13))
    T, L, tA, tB, LAST = mo.OUT_; T += off; P('smear', T - .17, .42, g(-7))
    P('chalk', T + .02, .34, g(-6), rate=.8, pan=-.2); P('chalk', T + .16, .3, g(-11), rate=1.2, pan=.2); P('pop', T + .22, .16, g(-9), pan=-.2); P('pop', T + .36, .16, g(-7), rate=.7, pan=.25); P('thud', T + .46, .25, g(-12), pan=.2)
    P('impact', T + tA, 1.2, g(-11)); P('chalk', T + tA, .1, g(-9)); P('impact', T + tB, 1.8, g(-6)); P('sub', T + tB, 1.1, g(-6)); boom = T + L - TAIL[0]
    P('fuse', T + .4, max(.3, tB - .4), g(-20), pan=.25, fi=.2)
    if LAST:
        import chaos; P('chalk', T + .5, .4, g(-10)); [P('chalk', T + chaos.SIX[0] + i * .13, .09, g(-10), rate=1 + .06 * i, pan=-.4 + .16 * i) for i in range(6)]
        P('fuse', T + tB, .75, g(-12), pan=.25, fo=.05); P('fizz', T + tB + .74, .7, g(-8), pan=.25); P('pop', T + tB + 1.1, .16, g(-12), rate=1.3, pan=.3); P('birds', T + tB + 1., max(.5, L - tB - 1.), g(-20), 'l', bed=True, fi=.5, fo=.5); return
    import chaos
    if chaos.SOFT[0]: P('fuse', T + tB, .75, g(-14), pan=.25, fo=.05); P('fizz', T + tB + .74, .6, g(-10), pan=.25); P('sub', boom, 1.5, g(-8)); P('impact', boom, 1.8, g(-15), fo=1.); return
    P('fuse', T + tB, max(.2, L - TAIL[0] - tB), g(-9), pan=.25, fo=.02); n = 0; u = T + tB + .3
    while u < boom - .1: P('tick', u, .05, g(-13 + n * .7), pan=.2); n += 1; u += max(.09, .34 - .035 * n)
    P('boom', boom - .02, 1.5, g(0), 'h0', fo=1.3); P('impact', boom, 1.6, g(-2), fo=1.2); P('sub', boom, 1.4, g(1), fo=.9); P('boom_deb', boom + .05, 1.4, g(-14), 'h0', .3, fo=1.2); P('ring', boom + .15, 1.5, g(-25)); P('pop', boom + .32, .16, g(-10), pan=.4, rate=.8)
