# usage: art.py ep [ep...]   -> raw/<ep>_<i>.png and raw/<ep>_<i>_1.png  (2 versions per scene, SDXL-Turbo, faceless style)
import sys, os, time, torch
from diffusers import AutoPipelineForText2Image
from story import S
torch.set_num_threads(4)
p = AutoPipelineForText2Image.from_pretrained('stabilityai/sdxl-turbo', torch_dtype=torch.bfloat16, variant='fp16')
STY = 'faceless characters with smooth blank featureless faces, hand painted semi-realistic graphic novel illustration, painterly brush strokes, cinematic, dramatic lighting, rich detailed environment, muted film colors, no text, no letters'
os.makedirs('raw', exist_ok=True)
for ep in sys.argv[1:]:
    for i, (_, _, _, prompt) in enumerate(S[ep]['sc'], 1):
        name = f'{ep}_{i}'; t = time.time()
        for k in range(2):
            out = f'raw/{name}{"" if k == 0 else "_1"}.png'
            if os.path.exists(out): continue
            im = p(prompt=f'{prompt}, {STY}', num_inference_steps=4, guidance_scale=0.0, width=576, height=1024, generator=torch.Generator().manual_seed(2000 + k * 131 + len(name))).images[0]
            im.save(out)
        print(name, round(time.time() - t, 1), flush=True)
