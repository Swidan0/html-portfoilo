# usage: voice.py ep [ep...] -> vo/<ep>_<i>.wav (+ vo/cnext.wav, vo/cnew.wav): Kokoro am_fenrir, trimmed + polished
import sys, os, subprocess, numpy as np, soundfile as sf
from kokoro import KPipeline
from pedalboard import Pedalboard, HighpassFilter, LowShelfFilter, PeakFilter, Compressor, Reverb, Gain, Limiter
from story import S, END
os.makedirs('vo', exist_ok=True); os.makedirs('/root/fn/vo_raw', exist_ok=True)
kp = KPipeline(lang_code='a')
board = Pedalboard([HighpassFilter(70), LowShelfFilter(cutoff_frequency_hz=160, gain_db=3.5), PeakFilter(cutoff_frequency_hz=3000, gain_db=2.5, q=0.9),
                    Compressor(threshold_db=-20, ratio=4, attack_ms=5, release_ms=100), Reverb(room_size=0.25, wet_level=0.09, dry_level=0.93, damping=0.5), Gain(3), Limiter(threshold_db=-1.5)])
jobs = [(k, v) for k, v in END.items()] + [(f'{ep}_{i}', t) for ep in sys.argv[1:] for i, (t, *_) in enumerate(S[ep]['sc'], 1)]
for lid, text in jobs:
    if os.path.exists(f'vo/{lid}.wav'): continue
    a = np.concatenate([r.audio.numpy() for r in kp(text, voice='am_fenrir', speed=0.95)]); raw = f'/root/fn/vo_raw/{lid}.wav'; sf.write(raw, a, 24000)
    tmp = f'/root/fn/vo_raw/{lid}_t.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.05', '-ar', '44100', tmp], check=True)
    b, sr = sf.read(tmp, dtype='float32'); b = b if b.ndim == 1 else b.mean(1)
    sf.write(f'vo/{lid}.wav', board(b[None, :], sr)[0], sr); print(lid, round(len(b) / sr, 2), flush=True)
