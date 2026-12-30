// Vercel serverless function: POST /api/enquiry
// All secrets live in Vercel environment variables, never in the frontend.
const crypto = require('crypto');
const L = require('./_lib');
const { NOTICE_VERSION, insert } = L;

const EDU = ['Class 10 or below', 'Class 11–12', 'Diploma', 'Undergraduate', 'Postgraduate', 'Working professional', 'Other'];
const AUD = ['Student', 'Parent', 'Working Professional'];
const SVC = ['Career Counselling', 'College Admissions', 'Both', 'Not sure yet'];

/* Spam filter for scripted submissions. Bots send random strings such as "MONjXYArwYNeHKMnaKO" in the name,
   course and message, and use Gmail addresses padded with dots. Real names and sentences do not look like that. */
const looksRandom = (v) => {
  const t = String(v ?? '').trim();
  if (t.length < 10 || /[\s.,'-]/.test(t)) return false;           // real text has spaces or punctuation
  const innerCaps = (t.slice(1).match(/[A-Z]/g) || []).length;
  return /^[A-Za-z]+$/.test(t) && innerCaps >= 3;                   // letters only, with 3+ capitals inside the word
};
const dotPaddedGmail = (e) => /@(gmail|googlemail)\.com$/i.test(e) && (String(e).split('@')[0].match(/\./g) || []).length >= 5;

const clean = (v, max) => String(v ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);

// Optional: email you when a lead arrives (set RESEND_API_KEY, NOTIFY_EMAIL, FROM_EMAIL).
async function notify(lead) {
  const { RESEND_API_KEY, NOTIFY_EMAIL, FROM_EMAIL } = process.env;
  if (!RESEND_API_KEY || !NOTIFY_EMAIL || !FROM_EMAIL) return;
  const text = [
    `New enquiry: ${lead.full_name}`,
    `Phone: ${lead.phone}`,
    `Email: ${lead.email}`,
    `I am a: ${lead.audience_type}`,
    `Education: ${lead.education_level}`,
    `Service: ${lead.service_required}`,
    `Age group: ${lead.age_group}${lead.parental_status === 'pending_callback' ? ' (PARENT/GUARDIAN CALL-BACK REQUIRED BEFORE ANY FURTHER PROCESSING)' : ''}`,
    `Marketing consent: ${lead.marketing_consent ? 'yes' : 'no'}`,
    `Course: ${lead.preferred_course || '-'}`,
    `Message: ${lead.message || '-'}`,
  ].join('\n');
  return L.sendEmail(`New lead: ${lead.full_name} (${lead.service_required})`, text, lead.email);
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch { b = {}; } }
  b = b || {};

  // Spam protection 1: honeypot. Bots fill the hidden field; pretend success.
  if (b.website) { console.warn('Enquiry not saved: honeypot field was filled'); return res.status(200).json({ ok: true }); }
  // Spam protection 2: submitted faster than a human can fill the form.
  if (!(Number(b.elapsed) >= 2500)) { console.warn('Enquiry rejected: submitted too fast'); return res.status(400).json({ error: 'Please try again.' }); }
  // Spam protection 3: random-looking text or a dot-padded Gmail address. Pretend success so bots do not adapt.
  if (looksRandom(b.name) || looksRandom(b.course) || looksRandom(b.message) || dotPaddedGmail(b.email)) {
    console.warn('Enquiry not saved: looked like scripted spam'); return res.status(200).json({ ok: true });
  }
  // The visitor must tick the consent box; we store that they did.
  if (b.consent !== true) { console.warn('Enquiry rejected: consent missing'); return res.status(400).json({ error: 'Please agree to be contacted.' }); }

  // Age and guardian rules. Under-18 enquiries must come from a parent/guardian: we collect no child
  // details directly, and a call-back to the guardian is required before we process anything further.
  const minor = b.age_group === 'under_18';
  if (b.age_group !== '18_or_above' && !minor) return res.status(400).json({ error: 'Invalid form data.' });
  if (minor && (b.guardian !== true || b.audience !== 'Parent')) {
    return res.status(400).json({ error: 'A parent or guardian must submit this enquiry.' });
  }

  const lead = {
    id: crypto.randomUUID(),
    age_group: b.age_group,
    marketing_consent: b.marketing === true,
    notice_version: NOTICE_VERSION,
    parental_status: minor ? 'pending_callback' : 'not_applicable',
    full_name: clean(b.name, 100),
    phone: clean(b.phone, 20),
    email: clean(b.email, 120).toLowerCase(),
    education_level: clean(b.education, 40),
    audience_type: clean(b.audience, 30),
    preferred_course: clean(b.course, 120) || null,
    service_required: clean(b.service, 40),
    message: clean(b.message, 1000) || null,
    consent: true,
  };

  // Server-side validation (never trust the browser).
  const bad =
    lead.full_name.length < 2 ||
    !/^\+?[0-9\s-]{10,15}$/.test(lead.phone) ||
    !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(lead.email) ||
    !EDU.includes(lead.education_level) ||
    !AUD.includes(lead.audience_type) ||
    !SVC.includes(lead.service_required);
  if (bad) { console.warn('Enquiry rejected: field validation failed'); return res.status(400).json({ error: 'Invalid form data.' }); }

  const { SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, IP_SALT, TURNSTILE_SECRET } = process.env;
  // Fail closed: without a secret salt the stored IP hashes could be reversed.
  if (!SUPABASE_URL || !SUPABASE_SERVICE_ROLE_KEY || !IP_SALT) {
    console.error('Missing SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY or IP_SALT');
    return res.status(500).json({ error: 'Server not configured.' });
  }

  // Prefer the platform-set client IP; fall back to the first X-Forwarded-For entry.
  const hdr = req.headers || {};
  const ip = String(hdr['x-real-ip'] || String(hdr['x-forwarded-for'] || '').split(',')[0]).trim() || 'unknown';
  lead.ip_hash = crypto.createHash('sha256').update(ip + IP_SALT).digest('hex');
  lead.user_agent = clean(req.headers && req.headers['user-agent'], 200);

  // Spam protection 4 (optional): Cloudflare Turnstile.
  if (TURNSTILE_SECRET) {
    try {
      const v = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams({ secret: TURNSTILE_SECRET, response: String(b.turnstileToken || ''), remoteip: ip }),
      }).then(r => r.json());
      if (!v.success) return res.status(400).json({ error: 'Verification failed.' });
    } catch { return res.status(502).json({ error: 'Verification unavailable.' }); }
  }

  const H = { apikey: SUPABASE_SERVICE_ROLE_KEY, Authorization: `Bearer ${SUPABASE_SERVICE_ROLE_KEY}` };

  try {
    // Spam protection 4: max 5 enquiries per IP per hour.
    const since = new Date(Date.now() - 3600 * 1000).toISOString();
    const q = await fetch(
      `${SUPABASE_URL}/rest/v1/leads?select=id&ip_hash=eq.${lead.ip_hash}&created_at=gte.${since}`,
      { headers: { ...H, Prefer: 'count=exact', Range: '0-0' } }
    );
    const total = Number((q.headers.get('content-range') || '').split('/')[1] || 0);
    if (total >= 5) { console.warn('Enquiry rejected: rate limit'); return res.status(429).json({ error: 'Too many requests.' }); }

    const ins = await insert(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, 'leads', lead);
    if (!ins.ok) { console.error('Supabase insert failed', ins.status, await ins.text()); return res.status(500).json({ error: 'Could not save.' }); }

    // Consent ledger (no personal data, only the lead id). A ledger failure is logged; the lead row
    // itself also carries consent, marketing_consent and notice_version.
    try {
      const base = { lead_id: lead.id, notice_version: NOTICE_VERSION, source: 'website_enquiry_form', parental_status: lead.parental_status };
      const led = await insert(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, 'consent_records', [
        { ...base, purpose: 'counselling', status: 'granted' },
        { ...base, purpose: 'marketing', status: lead.marketing_consent ? 'granted' : 'declined' },
      ]);
      if (!led.ok) console.error('Consent ledger insert failed', led.status);
    } catch (e) { console.error('Consent ledger error', e.message); }

    // The lead is saved. A failed email must never fail the visitor's request.
    try { await notify(lead); } catch (e) { console.error("Notification failed", e.message); }
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error(e);
    return res.status(500).json({ error: 'Server error.' });
  }
};
