import sys, importlib, skia, time; from multiprocessing import Pool; from film import W, H
m = importlib.import_module('scenes' + sys.argv[1]); ids = [int(x) for x in sys.argv[2].split(',')]; fr = [float(x) for x in (sys.argv[3] if len(sys.argv) > 3 else '.45,.95').split(',')]
def go(i):
    t0 = time.time(); s = m.SCENES[i - 1](); b = time.time() - t0; r = []
    for f in fr: su = skia.Surface.MakeRasterN32Premul(W, H); t1 = time.time(); s.draw(su.getCanvas(), f * 6.5, 6.5); r.append(time.time() - t1); su.makeImageSnapshot().save(f'/root/fn/s{i}_{f}.png')
    return i, round(b, 1), [round(x, 2) for x in r]
if __name__ == '__main__':
    with Pool(4) as p: print(p.map(go, ids, 1))
    from PIL import Image
    sh = Image.new('RGB', (400 * len(ids), 711 * len(fr)))
    for a, i in enumerate(ids):
        for b, f in enumerate(fr): sh.paste(Image.open(f'/root/fn/s{i}_{f}.png').convert('RGB').resize((400, 711)), (a * 400, b * 711))
    sh.save('/root/fn/stills_v.png')
