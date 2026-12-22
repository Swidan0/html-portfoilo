// Helpers shared by the API routes. Cloudflare Pages Functions bundle this in.
import { neon } from '@neondatabase/serverless';
import { verifyToken } from '@clerk/backend';

export const SHIPPING = 99;          // pesos
export const FREE_SHIPPING_FROM = 1500;

export const db = (env) => neon(env.DATABASE_URL);

export const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });

export const fail = (message, status = 400) => json({ error: message }, status);

// Returns the signed-in Clerk user ({ id, email }) or null.
export async function currentUser(request, env) {
  const h = request.headers.get('authorization') || '';
  const token = h.startsWith('Bearer ') ? h.slice(7) : null;
  if (!token || !env.CLERK_SECRET_KEY) return null;
  try {
    const claims = await verifyToken(token, { secretKey: env.CLERK_SECRET_KEY });
    // Add {"email":"{{user.primary_email_address}}"} to the Clerk session token (see README).
    return { id: claims.sub, email: (claims.email || '').toLowerCase() };
  } catch {
    return null;
  }
}

export async function requireAdmin(request, env) {
  const user = await currentUser(request, env);
  const admins = (env.ADMIN_EMAILS || '').toLowerCase().split(',').map((s) => s.trim()).filter(Boolean);
  return user && admins.includes(user.email) ? user : null;
}

// Sends one email through Resend. Never throws: an email problem must not lose an order.
export async function sendEmail(env, { to, subject, html, replyTo }) {
  if (!env.RESEND_API_KEY) return false;
  try {
    const r = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
      body: JSON.stringify({
        from: env.EMAIL_FROM || 'Swidan Store <onboarding@resend.dev>',
        to: Array.isArray(to) ? to : [to],
        subject,
        html,
        reply_to: replyTo,
      }),
    });
    return r.ok;
  } catch {
    return false;
  }
}

export const esc = (s) =>
  String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export const peso = (n) => '₱' + Number(n).toLocaleString('en-PH');

// Looks up a discount code and returns { code, amount } for this subtotal, or { error }.
export async function checkDiscount(sql, rawCode, subtotal) {
  const code = String(rawCode || '').trim().toUpperCase().slice(0, 30);
  if (!code) return { code: null, amount: 0 };
  const [d] = await sql`select * from discounts where code = ${code} and active`;
  if (!d) return { error: 'That code is not valid.' };
  if (subtotal < d.min_subtotal) return { error: `This code needs an order of at least ${peso(d.min_subtotal)}.` };
  const amount = d.kind === 'percent' ? Math.round((subtotal * d.value) / 100) : Math.min(d.value, subtotal);
  return { code, amount, label: d.kind === 'percent' ? `${d.value}% off` : `${peso(d.value)} off` };
}
