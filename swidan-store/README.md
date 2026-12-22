# Swidan Store: your own free online shop

The idea from the Revoply AI reel: a complete website with a database, customer login,
emails and photo storage for **$0 a month**, using five free plans.

| Job | Free tool | What it does here |
|---|---|---|
| Website + server | **Cloudflare Pages** | Hosts the shop and runs the small server code in `functions/` |
| Database | **Neon** (Postgres) | Keeps products and orders |
| Login | **Clerk** | Customer accounts ("My orders") and your owner page |
| Emails | **Resend** | Sends the order confirmation to the buyer and a "new order" email to you |
| Photos | **Cloudflare R2** | Stores product photos you upload from the owner page |

Only a custom domain (e.g. swidan.shop) costs money. Without one the shop lives at
`swidan-store.pages.dev` for free.

## What customers can do
- Browse, **search** and **filter by category**; "You may also like" on each product; sticky Add-to-cart bar on phones.
- Check out with **Cash on delivery** or **GCash** (₱99 shipping, free from ₱1,500 before discounts).
- Use a **discount code** and add a **gift message** (printed on a card by you).
- Get an email receipt, **track the order** with code + email (no account needed), or sign in to see all orders.
- Read the FAQ, see a top announcement bar (`ANNOUNCEMENT` variable), and tap the Messenger **Chat** button.

## What you can do (`/admin.html`)
See every order with phone, address, gift message and discount; mark it paid / shipped / delivered / cancelled;
**download all orders as CSV** (opens in Excel/Sheets); add or edit products and upload photos;
create and switch off **discount codes** (percent or pesos off, optional minimum order).

## Setup (about 30 minutes, only you can do the sign-ups)

1. **Neon**: sign up at neon.com → create project "swidan-store" (region Singapore).
   Open *SQL Editor*, paste and run `db/schema.sql`, then `db/seed.sql`.
   (Already set up before the upgrade? Just run `db/002-upgrade.sql`.)
   Copy the **connection string** (starts with `postgresql://`).
2. **Resend**: sign up at resend.com → *API Keys* → create one. Until you verify a domain,
   Resend only delivers to your own email, so verify a domain when you buy one.
3. **Clerk**: sign up at clerk.com → create application "Swidan Store" (Email + Google sign-in).
   Copy the **Publishable key** and **Secret key**. In *Sessions → Customize session token*
   add: `{"email": "{{user.primary_email_address}}"}` (this is how the owner page knows it's you).
4. **Cloudflare**: sign up at dash.cloudflare.com →
   *R2* → create bucket `swidan-store-images` (R2 asks for a card even on the free plan) →
   *Workers & Pages → Create → Pages → Connect to Git* → pick this repository,
   root directory `swidan-store`, build command `npm install`, output directory `public`.
   Then *Settings → Bindings*: add R2 bucket `IMAGES` = `swidan-store-images`.
5. In Cloudflare Pages *Settings → Variables and secrets* add:

| Name | Value |
|---|---|
| `DATABASE_URL` | Neon connection string |
| `CLERK_PUBLISHABLE_KEY` | from Clerk |
| `CLERK_SECRET_KEY` | from Clerk (mark as secret) |
| `RESEND_API_KEY` | from Resend (mark as secret) |
| `OWNER_EMAIL` | where new-order emails go |
| `ADMIN_EMAILS` | your login email(s), comma separated |
| `EMAIL_FROM` | `Swidan Store <orders@your-domain>` once a domain is verified |
| `GCASH_NUMBER` | the GCash number customers pay to |
| `ANNOUNCEMENT` | optional top-bar text; set it to an empty value to hide the bar |

6. Redeploy. Open the site, place a test order, then open `/admin.html` and sign in.

## Files
- `public/` the shop (`index.html`, `app.js`, `style.css`) and owner page (`admin.html`, `admin.js`).
  `products.json` is only used when no server is connected (preview).
- `functions/api/` server: products, orders, config, and owner-only `admin/*`.
- `functions/img/` serves photos from R2.
- `lib/shared.js` database, login check, email helper. Prices are always read from the database,
  so a customer can't change them in the browser.
- `db/` database tables and the 4 starting products.

Local test: `npm install && npx wrangler pages dev public` (with a `.dev.vars` file holding the variables above;
never commit it).
