import { db, json, fail } from '../../lib/shared.js';

// POST /api/track { code, email } : order status for a guest. Both must match.
export async function onRequestPost({ request, env }) {
  const b = await request.json().catch(() => ({}));
  const code = String(b.code || '').trim().toUpperCase();
  const email = String(b.email || '').trim().toLowerCase();
  if (!code || !email) return fail('Please enter your order code and email.');
  const sql = db(env);
  const [o] = await sql`select code, items, total, payment, status, created_at from orders
                        where code = ${code} and email = ${email}`;
  return o ? json(o) : fail('We could not find that order. Check the code and email.', 404);
}
