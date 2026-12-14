# Redraws the Chalk & Chaos round logo: stick figure with a hammer + a lit bomb on a green chalkboard.
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math
S = 1200; im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
yy, xx = np.mgrid[0:S, 0:S]; r = np.hypot(xx - S / 2, yy - S / 2) / (S / 2)
bg = np.zeros((S, S, 4), np.uint8); bg[..., 0] = (52 - 18 * r).clip(0, 255); bg[..., 1] = (92 - 30 * r).clip(0, 255); bg[..., 2] = (62 - 22 * r).clip(0, 255)
bg[..., 3] = np.where(r <= 1, 255, 0); bg[..., :3] = (bg[..., :3] + np.random.default_rng(3).normal(0, 4, (S, S, 1))).clip(0, 255)
im = Image.fromarray(bg, 'RGBA'); d = ImageDraw.Draw(im); C = (243, 240, 230, 255); c = S / 2
d.ellipse((50, 50, S - 50, S - 50), outline=C, width=30); d.ellipse((105, 105, S - 105, S - 105), outline=(243, 240, 230, 150), width=9)
L = 22
d.ellipse((410, 400, 590, 580), outline=C, width=L)                         # head
d.line((500, 580, 505, 900), fill=C, width=L)                                # body
d.line((505, 900, 435, 1040), fill=C, width=L); d.line((505, 900, 575, 1040), fill=C, width=L)   # legs
d.line((330, 790, 505, 690), fill=C, width=L); d.line((505, 690, 660, 600), fill=C, width=L)     # arms -> hammer
d.polygon([(625, 535), (690, 495), (735, 570), (670, 610)], fill=C)         # hammer head
d.ellipse((650, 700, 950, 1000), outline=C, width=L)                         # bomb
d.line((870, 720, 930, 640), fill=C, width=14)                               # fuse
sx, sy = 945, 620; pts = [(sx + (55 if i % 2 == 0 else 25) * math.cos(i * math.pi / 8), sy + (55 if i % 2 == 0 else 25) * math.sin(i * math.pi / 8)) for i in range(16)]
d.polygon(pts, fill=C); d.ellipse((sx - 20, sy - 20, sx + 20, sy + 20), fill=(255, 214, 10, 255))   # spark
im.resize((600, 600), Image.LANCZOS).save('art/logo.png')
