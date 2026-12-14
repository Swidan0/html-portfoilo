# Generates the ~30s dramatic background score (looped under every episode) with MusicGen-small.
import torch, numpy as np, soundfile as sf
from transformers import AutoProcessor, MusicgenForConditionalGeneration
torch.set_num_threads(4)
pr = AutoProcessor.from_pretrained('facebook/musicgen-small'); m = MusicgenForConditionalGeneration.from_pretrained('facebook/musicgen-small')
x = pr(text=['dramatic cinematic sports documentary score, tense low strings, deep slow drums, emotional piano, steady build, no vocals'], padding=True, return_tensors='pt')
a = m.generate(**x, max_new_tokens=1500, do_sample=True, guidance_scale=3.0)[0, 0].numpy()
sr = m.config.audio_encoder.sampling_rate; a = a / (np.abs(a).max() + 1e-6) * .8
fade = int(sr * 1.5); a[:fade] *= np.linspace(0, 1, fade); a[-fade:] *= np.linspace(1, 0, fade); sf.write('music.wav', a, sr); print('music', len(a) / sr)
