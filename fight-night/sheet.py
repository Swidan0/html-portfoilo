# usage: sheet.py ep -> blank faces on both versions, then raw/sheet_<ep>.png (top row: version 0, bottom: version 1)
import sys, os, subprocess
from PIL import Image, ImageDraw
ep = sys.argv[1]; S_ = (200, 356); im = Image.new('RGB', (S_[0] * 9, S_[1] * 2 + 20), 'black'); d = ImageDraw.Draw(im)
for c in range(9):
    i = f'{ep}_{c + 1}'
    for r, suf in enumerate(['', '_1']):
        src, dst = f'raw/{i}{suf}.png', f'raw/fx_{i}{suf}.png'
        if not os.path.exists(src): continue
        if not os.path.exists(dst): subprocess.run([sys.executable, 'faceless.py', src, dst], capture_output=True)
        im.paste(Image.open(dst).resize(S_), (c * S_[0], 20 + r * S_[1]))
    d.text((c * S_[0] + 5, 4), i, fill='yellow')
im.save(f'raw/sheet_{ep}.png')
