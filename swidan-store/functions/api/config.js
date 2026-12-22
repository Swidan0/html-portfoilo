import { json, SHIPPING, FREE_SHIPPING_FROM } from '../../lib/shared.js';

// GET /api/config : public settings the shop page needs.
export async function onRequestGet({ env }) {
  return json({
    clerkKey: env.CLERK_PUBLISHABLE_KEY || null,
    shipping: SHIPPING,
    freeShippingFrom: FREE_SHIPPING_FROM,
    gcash: env.GCASH_NUMBER || null,
    messenger: env.MESSENGER_URL || 'https://m.me/swidanevents',
    phone: env.STORE_PHONE || '+63 952 480 6832',
  });
}
