# usage: build.py ep -> pages/<ep>.html + pages/<ep>.json (timeline from the narration lengths)
import json, os, subprocess, sys
from story import S, END
ep = sys.argv[1]; C = S[ep]; GAP = .2; os.makedirs('pages', exist_ok=True)
dur = lambda p: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
hs = lambda h: 160 if len(h) <= 8 else 130 if len(h) <= 12 else 105 if len(h) <= 16 else 84
t = .1; subs = []; audio = []; starts = []
for i, (text, *_) in enumerate(C['sc'], 1):
    d = dur(f'vo/{ep}_{i}.wav'); starts.append(t); subs.append([round(t, 3), round(t + d, 3), text]); audio.append([f'vo/{ep}_{i}.wav', round(t, 3)]); t += d + GAP
outro = round(t - GAP + .3, 2); e = C['end']; ed = dur(f'vo/{e}.wav'); total = round(outro + ed + .9, 2)
subs.append([outro + .15, outro + .15 + ed, END[e]]); audio.append([f'vo/{e}.wav', outro + .15])
n = len(C['sc'])
scenes = [dict(art=f'{ep}_{i + 1}', start=(starts[i] if i else 0), end=(starts[i + 1] if i < n - 1 else outro),
               big=([[s, 'b', 62, 'acc', .2]] if s else []) + [[h, 'a', hs(h), 'hero', 1.3]]) for i, (_, h, s, _) in enumerate(C['sc'])]
sfx = [['sfx/boom.wav', 0]] + [['sfx/whoosh.wav', max(0, s['start'] - .05)] for s in scenes[1:]] + [['sfx/stamp.wav', round(s['start'] + 1.3, 2)] for s in scenes] \
    + [['sfx/pencil.wav', s['start'] + .05] for s in scenes] + [['sfx/boom.wav', scenes[-1]['start'] + .3], ['sfx/ching.wav', outro]]
EP = dict(scenes=scenes, outroStart=outro, total=total, arts=[f'film_{s["art"]}' for s in scenes], header=C['header'], outro=C['outro'])
html = ('<!doctype html><meta charset="utf-8"><style>@font-face{font-family:Anton;src:url(../fonts/Anton-Regular.ttf)}@font-face{font-family:Hand;src:url(../fonts/PatrickHand-Regular.ttf)}'
        'html,body{margin:0;background:#000}canvas{display:block}</style><base href="../"><canvas id="c" width="1080" height="1920"></canvas>'
        f'<script>const EP={json.dumps(EP)};const SUBS={json.dumps(subs)};\n{open("engine.js").read()}\n</script>')
open(f'pages/{ep}.html', 'w').write(html); json.dump(dict(audio=audio, sfx=sfx, total=total, name=C['name']), open(f'pages/{ep}.json', 'w'), indent=1)
print(ep, 'total', total)
