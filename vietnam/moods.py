"""More moods for parts 2-6. Each is (chords, layers). Layers: pad(inst,v0,v1,lo,hi) · bass(v[,inst]) · arp(inst,chord steps on 8ths,oct,v) · ost(inst,semitones on 16ths,v0,v1) · hit(drum inst,key,steps in 8ths,v0,v1) · mel(inst,oct,v[,first bar]) · one(inst,key,len,v)"""
PULSE = (0, 0, 12, 0, 0, 7, 0, 12)
M = {
 'sea': (('Dm', 'F', 'C', 'Dm'), [('pad', 'strings', 50, 62, 1, 5), ('bass', 58), ('arp', 'harp', (0, 2, 3, 2, 1, 3, 2, 3), 12, 62), ('mel', 'horn', 0, 66), ('mel', 'flute', 12, 48), ('hit', 'timp', 38, (0,), 50, 60)]),
 'chase': (('Dm', 'Dm', 'Bb', 'A'), [('ost', 'cello', (0, 0, 12, 0, 0, 10, 0, 7), 84, 104), ('bass', 80), ('hit', 'taiko', 48, (0, 1.5, 3, 4, 5.5, 7), 88, 112), ('hit', 'kit', 38, (2, 6), 66, 84), ('hit', 'kit', 42, (1, 3, 5, 7), 40, 50), ('pad', 'trem', 54, 84, 2, 5), ('mel', 'bone', 0, 90), ('mel', 'tpt', 12, 70)]),
 'dread': (('Dm', 'Eb', 'Dm', 'A'), [('pad', 'trem', 36, 66, 1, 4), ('bass', 64), ('arp', 'bell', (0, None, None, None, None, None, 1, None), 24, 34), ('hit', 'timp', 38, (0, 1), 50, 84), ('mel', 'solo', -12, 56)]),
 'panic': (('Dm', 'Eb', 'Gm', 'A'), [('ost', 'cello', (0, 1, 0, 12, 0, 1, 0, 13), 92, 108), ('pad', 'trem', 80, 96, 1, 5), ('pad', 'choir', 60, 84, 2, 5), ('bass', 90), ('hit', 'taiko', 45, (0, .5, 1.5, 3, 4, 4.5, 5.5, 6.5), 96, 120), ('hit', 'bone2', 38, (0, 3, 6), 92, 106), ('mel', 'horn', 0, 96)]),
 'doubt': (('Gm', 'Dm', 'Eb', 'A'), [('pad', 'strings', 40, 50, 1, 4), ('bass', 50), ('arp', 'piano', (0, None, 2, None, 3, None, 2, None), 12, 52), ('mel', 'solo', 0, 70), ('hit', 'kit', 37, (0, 2, 4, 6), 30, 36)]),
 'march': (('Dm', 'C', 'Bb', 'A'), [('hit', 'kit', 38, (0, 1, 1.5, 2, 3, 3.5, 4, 5, 5.5, 6, 6.5, 7, 7.5), 34, 66), ('hit', 'kit', 36, (0, 4), 80, 92), ('bass', 74), ('pad', 'strings', 56, 74, 1, 5), ('hit', 'bone2', 38, (0, 4), 66, 82), ('mel', 'tpt', 0, 76), ('mel', 'horn', 0, 80)]),
 'vote': (('Bb', 'F', 'Gm', 'A'), [('hit', 'kit', 38, (0, .5, 1, 2, 2.5, 3, 4, 4.5, 5, 6, 6.5, 7), 24, 60), ('pad', 'strings', 54, 78, 1, 5), ('pad', 'choir', 36, 74, 2, 5), ('bass', 68), ('mel', 'horn', 0, 82), ('hit', 'timp', 38, (0, 4), 60, 84)]),
 'sneak': (('Dm', 'Eb', 'Dm', 'A'), [('arp', 'pizz', (0, None, 2, 0, None, 1, None, 3), 0, 74), ('bass', 56), ('hit', 'kit', 37, (2, 5), 34, 44), ('hit', 'taiko', 53, (0, 3.5), 40, 58), ('pad', 'trem', 30, 58, 2, 4), ('mel', 'koto', 0, 70)]),
 'dig': (('Dm', 'F', 'Gm', 'Dm'), [('hit', 'taiko', 47, (0, 2, 4, 6), 74, 90), ('hit', 'taiko', 57, (1.5, 3, 5.5, 7), 46, 60), ('arp', 'marimba', (0, 1, 2, 1, 3, 2, 1, 2), 0, 72), ('bass', 70), ('pad', 'strings', 40, 66, 1, 5), ('mel', 'flute', 12, 70), ('mel', 'strings', 0, 58)]),
 'home': (('F', 'Dm', 'Bb', 'C'), [('arp', 'koto', (0, 2, 3, 2, 1, 2, 3, 1), 12, 64), ('bass', 52), ('pad', 'strings', 40, 50, 1, 5), ('arp', 'marimba', (0, None, 1, None, 2, None, 1, None), 0, 56), ('mel', 'flute', 12, 68), ('hit', 'kit', 37, (2, 6), 26, 32)]),
 'heat': (('Dm', 'Eb', 'Dm', 'Eb'), [('pad', 'cello', 44, 60, 0, 2), ('pad', 'choir', 30, 52, 1, 4), ('arp', 'flute', (0, None, None, None, None, 1, None, None), 0, 50), ('hit', 'taiko', 43, (0, 1), 50, 66), ('mel', 'solo', -12, 62)]),
 'hunt': (('Dm', 'Dm', 'Bb', 'A'), [('hit', 'taiko', 48, (0, 3, 4, 6), 80, 104), ('hit', 'kit', 38, (2, 6), 40, 70), ('ost', 'cello', (0, 0, 3, 0, 5, 0, 3, 0), 70, 94), ('bass', 74), ('pad', 'strings', 46, 74, 1, 5), ('mel', 'horn', 0, 78)]),
 'trap': (('Dm', 'Eb', 'A', 'Dm'), [('hit', 'timp', 38, (0, 1), 58, 96), ('pad', 'trem', 34, 74, 2, 5), ('arp', 'piano', (0, None, None, None, None, None, None, 1), 24, 44), ('bass', 60), ('arp', 'pizz', (None, None, 0, None, None, None, 1, None), -12, 70)]),
 'feast': (('F', 'C', 'Dm', 'Bb'), [('arp', 'koto', (0, 2, 3, 2, 0, 3, 2, 3), 12, 84), ('hit', 'taiko', 52, (0, 1, 1.5, 3, 4, 5, 5.5, 7), 70, 84), ('hit', 'kit', 49, (0,), 26, 34), ('hit', 'kit', 54, (0, 2, 4, 6), 40, 46), ('bass', 66), ('mel', 'flute', 12, 90), ('mel', 'koto', 24, 70), ('pad', 'strings', 40, 52, 1, 5)]),
 'tv': (('Bb', 'Gm', 'Eb', 'A'), [('arp', 'vibes', (0, None, 2, None, 3, None, 2, None), 12, 60), ('bass', 58, 'ebass'), ('hit', 'kit', 42, (0, 2, 3, 4, 6, 7), 30, 38), ('hit', 'kit', 37, (2, 6), 40, 44), ('pad', 'organ', 26, 40, 1, 5), ('mel', 'solo', 0, 60)]),
 'clock': (('Dm', 'Bb', 'Gm', 'A'), [('arp', 'piano', (0, None, 2, None, 1, None, 2, None), 12, 58), ('hit', 'kit', 37, (0, 2, 4, 6), 44, 52), ('arp', 'vibes', (None, 3, None, None, None, 2, None, None), 12, 44), ('bass', 54), ('pad', 'trem', 30, 58, 1, 4), ('mel', 'solo', -12, 54, 1)]),
 'folk': (('Dm', 'C', 'F', 'A'), [('arp', 'guitar', (0, 2, 3, 2, 4, 3, 2, 3), 0, 82), ('bass', 56, 'ebass'), ('mel', 'harmonica', 12, 72), ('pad', 'strings', 28, 42, 1, 5)]),
 'rock': (('Dm', 'C', 'Bb', 'C'), [('hit', 'kit', 36, (0, 3, 4, 5.5), 96, 104), ('hit', 'kit', 38, (2, 6), 98, 106), ('hit', 'kit', 42, (0, 1, 2, 3, 4, 5, 6, 7), 56, 62), ('ost', 'ebass', (0, 0, 0, 12, 0, 0, 10, 0), 90, 98), ('pad', 'organ', 60, 76, 1, 5), ('arp', 'egtr', (0, 1, 0, 2, 0, 1, 2, 3), 0, 84), ('mel', 'egtr2', 12, 84)]),
 'hush': (('Dm', 'Bb'), [('arp', 'piano', (0, None, None, None, 1, None, None, None), 12, 48), ('pad', 'cello', 28, 34, 0, 2)]),
 'elegy': (('Dm', 'Bb', 'F', 'A'), [('arp', 'piano', (0, 2, 3, 2, 1, 3, 2, 3), 0, 58), ('pad', 'strings', 46, 66, 1, 5), ('bass', 54), ('mel', 'solo', 0, 80), ('mel', 'strings', 12, 46), ('pad', 'choir', 26, 50, 2, 5)]),
 'gate': (('Dm', 'Gm', 'Bb', 'A'), [('ost', 'cello', (0, 0, 7, 0, 12, 0, 7, 0), 76, 100), ('pad', 'strings', 66, 88, 1, 5), ('pad', 'choir', 50, 84, 2, 5), ('bass', 82), ('hit', 'taiko', 45, (0, 3, 4, 7), 80, 104), ('mel', 'strings', 12, 82), ('mel', 'horn', 0, 80)]),
 'radio': (('F', 'Dm', 'Gm', 'C'), [('arp', 'vibes', (0, 2, 3, 2, 4, 3, 2, 3), 12, 58), ('pad', 'strings', 34, 40, 1, 5), ('bass', 48, 'ebass'), ('arp', 'bell', (0, None, None, None, None, None, None, None), 24, 34), ('mel', 'piano', 12, 64)]),
}
def play(s, m, t, L, skip, CH, T):
    pr, ls = M[m]; B = max(1, round(L / (1.95 if m in ('rock', 'chase', 'panic', 'feast', 'hunt', 'dig', 'gate') else 2.4))); bar = L / B; e = bar / 8
    for b in range(B):
        c = CH[pr[b % len(pr)]]; q0 = t + b * bar; k = b / max(1, B - 1); ok = lambda q: q0 + q * e >= t + skip; up = lambda a, z: a + (z - a) * k
        for l in ls:
            w = l[0]
            if w == 'pad' and ok(0): [s.note(l[1], q0, bar * 1.04, p, up(l[2], l[3])) for p in c[l[4]:l[5]]]
            elif w == 'bass' and ok(0): s.note(l[2] if len(l) > 2 else 'bass', q0, bar, c[0] + (12 if c[0] < 30 else 0), l[1])
            elif w == 'arp': [s.note(l[1], q0 + i * e, e * 2.4, c[min(4, 1 + x)] + l[3] + (12 if x > 3 else 0), l[4] + 8 * (i % 4 == 0)) for i, x in enumerate(l[2]) if x is not None and ok(i)]
            elif w == 'ost': [s.note(l[1], q0 + i * e / 2, e * .45, c[1 if l[1] == 'cello' else 0] + l[2][i % len(l[2])], up(l[3], l[4]) + 10 * (i % 4 == 0)) for i in range(16) if ok(i / 2)]
            elif w == 'hit': [([s.note('bone', q0 + i * e, e * 1.3, p, up(l[4], l[5])) for p in c[1:3]] if l[1] == 'bone2' else s.note(l[1], q0 + i * e, .5, l[2] + (c[0] - 38 if l[1] == 'timp' else 0), up(l[4], l[5]) + 8 * (i == 0))) for i in l[3] if ok(i)]
    for l in ls:
        if l[0] == 'mel':
            f = l[4] if len(l) > 4 else 0
            for b in range(f, B): [s.note(l[1], t + (b + a / 4) * bar, d / 4 * bar * .96, p + l[2], l[3] + 4 * (a == 0)) for a, d, p in T[b % len(T)] if t + (b + a / 4) * bar >= t + skip]
def ending(s, t, L):  # the ending chord
    for i, v in (('strings', 90), ('horn', 82), ('choir', 72)): [s.note(i, t, L, p, v) for p in (50, 57, 62, 65)]
    s.note('bass', t, L, 38, 92); s.note('kit', t, 4, 49, 98); s.note('timp', t, 3, 38, 114); s.note('taiko', t, 2, 43, 116); [s.note('piano', t + .9 + i * .22, 3, p, 66) for i, p in enumerate((62, 65, 69, 74, 81))]
