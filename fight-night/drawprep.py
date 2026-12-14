# usage: drawprep.py g4_1=0 g4_2=1 ...  -> art/film_<id>_c.jpg (colour), _s.jpg (pencil sketch), _t.png (draw-order map)
import sys, cv2, numpy as np
W, H = 1080, 1920
for a in sys.argv[1:]:
    k, v = a.split('='); col = cv2.resize(cv2.imread(f'raw/fx_{k}{"" if v == "0" else "_" + v}.png'), (W, H), interpolation=cv2.INTER_CUBIC)
    col = cv2.detailEnhance(col, sigma_s=6, sigma_r=0.12); gray = cv2.cvtColor(col, cv2.COLOR_BGR2GRAY)
    sk = cv2.divide(gray, 255 - cv2.GaussianBlur(255 - gray, (0, 0), 9), scale=250)
    sk = np.clip((cv2.addWeighted(sk, .85, cv2.GaussianBlur(gray, (0, 0), 2), .15, 0).astype(np.float32) - 40) * 1.15, 0, 255).astype(np.uint8)
    cv2.imwrite(f'art/film_{k}_c.jpg', col, [cv2.IMWRITE_JPEG_QUALITY, 90]); cv2.imwrite(f'art/film_{k}_s.jpg', sk, [cv2.IMWRITE_JPEG_QUALITY, 90])
    cs, _ = cv2.findContours(cv2.Canny(cv2.GaussianBlur(gray, (0, 0), 2.2), 30, 90), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    cs = sorted([c for c in cs if len(c) > 25], key=lambda c: (-min(len(c), 600), c[:, 0, 1].mean()))[:900]
    total = sum(len(c) for c in cs) or 1; acc = 0; rng = np.random.default_rng(len(k)); yy, xx = np.mgrid[0:H, 0:W]
    tm = (155 + 85 * (yy / H * .7 + xx / W * .3) + rng.normal(0, 6, (H, W))).clip(150, 250).astype(np.uint8)
    for c in cs:   # main lines drawn first, each traced along its length
        n = len(c); step = max(1, n // 10)
        for j in range(0, n, step):
            seg = c[j:j + step + 1]
            if len(seg) > 1: cv2.polylines(tm, [seg], False, int(150 * (acc + j) / total), 5)
        acc += n
    cv2.imwrite(f'art/film_{k}_t.png', tm); print(k, flush=True)
