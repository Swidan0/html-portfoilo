# usage: cover.py ep scene_no -> out/<name>-cover.jpg and out/<name>-tiktok.mp4 (thumbnail as the first 0.2s)
import sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from story import S
ep, sn = sys.argv[1], sys.argv[2]; C = S[ep]; top, red, series = C['cover']; W, H = 1080, 1920
bg = ImageEnhance.Brightness(Image.open(f'art/film_{ep}_{sn}_c.jpg').convert('RGB').resize((W, H))).enhance(.78)
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(700): d.line([(0, y), (W, y)], fill=(0, 0, 0, int(230 * (1 - y / 700))))
for y in range(1250, H): d.line([(0, y), (W, y)], fill=(0, 0, 0, int(235 * ((y - 1250) / (H - 1250)))))
im = Image.alpha_composite(bg.convert('RGBA'), ov); d = ImageDraw.Draw(im); F = lambda s: ImageFont.truetype('fonts/Anton-Regular.ttf', s)
def t(s, y, size, col, sw=12):
    f = F(size); w = d.textlength(s, font=f)
    while w > 1000: size -= 4; f = F(size); w = d.textlength(s, font=f)
    d.text(((W - w) / 2, y), s, font=f, fill=col, stroke_width=sw, stroke_fill='black')
l = top.split('|'); t(l[0], 120, 150, '#ffffff'); t(l[1], 300, 150, '#ffffff'); t(l[2], 470, 170, '#ffd60a', 14)
t(red, 1440, 110, '#ff6b6b'); t(series, 1610, 70, '#ffffff', 8)
logo = Image.open('art/logo.png').resize((150, 150)); im.paste(logo, (W - 180, H - 200), logo); t('CHALK & CHAOS', 1750, 56, '#ffd60a', 6)
cov = f'out/{C["name"]}-cover.jpg'; im.convert('RGB').save(cov, quality=92)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-t', '0.2', '-i', cov, '-f', 'lavfi', '-t', '0.2', '-i', 'anullsrc=r=44100:cl=stereo', '-i', f'out/{C["name"]}.mp4',
  '-filter_complex', '[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[2:v]setsar=1[v];[c][1:a][v][2:a]concat=n=2:v=1:a=1[ov][oa]', '-map', '[ov]', '-map', '[oa]',
  '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'out/{C["name"]}-tiktok.mp4'], check=True); print(cov)
