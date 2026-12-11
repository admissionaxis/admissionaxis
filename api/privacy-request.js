// Vercel serverless function: POST /api/privacy-request
// Records a Privacy Centre request (access, correction, erasure, consent withdrawal, grievance...).
// It NEVER discloses or deletes anything itself: staff verify identity first (see docs).
const L = require('./_lib');

const TYPES = ['access', 'correct', 'delete', 'withdraw_consent', 'unsubscribe_marketing', 'grievance', 'nominate'];
const LABEL = { access: 'Access my information', correct: 'Correct my information', delete: 'Delete my information',
  withdraw_consent: 'Withdraw my consent', unsubscribe_marketing: 'Unsubscribe from marketing', grievance: 'Privacy grievance', nominate: 'Nominate a person' };

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });
  const b = L.parseBody(req);

  if (b.website) return res.status(200).json({ ok: true });               // honeypot
  if (!(Number(b.elapsed) >= 2500)) return res.status(400).json({ error: 'Please try again.' });

  const row = {
    id: L.crypto.randomUUID(),
    request_type: L.clean(b.type, 30),
    on_behalf_of: L.clean(b.on_behalf, 10),
    full_name: L.clean(b.name, 100),
    email: L.clean(b.email, 120).toLowerCase(),
    phone: L.clean(b.phone, 20) || null,
    details: L.clean(b.details, 2000) || null,
    notice_version: L.NOTICE_VERSION,
  };
  const bad =
    !TYPES.includes(row.request_type) ||
    !['self', 'child'].includes(row.on_behalf_of) ||
    row.full_name.length < 2 ||
    !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(row.email) ||
    (row.phone && !/^\+?[0-9\s-]{10,15}$/.test(row.phone)) ||
    (['grievance', 'nominate'].includes(row.request_type) && !row.details);
  if (bad) return res.status(400).json({ error: 'Invalid form data.' });

  const { SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, IP_SALT, TURNSTILE_SECRET } = process.env;
  if (!SUPABASE_URL || !SUPABASE_SERVICE_ROLE_KEY || !IP_SALT) {
    console.error('Missing SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY or IP_SALT');
    return res.status(500).json({ error: 'Server not configured.' });
  }
  const ip = L.clientIp(req);
  row.ip_hash = L.ipHash(ip, IP_SALT);

  if (TURNSTILE_SECRET) {
    try { if (!(await L.verifyTurnstile(TURNSTILE_SECRET, b.turnstileToken, ip))) return res.status(400).json({ error: 'Verification failed.' }); }
    catch { return res.status(502).json({ error: 'Verification unavailable.' }); }
  }

  try {
    if ((await L.recentCount(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, 'privacy_requests', row.ip_hash)) >= 5) return res.status(429).json({ error: 'Too many requests.' });
    const ins = await L.insert(SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, 'privacy_requests', row);
    if (!ins.ok) { console.error('Supabase insert failed', ins.status, await ins.text()); return res.status(500).json({ error: 'Could not save.' }); }

    // Only a saved request is reported as received. A failed email never fails the request.
    try { await L.sendEmail(`Privacy request: ${LABEL[row.request_type]}`, `Reference: ${row.id}\nType: ${LABEL[row.request_type]}\nOn behalf of: ${row.on_behalf_of}\nName: ${row.full_name}\nEmail: ${row.email}\nPhone: ${row.phone || '-'}\nDetails: ${row.details || '-'}\n\nVerify identity before disclosing or deleting anything.`, row.email); }
    catch (e) { console.error('Notification failed', e.message); }
    return res.status(200).json({ ok: true, reference: row.id });
  } catch (e) {
    console.error(e);
    return res.status(500).json({ error: 'Server error.' });
  }
};
