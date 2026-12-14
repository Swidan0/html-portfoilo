// usage: node render.js <ep> [test t1,t2]  -> frames in /root/fn/frames_<ep> (or test stills in out/stills)
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const [ep, mode, ts] = process.argv.slice(2); const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message)); await p.goto(`http://127.0.0.1:8765/pages/${ep}.html`); await p.evaluate(() => window.ready());
  if (mode === 'test') { fs.mkdirSync('out/stills', { recursive: true }); for (const t of ts.split(',').map(Number)) { await p.evaluate(t => draw(t), t); await p.screenshot({ path: `out/stills/${ep}_${t}.png` }); } }
  else { const out = `/root/fn/frames_${ep}`; fs.mkdirSync(out, { recursive: true }); const N = await p.evaluate(() => Math.round(EP.total * 30));
    for (let i = 0; i < N; i++) { const d = await p.evaluate(t => { draw(t); return document.getElementById('c').toDataURL('image/jpeg', .9); }, i / 30);
      fs.writeFileSync(`${out}/${String(i).padStart(4, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64')); } }
  await b.close(); })();
