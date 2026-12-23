# soundcheck.py N: can a listener still follow the narration in the final mix, and is each chapter's level sane
import sys, re, importlib, numpy as np, soundfile as sf, subprocess, difflib; from faster_whisper import WhisperModel
n = sys.argv[1]; st = importlib.import_module(f'story{n}'); x, sr = sf.read(f'/root/fn/mix{n}.wav'); norm = lambda s: re.sub(r'[^a-z0-9 ]', '', s.lower()).split()
print(subprocess.run(['ffmpeg', '-hide_banner', '-i', f'/root/fn/mix{n}.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-420:])
for k in ('mix', 'stem_fx', 'stem_mu'): y = sf.read(f'/root/fn/{k}{n}.wav')[0]; print(k, 'dB every 3 s', [round(20 * np.log10(np.sqrt((y[i:i + 3 * sr] ** 2).mean()) + 1e-6)) for i in range(0, len(y) - sr, 3 * sr)], 'L/R difference', round(float(np.abs(y[:, 0] - y[:, 1]).mean() / np.abs(y).mean()), 2))
said = norm(' '.join(s.text for s in WhisperModel('base.en', compute_type='int8').transcribe(f'/root/fn/mix{n}.wav')[0])); want = norm(' '.join([l[0].replace('|', '') for l in st.LINES] + [st.END])); m = difflib.SequenceMatcher(None, want, said, autojunk=False)
print('words heard', sum(b.size for b in m.get_matching_blocks()), 'of', len(want), '| differences', [(' '.join(want[a:b]), ' '.join(said[c:d])) for t, a, b, c, d in m.get_opcodes() if t != 'equal'])
