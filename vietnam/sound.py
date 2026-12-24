"""Stereo soundtrack: an original orchestral score (written here as MIDI, played by FluidSynth with the MIT-licensed Fluid GM orchestra), recorded effects placed on the exact
frame they are seen (fxN.py; the recordings live outside the repo because each is licensed per video), a little synthesis, and the narration on top."""
import numpy as np, soundfile as sf, mido, subprocess, importlib, os, moods
from scipy.signal import butter, sosfilt, fftconvolve
from pedalboard import Pedalboard, Limiter, Compressor, HighpassFilter, LowShelfFilter, HighShelfFilter, PeakFilter, Reverb
SR = 44100; SF2 = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
def filt(x, f, k): return sosfilt(butter(2, f, k, fs=SR, output='sos'), x, axis=0)
# ---------- score ----------
CH = dict(Dm=(38, 50, 57, 62, 65), Bb=(34, 46, 53, 58, 65), Gm=(31, 43, 55, 58, 62), A=(33, 45, 52, 61, 64), F=(29, 41, 53, 57, 60), C=(36, 48, 55, 60, 64), D=(38, 50, 57, 62, 66), Eb=(39, 51, 55, 58, 63))
TH = [[(0, 1.5, 62), (1.5, .5, 69), (2, 1, 70), (3, 1, 69)], [(0, 1.5, 65), (1.5, .5, 64), (2, 2, 62)], [(0, 1.5, 67), (1.5, .5, 70), (2, 1, 74), (3, 1, 72)], [(0, 2, 73), (2, 2, 69)]]  # the four-bar theme every section is built from
INST = dict(strings=(0, 48, 64, 's'), trem=(1, 44, 50, 's'), bass=(2, 43, 70, 's'), cello=(3, 42, 44, 's'), pizz=(4, 45, 84, 's'), horn=(5, 60, 46, 'b'), bone=(6, 57, 80, 'b'), choir=(7, 52, 64, 'b'), tpt=(8, 56, 74, 'b'), taiko=(0, 116, 64, 'p'), kit=(9, 48, 64, 'p'), timp=(1, 47, 56, 'p'), koto=(0, 107, 40, 'm'), flute=(1, 77, 82, 'm'), harp=(2, 46, 88, 'm'), solo=(3, 42, 58, 'm'), bell=(4, 14, 64, 'm'), piano=(5, 0, 60, 'm'), guitar=(6, 25, 50, 'm'), marimba=(7, 12, 74, 'm'), vibes=(8, 11, 70, 'm'), harmonica=(10, 22, 76, 'm'), egtr=(11, 27, 40, 'm'), egtr2=(12, 29, 86, 'm'), ebass=(8, 33, 64, 's'), organ=(9 + 1, 16, 50, 'b'))
class Score:
    def __init__(s, st=None): s.n = []; s.x = []; s.st = st if hasattr(st, 'TH') else None; s.key = getattr(st, 'KEY', 0)
    def note(s, i, t, d, p, v): s.n.append((i, t, d, int(p), int(np.clip(v, 1, 127))))
    def expr(s, i, t0, t1, a, b): s.x += [(i, t0 + (t1 - t0) * k / 24, int(a + (b - a) * k / 24)) for k in range(25)]
    def theme(s, i, t, B, bar, oc, v, k0=0, n=4, leg=.96):
        for k in range(min(n, B)):
            for b, d, p in (s.st.TH if s.st else TH)[(k + k0) % 4]: s.note(i, t + (k + b / 4) * bar, d / 4 * bar * leg, p + oc, v + (4 if b == 0 else 0))
    def section(s, m, t, L, skip=0.):
        if s.st and m in moods.M: return moods.play(s, m, t, L, skip, CH, s.st.TH)
        if s.st and m == 'end': return moods.ending(s, t, L)
        B = max(1, round(L / 2.4)); bar = L / B; e = bar / 8; pr = dict(myst=('Dm', 'Bb'), colony=('Dm', 'Gm', 'A', 'Dm'), rise=('Dm', 'Bb', 'F', 'A'), fort=('Dm', 'F', 'Gm', 'A'), haul=('Dm', 'Dm', 'Bb', 'A'), storm=('Dm', 'Eb', 'Dm'), siege=('Gm', 'Dm', 'D'), line=('Bb', 'F', 'Gm', 'A'), watch=('Dm', 'Eb', 'Dm', 'A'), end=('Dm', 'Dm'))[m]
        for b in range(B):
            c = CH[pr[b % len(pr)]]; T = t + b * bar; k = b / max(1, B - 1); on = lambda q: T + q * e >= t + skip
            def pad(i, v, lo=1, hi=5): [s.note(i, T, bar * 1.04, p, v) for p in c[lo:hi]] if on(0) else None
            if m == 'myst': pad('strings', 46); s.note('bass', T, bar * 1.02, c[0], 58); [s.note('koto', T + q * e, 1.6, p, 62 + 10 * (q == 0)) for q, p in ((0, c[3]), (3, c[4]), (4, c[3] + 12), (6, c[4] + (2 if b else 0)))]; s.note('timp', T, 1.5, 38, 46)
            elif m == 'colony': pad('strings', 40, 2); [s.note('pizz', T + q * e, .3, c[1 + [0, 2, 3, 2, 0, 3, 2, 1][q]], 66 + 12 * (q % 4 == 0)) for q in range(8)]; s.note('bass', T, bar * .9, c[0], 54); [s.note('kit', T + q * e, .2, 36, 46) for q in (0, 5)]
            elif m == 'rise': pad('strings', 58 + 24 * k); pad('choir', 40 + 34 * k, 2); s.note('bass', T, bar, c[0], 74); [s.note('cello', T + q * e, e * .8, c[1] + (12 if q % 2 else 0), 60 + 20 * k) for q in range(8)]; [s.note('kit', T + q * e / 2, .1, 38, 26 + 40 * k + 16 * (q % 4 == 0)) for q in range(16) if q % 4 != 3]; [s.note('taiko', T + q * e, .8, 50, 70 + 30 * k) for q in (0, 3, 6)]
            elif m == 'fort': pad('strings', 60); s.note('bass', T, bar, c[0], 76); [s.note('bone', T + q * e, e * 1.6, p, 66) for q in (0, 4) for p in c[1:3]]; [s.note('kit', T + q * e / 2, .1, 38, 34 + 22 * (q % 4 == 0)) for q in (0, 2, 3, 4, 6, 8, 10, 11, 12, 13, 14, 15)]; [s.note('timp', T + q * e, .7, 38 if q % 4 == 0 else 45, 60) for q in (0, 2, 4, 6)]
            elif m == 'haul':
                [s.note('taiko', T + q * e, .7, 48 if q else 45, v + 22 * k) for q, v in ((0, 104), (1.5, 62), (3, 84), (4, 98), (5.5, 60), (6.5, 72), (7, 76)) if on(q)]; [s.note('cello', T + q * e / 2, e * .4, c[1] + (0, 0, 12, 0, 7, 0, 12, 10)[q % 8], 62 + 30 * k + 14 * (q % 4 == 0)) for q in range(16) if on(q / 2)]; s.note('bass', T, bar, c[0], 78) if on(0) else None
                if b >= 1: pad('trem', 44 + 30 * k, 2)
            elif m == 'storm':
                pad('trem', 88, 1); pad('choir', 86, 2); [s.note('bone', T + q * e, e * 1.3, p, 104) for q in (0, 3, 6) for p in c[:3] if on(q)]; [s.note('horn', T + q * e, e * 1.3, p, 98) for q in (0, 3, 6) for p in c[2:4] if on(q)]; [s.note('taiko', T + q * e / 2, .6, 45 if q % 8 == 0 else 50, 80 + 36 * (q % 6 == 0)) for q in range(16) if on(q / 2) and q % 6 in (0, 2, 3)]; [s.note('cello', T + q * e / 2, e * .4, c[1] + (0, 1, 0, 12)[q % 4], 92) for q in range(16) if on(q / 2)]; s.note('timp', T, 1.2, 38, 112) if on(0) else None
                if b == 0 or b == B - 1: s.note('kit', max(T, t + skip), 3, 49, 96)
            elif m == 'siege':
                v = 50 if b < B - 1 else 84; pad('strings', v); s.note('bass', T, bar * 1.02, c[0], 56)
                if b == B - 1: pad('horn', 82, 2); pad('choir', 78, 2); s.note('kit', T, 3, 49, 74); s.note('timp', T, 2, 38, 96); [s.note('tpt', T + q * e, d * e, p, 78) for q, d, p in ((0, 2, 69), (2, 2, 74), (4, 4, 78))]
            elif m == 'line': pad('strings', 38 + 8 * (b % 2), 2); s.note('bass', T, bar, c[0], 46); [s.note('harp', T + q * e, 2., c[1 + (0, 1, 2, 3, 2, 3, 2, 1)[q]] + 12, 60) for q in range(8)]
            elif m == 'watch': pad('trem', 44 + 34 * k, 1, 4); s.note('bass', T, bar, c[0], 66); [s.note('pizz', T + q * e, .2, c[1] + (0, 0, 1, 0, 0, 0, 3, 1)[q], 58 + 20 * k) for q in range(8)]; [s.note('timp', T + q * e, .8, 38, 54 + 34 * k) for q in (0, 1)]; s.note('bell', T, 3, 74, 40)
            elif m == 'end': pad('strings', 90 if b == 0 else 60); pad('horn', 84 if b == 0 else 50, 2); pad('choir', 70, 2); s.note('bass', T, bar, c[0], 90)
        if m == 'myst': s.theme('flute', t + .2, B, bar, 12, 66)
        if m == 'colony': s.theme('koto', t, B, bar, 12, 74, 0, B); s.theme('solo', t, B, bar, 0, 52, 0, B)
        if m == 'rise': s.theme('horn', t, B, bar, 0, 84); s.theme('strings', t, B, bar, 12, 74)
        if m == 'fort': s.theme('horn', t, B, bar, 0, 80, 0, B); s.theme('tpt', t, B, bar, 0, 62, 0, B)
        if m == 'haul': s.theme('horn', t + 2 * bar, B - 2, bar, 0, 88)
        if m == 'storm': s.theme('horn', t + bar, B - 1, bar, 0, 108); s.theme('tpt', t + bar, B - 1, bar, 12, 90)
        if m == 'siege': s.theme('solo', t, B - 1, bar, 0, 88, 2)
        if m == 'line': s.theme('flute', t, B, bar, 12, 54, 0, B)
        if m == 'end': s.note('kit', t, 4, 49, 100); s.note('timp', t, 3, 38, 116); s.note('taiko', t, 2, 43, 120); [s.note('koto', t + .9 + i * .22, 3, p, 70) for i, p in enumerate((62, 65, 69, 74, 81))]
    def render(s, n, T):
        ps = {}
        for st in 'sbpm':
            f = mido.MidiFile(ticks_per_beat=500); ev = []
            for i, (ch, pg, pan, w) in INST.items():
                if w == st: ev += [(0, 0, mido.Message('program_change', channel=ch, program=pg)), (0, 0, mido.Message('control_change', channel=ch, control=10, value=pan)), (0, 0, mido.Message('control_change', channel=ch, control=91, value=70))]
            h = np.random.default_rng(3)
            for i, t, d, p, v in s.n:
                ch, _, _, w = INST[i]; p = p + s.key if w != 'p' or i == 'timp' else p
                if w == st: t += h.uniform(0, .012); v = int(np.clip(v + h.integers(-4, 5), 1, 127)); ev += [(t, 2, mido.Message('note_on', channel=ch, note=p, velocity=v)), (t + d, 1, mido.Message('note_off', channel=ch, note=p))]
            tr = mido.MidiTrack(); f.tracks.append(tr); last = 0
            for t, _, m in sorted(ev, key=lambda q: (q[0], q[1])): k = int(round(t * 1000)); tr.append(m.copy(time=k - last)); last = k
            f.save(f'/root/fn/sc{n}{st}.mid'); ps[st] = subprocess.Popen(['fluidsynth', '-ni', '-q', '-g', '0.6', '-r', str(SR), '-F', f'/root/fn/sc{n}{st}.wav', SF2, f'/root/fn/sc{n}{st}.mid'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        out = {}
        for st, p in ps.items(): p.wait(); a = sf.read(f'/root/fn/sc{n}{st}.wav')[0]; b = np.zeros((int(T * SR), 2)); k = min(len(a), len(b)); b[:k] = a[:k]; out[st] = b
        return out
# ---------- effects ----------
_F = {}
def rec(k, n):
    k = 'wind_soft' if k == 'windy' else k; return next((p for p in (f'/root/fn/sfx{n}/{k}.wav', f'/root/fn/foley2/{k}.wav') if os.path.exists(p)), None)
def load(k, n):
    if k not in _F: _F[k] = sf.read(rec(k, n))[0]
    return _F[k]
def synth(k, d):
    r = np.random.default_rng(7); N = int(SR * d); t = np.arange(N) / SR; w = r.normal(0, 1, N)
    if k == 'shell': f = 1500 - 1000 * (t / d) ** 1.5; x = (np.sin(2 * np.pi * np.cumsum(f) / SR) * .4 + filt(w, [500, 2600], 'band') * .5) * (t / d) ** 1.6
    elif k == 'static': x = filt(w, [900, 3200], 'band') * (.5 + .5 * (np.sin(2 * np.pi * 3.7 * t) * np.sin(2 * np.pi * 1.3 * t) > .1)) + .16 * np.sin(2 * np.pi * 1180 * t) * (np.sin(2 * np.pi * 7 * t) > .3)
    elif k == 'sub': x = np.sin(2 * np.pi * (34 * t + 1.4 * (1 - np.exp(-t * 16)))) * np.exp(-t * 2.6)
    elif k == 'tick': x = filt(w, [1800, 5200], 'band') * np.exp(-t * 130)
    elif k == 'click': x = filt(w, [900, 5000], 'band') * np.exp(-t * 90) + np.sin(2 * np.pi * 240 * t) * np.exp(-t * 60)
    elif k == 'whoosh': u = t / d; f = np.exp(-((u - .5) / .17) ** 2); x = (filt(w, [300, 900], 'band') * (1 - u) + filt(w, [900, 3600], 'band') * u * .8) * f + filt(w, 160, 'low') * f * .8; return np.column_stack([x * np.clip(1.4 - u, 0, 1), x * np.clip(.4 + u, 0, 1)])
    elif k == 'impact': x = np.sin(2 * np.pi * (46 * t + 3.2 * (1 - np.exp(-t * 14)))) * np.exp(-t * 2.1) + filt(w, 240, 'low') * np.exp(-t * 5) * 1.5 + filt(w, [300, 2400], 'band') * np.exp(-t * 16) * .5 + filt(w, [120, 900], 'band') * np.exp(-t * 1.6) * .1
    elif k == 'riser': u = t / d; f = 110 * 2 ** (u * 1.6); x = (filt(w, [400, 5000], 'band') * u ** 3 * .7 + sum(np.sin(2 * np.pi * np.cumsum(f * m) / SR) for m in (1, 1.498, 2.003)) * .16 * u ** 2 * (.7 + .3 * np.sin(2 * np.pi * np.cumsum(4 + 10 * u) / SR)))
    elif k == 'ping': x = np.sin(2 * np.pi * 1130 * t) * np.exp(-t * 2.4) * (1 - np.exp(-t * 200)) + .4 * np.sin(2 * np.pi * 1122 * (t - .22)) * np.exp(-(t - .22).clip(0) * 3) * (t > .22)
    elif k == 'hum': x = sum(np.sin(2 * np.pi * 60 * m * t) / m for m in (1, 2, 3, 5)) * .4 + filt(w, [1500, 6000], 'band') * .05
    elif k == 'whine': x = np.sin(2 * np.pi * np.cumsum(1500 - 900 * (t / d)) / SR) * .3 * (t / d) + filt(w, [500, 2600], 'band') * .3 * (t / d) ** 2
    elif k == 'ring': x = np.sin(2 * np.pi * 3900 * t) * np.exp(-t * .8) * .3 + np.sin(2 * np.pi * 3907 * t) * np.exp(-t * .8) * .2
    elif k == 'thud': x = np.sin(2 * np.pi * (70 * t + 1.2 * (1 - np.exp(-t * 30)))) * np.exp(-t * 11) + filt(w, 500, 'low') * np.exp(-t * 26) * 1.2
    elif k == 'chalk':  # stick-slip: many tiny taps under a dry scrape
        u = t / d; g_ = np.zeros(N); at_ = np.cumsum(r.uniform(.0025, .0075, 400)); [g_.__setitem__(slice(int(a * SR), int(a * SR) + 90), r.uniform(.4, 1.)) for a in at_ if a < d - .01]; x = filt(w, [1700, 5200], 'band') * (.35 + g_) * np.sin(np.pi * np.clip(u, 0, 1)) ** .5 + filt(w, [350, 900], 'band') * .35 * np.exp(-t * 30)
    elif k == 'pop': f = 320 + 900 * (t / d) ** .6; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 34) + filt(w, [700, 3000], 'band') * np.exp(-t * 160) * .5
    elif k == 'fuse': x = filt(w, [2200, 7000], 'band') * (.35 + .3 * np.abs(filt(r.normal(0, 1, N), 30, 'low')) * 25) + filt(w * (r.random(N) > .9985) * 60, [900, 5000], 'band') * .5
    elif k == 'fizz': x = filt(w, [1200, 5000], 'band') * np.exp(-t * 5) + filt(w, [300, 900], 'band') * np.exp(-t * 9) * .4
    elif k == 'smear': u = t / d; x = filt(w, [500, 2400], 'band') * np.sin(np.pi * u) ** 1.4 * (.7 + .3 * np.sin(2 * np.pi * 9 * t)); return np.column_stack([x * (1.2 - u), x * (.2 + u)])
    elif k != 'wind_': raise KeyError('no sound called ' + k)
    else: x = filt(w, [160, 700], 'band') * (.6 + .4 * np.sin(2 * np.pi * t / 3.1))
    return np.column_stack([x, x])
_O = {}
def spot(k, n, src, d):  # find a hit or the loudest steady stretch by listening to the level
    key = (k, src, round(d, 1) if src == 'l' else 0)
    if key not in _O:
        x = load(k, n); h = SR // 100; m = len(x) // h; v = np.sqrt((x[:m * h].reshape(m, h, -1) ** 2).mean((1, 2)))
        if src == 'l':
            w = min(m, max(1, int(d * 100))); c = np.convolve(np.minimum(v, np.percentile(v, 90)), np.ones(w), 'valid'); _O[key] = int(c.argmax()) / 100 if len(c) > 1 else 0.
        else:
            o = v.copy(); o[1:] = np.maximum(v[1:] - np.array([v[max(0, i - 6):i].mean() for i in range(1, m)]), 0) * np.sqrt(v[1:] + 1e-9); T = []
            for _ in range(int(src[1:]) + 1):
                i = int(o.argmax()); (T.append(i) if o[i] > 0 else T.append(T[0] if T else 0)); o[max(0, i - 35):i + 35] = 0
            _O[key] = max(0, T[-1] / 100 - .02)
    return _O[key]
def place(bus, n, k, t, d, g=0, src=0, pan=0., bed=False, fi=.004, fo=.08, rate=1., lpf=None, norm=True):
    """k: recording (or synth) name, t: when, d: how long, g: dB, src: where in the recording to start, pan -1..1, bed: level by loudness, not by peak"""
    if isinstance(src, str): src = spot(k, n, src, d * rate) if rec(k, n) else 0
    x = synth(k, d) if not rec(k, n) else load(k, n)[int(src * SR):int((src + d * rate) * SR) + 2].copy()
    if rate != 1: q = np.arange(0, len(x) - 2, rate); i = q.astype(int); f = (q - i)[:, None]; x = x[i] * (1 - f) + x[i + 1] * f
    if len(x) < 40: return
    if lpf: x = filt(x, lpf, 'low')
    x = x / (np.sqrt((x ** 2).mean()) * 10 if bed else np.abs(x).max() + 1e-9) * 10 ** (g / 20); a, b = min(len(x) // 2, int(fi * SR)), min(len(x) // 2, int(fo * SR))
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    x = x * np.array([min(1, 1 - pan), min(1, 1 + pan)]); i = int(round(t * SR))
    if i < 0: x = x[-i:]; i = 0
    e = min(len(bus), i + len(x)); 
    if e > i: bus[i:e] += x[:e - i]
def follow(x, ms): a = np.abs(x) if x.ndim == 1 else np.abs(x).max(1); return np.maximum(filt(a, 1000 / ms / 6, 'low'), 0)
def finish2(n, N, vo, fx, mu, hush, st):
    """Parts 2-6. The voice leads, the music carries the feeling, effects are short and loud with air between them; before a big moment everything goes quiet."""
    B = lambda x, *q: Pedalboard(list(q))(x.T.astype(np.float32), SR).T
    fx = B(fx, HighpassFilter(30), LowShelfFilter(cutoff_frequency_hz=110, gain_db=3), HighShelfFilter(cutoff_frequency_hz=3200, gain_db=-3), Compressor(threshold_db=-17, ratio=2.4, attack_ms=9, release_ms=150)); fx *= 10 ** (4.5 / 20)
    ir = np.random.default_rng(5).normal(0, 1, (int(SR * .9), 2)) * np.exp(-np.arange(int(SR * .9)) / SR * 6)[:, None]; ir = np.column_stack([filt(ir[:, c], 3000, 'low') for c in (0, 1)]); wet = np.column_stack([fftconvolve(fx[:, c], ir[:, c])[:N] for c in (0, 1)]); fx = fx + .16 * wet * np.sqrt((fx ** 2).mean() / ((wet ** 2).mean() + 1e-12))  # one shared room
    mu = B(mu, LowShelfFilter(cutoff_frequency_hz=120, gain_db=2.5), PeakFilter(cutoff_frequency_hz=2200, gain_db=-4, q=.7), HighShelfFilter(cutoff_frequency_hz=7000, gain_db=-2)); m_ = mu.mean(1, keepdims=True); mu = m_ + (mu - m_) * 1.5
    e = np.clip(follow(vo, 60) / .05, 0, 1)[:, None]; h = np.clip(follow(fx, 40) / .35, 0, 1)[:, None]; mu = mu * (1 - .45 * e) * (1 - .35 * h); fx = fx * (1 - .4 * e)
    g = np.ones(N); t = np.arange(N) / SR
    for b, s_ in hush: g = np.minimum(g, np.interp(t, [b - s_ - .18, b - s_, b - .015, b], [1, .05, .05, 1], left=1, right=1))
    fx = fx * (.12 + .88 * g[:, None]); mu = mu * g[:, None]; f = int(SR * 1.6); mu[-f:] *= np.linspace(1, 0, f)[:, None]
    fx, mu = fx * getattr(st, 'FXG', 1.), mu * 1.45 * getattr(st, 'MUG', 1.); mix = B(vo[:, None] * 1.06 + fx + mu, HighpassFilter(26), Compressor(threshold_db=-7, ratio=1.5, attack_ms=15, release_ms=180), Limiter(threshold_db=-1.6, release_ms=120)); mix *= getattr(st, 'PEAK', .72) / np.abs(mix).max(); sf.write(f'/root/fn/mix{n}.wav', mix, SR); dB = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
    [sf.write(f'/root/fn/stem_{k}{n}.wav', x, SR) for k, x in (('fx', fx), ('mu', mu))]; v = e[:, 0] > .6; print('while speaking, dB: voice', dB(vo[v]), 'effects', dB(fx[v]), 'music', dB(mu[v]), '| in the gaps: effects', dB(fx[~v]), 'music', dB(mu[~v]))
def make(n, st, T0, SD, D, LEAD, TOTAL, off, SH, mo):
    N = int((TOTAL + off) * SR); vo = np.zeros(N); fx = np.zeros((N, 2))
    for i, t in enumerate(T0): x = sf.read(f'vo/e{n}_{i + 1}.wav')[0]; k = int((t + LEAD + off) * SR); x = x[:N - k]; vo[k:k + len(x)] += x
    sc = Score(st)
    for (m, skip), t, d in zip(st.SCORE, T0, SD): sc.section(m, t + off, d, skip)
    stems = sc.render(n, TOTAL + off); mu = stems['s'] * 1.0 + stems['b'] * .9 + stems['p'] * 1.05 + stems['m'] * 1.1; r = np.random.default_rng(1); L = int(SR * 2.2); ir = np.column_stack([filt(r.normal(0, 1, L), 4200, 'low') * np.exp(-np.arange(L) / SR * 2.9) for _ in (0, 1)]); wet = np.column_stack([fftconvolve(mu[:, c], ir[:, c])[:N] for c in (0, 1)]); mu = mu / np.sqrt((mu ** 2).mean()) + .32 * wet / np.sqrt((wet ** 2).mean()); mu *= .1 / np.sqrt((mu ** 2).mean())
    v2 = getattr(st, 'CLEAR', 0) or str(n) != '1'
    if v2: import fxkit; fxkit.CTX.update(CUT=mo.CUT_, BE=[(q[0] + off, q[1]) for q in mo.BE_], HU=[q + off for q in mo.HU_], CUE=getattr(mo, 'CUE', {}))
    P = lambda *a, **k: place(fx, n, *a, **k); importlib.import_module(f'fx{n}').cues(P, [(q[2].__name__, q[0] + off, q[1] - q[0]) for q in SH], T0, off, st, mo)
    import chaosfx; chaosfx.run(P, mo, off, 0. if v2 else -9.)
    if v2: return finish2(n, N, vo, fx, mu, [(b + off, s_) for b, s_ in mo.HUSH_], st)
    fx = Compressor(threshold_db=-34, ratio=2.2, attack_ms=4, release_ms=220)(fx.T.astype(np.float32), SR).T * 10 ** (14.5 / 20)  # lift the quiet scenes, hold the explosions
    e = np.clip(follow(vo, 60) / .05, 0, 1)[:, None]; h = np.clip(follow(fx, 40) / .35, 0, 1)[:, None]; mu = mu * (1 - .5 * e) * (1 - .3 * h); fx = fx * (1 - .34 * e); f = int(SR * 1.6); mu[-f:] *= np.linspace(1, 0, f)[:, None]
    mu = PeakFilter(cutoff_frequency_hz=2200, gain_db=-3.5, q=.7)(mu.T.astype(np.float32), SR).T; mix = vo[:, None] * 1.0 + fx * .8 + mu * 1.4  # leave room for the voice
    mix = Pedalboard([HighpassFilter(28), Compressor(threshold_db=-9, ratio=1.6, attack_ms=12, release_ms=160), Limiter(threshold_db=-1.6, release_ms=120)])(mix.T.astype(np.float32), SR).T; mix *= .74 / np.abs(mix).max(); sf.write(f'/root/fn/mix{n}.wav', mix, SR); dB = lambda x: round(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9), 1)
    [sf.write(f'/root/fn/stem_{k}{n}.wav', x, SR) for k, x in (('fx', fx * .8), ('mu', mu * 1.4))]; v = e[:, 0] > .6; print('while speaking, dB: voice', dB(vo[v]), 'effects', dB(fx[v] * .8), 'music', dB(mu[v] * 1.4), '| in the gaps: effects', dB(fx[~v] * .8), 'music', dB(mu[~v] * 1.4), '| peak', round(float(np.abs(mix).max()), 2))
