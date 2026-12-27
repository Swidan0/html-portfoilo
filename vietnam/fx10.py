from fxkit import *
def cues(P, SH, T0, off, st, mo):
    from collections import defaultdict; S = defaultdict(lambda: 2., {n: d for n, t, d in SH})
    run(P, SH, T0, off, dict(
        Hook=[('wind_eerie', .0, 1.2, -9), ('steps_hall', .1, .8, -10), ('swoosh', mo.CUE['Hook'][0], .7, -8), ('thud', mo.CUE['Hook'][1], .5, -2), ('sub', mo.CUE['Hook'][1], 1.3, 0), ('crowd_big', mo.CUE['Hook'][1], 1.4, -8)],
        Ladder=[('steps_hall', None, 0, -8), ('sub', .02, 1.2, -5)], Chess=[('wind_eerie', None, 0, -9), ('thud', .1, .4, -5)],
        Empty=[('steps_hall', None, 0, -17), ('murmur', None, 0, -19)], Golden=[('party', None, 0, -8)], Three=[('tick', every(.2, .25, 3), .05, -7), ('murmur', None, 0, -18)],
        Graph=[('thud', every(.5, .3, 5), .4, -3), ('sub', 1.7, 1., -5), ('wind', None, 0, -17)], Bank=[('crowd_mad', None, 0, -9), ('metaldoor', .05, .9, -7)], Factory=[('gear', .02, 1.2, -10), ('wind', None, 0, -9)], Sign=[('wind', None, 0, -11), ('murmur', None, 0, -16)],
        Listen=[('murmur', None, 0, -9)], Plane=[('propeller' if 0 else 'boat_fast', None, 0, -10), ('wind', None, 0, -13)], Mikes=[('cheer', None, 0, -8), ('stamp', [S['Mikes'] * .28, S['Mikes'] * .62], .5, -6)], Point=[('crowd_agit', None, 0, -8), ('heart', None, 0, -15)],
        Climb=[('tick', every(.35, .12, 24), .05, -9), ('crowd_big', None, 0, -14)], Biggest=[('swoosh', [.1, .3], .5, -10), ('cheer', None, 0, -12), ('thud', .7, .4, -5)],
        Most=[('murmur', None, 0, -12), ('ping', .5, .8, -16)], Doors=[('metaldoor', [.3, 1.1], .6, -4), ('steps_hall', None, 0, -15)], Hinden=[('tick', every(.2, .5, 6), .05, -8), ('fire_soft', None, 0, -16)],
        Salon=[('fire_soft', None, 0, -9), ('murmur', None, 0, -13), ('dishes', None, 0, -20)], Puppet=[('bow' if 0 else 'tick', every(.2, .45, 5), .05, -9), ('wind_eerie', None, 0, -13)],
        Sworn=[('steps_hall', None, 0, -14), ('stamp', S['Sworn'] * .5, .5, -2), ('sub', S['Sworn'] * .5, 1.2, -5), ('applause', None, 0, -17)], Cut=[('whine', .22, .5, -18), ('impact', .3, 1.4, -5), ('crowd_big', None, 0, -11)],
        Dome=[('fire', None, 0, -4), ('siren', None, 0, -15), ('glass', .4, 1., -8)], Accuse=[('swoosh', .02, .5, -8), ('paper', .3, .7, -5), ('thud', .4, .4, -6), ('fire', None, 0, -16)], Rights=[('paper', [.35 + i * S['Rights'] * .22 for i in range(3)], .7, -2), ('wind_eerie', None, 0, -14)], Knock=[('thud', [.2, .5, .8, 1.1], .3, -1), ('dog', .9, 1.2, -13), ('wind', None, 0, -16)],
        Camp=[('dogs', None, 0, -12), ('wind', None, 0, -9), ('jail', .05, 1., -9)], NewLaw=[('pen', [.4, 1.1, 1.8, 2.4], .5, -7), ('tick', every(.2, .5, 6), .05, -14)], Chamber=[('steps_hall', None, 0, -11), ('rattle', .2, .8, -12), ('murmur', None, 0, -14)], Brave=[('crowd_mad', None, 0, -11), ('stamp', S['Brave'] * .5, .5, -2)],
        Banned=[('stamp', [.1 + i * S['Banned'] * .13 for i in range(6)], .4, -4), ('steps_hall', None, 0, -18)], Radio=[('tuning', .02, .9, -8), ('crowd_big', None, 0, -15)], Same=[('paper', [.05 + i * S['Same'] * .06 for i in range(9)], .35, -8)],
        Cars=[('convoy', None, 0, -7), ('dog', .8, 1., -16)], List=[('pen', every(.2, .4, 6), .4, -4), ('pistol', [S['List'] * .55, S['List'] * .8], .7, -11)],
        Coffin=[('churchbell', .1, 2.4, -8), ('wind_soft', None, 0, -13)], Oath=[('march', .02, 1., -9), ('stomp' if 0 else 'thud', .35, .5, -3), ('flag', None, 0, -14)], Name=[('pen', .35, .5, -5), ('stamp', S['Name'] * .5, .5, -1), ('sub', S['Name'] * .5, 1.3, -4)],
        NoArmy=[('steps_hall', None, 0, -10), ('flag', None, 0, -12)], Away=[('swoosh', [.2 + i * S['Away'] * .1 for i in range(6)], .35, -10), ('crowd_mad', None, 0, -16), ('heart', None, 0, -11)],
    ))
