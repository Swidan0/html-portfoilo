-- Upgrade 2 (Dec 2026): discount codes, gift messages, discounts on orders.
-- Safe to run more than once. New installs: schema.sql already includes this.

create table if not exists discounts (
  code         text primary key,            -- stored in CAPITALS, e.g. SALAMAT10
  kind         text not null check (kind in ('percent','amount')),
  value        integer not null check (value > 0),   -- 10 = 10% or ₱10
  min_subtotal integer not null default 0,
  active       boolean not null default true,
  uses         integer not null default 0,
  created_at   timestamptz not null default now()
);

alter table orders add column if not exists discount_code text;
alter table orders add column if not exists discount integer not null default 0;
alter table orders add column if not exists gift_message text;
