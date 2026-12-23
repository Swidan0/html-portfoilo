from fxkit import *
def cues(P, SH, T0, off, st, mo):
    S = {n: d for n, t, d in SH}; w = S['C1'] * .56; wa = [w + i * .35 for i in range(4) if w + i * .35 < S['C1'] - .2]
    run(P, SH, T0, off, dict(
        A1=[('party', None, 0, -9), ('firecrackers', .1, 1.8, -13, 'h0', -.4), ('gong', .02, 2.4, -11), ('cheer', .6, 2., -14), ('street_asia', None, 0, -16)],
        A2=[('dinner', None, 0, -11), ('dishes', [.3, 1.4], .6, -13, 'h0', .3), ('laugh', .5, 1.4, -13), ('kids', None, 0, -19)],
        A3=[('steps_dirt', .05, S['A3'] * .5, -11), ('kids', None, 0, -11, 'l', -.3), ('laugh', S['A3'] * .52, 1.4, -11), ('birds', None, 0, -19), ('baby', S['A3'] * .7, .8, -20)],
        B1=[('steps_dirt', None, 0, -11), ('woodcreak', None, 0, -16), ('crickets', None, 0, -20), ('sub', S['B1'] * .5, 1.2, -8), ('heart', S['B1'] * .5, 2., -11)],
        B2=[('truck', None, 0, -8), ('bolt', S['B2'] * .5, .7, -3), ('gear', S['B2'] * .5 - .1, .7, -9), ('impact', S['B2'] * .5, 1.5, -9)],
        C1=[('firecrackers', None, 0, -6, 'h0'), ('fireworks', .3, 1.4, -13, 'h0', .4), ('cheer', None, 0, -19), ('boom', wa, 1.3, -5, 'h0', .5), ('ptgun', [w + .2, w + .9], .7, -7, 'h0', -.6), ('sub', wa, .8, -6), ('scream', w + .5, 1., -17)],
        C2=[('booms', [.05, .9], 1.8, -6, 'h0'), ('boom', every(.2, .34, 8), 1.1, -10, 'h0', .5), ('battle', None, 0, -9), ('airraid', None, 0, -19), ('mg_far', None, 0, -14)],
        D1=[('boom_deb', .34, 2.2, -2, 'h0'), ('wall_boom', .34, 1.8, -5, 'h0'), ('sub', .34, 1.4, -4), ('rubble', .7, 1.8, -8), ('steps_run', 1.05, S['D1'] - 1.05, -8), ('siren', None, 0, -22), ('dogs', 1.2, 1.6, -21)],
        D2=[('m16', [.05, .8, 1.7], .7, -5, 'h0', .5), ('ptgun', [.45, 1.3, 2.2], .6, -8, 'h0', -.5), ('rico', [.3, 1.1, 1.9], .8, -13, 'h0', -.3), ('tick', every(.2, .42, 7), .06, -18, 0, 0), ('grenade', 1.5, 1.4, -8)],
        E1=[('thunder', .1, 2.2, -12), ('wind_eerie', None, 0, -13), ('flag', None, 0, -13), ('far_booms', None, 0, -12), ('fire', None, 0, -19)],
        E2=[('m16', [.1, 1.1], .8, -6, 'h0', -.4), ('explode' if 0 else 'grenade', [.25, .8, 1.5], 1.3, -5, 'h0', .3), ('steps_run', None, 0, -11), ('collapse', .5, 1.6, -11), ('tank', None, 0, -18)],
        E3=[('rico', [.7, 1.0], .7, -5, 'h0', -.3), ('ptgun', .62, .6, -10, 'h0', .5), ('breath', None, 0, -9), ('rubble', .75, .9, -11), ('mg_far', None, 0, -15)],
        E4=[('rain', None, 0, -9), ('wind_soft', None, 0, -15), ('metalcreak', .3, 1.4, -17), ('thunder', .6, 2.2, -21)],
        F1=[('wind_eerie', None, 0, -11), ('churchbell', .2, 3., -15), ('murmur', None, 0, -22), ('birds', None, 0, -25)],
        F2=[('wind', None, 0, -14), ('fire_soft', None, 0, -15), ('sub', .1, 1.4, -9), ('heart', None, 0, -13)],
        G1=[('dinner', None, 0, -13), ('static', None, 0, -27), ('battle', None, 0, -22), ('dishes', [.4, 1.5], .6, -15, 'h0', .3), ('switch', .02, .2, -9)],
        G2=[('static', None, 0, -21), ('mg_far', None, 0, -10), ('m16', [.3, 1.1], .6, -13), ('siren', None, 0, -20)],
        G3=[('dishes', .15, .5, -7, 'h0', -.2), ('ring', .15, 1.2, -18), ('battle', None, 0, -24), ('heart', None, 0, -14)],
        H1=[('heli_away', None, 0, -11, 'l', .4), ('far_booms', None, 0, -13), ('wind', None, 0, -18), ('switch', .1, .2, -9), ('convoy', None, 0, -21)],
        H2=[('studio', None, 0, -15), ('teletype', None, 0, -22), ('paper', .1, .8, -12), ('stamp', max(.2, S['H2'] - 1.6), .5, -5), ('impact', max(.2, S['H2'] - 1.6), 1.6, -9)],
        I1=[('clap2' if 0 else 'studio', None, 0, -17), ('hum', None, 0, -31, 0), ('paper', S['I1'] * .7, .8, -11), ('heart', None, 0, -18), ('pen', S['I1'] * .75, .5, -11)],
        I2=[('flag', None, 0, -12), ('march', .0, S['I2'] * .46, -15), ('static', S['I2'] * .46, S['I2'] * .54, -17), ('whoosh', S['I2'] * .46 - .1, .6, -9), ('thud', S['I2'] * .46 + .12, .5, -6)],
        I3=[('riot_chant', None, 0, -7), ('crowd_out', None, 0, -12), ('siren', None, 0, -22)],
    ), [('mg_far', 'C1', 'C2', -22), ('far_booms', 'E1', 'E4', -20)], quiet=('E4', 'F1', 'G3', 'I1'), riser=('D1', 'C2'))
