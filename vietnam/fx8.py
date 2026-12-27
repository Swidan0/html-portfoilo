from fxkit import *
def cues(P, SH, T0, off, st, mo):
    from collections import defaultdict; S = defaultdict(lambda: 2., {n: d for n, t, d in SH})
    run(P, SH, T0, off, dict(
        Hook=[('birds', .0, 1., -14), ('pen', [.05, .5], .4, -10), ('fire', mo.CUE['Hook'][0], 2.2, -6), ('thud', mo.CUE['Hook'][1], .5, -3), ('sub', mo.CUE['Hook'][1], 1.2, 0), ('boom_deb', mo.CUE['Hook'][1], 1.4, -9)],
        Hill=[('birds', None, 0, -9), ('wind_soft', None, 0, -16), ('pen', [.3, 1.1, 1.9], .5, -13)], Burnt=[('airraid', None, 0, -10), ('fire', None, 0, -8), ('boom_deb', [.3, 1.4], 1.4, -6, 'h0', .3), ('sub', .02, 1.2, -4)],
        Braunau=[('birds', None, 0, -12), ('churchbell', .1, 2.8, -11), ('surf', None, 0, -20)], Cradle=[('wind_soft', None, 0, -18), ('baby', .3, 1.3, -14)],
        Father=[('heart', None, 0, -9), ('metaldoor', .05, .8, -12), ('thud', [.72, 1.62], .3, -7)], Mother=[('fire_soft', None, 0, -11), ('crickets', None, 0, -20)], Grave13=[('wind', None, 0, -9), ('churchbell', .3, 2.4, -13)],
        Arrive=[('steps_hall', None, 0, -11), ('murmur', None, 0, -14), ('shiphorn' if 0 else 'truck', .05, 1.4, -16)], Exam=[('pen', [.1, .5, .9, 1.4], .45, -9), ('steps_hall', None, 0, -18)], Judges=[('paper', .1, .7, -9), ('murmur', None, 0, -15), ('stamp', S['Judges'] * .66, .5, -2), ('thud', S['Judges'] * .66, .4, -7)],
        Winter=[('wind', None, 0, -11), ('heart', None, 0, -14)], Doctor=[('fire_soft', None, 0, -15), ('wind_soft', None, 0, -16)], Thanks=[('pen', [.05 + i * .42 for i in range(5)], .4, -8), ('wind_soft', None, 0, -20)],
        Steps=[('rain', None, 0, -8), ('steps_hall', None, 0, -13), ('metaldoor', .05, .9, -8)], Shelter=[('rain', None, 0, -16), ('murmur', None, 0, -18)], Sell=[('market', None, 0, -11), ('steps_hall', None, 0, -15)],
        Press=[('paper', [.1, S['Press'] * .33, S['Press'] * .62], .7, -7), ('thud', [.2, S['Press'] * .33 + .1, S['Press'] * .62 + .1], .3, -10), ('dishes', None, 0, -18)], Mayor=[('crowd_agit', None, 0, -9), ('applause', None, 0, -18)],
        War14=[('churchbell', .05, 2., -9), ('murmur', None, 0, -12)], Cheer=[('cheer', None, 0, -6), ('crowd_big', None, 0, -15)], Enlist=[('steps_hall', None, 0, -14), ('stamp', S['Enlist'] * .55, .5, -3), ('march', None, 0, -15)],
        Wire=[('mg_far', None, 0, -10), ('steps_run', None, 0, -10), ('boom_deb', [.7, 1.8], 1.4, -6, 'h0', .3), ('sub', [.7, 1.8], .8, -8)], Hurt=[('bombard', None, 0, -12), ('boom', [.0, 1.0], 1.4, -5, 'h0'), ('ring', .1, 1.4, -20)], Medal=[('tick', .22, .05, -8), ('ring', .22, 1., -24), ('wind_soft', None, 0, -18)], Belong=[('murmur', None, 0, -13), ('click', S['Belong'] * .5, .12, -5), ('birds', None, 0, -18)],
        Gas=[('gas', None, 0, -8), ('heart_fast', None, 0, -13), ('shells', .05, 1.4, -9)], Blind=[('heart', None, 0, -9), ('drip', every(.5, .8, 3), .4, -17)],
        News=[('steps_hall', None, 0, -16), ('paper', .1, .7, -10), ('sub', S['News'] * .52, 1.4, -4), ('thud', S['News'] * .52, .4, -8)], Hate=[('heart', None, 0, -7), ('fire_soft', None, 0, -16)],
        Home=[('rain', None, 0, -10), ('steps_dirt', None, 0, -11)], Whisper=[('wind_eerie', None, 0, -9), ('sub', S['Whisper'] * .6, 1.4, -4), ('stamp', S['Whisper'] * .6, .5, -5)],
    ))
