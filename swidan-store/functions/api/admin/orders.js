import { db, json, fail, requireAdmin } from '../../../lib/shared.js';

const STATUSES = ['new', 'paid', 'shipped', 'delivered', 'cancelled'];

// GET /api/admin/orders : latest orders (owner only).
export async function onRequestGet({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  const sql = db(env);
  return json(await sql`select * from orders order by created_at desc limit 200`);
}

// PATCH /api/admin/orders  { code, status }
export async function onRequestPatch({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  const { code, status } = await request.json().catch(() => ({}));
  if (!STATUSES.includes(status)) return fail('Unknown status.');
  const sql = db(env);
  const r = await sql`update orders set status = ${status} where code = ${String(code)} returning code, status`;
  return r.length ? json(r[0]) : fail('Order not found.', 404);
}
