"""Old library tapes start with a person reading the title. This cuts every spoken stretch out of the effects: foley/ -> foley2/. Ranges in data/foley_cuts.json."""
import json, os, glob, numpy as np, soundfile as sf
I, O = '/root/fn/foley', '/root/fn/foley2'; os.makedirs(O, exist_ok=True); C = json.load(open('data/foley_cuts.json'))
for p in glob.glob(I + '/*.wav'):
    k = os.path.basename(p)[:-4]; x, sr = sf.read(p, dtype='float32'); f = int(.03 * sr); parts = []; a = 0
    for s, e in C.get(k, []): s = int(max(0, s - .25) * sr); e = int((e + .35) * sr); (s - a > .4 * sr) and parts.append(x[a:s]); a = max(a, e)
    parts.append(x[a:]); y = []
    for q in parts:
        if len(q) > 4 * f: q = q.copy(); q[:f] *= np.linspace(0, 1, f)[:, None]; q[-f:] *= np.linspace(1, 0, f)[:, None]; y.append(q)
    sf.write(f'{O}/{k}.wav', np.concatenate(y), sr)
print(len(os.listdir(O)), 'clean sounds')
