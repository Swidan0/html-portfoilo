import { db, json, fail, checkDiscount } from '../../lib/shared.js';

// GET /api/discount?code=SALAMAT10&subtotal=2590 : checks a code before checkout.
export async function onRequestGet({ request, env }) {
  const u = new URL(request.url);
  const r = await checkDiscount(db(env), u.searchParams.get('code'), parseInt(u.searchParams.get('subtotal'), 10) || 0);
  return r.error ? fail(r.error) : json(r);
}
