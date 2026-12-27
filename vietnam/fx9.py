from fxkit import *
def cues(P, SH, T0, off, st, mo):
    from collections import defaultdict; S = defaultdict(lambda: 2., {n: d for n, t, d in SH})
    run(P, SH, T0, off, dict(
        Hook=[('heart', .0, .9, -8), ('swoosh', mo.CUE['Hook'][0] - .1, .5, -5), ('paper', mo.CUE['Hook'][0], .5, -5), ('thud', mo.CUE['Hook'][1], .5, -2), ('sub', mo.CUE['Hook'][1], 1.2, 0), ('crowd_mad', mo.CUE['Hook'][1], 1.2, -7)],
        Stage=[('crowd_agit', None, 0, -8)], Flags=[('wind_eerie', None, 0, -10), ('swoosh', S['Flags'] * .3, .5, -9), ('thud', S['Flags'] * .3 + .3, .4, -5)],
        Beaten=[('rain', None, 0, -9), ('far_booms', None, 0, -13)], Generals=[('steps_hall', None, 0, -16), ('paper', .1, .7, -9), ('stamp', S['Generals'] * .55, .5, -4)],
        Press2=[('murmur', None, 0, -11), ('click', [.3, .9, 1.5, 2.1], .12, -4), ('pop', [.32, .92, 1.52], .16, -16)], Poster=[('paper', [.1, .45, .8], .6, -7), ('thud', [.15, .5, .85], .3, -8), ('street_asia' if 0 else 'murmur', None, 0, -14)],
        Blame=[('crowd_mad', None, 0, -9), ('heart', None, 0, -15)], Jews14=[('march', None, 0, -12), ('far_booms', None, 0, -18)], Stones=[('birds', None, 0, -13), ('churchbell', .1, 2.4, -12), ('wind_soft', None, 0, -14)],
        Office=[('typing', None, 0, -13), ('paper', .45, .7, -8)], Backroom=[('murmur', None, 0, -9), ('dishes', None, 0, -14)],
        Shout=[('murmur', None, 0, -13), ('impact', .75, 1., -9), ('thud', .75, .4, -5)], Clap=[('applause', None, 0, -7), ('stamp', S['Clap'] * .5, .5, -4)],
        Mirror=[('steps_hall', None, 0, -16), ('swoosh', [.6, 1.2, 1.8], .4, -14), ('fire_soft', None, 0, -17)], Fill=[('crowd_big', None, 0, -8), ('applause', None, 0, -11)],
        Paint=[('steps_dirt', None, 0, -18), ('pen', [.1, .6, 1.1], .5, -12)], Leader=[('cheer', None, 0, -8), ('crowd_big', None, 0, -14)], Brawl=[('crowd_mad', None, 0, -8), ('thud', [.4, 1.1, 1.8, 2.5], .35, -4), ('glass', .8, 1., -10)],
        Barrow=[('convoy', None, 0, -17), ('steps_dirt', None, 0, -11), ('paper', [.4, 1.3], .6, -12)], Loaf=[('typing', None, 0, -10), ('tick', every(.1, .09, 18), .05, -13), ('ringbell', S['Loaf'] * .82, .8, -10)], Hungry=[('wind', None, 0, -11), ('baby', .3, 1.2, -17)],
        Clock=[('heart', None, 0, -9), ('tick', every(.2, .5, 5), .05, -9)], Around=[('march', None, 0, -8), ('truck', .05, 1.6, -12), ('fire', None, 0, -17)], Shot1=[('murmur', None, 0, -13), ('pistol', S['Shot1'] * .42, .9, -1), ('sub', S['Shot1'] * .42, .8, -5), ('rubble', S['Shot1'] * .42 + .2, 1., -11), ('scream', S['Shot1'] * .42 + .25, .9, -16)],
        March=[('march', None, 0, -6), ('crowd_agit', None, 0, -14)], Fire23=[('rifles', .15, 1.2, -4), ('crowd_mad', None, 0, -14), ('rico', [.5, 1.0], .4, -13)], Run=[('steps_run', None, 0, -7), ('rifle_far', None, 0, -14)],
        Arrest=[('metaldoor', .05, .9, -6), ('steps_hall', None, 0, -12)], Judge=[('gavel', [.15, .5], .5, -3), ('court', None, 0, -11)], Free=[('wind', None, 0, -10), ('jail', .02, 1., -9), ('stamp', S['Free'] * .45, .5, -6)],
        Book=[('pen', every(.05, .5, 6), .45, -9), ('heart', None, 0, -13)], Cell2=[('drip', every(.3, .9, 3), .4, -13), ('wind_eerie', None, 0, -14)], Ballot=[('thud', S['Ballot'] * .2, .4, -6), ('metaldoor', S['Ballot'] * .42, .5, -13), ('paper', S['Ballot'] * .42 + .25, .7, -4), ('sub', S['Ballot'] * .42 + .7, 1., -7)],
    ))
