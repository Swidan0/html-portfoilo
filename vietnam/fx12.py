from fxkit import *
def cues(P, SH, T0, off, st, mo):
    from collections import defaultdict; S = defaultdict(lambda: 2., {n: d for n, t, d in SH})
    run(P, SH, T0, off, dict(
        Hook=[('fire_soft', None, 0, -14), ('wind_soft', None, 0, -15), ('sub', mo.CUE['Hook'][0], 1.6, -9)],
        Sabbath=[('dishes', None, 0, -13), ('fire_soft', None, 0, -18)], SabbathEmpty=[('wind_eerie', None, 0, -8), ('tick', every(.3, .7, 6), .05, -9)],
        Speaker=[('tuning', .02, .7, -11), ('crowd_mad', None, 0, -14)], Laws=[('stamp', [.1 + i * S['Laws'] * .22 for i in range(3)], .4, -3)], Pane=[('glass', .22, 1.2, -3)], Boots=[('march', None, 0, -4), ('far_booms', None, 0, -12)],
        Armband=[('wind_soft', None, 0, -11), ('sub', .4, 1.2, -8)], Pushed=[('steps_dirt', None, 0, -7), ('murmur', None, 0, -12), ('dogs', None, 0, -17)], Closed=[('metaldoor', .1, 1., -5), ('wind', None, 0, -11)],
        Soup=[('murmur', None, 0, -14), ('dishes', None, 0, -13)], Hole=[('rubble', .2, 1., -13), ('wind', None, 0, -13), ('heart', None, 0, -12)], Lights=[('switch', [.4, .8, 1.3, 1.7, 2.1, 2.6], .2, -9), ('wind_eerie', None, 0, -9)],
        ToEast=[('whoosh', [.15, .35, .55], .6, -10), ('tanks', None, 0, -13)], Shadows=[('steps_dirt', None, 0, -8), ('wind_eerie', None, 0, -12)], Ravine=[('wind', None, 0, -7), ('leaves', None, 0, -11)],
        Villa=[('wind_soft', None, 0, -9), ('jeep', .02, 1.2, -15)], Fifteen=[('murmur', None, 0, -13), ('paper', [.4, 1.2], .5, -10), ('dishes', None, 0, -19)], Plan=[('typing', None, 0, -7), ('sub', S['Plan'] * .8, 1.2, -5)],
        Rails=[('convoy', None, 0, -11), ('whoosh', .1, .8, -12)], Hope=[('murmur', None, 0, -11), ('shiphorn', .2, 1.2, -19)], Inside=[('convoy', None, 0, -5), ('metaldoor', .02, .8, -5)],
        Gatehouse=[('wind', None, 0, -6), ('dogs', None, 0, -18)], Hooks=[('wind_eerie', None, 0, -8), ('tick', every(.4, .8, 4), .05, -13)], Shut=[('metaldoor', S['Shut'] * .72, 1.1, -1)], Million=[('wind_soft', None, 0, -9), ('fire_soft', None, 0, -15)],
        Young=[('fire', None, 0, -11), ('heart', None, 0, -10)], Attic=[('rifles', None, 0, -9), ('fire', None, 0, -10), ('boom_deb', .75, 1.6, -7), ('glass', .7, .8, -10)], Days=[('paper', every(.15, .3, 7), .25, -7), ('fire', None, 0, -12)],
        Fisher=[('surf', None, 0, -7), ('wind_soft', None, 0, -14)], Hold=[('boat_by' if 0 else 'splash', [.3, 1.6, 2.8], .8, -12), ('ship_eng', None, 0, -13)], Sweden=[('surf', None, 0, -8), ('birds', None, 0, -15)],
        Pass=[('convoy', None, 0, -7), ('birds', None, 0, -17)], Freed=[('jail', .1, 1.2, -6), ('wind', None, 0, -9), ('steps_dirt', None, 0, -13)], Alive=[('wind_soft', None, 0, -10), ('murmur', None, 0, -16)], Shoes=[('wind_eerie', None, 0, -8), ('sub', .05, 1.6, -7)],
        Wall6=[('wind_soft', None, 0, -9), ('sub', .1, 1.6, -7)], Swing=[('wind', None, 0, -10), ('kids', .1, 1.6, -21)], Also=[('fire_soft', None, 0, -10), ('sub', [.2, 1.2], 1.2, -10)],
        Faces=[('pages', None, 0, -12)], Brass=[('birds', None, 0, -13), ('murmur', None, 0, -20)], Never=[('fire_soft', None, 0, -11), ('churchbell', S['Never'] * .4, 2.2, -13)],
    ))
