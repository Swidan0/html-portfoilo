import sys, importlib, time; from multiprocessing import Pool; from film10 import *
m = importlib.import_module('scenes' + sys.argv[1]); ids = [int(x) for x in sys.argv[2].split(',')]; T = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '1.3').split(',')]
def go(i):
    try:
        t0 = time.time(); s = m.SHOTS[i][2](); s.cut = 1.5; b = time.time() - t0
        for q in T: su = skia.Surface.MakeRasterN32Premul(W, H); t1 = time.time(); s.draw(su.getCanvas(), q, 3.4); a = finish(su); e = time.time() - t1; skia.Image.fromarray(a, colorType=skia.kBGRA_8888_ColorType).save(f'/root/fn/k{i}_{q}.png')
        return i, round(b, 1), round(e, 2)
    except Exception: import traceback; return i, traceback.format_exc()[-700:]
if __name__ == '__main__':
    with Pool(4) as p: [print(*r) for r in p.imap_unordered(go, ids)]
