// Shared helpers for the serverless functions. Files starting with "_" are not exposed as routes.
const crypto = require('crypto');

// Bump when the Privacy Policy changes in a way that affects consent. Keep in step with scripts/privacy_content.py.
const NOTICE_VERSION = '1.0';

const clean = (v, max) => String(v ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, max);

function parseBody(req) {
  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch { b = {}; } }
  return b && typeof b === 'object' ? b : {};
}

// Prefer the platform-set client IP; fall back to the first X-Forwarded-For entry.
function clientIp(req) {
  const h = req.headers || {};
  return String(h['x-real-ip'] || String(h['x-forwarded-for'] || '').split(',')[0]).trim() || 'unknown';
}
const ipHash = (ip, salt) => crypto.createHash('sha256').update(ip + salt).digest('hex');

const dbHeaders = key => ({ apikey: key, Authorization: `Bearer ${key}` });

// How many rows in `table` carry this ip_hash in the last hour.
async function recentCount(url, key, table, hash) {
  const since = new Date(Date.now() - 3600 * 1000).toISOString();
  const q = await fetch(`${url}/rest/v1/${table}?select=id&ip_hash=eq.${hash}&created_at=gte.${since}`,
    { headers: { ...dbHeaders(key), Prefer: 'count=exact', Range: '0-0' } });
  return Number((q.headers.get('content-range') || '').split('/')[1] || 0);
}

async function insert(url, key, table, rows) {
  return fetch(`${url}/rest/v1/${table}`, {
    method: 'POST',
    headers: { ...dbHeaders(key), 'Content-Type': 'application/json', Prefer: 'return=minimal' },
    body: JSON.stringify(rows),
  });
}

async function verifyTurnstile(secret, token, ip) {
  const v = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ secret, response: String(token || ''), remoteip: ip }),
  }).then(r => r.json());
  return !!v.success;
}

async function sendEmail(subject, text, replyTo) {
  const { RESEND_API_KEY, NOTIFY_EMAIL, FROM_EMAIL } = process.env;
  if (!RESEND_API_KEY || !NOTIFY_EMAIL || !FROM_EMAIL) return;
  await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ from: FROM_EMAIL, to: NOTIFY_EMAIL, reply_to: replyTo, subject, text }),
  });
}

module.exports = { NOTICE_VERSION, clean, parseBody, clientIp, ipHash, dbHeaders, recentCount, insert, verifyTurnstile, sendEmail, crypto };
