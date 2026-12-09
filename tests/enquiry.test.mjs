import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const handler = createRequire(import.meta.url)('../api/enquiry.js');

const good = { name: 'Asha Patil', phone: '+91 98765 43210', email: 'Asha@Example.com', audience: 'Student',
  education: 'Class 11–12', service: 'College Admissions', course: 'MBA', message: 'Hi', website: '', consent: true, elapsed: 9000 };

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

test('500 when the database insert fails', async () => {
  const { res } = await run(good, { fetchImpl: (u, o) => (o.method === 'POST' ? { ok: false, status: 500, text: async () => 'boom', headers: { get: () => '' } } : ok()) });
  assert.equal(res.code, 500);
});
