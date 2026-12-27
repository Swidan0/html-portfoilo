# voice2.py N: narration + exact word times in one go. '|' = a held breath (.42 s). Each line has its own speed. -> vo/eN_i.wav, vo/eN_words.json
import sys, os, time, json, re, importlib, torch, numpy as np, soundfile as sf, warnings; warnings.filterwarnings('ignore')
from kokoro import KPipeline
from scipy.signal import resample_poly
from pedalboard import Pedalboard, HighpassFilter, LowShelfFilter, PeakFilter, Compressor, Reverb, Gain, Limiter
from pron import say
torch.set_num_threads(int(os.environ.get('TH', 1))); kp = KPipeline(lang_code='a', repo_id='hexgrad/Kokoro-82M')
B = lambda: Pedalboard([HighpassFilter(75), LowShelfFilter(cutoff_frequency_hz=170, gain_db=2.5), PeakFilter(cutoff_frequency_hz=320, gain_db=-2, q=1), PeakFilter(cutoff_frequency_hz=3200, gain_db=3, q=.8), Compressor(threshold_db=-20, ratio=3.5, attack_ms=6, release_ms=110), Reverb(room_size=.18, wet_level=.05, dry_level=.95, damping=.6), Gain(3), Limiter(threshold_db=-1.5)])
# args are N or N:line; each line saves its own timing, 'N:join' gathers them
for arg in sys.argv[1:]:
    n, _, pick = arg.partition(':'); m = importlib.import_module(f'story{n}'); LL = list(m.LINES) + [(m.END, '', .85 if getattr(m, 'CLEAR', 0) else 1.0)]
    if pick == 'join': json.dump([json.load(open(f'/root/fn/vw/{n}_{i}.json')) for i in range(1, len(LL) + 1)], open(f'vo/e{n}_words.json', 'w')); continue
    for i, l in enumerate(LL, 1):
        if pick and int(pick) != i: continue
        t0_ = time.time(); src, sp = l[0], l[2]; au = []; toks = []; off = 0.; clean = ''
        cuts = [(p_, .9 if a_ and not b_ and getattr(m, 'CLEAR', 0) and src is m.END else .42 if a_ and not b_ else .36) for a_, big in enumerate(src.split('|')) for b_, p_ in enumerate(re.split(r'(?<=[.?!:]) +', big.strip()) if getattr(m, 'CLEAR', 0) else [big])]  # clear version: a breath after every sentence
        for j, (part, rest) in enumerate(cuts):
            if j: au.append(np.zeros(int(rest * 24000))); off += rest
            for r in kp(say(part.strip()), voice='am_fenrir', speed=sp if not isinstance(sp, tuple) else sp[min(j, len(sp) - 1)]):
                a = r.audio.numpy(); e = np.abs(a) > .012; k0 = max(0, int(e.argmax()) - 240); k1 = min(len(a), len(a) - int(e[::-1].argmax()) + 700)
                toks += [(k.text, off + max(0, k.start_ts - k0 / 24000), off + k.end_ts - k0 / 24000) for k in r.tokens if k.start_ts is not None and k.end_ts is not None]; au.append(a[k0:k1]); off += (k1 - k0) / 24000
        x = resample_poly(np.concatenate(au), 147, 80).astype(np.float32); x = x / np.sqrt((x[np.abs(x) > .02] ** 2).mean()) * .12; sf.write(f'vo/e{n}_{i}.wav', B()(x[None], 44100)[0], 44100)
        s = re.sub(r' *\| *', ' ', src); p = 0; w = []
        for t, a, b in toks:
            q = s.find(t, p)
            if q >= 0 and any(ch.isalnum() for ch in t): w.append([q, q + len(t), round(a, 3), round(b, 3)]); p = q + len(t)
        os.makedirs('/root/fn/vw', exist_ok=True); json.dump(w, open(f'/root/fn/vw/{n}_{i}.json', 'w')); print(n, i, round(off, 2), len(w), 'of', len(s.split()), 'took', round(time.time() - t0_, 1), flush=True)
