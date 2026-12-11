import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const handler = createRequire(import.meta.url)('../api/privacy-request.js');

const good = { type: 'access', on_behalf: 'self', name: 'Asha Patil', email: 'Asha@Example.com', phone: '', details: '', website: '', elapsed: 9000 };
const ok = (count = 0) => ({ ok: true, status: 200, headers: { get: () => `*/${count}` }, json: async () => ({}), text: async () => '' });

function run(body, { method = 'POST', env = {}, fetchImpl } = {}) {
  const saved = { ...process.env };
  Object.assign(process.env, { SUPABASE_URL: 'https://x.supabase.co', SUPABASE_SERVICE_ROLE_KEY: 'srv-secret', IP_SALT: 's' }, env);
  for (const k of Object.keys(env)) if (env[k] === undefined) delete process.env[k];
  const calls = [];
  global.fetch = async (url, opts) => { calls.push({ url: String(url), opts }); return fetchImpl ? fetchImpl(String(url), opts) : ok(); };
  const res = { headers: {}, setHeader(k, v) { this.headers[k] = v; }, status(c) { this.code = c; return this; }, json(o) { this.body = o; return this; } };
  return handler({ method, body, headers: { 'x-forwarded-for': '1.2.3.4' } }, res).then(() => { process.env = saved; return { res, calls }; });
}

test('rejects non-POST', async () => { assert.equal((await run(good, { method: 'GET' })).res.code, 405); });
test('honeypot stores nothing', async () => { const { res, calls } = await run({ ...good, website: 'x' }); assert.equal(res.code, 200); assert.equal(calls.length, 0); });
test('rejects too-fast submissions', async () => { assert.equal((await run({ ...good, elapsed: 100 })).res.code, 400); });
test('rejects unknown request type', async () => { assert.equal((await run({ ...good, type: 'hack' })).res.code, 400); });
test('rejects invalid email', async () => { assert.equal((await run({ ...good, email: 'x' })).res.code, 400); });
test('a grievance needs details', async () => { assert.equal((await run({ ...good, type: 'grievance' })).res.code, 400); });
test('500 (never a fake success) when the server is not configured', async () => { const { res } = await run(good, { env: { SUPABASE_URL: undefined } }); assert.equal(res.code, 500); });
test('500 (never a fake success) when the database insert fails', async () => {
  const { res } = await run(good, { fetchImpl: (u, o) => (o.method === 'POST' ? { ok: false, status: 500, text: async () => '', headers: { get: () => '' } } : ok()) });
  assert.equal(res.code, 500); assert.notEqual(res.body.ok, true);
});
test('429 after 5 requests from one IP in an hour', async () => { assert.equal((await run(good, { fetchImpl: () => ok(5) })).res.code, 429); });
test('saves a valid request, returns a reference, hashes the IP', async () => {
  const { res, calls } = await run({ ...good, type: 'delete', on_behalf: 'child' });
  assert.equal(res.code, 200); assert.equal(res.body.ok, true); assert.match(res.body.reference, /^[0-9a-f-]{36}$/);
  const row = JSON.parse(calls.find(c => c.opts.method === 'POST').opts.body);
  assert.equal(row.request_type, 'delete'); assert.equal(row.email, 'asha@example.com'); assert.match(row.ip_hash, /^[a-f0-9]{64}$/);
  assert.ok(!calls[1].opts.body.includes('1.2.3.4'));
});
