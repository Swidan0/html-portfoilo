import sys, os, subprocess, importlib, numpy as np, soundfile as sf
from kokoro import KPipeline
from pedalboard import Pedalboard, HighpassFilter, LowShelfFilter, PeakFilter, Compressor, Reverb, Gain, Limiter
n = sys.argv[1]; m = importlib.import_module(f'story{n}'); kp = KPipeline(lang_code='a')
board = Pedalboard([HighpassFilter(70), LowShelfFilter(cutoff_frequency_hz=160, gain_db=3.5), PeakFilter(cutoff_frequency_hz=3000, gain_db=2.5, q=0.9), Compressor(threshold_db=-20, ratio=4, attack_ms=5, release_ms=100), Reverb(room_size=0.25, wet_level=0.09, dry_level=0.93, damping=0.5), Gain(3), Limiter(threshold_db=-1.5)])
only = [int(x) for x in sys.argv[2:]]
for i, t in enumerate([l[0] for l in m.LINES] + [m.END], 1):
    if only and i not in only: continue
    t = t.replace('Dien Bien Phu', '[Dien Bien Phu](/djˌɛn bjˌɛn fˈu/)').replace('Ho Chi Minh', '[Ho Chi Minh](/hˌO ʧˌi mˈɪn/)')
    a = np.concatenate([r.audio.numpy() for r in kp(t, voice='am_fenrir', speed=0.95)]); sf.write('/tmp/a.wav', a, 24000)
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/a.wav','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.05','-ar','44100','/tmp/b.wav'], check=True)
    b, sr = sf.read('/tmp/b.wav', dtype='float32'); sf.write(f'vo/e{n}_{i}.wav', board(b[None], sr)[0], sr); print(i, round(len(b)/sr, 2), flush=True)
