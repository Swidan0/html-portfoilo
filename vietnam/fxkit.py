"""Data-driven effect cues. SHOT: [(name, start, length, gain, where, pan, options)]. start None = a bed under the whole shot; where 'h0' = loudest hit in the recording, 'l' = its loudest steady part, or seconds."""
def run(P, SH, T0, off, table, beds=(), quiet=(), riser=()):
    S = {n: (t, d) for n, t, d in SH}; line = [t + off for t in T0]; miss = set(table) - set(S); assert not miss, miss
    P('impact', 0, 3.4, -7); P('sub', 0, 1.4, -8)
    for i, (n, t, d) in enumerate(SH[1:], 1):
        head = any(abs(t - x) < .06 for x in line)
        if n not in quiet: P('whoosh', t - .5, 1.0, -15 if head else -21, pan=(-1) ** i * .35, rate=(1, .86, 1.15, .94)[i % 4]); head and P('impact', t, 2., -19)
        if n in riser: P('riser', t - 2.4, 2.4, -14)
    for k, a, b, g, *o in beds: t = S[a][0] - .1; P(k, t, S[b][0] + S[b][1] - t + .15, g, o[0] if o else 'l', bed=True, fi=.25, fo=.35, **(o[1] if len(o) > 1 else {}))
    for n, cs in table.items():
        t, d = S[n]
        for q in cs:
            k, a, l, g, w, p, o = (*q, *(None, None, -12, 'h0', 0., {})[len(q) - 1:])[:7] if len(q) < 7 else q
            if a is None: P(k, t - .04, d + .1, g, 'l' if w == 'h0' else w, pan=p, bed=True, **{**dict(fi=.08, fo=.14), **o})
            else:
                for u in (a if isinstance(a, (list, tuple)) else [a]):
                    if u < d: P(k, t + u, l, g, w, pan=p, **o)
    e = T0[-1] + off; P('riser', e - 2.6, 2.6, -11); P('impact', e + .06, 3.4, -5); P('sub', e + .06, 1.4, -6); P('whoosh', e - .3, 1.0, -13)
def every(a, step, n, jit=0.): return [a + i * step + jit * ((i * 37 % 11) / 11 - .5) for i in range(n)]
