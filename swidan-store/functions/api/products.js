import { db, json } from '../../lib/shared.js';

// GET /api/products : every active product, in shop order.
export async function onRequestGet({ env }) {
  const sql = db(env);
  const rows = await sql`select slug, name, price, compare_at, short, details, images, category
                         from products where active order by sort, id`;
  return json(rows);
}
