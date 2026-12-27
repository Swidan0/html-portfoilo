from fxkit import *
def cues(P, SH, T0, off, st, mo):
    from collections import defaultdict; S = defaultdict(lambda: 2., {n: d for n, t, d in SH})
    run(P, SH, T0, off, dict(
        Hook=[('crowd_big', .0, 1.2, -7), ('swoosh', mo.CUE['Hook'][0] - .1, .6, -4), ('thud', mo.CUE['Hook'][0] + .42, .5, -2), ('sub', mo.CUE['Hook'][0] + .42, 1.3, 0), ('booms', mo.CUE['Hook'][0] + .5, 1.6, -8), ('rubble', mo.CUE['Hook'][1], .8, -9)],
        Throne=[('crowd_big', None, 0, -8), ('flag', None, 0, -14)], Under=[('booms', None, 0, -7), ('rubble', [.4, 1.2, 1.9], .9, -10)],
        MapHand=[('pen', .15, 1., -5), ('fire_soft', None, 0, -16)], Endless=[('march', None, 0, -7), ('tanks', None, 0, -14)], Leaves=[('paper', [S['Leaves'] * i / 4.6 for i in (1, 2, 3)], .5, -4), ('wind', S['Leaves'] * .5, 0, -11)],
        Stuck=[('wind', None, 0, -4), ('jeep', .2, 1.2, -14)], Shiver=[('wind', None, 0, -6), ('heart', None, 0, -11)], Domes=[('wind', None, 0, -7), ('far_booms', None, 0, -14)], America=[('shiphorn', .1, 1.8, -8), ('flag', None, 0, -11), ('surf', None, 0, -15)],
        Ring=[('whoosh', .1, 1., -8), ('metaldoor', S['Ring'] * .68, .9, -5), ('tanks', None, 0, -14)], Never2=[('phone', .02, .4, -13), ('stamp', S['Never2'] * .45, .5, -3)], Crumb=[('wind', None, 0, -7), ('far_booms', None, 0, -13)], Column=[('steps_dirt', None, 0, -7), ('wind', None, 0, -9)], Few=[('wind', None, 0, -6), ('sub', .1, 1.4, -8)],
        Shrink=[('whoosh', [.4, .8], .8, -9), ('tanks', None, 0, -11)], Raid=[('airraid', None, 0, -8), ('booms', None, 0, -6), ('bombs_far', None, 0, -11)],
        Ramp=[('surf', None, 0, -8), ('metaldoor', .7, .9, -5), ('mg_far', None, 0, -11), ('shells', [.6, 1.2], .8, -10)], Armada=[('surf', None, 0, -8), ('shiphorn', .1, 1.4, -13), ('ship_eng', None, 0, -15)],
        Stauff=[('tick', every(.2, .4, 6), .05, -8), ('heart', None, 0, -12)], Case=[('tick', every(.05, .25, 8), .05, -4), ('murmur', None, 0, -16)], Blast=[('boom_deb', .02, 2.2, 0), ('glass', .1, 1., -8)], Saved=[('rubble', None, 0, -9), ('whine', .02, 1.2, -19)],
        Fury=[('sub', .05, 1.4, -4), ('crowd_mad', None, 0, -15)], Cells=[('jail', [.15 + i * S['Cells'] * .14 for i in range(4)], .7, -4)],
        Down=[('steps_hall', None, 0, -6), ('far_booms', None, 0, -13)], Toys=[('tick', every(.2, .6, 5), .05, -11), ('dirt', S['Toys'] * .35, 1.2, -9), ('far_booms', None, 0, -14)],
        LastMen=[('far_booms', None, 0, -9), ('wind', None, 0, -11)], Boy=[('heart', None, 0, -7), ('bombs_far', None, 0, -13)],
        Street=[('tanks', None, 0, -7), ('rifles', None, 0, -10), ('boom_deb', .7, 1.8, -5)], LampOut=[('far_booms', None, 0, -12), ('switch', S['LampOut'] * .55, .3, -1), ('sub', S['LampOut'] * .55, 1.8, -5)],
        White=[('flag', None, 0, -9), ('wind_soft', None, 0, -11)], Silent=[('birds', None, 0, -6), ('churchbell', .3, 2., -14)],
        Dock=[('murmur', None, 0, -11), ('gavel', .1, .8, -7)], Proof=[('projector' if 0 else 'gear', None, 0, -15), ('switch', [S['Proof'] / 3, S['Proof'] * 2 / 3], .2, -7)], Gavel=[('gavel', .33, 1.4, -1)],
        Studio=[('wind_soft', None, 0, -10), ('tick', every(.2, .8, 4), .05, -13)], Two=[('crowd_mad', None, 0, -9)], Tear=[('paper', S['Tear'] * .25, 1.2, -1), ('birds', S['Tear'] * .5, 0, -10)],
    ))
