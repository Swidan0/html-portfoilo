import { json, fail, requireAdmin } from '../../../lib/shared.js';

const TYPES = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' };

// POST /api/admin/upload (multipart, field "file") : saves a product photo to R2.
export async function onRequestPost({ request, env }) {
  if (!(await requireAdmin(request, env))) return fail('Owner sign-in needed.', 403);
  const form = await request.formData();
  const file = form.get('file');
  if (!file || !TYPES[file.type]) return fail('Please choose a JPG, PNG or WebP photo.');
  if (file.size > 5 * 1024 * 1024) return fail('Photo is over 5 MB.');
  const key = `products/${Date.now()}-${crypto.randomUUID().slice(0, 8)}.${TYPES[file.type]}`;
  await env.IMAGES.put(key, file.stream(), { httpMetadata: { contentType: file.type } });
  return json({ url: `/img/${key}` });
}
