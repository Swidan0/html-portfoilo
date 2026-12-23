# Original score and effects, synthesised here from scratch (no samples, no licence limits), mixed under the narration.
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def pluck(f, d, r, b=.5):  # Karplus-Strong string, like a zither
    N = int(SR / f); buf = lp(r.uniform(-1, 1, N * 2), 5200)[-N:]; out = np.zeros(int(SR * d)); 
    for i in range(0, len(out), N): m = min(N, len(out) - i); out[i:i + m] = buf[:m]; buf = .996 * ((1 - b) * buf + b * np.roll(buf, 1))
    return out * np.exp(-np.arange(len(out)) / SR * 1.1)
def drum(d=1.6, f=58): t = np.arange(int(SR * d)) / SR; return np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t * 26)) / 26)) * np.exp(-t * 4.2) + lp(np.random.default_rng(5).normal(0, .5, len(t)), 420) * np.exp(-t * 26)
def add(m, x, t, g):
    i = int(t * SR)
    if i < len(m): x = x[:len(m) - i]; m[i:i + len(x)] += x * g
def score(T, seed, root=73.42):
    r = np.random.default_rng(seed); n = int(T * SR); t = np.arange(n) / SR; m = np.zeros(n); sc = [0, 3, 5, 7, 10]
    bars = int(T / 4.8) + 1; prog = [0, 0, -4, -2]
    for b in range(bars):   # low strings: detuned saws, filtered, swelling per bar
        f0 = root * 2 ** (prog[b % 4] / 12); d = 5.6; tt = np.arange(int(SR * d)) / SR; env = np.sin(np.pi * np.clip(tt / d, 0, 1)) ** .8; s = 0
        for k, g in ((1, .5), (1.5, .28), (2, .24)):
            for c in (-.18, .02, .2): s = s + g * (2 * ((f0 * k * 2 ** (c / 12) * tt + r.random()) % 1) - 1)
        add(m, lp(s, 300 + 260 * min(1, b / bars * 1.4)) * env, b * 4.8 - .4 if b else 0, .13)
        for q, g in ((0, .5), (1.8, .2), (2.4, .34)) + (((3.6, .3), (4.2, .24)) if b > bars // 3 else ()): add(m, drum(), b * 4.8 + q, g * .62)
        note = 5 + int(r.integers(0, 3))
        for q in (0, .6, 1.2, 2.4, 3.0, 3.6):
            if r.random() < .72: note = int(np.clip(note + r.integers(-2, 3), 2, 11)); f = root * 2 * 2 ** ((sc[note % 5] + 12 * (note // 5)) / 12); add(m, pluck(f, 2.6, r), b * 4.8 + q, .2)
    ir = r.normal(0, 1, int(SR * 1.9)) * np.exp(-np.arange(int(SR * 1.9)) / SR * 3.2); wet = fftconvolve(m, lp(ir, 3500))[:n]; m = m + wet / (np.abs(wet).max() + 1e-9) * np.abs(m).max() * .4
    return m / np.abs(m).max()
def boom(s): r = np.random.default_rng(s); t = np.arange(int(SR * 1.8)) / SR; return np.tanh(2.2 * (np.sin(2 * np.pi * (42 * t + 1.6 * (1 - np.exp(-t * 18)))) * np.exp(-t * 3) + lp(r.normal(0, 1.6, len(t)), 650) * np.exp(-t * 4.5)))
def whoosh(s): r = np.random.default_rng(s); n = int(SR * .42); e = np.sin(np.pi * np.linspace(0, 1, n)) ** 2; return bp(r.normal(0, 1, n), 380, 2400) * e
def bed(kind, d, s):
    r = np.random.default_rng(s); n = int(SR * d); t = np.arange(n) / SR; w = r.normal(0, 1, n)
    if kind == 'rain': x = bp(w, 900, 7500) * .55 + lp(w, 260) * .5
    elif kind == 'sea': x = bp(w, 120, 900) * (.55 + .45 * np.sin(2 * np.pi * t / 4.3))
    elif kind == 'night': x = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 27 * t) > 0) * (np.sin(2 * np.pi * 1.4 * t) > .1) * .16 + lp(w, 300) * .3
    else: x = bp(w, 160, 700) * (.6 + .4 * np.sin(2 * np.pi * t / 3.1))
    k = int(SR * .35); e = np.ones(n); e[:k] = np.linspace(0, 1, k); e[-k:] = np.linspace(1, 0, k); return x * e
def make(n, st, T0, SD, D, LEAD, TOTAL, off, cuts=()):
    N = int((TOTAL + off) * SR); vo = np.zeros(N); fx = np.zeros(N)
    for i, t in enumerate(T0): add(vo, sf.read(f'vo/e{n}_{i + 1}.wav')[0], t + LEAD + off, 1.); add(fx, whoosh(i), t + off - .06 if i else 0, .5)
    for q in cuts:
        if min(abs(q - t) for t in T0) > .1: add(fx, whoosh(int(q * 10)), q + off - .1, .2)
    for k, cs in st.CUES.items():
        for kind, a, b in cs:
            t = T0[k - 1] + off
            if kind == 'boom': add(fx, boom(int(a * 100)), t + a, b * .62) if a < SD[k - 1] else None
            elif kind == 'stamp': add(fx, drum(1.2, 74), t + a, b * .8)
            else: add(fx, bed(kind, SD[k - 1] * (b or 1), k), t, dict(rain=.17, sea=.16, night=.22, wind=.13)[kind])
    mu = score(TOTAL + off, 10 + int(n)); e = np.sqrt(np.maximum(lp(vo ** 2, 3), 0)); duck = 1 - .5 * np.clip(e / .06, 0, 1)
    f = int(SR * 1.4); mu[-f:] *= np.linspace(1, 0, f); mix = vo * 1.0 + fx + mu * .34 * duck; mix = np.tanh(mix * 1.05) * .92; sf.write(f'/root/fn/mix{n}.wav', np.column_stack([mix, mix]), SR)
    print('voice/bed rms', round(float(np.sqrt((vo ** 2).mean())), 3), round(float(np.sqrt(((mix - vo) ** 2).mean())), 3), 'peak', round(float(np.abs(mix).max()), 2))
