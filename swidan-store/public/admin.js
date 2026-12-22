{
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const peso = (n) => '₱' + Number(n).toLocaleString('en-PH');
const STATUSES = ['new', 'paid', 'shipped', 'delivered', 'cancelled'];
let clerk, tab = 'orders', orders = [], products = [], discounts = [];

async function api(path, opts = {}) {
  const headers = { authorization: 'Bearer ' + (await clerk.session.getToken()), ...(opts.headers || {}) };
  if (typeof opts.body === 'string') headers['content-type'] = 'application/json';
  const r = await fetch(path, { ...opts, headers });
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(d.error || 'Request failed');
  return d;
}

async function boot() {
  const cfg = await fetch('/api/config').then((r) => r.json()).catch(() => ({}));
  if (!cfg.clerkKey) { $('#app').innerHTML = '<p class="sec">Clerk is not set up yet. See README step 3.</p>'; return; }
  const s = document.createElement('script');
  s.src = 'https://cdn.jsdelivr.net/npm/@clerk/clerk-js@5/dist/clerk.browser.js';
  s.dataset.clerkPublishableKey = cfg.clerkKey;
  s.onload = async () => { await Clerk.load(); clerk = Clerk; clerk.addListener(start); start(); };
  document.head.appendChild(s);
}

async function start() {
  $('#out').hidden = !clerk.user;
  if (!clerk.user) { $('#app').innerHTML = '<div class="done"><h1>Owner sign-in</h1><button class="btn" id="si">Sign in</button></div>'; return; }
  try { [orders, products, discounts] = await Promise.all([api('/api/admin/orders'), api('/api/admin/products'), api('/api/admin/discounts')]); }
  catch (e) { $('#app').innerHTML = `<p class="sec">${esc(e.message)} (Is your email in ADMIN_EMAILS?)</p>`; return; }
  render();
}

function render() {
  const open = orders.filter((o) => o.status === 'new' || o.status === 'paid');
  const sales = orders.filter((o) => o.status !== 'cancelled').reduce((s, o) => s + o.total, 0);
  $('#app').innerHTML = `<div class="stat"><div><b>${orders.length}</b>orders</div><div><b>${open.length}</b>to ship</div><div><b>${peso(sales)}</b>sales</div></div>
    <div class="tabs"><button class="btn ghost" data-tab="orders" aria-pressed="${tab === 'orders'}">Orders</button>
    <button class="btn ghost" data-tab="products" aria-pressed="${tab === 'products'}">Products</button>
    <button class="btn ghost" data-tab="discounts" aria-pressed="${tab === 'discounts'}">Discount codes</button></div>
    ${tab === 'orders' ? ordersView() : tab === 'products' ? productsView() : discountsView()}`;
}

const ordersView = () => `<p><button class="btn ghost" id="csv">Download orders (CSV)</button></p><div class="orders">${orders.map((o) => `<div class="order">
  <div><b>${esc(o.code)}</b> · ${esc(new Date(o.created_at).toLocaleString('en-PH'))}<br>
  ${esc(o.name)} · ${esc(o.phone)} · ${esc(o.email)}<br><span class="hint">${esc(o.address)}, ${esc(o.city)}</span><br>
  ${o.items.map((i) => esc(i.name) + ' × ' + i.qty).join(', ')}${o.note ? `<br><i>${esc(o.note)}</i>` : ''}
  ${o.gift_message ? `<br>🎁 <b>Gift card:</b> ${esc(o.gift_message)}` : ''}${o.discount ? `<br><span class="hint">Code ${esc(o.discount_code)}: −${peso(o.discount)}</span>` : ''}</div>
  <div><b>${peso(o.total)}</b> · ${o.payment === 'gcash' ? 'GCash' : 'COD'}<br>
  <select data-code="${esc(o.code)}" aria-label="Status">${STATUSES.map((s) => `<option ${s === o.status ? 'selected' : ''}>${s}</option>`).join('')}</select></div></div>`).join('') || '<p>No orders yet.</p>'}</div>`;

const productsView = () => `${products.map((p, i) => `<div class="pl"><img src="${esc(p.images[0] || '')}" alt="">
  <div><b>${esc(p.name)}</b>${p.active ? '' : ' <span class="tag">hidden</span>'}<br><span class="hint">${peso(p.price)} · ${esc(p.category)}</span></div>
  <button class="btn ghost" data-edit="${i}">Edit</button></div>`).join('')}
  <p><button class="btn" data-edit="-1">Add product</button></p><div id="pfw"></div>`;

const discountsView = () => `<div class="orders">${discounts.map((d) => `<div class="order"><div><b>${esc(d.code)}</b> ${d.active ? '' : '<span class="tag">off</span>'}<br>
  <span class="hint">${d.kind === 'percent' ? d.value + '% off' : peso(d.value) + ' off'}${d.min_subtotal ? ' · min ' + peso(d.min_subtotal) : ''} · used ${d.uses}×</span></div>
  <button class="btn ghost" data-toggle="${esc(d.code)}">${d.active ? 'Turn off' : 'Turn on'}</button></div>`).join('') || '<p>No codes yet.</p>'}</div>
  <form id="df" style="margin-top:20px"><h3>New code</h3><div class="two"><div><label for="d-code">Code</label><input id="d-code" placeholder="SALAMAT10"></div>
  <div><label for="d-kind">Type</label><select id="d-kind"><option value="percent">Percent off</option><option value="amount">Pesos off</option></select></div></div>
  <div class="two"><div><label for="d-value">Value</label><input id="d-value" type="number" placeholder="10"></div>
  <div><label for="d-min">Minimum order (₱, optional)</label><input id="d-min" type="number" placeholder="0"></div></div>
  <p class="err" id="derr"></p><button class="btn glow">Save code</button></form>`;

async function saveDiscount(body) {
  try { await api('/api/admin/discounts', { method: 'POST', body: JSON.stringify(body) });
    discounts = await api('/api/admin/discounts'); render(); }
  catch (x) { const e = $('#derr'); if (e) e.textContent = x.message; else alert(x.message); }
}

function csv() {
  const cols = ['code', 'created_at', 'status', 'name', 'phone', 'email', 'address', 'city', 'payment', 'items', 'subtotal', 'discount', 'shipping', 'total', 'gift_message', 'note'];
  const cell = (v) => '"' + String(v ?? '').replace(/"/g, '""') + '"';
  const rows = orders.map((o) => cols.map((c) => cell(c === 'items' ? o.items.map((i) => i.name + ' x' + i.qty).join('; ') : o[c])).join(','));
  const blob = new Blob(['\ufeff' + [cols.join(','), ...rows].join('\n')], { type: 'text/csv' });
  const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = `swidan-orders-${new Date().toLocaleDateString('en-CA')}.csv`; a.click();
}

function form(p = { images: [], details: [], active: true }) {
  $('#pfw').innerHTML = `<form id="pf"><h3>${p.slug ? 'Edit product' : 'New product'}</h3>
    <input type="hidden" id="f-slug" value="${esc(p.slug || '')}">
    <label for="f-name">Name</label><input id="f-name" value="${esc(p.name || '')}">
    <div class="two"><div><label for="f-price">Price (₱)</label><input id="f-price" type="number" value="${esc(p.price || '')}"></div>
    <div><label for="f-cmp">Old price (optional)</label><input id="f-cmp" type="number" value="${esc(p.compare_at || '')}"></div></div>
    <div class="two"><div><label for="f-cat">Category</label><input id="f-cat" value="${esc(p.category || '')}"></div>
    <div><label for="f-sort">Order in shop</label><input id="f-sort" type="number" value="${esc(p.sort ?? 0)}"></div></div>
    <label for="f-short">One-line description</label><input id="f-short" value="${esc(p.short || '')}">
    <label for="f-details">Details (one per line)</label><textarea id="f-details" rows="4">${esc(p.details.join('\n'))}</textarea>
    <label for="f-images">Photo links (one per line, first = main)</label><textarea id="f-images" rows="3">${esc(p.images.join('\n'))}</textarea>
    <label for="f-file">Upload a photo</label><input id="f-file" type="file" accept="image/jpeg,image/png,image/webp">
    <label><input id="f-active" type="checkbox" style="width:auto" ${p.active ? 'checked' : ''}> Show in shop</label>
    <p class="err" id="ferr"></p><button class="btn glow">Save</button></form>`;
  $('#pf').scrollIntoView({ behavior: 'smooth' });
}

async function save(e) {
  e.preventDefault();
  const v = (id) => $('#f-' + id).value;
  try {
    await api('/api/admin/products', { method: 'POST', body: JSON.stringify({ slug: v('slug'), name: v('name'), price: v('price'),
      compare_at: v('cmp'), category: v('cat'), sort: v('sort'), short: v('short'), details: v('details'), images: v('images'), active: $('#f-active').checked }) });
    products = await api('/api/admin/products'); render();
  } catch (x) { $('#ferr').textContent = x.message; }
}

document.addEventListener('click', (e) => {
  const t = e.target.closest('button'); if (!t) return;
  if (t.id === 'si') clerk.openSignIn();
  if (t.id === 'out') clerk.signOut();
  if (t.dataset.tab) { tab = t.dataset.tab; render(); }
  if (t.dataset.edit) form(products[+t.dataset.edit]);
  if (t.id === 'csv') csv();
  if (t.dataset.toggle) { const d = discounts.find((x) => x.code === t.dataset.toggle); saveDiscount({ ...d, active: !d.active }); }
});
document.addEventListener('change', async (e) => {
  const t = e.target;
  if (t.dataset.code) {
    try { await api('/api/admin/orders', { method: 'PATCH', body: JSON.stringify({ code: t.dataset.code, status: t.value }) });
      orders.find((o) => o.code === t.dataset.code).status = t.value; render(); } catch (x) { alert(x.message); }
  }
  if (t.id === 'f-file' && t.files[0]) {
    const fd = new FormData(); fd.append('file', t.files[0]);
    try { const { url } = await api('/api/admin/upload', { method: 'POST', body: fd });
      const ta = $('#f-images'); ta.value = (ta.value.trim() + '\n' + url).trim(); } catch (x) { $('#ferr').textContent = x.message; }
  }
});
document.addEventListener('submit', (e) => {
  if (e.target.id === 'pf') save(e);
  if (e.target.id === 'df') { e.preventDefault(); saveDiscount({ code: $('#d-code').value, kind: $('#d-kind').value, value: $('#d-value').value, min_subtotal: $('#d-min').value }); }
});
boot();
}
