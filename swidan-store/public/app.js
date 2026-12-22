{
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const peso = (n) => '₱' + Number(n).toLocaleString('en-PH');
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} },
};

let cfg = { shipping: 99, freeShippingFrom: 1500, clerkKey: null, gcash: null };
let products = [];
let demo = false;
let cart = store.get('sw-cart', []);   // [{slug, qty}]
let clerk = null;

const find = (slug) => products.find((p) => p.slug === slug);
const lines = () => cart.map((c) => ({ ...c, p: find(c.slug) })).filter((l) => l.p);
const totals = () => {
  const subtotal = lines().reduce((s, l) => s + l.p.price * l.qty, 0);
  const shipping = !subtotal || subtotal >= cfg.freeShippingFrom ? 0 : cfg.shipping;
  return { subtotal, shipping, total: subtotal + shipping };
};

async function api(path, opts = {}) {
  const headers = { ...(opts.headers || {}) };
  if (clerk?.session) headers.authorization = 'Bearer ' + (await clerk.session.getToken());
  if (opts.body) headers['content-type'] = 'application/json';
  const r = await fetch(path, { ...opts, headers });
  const data = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(data.error || 'Something went wrong. Please try again.');
  return data;
}

async function boot() {
  try {
    cfg = { ...cfg, ...(await api('/api/config')) };
    products = await api('/api/products');
  } catch {
    // No server (local file or preview): use the bundled product list.
    demo = true;
    $('#preview').hidden = false;
    products = window.SW_PRODUCTS || (await fetch('products.json').then((r) => r.json()).catch(() => []));
  }
  if (cfg.messenger) $('#msgr').href = cfg.messenger;
  if (cfg.phone) $('#phone').textContent = cfg.phone;
  if (cfg.clerkKey) loadClerk();
  renderCount();
  route();
}

function loadClerk() {
  const s = document.createElement('script');
  s.src = 'https://cdn.jsdelivr.net/npm/@clerk/clerk-js@5/dist/clerk.browser.js';
  s.crossOrigin = 'anonymous';
  s.dataset.clerkPublishableKey = cfg.clerkKey;
  s.onload = async () => {
    await window.Clerk.load();
    clerk = window.Clerk;
    clerk.addListener(() => { renderAcct(); if (location.hash === '#account') route(); });
    renderAcct();
  };
  document.head.appendChild(s);
}
const renderAcct = () => { $('#acct').textContent = clerk?.user ? 'My orders' : 'Sign in'; };

const card = (p) => `<a class="card" href="#p-${esc(p.slug)}">
  <img src="${esc(p.images[0])}" alt="${esc(p.name)}" loading="lazy">
  <div><small>${esc(p.category)}</small><h3>${esc(p.name)}</h3>
  <span class="price">${peso(p.price)}${p.compare_at ? `<s>${peso(p.compare_at)}</s>` : ''}</span></div></a>`;

const views = {
  home() {
    const pics = products.slice(0, 3).map((p) => `<img src="${esc(p.images[0])}" alt="${esc(p.name)}">`).join('');
    return `<section class="hero"><div class="wrap hero-in">
      <div><h1>Soft light for the room you come home to</h1>
      <p>Glowing lamps and little room upgrades, picked for small Manila spaces and easy gifting.</p>
      <a class="btn" href="#shop">Shop the lamps</a>
      <div class="perks"><span>Cash on delivery</span><span>GCash</span><span>Free shipping from ${peso(cfg.freeShippingFrom)}</span></div></div>
      <div class="hero-pics">${pics}</div></div></section>
      <section class="sec wrap" id="shop-list"><h2>Shop</h2><div class="grid">${products.map(card).join('')}</div></section>`;
  },
  shop() { return `<section class="sec wrap"><h2>All products</h2><div class="grid">${products.map(card).join('')}</div></section>`; },
  product(slug) {
    const p = find(slug);
    if (!p) return views.home();
    return `<section class="wrap pd">
      <div><div class="gallery" id="gal">${p.images.map((u, i) => `<img src="${esc(u)}" alt="${esc(p.name)} photo ${i + 1}">`).join('')}</div>
        <div class="thumbs">${p.images.map((u, i) => `<button data-i="${i}" aria-current="${i === 0}" aria-label="Photo ${i + 1}"><img src="${esc(u)}" alt=""></button>`).join('')}</div></div>
      <div><small class="hint">${esc(p.category)}</small><h1>${esc(p.name)}</h1>
        <div class="price">${peso(p.price)}${p.compare_at ? `<s>${peso(p.compare_at)}</s>` : ''}</div>
        <p>${esc(p.short)}</p><ul>${p.details.map((d) => `<li>${esc(d)}</li>`).join('')}</ul>
        <div class="buy"><div class="qty"><button data-q="-1" aria-label="Less">−</button><span id="q">1</span><button data-q="1" aria-label="More">+</button></div>
        <button class="btn" id="add" data-slug="${esc(p.slug)}">Add to cart</button></div>
        <div class="note">Cash on delivery or GCash · ₱99 shipping, free from ${peso(cfg.freeShippingFrom)} · arrives in about 7–15 business days</div>
        <a class="back" href="#shop">← Back to shop</a></div></section>`;
  },
  checkout() {
    if (!lines().length) return `<section class="done"><h1>Your cart is empty</h1><p><a class="btn" href="#shop">Go shopping</a></p></section>`;
    const t = totals();
    const u = clerk?.user;
    const saved = store.get('sw-addr', {});
    const v = (k, d = '') => esc(saved[k] ?? d);
    return `<section class="wrap form"><form id="co" novalidate>
      <h1>Checkout</h1>
      <label for="name">Full name</label><input id="name" autocomplete="name" value="${v('name', u?.fullName || '')}" required>
      <div class="two"><div><label for="email">Email</label><input id="email" type="email" autocomplete="email" value="${v('email', u?.primaryEmailAddress?.emailAddress || '')}" required></div>
      <div><label for="phone">Mobile number</label><input id="phone" type="tel" autocomplete="tel" placeholder="09xx xxx xxxx" value="${v('phone')}" required></div></div>
      <label for="address">House no., street, barangay</label><input id="address" autocomplete="street-address" value="${v('address')}" required>
      <label for="city">City / province</label><input id="city" autocomplete="address-level2" value="${v('city')}" required>
      <label for="note">Note for us (optional)</label><textarea id="note" rows="2"></textarea>
      <label>Payment</label>
      <div class="pay">
        <label><input type="radio" name="pay" value="cod" checked><span><b>Cash on delivery</b><br><span class="hint">Pay the rider when it arrives.</span></span></label>
        <label><input type="radio" name="pay" value="gcash"><span><b>GCash</b><br><span class="hint">We email you the GCash details. We ship once paid.</span></span></label>
      </div>
      <p class="err" id="err"></p>
      <button class="btn glow" id="place" style="width:100%">Place order · ${peso(t.total)}</button>
      ${clerk && !u ? `<p class="hint">Want to track orders later? <a href="#" id="si">Sign in first</a> (optional).</p>` : ''}
    </form>
    <div class="box"><h3>Order summary</h3>${lines().map((l) => `<div class="line"><img src="${esc(l.p.images[0])}" alt=""><span>${esc(l.p.name)} × ${l.qty}</span><b>${peso(l.p.price * l.qty)}</b></div>`).join('')}
      <div class="sum"><span>Subtotal</span><span>${peso(t.subtotal)}</span><span>Shipping</span><span>${t.shipping ? peso(t.shipping) : 'Free'}</span><b>Total</b><b>${peso(t.total)}</b></div></div></section>`;
  },
  done() {
    const o = store.get('sw-last', null);
    if (!o) return views.home();
    const pay = o.payment === 'gcash'
      ? `Please send <b>${peso(o.total)}</b> by GCash${cfg.gcash ? ` to <b>${esc(cfg.gcash)}</b>` : ''} and message us the receipt with your order code.`
      : `Please have <b>${peso(o.total)}</b> ready for the rider.`;
    return `<section class="done"><h1>Salamat! Your order is in.</h1><div class="code">${esc(o.code)}</div>
      <p>${pay}</p><p class="hint">We sent the details to your email. Delivery takes about 7–15 business days.</p>
      <p><a class="btn ghost" href="#shop">Keep shopping</a></p></section>`;
  },
  account() {
    if (demo || !cfg.clerkKey) return `<section class="done"><h1>Customer accounts</h1><p>Sign-in turns on once the store is connected to Clerk (see the setup guide).</p>
      <p class="hint">You can still order as a guest.</p></section>`;
    if (!clerk) return `<section class="done"><p>Loading…</p></section>`;
    if (!clerk.user) return `<section class="done"><h1>Sign in</h1><p>See your orders and check out faster.</p><button class="btn" id="si">Sign in or create account</button></section>`;
    setTimeout(loadOrders);
    return `<section class="sec wrap"><h2>My orders</h2><div id="ol" class="orders"><p>Loading…</p></div>
      <p><button class="btn ghost" id="so">Sign out</button></p></section>`;
  },
};

async function loadOrders() {
  const el = $('#ol');
  try {
    const rows = await api('/api/orders');
    el.innerHTML = rows.length ? rows.map((o) => `<div class="order"><div><b>${esc(o.code)}</b><br><span class="hint">${esc(new Date(o.created_at).toLocaleDateString('en-PH'))} · ${o.items.map((i) => esc(i.name) + ' × ' + i.qty).join(', ')}</span></div>
      <div><b>${peso(o.total)}</b> <span class="tag">${esc(o.status)}</span></div></div>`).join('') : '<p>No orders yet.</p>';
  } catch (e) { el.textContent = e.message; }
}

function route() {
  const h = location.hash.slice(1);
  let html;
  if (h.startsWith('p-')) html = views.product(h.slice(2));
  else html = (views[h] || views.home)();
  $('#view').innerHTML = html;
  if (h !== 'shop' || !document.getElementById('shop-list')) window.scrollTo(0, 0);
}

function renderCount() { $('#count').textContent = cart.reduce((s, c) => s + c.qty, 0); }
function saveCart() { cart = cart.filter((c) => c.qty > 0); store.set('sw-cart', cart); renderCount(); renderCart(); }
function add(slug, qty) {
  const c = cart.find((x) => x.slug === slug);
  c ? (c.qty = Math.min(20, c.qty + qty)) : cart.push({ slug, qty });
  saveCart(); openCart(true);
}
function renderCart() {
  const ls = lines(), t = totals();
  const left = cfg.freeShippingFrom - t.subtotal;
  $('#cartBody').innerHTML = ls.length ? `${ls.map((l) => `<div class="line"><img src="${esc(l.p.images[0])}" alt="">
      <div><b>${esc(l.p.name)}</b><br><div class="qty"><button data-cq="-1" data-slug="${esc(l.slug)}" aria-label="Less">−</button><span>${l.qty}</span><button data-cq="1" data-slug="${esc(l.slug)}" aria-label="More">+</button></div></div>
      <b>${peso(l.p.price * l.qty)}</b></div>`).join('')}
    <p class="hint">${left > 0 ? `Add ${peso(left)} more for free shipping.` : 'You get free shipping.'}</p>
    <div class="sum"><span>Subtotal</span><span>${peso(t.subtotal)}</span><span>Shipping</span><span>${t.shipping ? peso(t.shipping) : 'Free'}</span><b>Total</b><b>${peso(t.total)}</b></div>
    <a class="btn glow" href="#checkout" id="toCo" style="width:100%">Checkout</a>`
    : `<p>Your cart is empty.</p><a class="btn" href="#shop" id="toCo">Browse products</a>`;
}
function openCart(on) {
  if (on) renderCart();
  $('#drawer').classList.toggle('open', on);
  $('#drawer').setAttribute('aria-hidden', String(!on));
  $('#shade').classList.toggle('on', on);
}

async function placeOrder(e) {
  e.preventDefault();
  const val = (id) => $('#' + id).value.trim();
  const body = { name: val('name'), email: val('email'), phone: val('phone'), address: val('address'), city: val('city'),
    note: val('note'), payment: document.querySelector('input[name=pay]:checked').value, items: cart };
  const err = $('#err');
  if (!body.name || !body.address || !body.city) return (err.textContent = 'Please fill in your name and address.');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(body.email)) return (err.textContent = 'Please check your email address.');
  if (body.phone.replace(/\D/g, '').length < 10) return (err.textContent = 'Please check your mobile number.');
  err.textContent = '';
  const btn = $('#place'); btn.disabled = true; btn.textContent = 'Placing order…';
  try {
    const o = demo
      ? { code: 'SW-DEMO' + Math.floor(Math.random() * 90 + 10), total: totals().total, payment: body.payment }
      : await api('/api/orders', { method: 'POST', body: JSON.stringify(body) });
    store.set('sw-addr', { name: body.name, email: body.email, phone: body.phone, address: body.address, city: body.city });
    store.set('sw-last', o);
    cart = []; saveCart();
    location.hash = 'done';
  } catch (x) {
    err.textContent = x.message; btn.disabled = false; btn.textContent = 'Place order';
  }
}

document.addEventListener('click', (e) => {
  const t = e.target.closest('button,a');
  if (!t) return;
  if (t.id === 'cartBtn') return openCart(true);
  if (t.id === 'closeCart') return openCart(false);
  if (t.id === 'toCo') return openCart(false);
  if (t.id === 'add') return add(t.dataset.slug, +$('#q').textContent);
  if (t.dataset.q) { const q = $('#q'); q.textContent = Math.min(20, Math.max(1, +q.textContent + +t.dataset.q)); return; }
  if (t.dataset.cq) { const c = cart.find((x) => x.slug === t.dataset.slug); if (c) c.qty += +t.dataset.cq; return saveCart(); }
  if (t.dataset.i) {
    const g = $('#gal'); g.children[t.dataset.i].scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'start' });
    document.querySelectorAll('.thumbs button').forEach((b) => b.setAttribute('aria-current', String(b === t))); return;
  }
  if (t.id === 'si') { e.preventDefault(); clerk?.openSignIn(); return; }
  if (t.id === 'so') { clerk?.signOut(); return; }
});
$('#shade').addEventListener('click', () => openCart(false));
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') openCart(false); });
document.addEventListener('submit', (e) => { if (e.target.id === 'co') placeOrder(e); });
addEventListener('hashchange', route);
boot();
}
