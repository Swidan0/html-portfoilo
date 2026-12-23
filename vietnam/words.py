# words.py N -> vo/eN_words.json: per line [[char_start, char_end, t0, t1], ...], word times taken from the voice model and aligned to the finished wav
import sys, json, importlib, numpy as np, soundfile as sf, warnings; warnings.filterwarnings('ignore')
from kokoro import KPipeline
n = sys.argv[1]; m = importlib.import_module(f'story{n}'); kp = KPipeline(lang_code='a'); out = []
env = lambda x, sr: np.array([np.abs(x[i:i + sr // 100]).mean() for i in range(0, len(x) - sr // 100, sr // 100)])
for i, src in enumerate([l[0] for l in m.LINES] + [m.END], 1):
    t = src.replace('Dien Bien Phu', '[Dien Bien Phu](/djˌɛn bjˌɛn fˈu/)').replace('Ho Chi Minh', '[Ho Chi Minh](/hˌO ʧˌi mˈɪn/)'); au, toks, off = [], [], 0.
    for r in kp(t, voice='am_fenrir', speed=.95):
        toks += [(k.text, off + k.start_ts, off + k.end_ts) for k in r.tokens if k.start_ts is not None and k.end_ts is not None]; au.append(r.audio.numpy()); off += len(au[-1]) / 24000
    a, b = env(np.concatenate(au), 24000), env(sf.read(f'vo/e{n}_{i}.wav')[0], 44100); a, b = a / a.max(), b / b.max(); L = range(0, max(1, len(a) - len(b) + 12)); s = [np.corrcoef(a[k:k + min(len(b), len(a) - k)], b[:min(len(b), len(a) - k)])[0, 1] for k in L]; lead = int(np.argmax(s)) / 100
    p, w = 0, []
    for x, t0, t1 in toks:
        j = src.find(x, p)
        if j >= 0 and any(ch.isalnum() for ch in x): w.append([j, j + len(x), round(max(0, t0 - lead), 3), round(max(0, t1 - lead), 3)]); p = j + len(x)
    out.append(w); print(i, 'trim', lead, 'match', round(max(s), 3), 'words', len(w), 'of', len(src.split()))
json.dump(out, open(f'vo/e{n}_words.json', 'w'))
