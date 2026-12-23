"""Data-driven effect cues. SHOT: [(name, start, length, gain, where, pan, options)]. start None = a bed under the whole shot; where 'h0' = loudest hit in the recording, 'l' = its loudest steady part, or seconds."""
BAD = {'gulls', 'breath', 'crawl', 'metalcreak', 'napalm', 'jungle_night', 'woodcreak', 'giant', 'hum', 'static'}  # recordings that do not sound like their name, or only add noise
CTX = {}  # filled by sound.make: BE (second, kind) camera beats, HU counter changes
def run(P, SH, T0, off, table, beds=(), quiet=(), riser=()):
    """Few sounds, each with a job: one or two beds a shot, hits tied to what moves, a swoosh only when a chapter starts, a low thump on key words."""
    S = {n: (t, d) for n, t, d in SH}; line = [t + off for t in T0]; no = [n for n, *_ in SH if n not in table]; no and print('shots without their own sound:', no)
    P('impact', 0, 3., -8); P('sub', 0, 1.6, -5)
    for i, (n, t, d) in enumerate(SH[1:], 1):
        if any(abs(t - x) < .06 for x in line) and n not in quiet: P('swoosh', t - .34, .8, -15, 'h0', pan=(-1) ** i * .5, rate=(1, .88, 1.14)[i % 3], lpf=6000)
        if n in riser: P('riser', t - 1.8, 1.8, -19)
    for k, a, b, g, *o in beds:
        if k not in BAD and a in S and b in S: t = S[a][0] - .1; P(k, t, S[b][0] + S[b][1] - t + .15, g - 5, o[0] if o else 'l', bed=True, fi=.3, fo=.4, lpf=6500)
    for n, cs in table.items():
        if n not in S: continue
        t, d = S[n]; Q = [(*q, *(None, None, None, -12, 'h0', 0., {})[len(q):]) for q in cs if q[0] not in BAD]
        B = sorted((q for q in Q if q[1] is None), key=lambda q: -q[3])[:2]
        for i, (k, a, l, g, w, p, o) in enumerate(B): P(k, t - .1, d + .24, g - 2 - 5 * i, 'l' if w == 'h0' else w, pan=p or (-.3, .4)[i], bed=True, **{**dict(fi=.14, fo=.2, lpf=6500), **o})
        for k, a, l, g, w, p, o in Q:
            if a is None or k in ('impact', 'whoosh', 'riser'): continue
            L = a if isinstance(a, (list, tuple)) else [a]
            for j, u in enumerate(L):
                if u < d - .05: P(k, t + u, l, g + (0, -1.5, -.6, -2.2)[j % 4] + (2 if k == 'sub' else 0), w, pan=max(-.8, min(.8, p + (.0, .3, -.25, .15)[j % 4] * (len(L) > 1))), rate=1 if k in ('sub', 'tick', 'click', 'ping') else (1, .95, 1.06, .91)[j % 4], **o)
    for b, k in CTX.get('BE', ()):
        if k == 'punch': P('sub', b, 1., -9); P('thud', b, .4, -13)
        if k == 'shake': P('sub', b, 1.3, -3); P('impact', b, 1.4, -13)
        if k == 'slam': P('impact', b, 2.6, -5); P('sub', b, 1.8, -1); P('swoosh', b + .66, .6, -15, 'h0')
    for b in CTX.get('HU', ()): P('tick', b, .05, -17, pan=.6); P('tick', b + .09, .05, -20, pan=.6)
    e = T0[-1] + off; P('riser', e - 1.8, 1.8, -17); P('impact', e + .06, 3., -9); P('sub', e + .06, 1.6, -4)
def every(a, step, n, jit=0.): return [a + i * step + jit * ((i * 37 % 11) / 11 - .5) for i in range(n)]
