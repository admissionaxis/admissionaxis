-- Handy queries. Run in Supabase > SQL Editor.

-- New leads, newest first
select created_at, full_name, phone, email, audience_type, service_required, preferred_course, message
from public.leads where status = 'new' order by created_at desc;

-- Mark a lead as contacted
-- update public.leads set status = 'contacted' where id = 'PASTE-LEAD-ID';

-- Leads per service
select service_required, count(*) from public.leads group by 1 order by 2 desc;

-- Leads per audience type, last 30 days
select audience_type, count(*) from public.leads
where created_at > now() - interval '30 days' group by 1;

-- Export: run any select above, then use "Download CSV" in the results panel.

-- ---- Privacy requests (Privacy Centre) ----
-- Open requests, oldest first. Verify identity BEFORE disclosing or deleting anything.
select id, created_at, request_type, on_behalf_of, full_name, email, phone, status, identity_verified
from public.privacy_requests where status in ('received','verifying','in_progress') order by created_at;

-- After verifying the person (e.g. call-back on the number they gave us on the original enquiry):
-- update public.privacy_requests set identity_verified = true, status = 'in_progress' where id = 'PASTE-ID';

-- Withdraw marketing consent for a lead and keep an evidence row (no personal data in the ledger):
-- update public.leads set marketing_consent = false where id = 'PASTE-LEAD-ID';
-- insert into public.consent_records (lead_id, purpose, status, notice_version, source, withdrawn_at)
--   values ('PASTE-LEAD-ID', 'marketing', 'withdrawn', '1.0', 'privacy_centre', now());

-- Under-18 enquiries awaiting the parent/guardian call-back:
select id, created_at, full_name, phone from public.leads where parental_status = 'pending_callback' order by created_at;
