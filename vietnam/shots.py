# usage: shots.py N idx,idx.. [fraction] -> /root/fn/k<idx>.png, full frames with captions, four at a time
import sys, traceback; from multiprocessing import Pool
A = sys.argv[:]; sys.argv = A[:2]; import render as R
def go(i):
    try: a, b = R.SH[i][:2]; R.surf(R.frame, a + (b - a) * F).save(f'/root/fn/k{A[1]}_{i}.png'); return i, 'ok'
    except Exception: return i, traceback.format_exc()[-600:]
F = float(A[3]) if len(A) > 3 else .6
if __name__ == '__main__':
    print([(i, round(q[0], 2), q[2].__name__) for i, q in enumerate(R.SH)])
    with Pool(4) as p: [print(*r) for r in p.imap_unordered(go, [int(x) for x in A[2].split(',')]) if r[1] != 'ok']
