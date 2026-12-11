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

-- ============================================================================
-- Privacy & consent upgrade (run once in the SQL Editor; safe to re-run)
-- ============================================================================
alter table public.leads add column if not exists age_group text check (age_group in ('18_or_above','under_18'));
alter table public.leads add column if not exists marketing_consent boolean not null default false;
alter table public.leads add column if not exists notice_version text;
alter table public.leads add column if not exists parental_status text
  check (parental_status in ('not_applicable','pending_callback','verified','failed'));

-- Consent ledger: one row per purpose per submission. Holds NO name, phone or email,
-- only the lead id, so it can be kept as evidence of consent even after a lead is erased.
create table if not exists public.consent_records (
  id uuid primary key default gen_random_uuid(),
  lead_id uuid,                                    -- no foreign key on purpose (see above)
  purpose text not null check (purpose in ('counselling','marketing')),
  status text not null check (status in ('granted','declined','withdrawn')),
  notice_version text not null,
  source text not null,                            -- e.g. 'website_enquiry_form', 'privacy_centre', 'whatsapp_stop'
  parental_status text check (parental_status in ('not_applicable','pending_callback','verified','failed')),
  created_at timestamptz not null default now(),   -- consent timestamp
  withdrawn_at timestamptz
);
alter table public.consent_records enable row level security;
create index if not exists consent_lead_idx on public.consent_records (lead_id);

-- Requests made through the Privacy Centre (access, correction, erasure, withdrawal, grievance...).
create table if not exists public.privacy_requests (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  request_type text not null check (request_type in ('access','correct','delete','withdraw_consent','unsubscribe_marketing','grievance','nominate')),
  on_behalf_of text not null check (on_behalf_of in ('self','child')),
  full_name text not null check (char_length(full_name) between 2 and 100),
  email text not null,
  phone text,
  details text,
  identity_verified boolean not null default false,  -- set to true by staff only after verification
  status text not null default 'received' check (status in ('received','verifying','in_progress','completed','rejected')),
  due_by timestamptz,                                -- staff-set deadline
  ip_hash text,
  notice_version text
);
alter table public.privacy_requests enable row level security;
create index if not exists privacy_req_ip_idx on public.privacy_requests (ip_hash, created_at desc);
