-- Swidan Store database (Neon Postgres, free plan)
-- Run once in the Neon SQL editor, then run seed.sql.

create table if not exists products (
  id          serial primary key,
  slug        text unique not null,
  name        text not null,
  price       integer not null,          -- pesos, whole numbers
  compare_at  integer,                   -- old price, optional
  short       text not null,             -- one line under the name
  details     text[] not null default '{}',
  images      text[] not null default '{}',  -- full URLs or /img/<key> (R2)
  category    text not null,
  active      boolean not null default true,
  sort        integer not null default 0,
  created_at  timestamptz not null default now()
);

create table if not exists orders (
  id          serial primary key,
  code        text unique not null,      -- e.g. SW-7K2Q9
  user_id     text,                      -- Clerk user id, null for guests
  name        text not null,
  email       text not null,
  phone       text not null,
  address     text not null,
  city        text not null,
  payment     text not null check (payment in ('cod','gcash')),
  note        text,
  gift_message text,
  discount_code text,
  discount    integer not null default 0,
  items       jsonb not null,            -- [{slug,name,price,qty}]
  subtotal    integer not null,
  shipping    integer not null,
  total       integer not null,
  status      text not null default 'new'
              check (status in ('new','paid','shipped','delivered','cancelled')),
  created_at  timestamptz not null default now()
);

create index if not exists orders_user_idx on orders(user_id);
create index if not exists orders_created_idx on orders(created_at desc);

create table if not exists discounts (
  code         text primary key,            -- stored in CAPITALS, e.g. SALAMAT10
  kind         text not null check (kind in ('percent','amount')),
  value        integer not null check (value > 0),   -- 10 = 10% or ₱10
  min_subtotal integer not null default 0,
  active       boolean not null default true,
  uses         integer not null default 0,
  created_at   timestamptz not null default now()
);

