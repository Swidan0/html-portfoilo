# usage: faceless.py in.png out.png  -> detected faces painted into smooth blank featureless faces
import sys, os, cv2, numpy as np
D = os.path.dirname(os.path.abspath(__file__))
im = cv2.imread(sys.argv[1]); h, w = im.shape[:2]
def _det(img):
    hh, ww = img.shape[:2]; d = cv2.FaceDetectorYN.create(f'{D}/models/yunet.onnx', '', (ww, hh), 0.3, 0.3, 50); d.setInputSize((ww, hh)); _, r = d.detect(img)
    return [] if r is None else [list(x[:4]) for x in r]
faces = []
def add(x, y, fw, fh):
    if not any(abs(x - a) < fw * .5 and abs(y - b) < fh * .5 for a, b, *_ in faces): faces.append([x, y, fw, fh])
for rot in (None, cv2.ROTATE_90_CLOCKWISE, cv2.ROTATE_90_COUNTERCLOCKWISE):   # also catch faces lying sideways
    img = im if rot is None else cv2.rotate(im, rot)
    for (x, y, fw, fh) in _det(cv2.resize(img, None, fx=1.6, fy=1.6)):
        x, y, fw, fh = x / 1.6, y / 1.6, fw / 1.6, fh / 1.6
        if rot == cv2.ROTATE_90_CLOCKWISE: x, y, fw, fh = y, h - x - fw, fh, fw
        elif rot == cv2.ROTATE_90_COUNTERCLOCKWISE: x, y, fw, fh = w - y - fh, x, fh, fw
        add(x, y, fw, fh)
pc = cv2.CascadeClassifier(f'{D}/models/haar_profile.xml'); gr = cv2.equalizeHist(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY))
for flip in (False, True):   # side profiles
    gg = cv2.flip(gr, 1) if flip else gr
    for (x, y, fw, fh) in pc.detectMultiScale(gg, 1.08, 4, minSize=(40, 40)): add(w - x - fw if flip else x, y, fw, fh)
out = im.copy()
for x, y, fw, fh in faces:
    cx, cy = x + fw / 2, y + fh * .52; ax, ay = fw * .52, fh * .62
    mask = np.zeros((h, w), np.uint8); cv2.ellipse(mask, (int(cx), int(cy)), (int(ax), int(ay)), 0, 0, 360, 255, -1)
    core = np.zeros((h, w), np.uint8); cv2.ellipse(core, (int(cx), int(cy + fh * .08)), (int(ax * .78), int(ay * .7)), 0, 0, 360, 255, -1)
    filled = cv2.inpaint(out, core, 9, cv2.INPAINT_TELEA)
    k = int(max(fw, fh) * .45) | 1; smooth = cv2.GaussianBlur(filled, (k, k), 0)
    reg = im[max(0, int(y)):int(y + fh), max(0, int(x)):int(x + fw)].reshape(-1, 3); med = np.median(reg, 0) if len(reg) else np.array([90, 90, 90])
    yy, xx = np.mgrid[0:h, 0:w]; shade = np.clip(1.12 - (yy - (cy - ay)) / (2 * ay) * .3 - (xx - (cx - ax)) / (2 * ax) * .1, .75, 1.15)[..., None]
    smooth = np.clip(med * shade, 0, 255) * .6 + smooth * .4
    soft = cv2.GaussianBlur(mask, (0, 0), max(fw, fh) * .08).astype(np.float32)[..., None] / 255
    out = (smooth * soft + out * (1 - soft)).astype(np.uint8)
cv2.imwrite(sys.argv[2], out); print(os.path.basename(sys.argv[1]), 'faces', len(faces))
