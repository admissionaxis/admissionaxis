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
