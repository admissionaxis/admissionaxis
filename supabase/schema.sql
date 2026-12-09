-- Run this once in Supabase: SQL Editor > New query > Run
create table if not exists public.leads (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  full_name text not null check (char_length(full_name) between 2 and 100),
  phone text not null,
  email text not null,
  education_level text not null,
  audience_type text not null check (audience_type in ('Student','Parent','Working Professional')),
  preferred_course text,
  service_required text not null,
  message text,
  consent boolean not null check (consent),  -- the API only saves enquiries where the visitor ticked consent
  ip_hash text,
  user_agent text,
  status text not null default 'new' check (status in ('new','contacted','qualified','closed'))
);

-- Lock the table down: with RLS on and NO policies, the public (anon) key
-- can neither read nor write leads. Only the server (service role key) can insert.
alter table public.leads enable row level security;

create index if not exists leads_created_idx on public.leads (created_at desc);
create index if not exists leads_ip_idx on public.leads (ip_hash, created_at desc);
