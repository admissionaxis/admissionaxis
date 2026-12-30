import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const handler = createRequire(import.meta.url)('../api/enquiry.js');

const good = { name: 'Asha Patil', phone: '+91 98765 43210', email: 'Asha@Example.com', audience: 'Student',
  education: 'Class 11–12', service: 'College Admissions', course: 'MBA', message: 'Hi', website: '', consent: true, elapsed: 9000, age_group: '18_or_above', marketing: false };

function run(body, { method = 'POST', env = {}, fetchImpl } = {}) {
  const saved = { ...process.env };
  Object.assign(process.env, { SUPABASE_URL: 'https://x.supabase.co', SUPABASE_SERVICE_ROLE_KEY: 'srv-secret', IP_SALT: 's' }, env);
  for (const k of Object.keys(env)) if (env[k] === undefined) delete process.env[k];
  const calls = [];
  global.fetch = async (url, opts) => { calls.push({ url: String(url), opts }); return fetchImpl ? fetchImpl(String(url), opts) : ok(); };
  const res = { headers: {}, setHeader(k, v) { this.headers[k] = v; }, status(c) { this.code = c; return this; }, json(o) { this.body = o; return this; } };
  const req = { method, body, headers: { 'x-forwarded-for': '1.2.3.4', 'user-agent': 'test' } };
  return handler(req, res).then(() => { process.env = saved; return { res, calls }; });
}
const ok = (count = 0) => ({ ok: true, status: 200, headers: { get: () => `*/${count}` }, json: async () => ({}), text: async () => '' });

test('rejects non-POST', async () => { const { res } = await run(good, { method: 'GET' }); assert.equal(res.code, 405); });
test('honeypot pretends success and stores nothing', async () => { const { res, calls } = await run({ ...good, website: 'spam.com' }); assert.equal(res.code, 200); assert.equal(calls.length, 0); });
test('random-looking bot text is dropped quietly and not stored', async () => {
  const bot = { ...good, name: 'MONjXYArwYNeHKMnaKO', course: 'xOJUFfRXmPgWzjDEBgTclWX', message: 'ZRYspzxThZIxULmqbZx', email: 'noahc.r.aw.fo.rd.r.o.q.ak.zn.v2@gmail.com' };
  const { res, calls } = await run(bot); assert.equal(res.code, 200); assert.equal(calls.length, 0);
});
test('a dot-padded Gmail address alone is dropped', async () => {
  const { res, calls } = await run({ ...good, email: 'a.b.c.d.e.f.g@gmail.com' }); assert.equal(res.code, 200); assert.equal(calls.length, 0);
});
test('real names and messages with capitals still go through', async () => {
  const names = ['Asha Patil', 'McDonald', 'Prathamesh', 'Rohit Jagtap', 'Anne-Marie DeSouza', 'PRathamesh'];
  for (const name of names) { const { res, calls } = await run({ ...good, name, message: 'Please call me after 5 pm' }); assert.equal(res.code, 200, name); assert.ok(calls.length > 0, name + ' was dropped'); }
});
test('rejects forms submitted too fast', async () => { const { res } = await run({ ...good, elapsed: 500 }); assert.equal(res.code, 400); });
test('rejects invalid email', async () => { const { res } = await run({ ...good, email: 'nope' }); assert.equal(res.code, 400); });
test('rejects invalid phone', async () => { const { res } = await run({ ...good, phone: '123' }); assert.equal(res.code, 400); });
test('rejects unknown audience type', async () => { const { res } = await run({ ...good, audience: 'Hacker' }); assert.equal(res.code, 400); });
test('500 when server env is missing', async () => { const { res } = await run(good, { env: { SUPABASE_URL: undefined } }); assert.equal(res.code, 500); });
test('500 when IP_SALT is missing', async () => { const { res, calls } = await run(good, { env: { IP_SALT: undefined } }); assert.equal(res.code, 500); assert.equal(calls.length, 0); });
test('rejects enquiries without consent', async () => { const { res, calls } = await run({ ...good, consent: false }); assert.equal(res.code, 400); assert.equal(calls.length, 0); });
test('429 after 5 enquiries from one IP in an hour', async () => { const { res } = await run(good, { fetchImpl: () => ok(5) }); assert.equal(res.code, 429); });

test('saves a valid lead, hashes the IP, never leaks the key', async () => {
  const { res, calls } = await run(good);
  assert.equal(res.code, 200); assert.deepEqual(res.body, { ok: true });
  const ins = calls.find(c => c.opts.method === 'POST');
  assert.ok(ins.url.endsWith('/rest/v1/leads'));
  const row = JSON.parse(ins.opts.body);
  assert.equal(row.email, 'asha@example.com');
  assert.equal(row.consent, true);
  assert.match(row.ip_hash, /^[a-f0-9]{64}$/);
  assert.ok(!ins.opts.body.includes('1.2.3.4'));
  assert.ok(!JSON.stringify(res.body).includes('srv-secret'));
});

test('sends email notification when configured', async () => {
  const env = { RESEND_API_KEY: 're_x', NOTIFY_EMAIL: 'me@x.com', FROM_EMAIL: 'leads@x.com' };
  const { res, calls } = await run(good, { env });
  assert.equal(res.code, 200); assert.ok(calls.some(c => c.url.includes('api.resend.com')));
});

test('a failing email never fails the visitor request', async () => {
  const env = { RESEND_API_KEY: 're_x', NOTIFY_EMAIL: 'me@x.com', FROM_EMAIL: 'leads@x.com' };
  const { res } = await run(good, { env, fetchImpl: u => { if (u.includes('resend')) throw new Error('down'); return ok(); } });
  assert.equal(res.code, 200);
});

test('a Resend rejection is logged without personal data and never fails the visitor', async () => {
  const env = { RESEND_API_KEY: 're_x', NOTIFY_EMAIL: 'me@x.com', FROM_EMAIL: 'leads@x.com' };
  const logged = []; const orig = console.error; console.error = (...a) => logged.push(a.join(' '));
  let r;
  try { r = await run(good, { env, fetchImpl: u => (u.includes('resend') ? { ok: false, status: 403, json: async () => ({ name: 'validation_error' }) } : ok()) }); }
  finally { console.error = orig; }
  assert.equal(r.res.code, 200);
  const line = logged.find(l => l.includes('rejected by Resend'));
  assert.ok(line && line.includes('403') && line.includes('validation_error'));
  assert.ok(!line.includes(good.email) && !line.includes(good.name));
});

test('500 when the database insert fails', async () => {
  const { res } = await run(good, { fetchImpl: (u, o) => (o.method === 'POST' ? { ok: false, status: 500, text: async () => 'boom', headers: { get: () => '' } } : ok()) });
  assert.equal(res.code, 500);
});

test('rejects a missing or unknown age group', async () => { const { res } = await run({ ...good, age_group: undefined }); assert.equal(res.code, 400); });
test('under-18 enquiry must come from a guardian who is a Parent', async () => {
  let r = await run({ ...good, age_group: 'under_18', audience: 'Parent', guardian: false }); assert.equal(r.res.code, 400); assert.equal(r.calls.length, 0);
  r = await run({ ...good, age_group: 'under_18', audience: 'Student', guardian: true }); assert.equal(r.res.code, 400); assert.equal(r.calls.length, 0);
});
test('under-18 enquiry from a guardian is saved as pending call-back', async () => {
  const { res, calls } = await run({ ...good, age_group: 'under_18', audience: 'Parent', guardian: true });
  assert.equal(res.code, 200);
  const row = JSON.parse(calls.find(c => c.url.endsWith('/rest/v1/leads')).opts.body);
  assert.equal(row.parental_status, 'pending_callback'); assert.equal(row.age_group, 'under_18');
});
test('marketing consent is stored only when ticked, and is never assumed', async () => {
  let r = await run(good);
  assert.equal(JSON.parse(r.calls.find(c => c.url.endsWith('/rest/v1/leads')).opts.body).marketing_consent, false);
  r = await run({ ...good, marketing: true });
  assert.equal(JSON.parse(r.calls.find(c => c.url.endsWith('/rest/v1/leads')).opts.body).marketing_consent, true);
});
test('writes a consent ledger with no personal data', async () => {
  const { calls } = await run({ ...good, marketing: true });
  const led = calls.find(c => c.url.endsWith('/rest/v1/consent_records'));
  const rows = JSON.parse(led.opts.body);
  assert.deepEqual(rows.map(r => [r.purpose, r.status]), [['counselling', 'granted'], ['marketing', 'granted']]);
  assert.equal(rows[0].notice_version, '1.0'); assert.equal(rows[0].source, 'website_enquiry_form');
  assert.ok(!led.opts.body.includes('Asha') && !led.opts.body.includes('example.com'));
});
test('a failing consent ledger does not lose the saved lead', async () => {
  const { res } = await run(good, { fetchImpl: u => (u.endsWith('consent_records') ? { ok: false, status: 500, text: async () => '', headers: { get: () => '' } } : ok()) });
  assert.equal(res.code, 200);
});
