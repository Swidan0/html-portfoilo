import { db, json, fail, requireAdmin } from '../../../lib/shared.js';

// GET /api/admin/products : all products, hidden ones too (owner only).
export async function onRequestGet({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  const sql = db(env);
  return json(await sql`select * from products order by sort, id`);
}

// POST /api/admin/products : add a product, or update it if the slug exists.
export async function onRequestPost({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  const p = await request.json().catch(() => null);
  if (!p) return fail('Bad request');
  const slug = String(p.slug || p.name || '').toLowerCase().trim().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const price = parseInt(p.price, 10);
  if (!slug || !p.name || !(price > 0)) return fail('Name and price are required.');
  const list = (v) => (Array.isArray(v) ? v : String(v || '').split('\n')).map((s) => String(s).trim()).filter(Boolean);
  const sql = db(env);
  const r = await sql`
    insert into products (slug, name, price, compare_at, short, details, images, category, active, sort)
    values (${slug}, ${String(p.name)}, ${price}, ${parseInt(p.compare_at, 10) || null}, ${String(p.short || '')},
            ${list(p.details)}, ${list(p.images)}, ${String(p.category || 'Other')}, ${p.active !== false}, ${parseInt(p.sort, 10) || 0})
    on conflict (slug) do update set name = excluded.name, price = excluded.price, compare_at = excluded.compare_at,
      short = excluded.short, details = excluded.details, images = excluded.images, category = excluded.category,
      active = excluded.active, sort = excluded.sort
    returning *`;
  return json(r[0]);
}
