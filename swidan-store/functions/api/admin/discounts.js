import { db, json, fail, requireAdmin } from '../../../lib/shared.js';

// GET /api/admin/discounts : all codes (owner only).
export async function onRequestGet({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  return json(await db(env)`select * from discounts order by created_at desc`);
}

// POST /api/admin/discounts { code, kind, value, min_subtotal, active } : add or update a code.
export async function onRequestPost({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  const d = await request.json().catch(() => ({}));
  const code = String(d.code || '').trim().toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 30);
  const kind = d.kind === 'amount' ? 'amount' : 'percent';
  const value = parseInt(d.value, 10);
  if (!code || !(value > 0) || (kind === 'percent' && value > 90)) return fail('Enter a code and a value (percent up to 90).');
  const r = await db(env)`
    insert into discounts (code, kind, value, min_subtotal, active)
    values (${code}, ${kind}, ${value}, ${parseInt(d.min_subtotal, 10) || 0}, ${d.active !== false})
    on conflict (code) do update set kind = excluded.kind, value = excluded.value,
      min_subtotal = excluded.min_subtotal, active = excluded.active
    returning *`;
  return json(r[0]);
}
