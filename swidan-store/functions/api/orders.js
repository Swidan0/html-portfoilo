import { db, json, fail, currentUser, sendEmail, esc, peso, checkDiscount, SHIPPING, FREE_SHIPPING_FROM } from '../../lib/shared.js';

const code = () => 'SW-' + Array.from(crypto.getRandomValues(new Uint8Array(5)),
  (b) => 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'[b % 32]).join('');

const clean = (v, max) => String(v ?? '').trim().slice(0, max);

// POST /api/orders : place an order (guest or signed in).
// Prices always come from the database, never from the browser.
export async function onRequestPost({ request, env }) {
  let b;
  try { b = await request.json(); } catch { return fail('Bad request'); }

  const f = {
    name: clean(b.name, 80), email: clean(b.email, 120).toLowerCase(), phone: clean(b.phone, 30),
    address: clean(b.address, 300), city: clean(b.city, 80), note: clean(b.note, 500), gift: clean(b.gift_message, 300),
    payment: b.payment === 'gcash' ? 'gcash' : 'cod',
  };
  if (!f.name || !f.address || !f.city) return fail('Please fill in your name and address.');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.email)) return fail('Please check your email address.');
  if (f.phone.replace(/\D/g, '').length < 10) return fail('Please check your mobile number.');

  const wanted = (Array.isArray(b.items) ? b.items : [])
    .map((i) => ({ slug: clean(i.slug, 100), qty: Math.min(20, Math.max(1, parseInt(i.qty, 10) || 1)) }))
    .slice(0, 30);
  if (!wanted.length) return fail('Your cart is empty.');

  const sql = db(env);
  const rows = await sql`select slug, name, price from products where active and slug = any(${wanted.map((w) => w.slug)})`;
  const items = wanted
    .map((w) => { const p = rows.find((r) => r.slug === w.slug); return p && { slug: p.slug, name: p.name, price: p.price, qty: w.qty }; })
    .filter(Boolean);
  if (!items.length) return fail('Those products are no longer available.');

  const subtotal = items.reduce((s, i) => s + i.price * i.qty, 0);
  const shipping = subtotal >= FREE_SHIPPING_FROM ? 0 : SHIPPING;
  const disc = await checkDiscount(sql, b.discount_code, subtotal);
  if (disc.error) return fail(disc.error);
  const total = subtotal - disc.amount + shipping;
  const user = await currentUser(request, env);
  const orderCode = code();

  await sql`insert into orders (code, user_id, name, email, phone, address, city, payment, note, gift_message,
                              discount_code, discount, items, subtotal, shipping, total)
            values (${orderCode}, ${user?.id ?? null}, ${f.name}, ${f.email}, ${f.phone}, ${f.address}, ${f.city},
                    ${f.payment}, ${f.note || null}, ${f.gift || null}, ${disc.code}, ${disc.amount},
                    ${JSON.stringify(items)}, ${subtotal}, ${shipping}, ${total})`;
  if (disc.code) await sql`update discounts set uses = uses + 1 where code = ${disc.code}`;

  const lines = items.map((i) => `<tr><td>${esc(i.name)} × ${i.qty}</td><td align="right">${peso(i.price * i.qty)}</td></tr>`).join('');
  const table = `<table cellpadding="6" style="border-collapse:collapse;width:100%;max-width:480px">${lines}
    ${disc.amount ? `<tr><td>Discount (${esc(disc.code)})</td><td align="right">−${peso(disc.amount)}</td></tr>` : ''}
    <tr><td>Shipping</td><td align="right">${shipping ? peso(shipping) : 'Free'}</td></tr>
    <tr><td><b>Total</b></td><td align="right"><b>${peso(total)}</b></td></tr></table>`;
  const pay = f.payment === 'gcash'
    ? `<p>You chose <b>GCash</b>. Please send <b>${peso(total)}</b>${env.GCASH_NUMBER ? ` to <b>${esc(env.GCASH_NUMBER)}</b>` : ''} and message us the receipt with your order code. We ship once it's received.</p>`
    : `<p>You chose <b>Cash on delivery</b>. Please have <b>${peso(total)}</b> ready when the rider arrives.</p>`;

  await sendEmail(env, {
    to: f.email,
    subject: `Order ${orderCode} received – Swidan Store`,
    replyTo: env.OWNER_EMAIL,
    html: `<div style="font-family:Arial,sans-serif;color:#2b1830"><h2>Salamat, ${esc(f.name)}!</h2>
      <p>We got your order <b>${orderCode}</b>.</p>${table}${pay}
      <p>Delivery takes about 7–15 business days. We'll message you when it ships.</p>
      <p>Questions? Just reply to this email.</p></div>`,
  });
  if (env.OWNER_EMAIL) {
    await sendEmail(env, {
      to: env.OWNER_EMAIL,
      subject: `New order ${orderCode}: ${peso(total)} (${f.payment.toUpperCase()})`,
      html: `<div style="font-family:Arial,sans-serif"><p><b>${esc(f.name)}</b> · ${esc(f.phone)} · ${esc(f.email)}<br>
        ${esc(f.address)}, ${esc(f.city)}</p>${table}${f.note ? `<p>Note: ${esc(f.note)}</p>` : ''}${f.gift ? `<p>🎁 Gift message: ${esc(f.gift)}</p>` : ''}</div>`,
    });
  }

  return json({ code: orderCode, total, shipping, discount: disc.amount, payment: f.payment });
}

// GET /api/orders : the signed-in customer's own orders.
export async function onRequestGet({ request, env }) {
  const user = await currentUser(request, env);
  if (!user) return fail('Please sign in.', 401);
  const sql = db(env);
  const rows = await sql`select code, items, total, payment, status, created_at from orders
                         where user_id = ${user.id} order by created_at desc limit 50`;
  return json(rows);
}
