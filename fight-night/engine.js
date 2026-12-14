// Chalk & Chaos · Fight Night video engine (canvas, 1080x1920). Expects globals EP and SUBS from build.py.
const c = document.getElementById('c'), g = c.getContext('2d'), W = 1080, H = 1920;
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), pr = (t, a, b) => cl((t - a) / (b - a));
const back = x => { const s = 1.70158; x = cl(x); return 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2); };
const HERO = '#ffd60a', ACC = '#ffffff', INK = '#ff6b6b', SLOT = { a: 370, b: 500, c: 1300 };
const FL = {}; let LOGO = null;
function T_(s, x, y, size, col, o = {}) { g.save(); g.translate(x, y); if (o.rot) g.rotate(o.rot); if (o.scale) g.scale(o.scale, o.scale);
  g.font = `${size}px ${o.font || 'Anton'}`; const max = o.max || 980; const w = g.measureText(s).width; if (w > max) { size *= max / w; g.font = `${size}px ${o.font || 'Anton'}`; }
  g.textAlign = 'center'; g.textBaseline = 'middle'; if (o.stroke) { g.lineJoin = 'round'; g.lineWidth = o.sw || size * .16; g.strokeStyle = o.stroke; g.strokeText(s, 0, 0); } g.fillStyle = col; g.fillText(s, 0, 0); g.restore(); }
function big(s, y, size, kind, lt, t0) { const q = back(pr(lt, t0, t0 + .25)); if (q <= 0) return;
  T_(s, 540, y, size, kind === 'hero' ? HERO : kind === 'acc' ? ACC : INK, { stroke: 'rgba(0,0,0,.9)', sw: size * .16, scale: q, rot: kind === 'hero' ? -.03 : 0 }); }
function frame() { let gr = g.createLinearGradient(0, 0, 0, 600); gr.addColorStop(0, 'rgba(0,0,0,.85)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 600);
  gr = g.createLinearGradient(0, 1250, 0, H); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(0,0,0,.85)'); g.fillStyle = gr; g.fillRect(0, 1250, W, H - 1250);
  if (LOGO) g.drawImage(LOGO, 30, 22, 118, 118);
  T_('CHALK & CHAOS', 540, 78, 70, '#ffffff'); T_(EP.header, 540, 190, 40, HERO); }
// live drawing: pencil lines (draw-order map) -> shading -> colour, with a slow camera drift
const fcv = document.createElement('canvas'); fcv.width = W; fcv.height = H; const fx = fcv.getContext('2d'); const fImg = fx.createImageData(W, H);
function pix(im) { const k = document.createElement('canvas'); k.width = W; k.height = H; const x = k.getContext('2d'); x.drawImage(im, 0, 0, W, H); return x.getImageData(0, 0, W, H).data; }
function filmArt(n, lt, d, idx) { const L = FL[n]; if (!L || !L.s || !L.t || !L.c) return; if (!L.sk) { L.sk = pix(L.s); L.tm = pix(L.t); }
  const Tl = Math.min(d * .3, 2.6), Ts = Math.min(d * .42, 3.6), Tc = Ts + 1.0;
  const thr = lt < Tl ? 150 * lt / Tl : lt < Ts ? 150 + 106 * (lt - Tl) / (Ts - Tl) : 256;
  const z = 1.02 + .07 * (lt / d), ox = (idx % 2 ? -1 : 1) * 18 * (lt / d);
  g.save(); g.translate(540 + ox, 960); g.scale(z, z); g.translate(-540, -960);
  if (lt < Tc) { const q = Math.floor(thr); if (FL._last !== n || L.q !== q) { const o = fImg.data, sk = L.sk, tm = L.tm;
      for (let i = 0; i < o.length; i += 4) { const v = tm[i] <= q ? sk[i] : 246; o[i] = v; o[i + 1] = v * .985; o[i + 2] = v * .94; o[i + 3] = 255; }
      fx.putImageData(fImg, 0, 0); L.q = q; FL._last = n; }
    g.drawImage(fcv, 0, 0); }
  const a = cl((lt - Ts) / (Tc - Ts)); if (a > 0) { g.globalAlpha = a; g.drawImage(L.c, 0, 0, W, H); g.globalAlpha = 1; }
  g.restore(); }
function caption(t) { for (const [a, b, s] of SUBS) { if (t < a - .05 || t > b + .15) continue;
  const words = s.split(' '), wts = words.map(w => w.length + 2), tot = wts.reduce((x, y) => x + y, 0); let acc = 0, cur = words.length - 1;
  for (let i = 0; i < words.length; i++) { acc += wts[i]; if (t < a + (b - a) * acc / tot) { cur = i; break; } }
  const size = 56; g.font = `${size}px Anton`; const lines = [[]]; let lw = 0;
  words.forEach((w, i) => { const ww = g.measureText(w + ' ').width; if (lw + ww > 900 && lines.at(-1).length) { lines.push([]); lw = 0; } lines.at(-1).push(i); lw += ww; });
  const lh = size * 1.22, bh = lines.length * lh + 36, by = 1830 - bh; g.fillStyle = 'rgba(0,0,0,.55)'; g.beginPath(); g.roundRect(60, by, W - 120, bh, 22); g.fill();
  g.textBaseline = 'middle'; g.textAlign = 'left';
  lines.forEach((ln, li) => { const full = ln.map(i => words[i]).join(' '); let x = 540 - g.measureText(full).width / 2; const y = by + 18 + lh / 2 + li * lh;
    ln.forEach(i => { g.fillStyle = i === cur ? HERO : '#ffffff'; g.fillText(words[i], x, y - (i === cur ? 3 : 0)); x += g.measureText(words[i] + ' ').width; }); }); } }
function draw(t) { g.fillStyle = '#f3eee3'; g.fillRect(0, 0, W, H);
  if (t >= EP.outroStart) { const lt = t - EP.outroStart; g.fillStyle = '#101010'; g.fillRect(0, 0, W, H);
    const q = back(pr(lt, 0, .45)); if (LOGO && q > 0) { const z = 560 * q; g.drawImage(LOGO, 540 - z / 2, 520 - z / 2, z, z); }
    T_('CHALK & CHAOS', 540, 900, 120, HERO, { stroke: '#000', sw: 14, scale: back(pr(lt, .25, .6)) || .001 });
    big('FOLLOW', 1060, 150, 'acc', lt, .5); big(EP.outro[0], 1210, 70, 'hero', lt, .8); big(EP.outro[1], 1310, 56, 'ink', lt, 1.0); caption(t); return; }
  EP.scenes.forEach((s, idx) => { if (t < s.start || t >= s.end) return; const lt = t - s.start, d = s.end - s.start;
    filmArt('film_' + s.art, lt, d, idx); s.big.forEach(([txt, slot, size, kind, t0]) => big(txt, SLOT[slot], size, kind, lt, t0)); frame();
    const p = pr(lt, 0, .22); if (p < 1) { g.fillStyle = `rgba(243,238,227,${.6 * (1 - p)})`; g.fillRect(0, 0, W, H); } });
  g.fillStyle = HERO; g.fillRect(0, H - 10, W * t / EP.outroStart, 10); caption(t); }
window.draw = draw;
window.ready = async () => { for (const f of ['Anton', 'Hand']) await document.fonts.load(`40px ${f}`);
  const load = (src) => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
  LOGO = await load('art/logo.png');
  await Promise.all(EP.arts.flatMap(n => ['c', 's', 't'].map(async k => { (FL[n] = FL[n] || {})[k] = await load(`art/${n}_${k}.${k === 't' ? 'png' : 'jpg'}`); })));
  return Object.keys(FL).length; };
