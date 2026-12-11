import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const auth = require('../api/auth.js');
const callback = require('../api/callback.js');

function mkRes() {
  const r = { headers: {}, statusCode: 200, body: '', redirectedTo: null };
  r.setHeader = (k, v) => { r.headers[k.toLowerCase()] = v; return r; };
  r.status = (c) => { r.statusCode = c; return r; };
  r.send = (b) => { r.body = b; return r; };
  r.end = () => r;
  r.redirect = (c, u) => { r.statusCode = c; r.redirectedTo = u; return r; };
  return r;
}
const env = (o) => { for (const k of ['GITHUB_CLIENT_ID', 'GITHUB_CLIENT_SECRET']) delete process.env[k]; Object.assign(process.env, o); };

test('auth: refuses when not configured', () => {
  env({}); const r = mkRes(); auth({ method: 'GET' }, r);
  assert.equal(r.statusCode, 503);
});
test('auth: redirects to GitHub with a state cookie and no secret', () => {
  env({ GITHUB_CLIENT_ID: 'abc', GITHUB_CLIENT_SECRET: 'shh' });
  const r = mkRes(); auth({ method: 'GET' }, r);
  assert.equal(r.statusCode, 302);
  assert.match(r.redirectedTo, /^https:\/\/github\.com\/login\/oauth\/authorize\?/);
  assert.ok(!r.redirectedTo.includes('shh'));
  const state = new URL(r.redirectedTo).searchParams.get('state');
  assert.ok(state.length >= 32);
  assert.match(r.headers['set-cookie'], new RegExp('aa_oauth_state=' + state));
  assert.match(r.headers['set-cookie'], /HttpOnly; Secure; SameSite=Lax/);
});
test('auth: only GET', () => {
  env({ GITHUB_CLIENT_ID: 'abc', GITHUB_CLIENT_SECRET: 'shh' });
  const r = mkRes(); auth({ method: 'POST' }, r); assert.equal(r.statusCode, 405);
});
test('callback: rejects a missing or mismatched state (CSRF)', async () => {
  env({ GITHUB_CLIENT_ID: 'abc', GITHUB_CLIENT_SECRET: 'shh' });
  const r1 = mkRes(); await callback({ method: 'GET', query: { code: 'c', state: 's' }, headers: {} }, r1);
  assert.equal(r1.statusCode, 400);
  const r2 = mkRes(); await callback({ method: 'GET', query: { code: 'c', state: 's' }, headers: { cookie: 'aa_oauth_state=other' } }, r2);
  assert.equal(r2.statusCode, 400);
  assert.ok(!/authorization:github:success/.test(r2.body));
});
test('callback: success posts the token only to the site origin', async () => {
  env({ GITHUB_CLIENT_ID: 'abc', GITHUB_CLIENT_SECRET: 'shh' });
  const real = globalThis.fetch;
  globalThis.fetch = async () => ({ json: async () => ({ access_token: 'tok_</script>' }) });
  try {
    const r = mkRes(); await callback({ method: 'GET', query: { code: 'c', state: 's' }, headers: { cookie: 'aa_oauth_state=s' } }, r);
    assert.equal(r.statusCode, 200);
    assert.match(r.body, /authorization:github:success/);
    assert.ok(r.body.includes('e.origin!==site'));
    assert.ok(!/<\/script>[^<]*<\/script>/.test(r.body.replace(/<\/script>$/, '')), 'token cannot break out of the script tag');
    assert.match(r.headers['set-cookie'], /Max-Age=0/);
  } finally { globalThis.fetch = real; }
});
test('callback: GitHub refusal shows an error and no token', async () => {
  env({ GITHUB_CLIENT_ID: 'abc', GITHUB_CLIENT_SECRET: 'shh' });
  const real = globalThis.fetch;
  globalThis.fetch = async () => ({ json: async () => ({ error: 'bad_verification_code' }) });
  try {
    const r = mkRes(); await callback({ method: 'GET', query: { code: 'c', state: 's' }, headers: { cookie: 'aa_oauth_state=s' } }, r);
    assert.equal(r.statusCode, 401);
    assert.match(r.body, /authorization:github:error/);
  } finally { globalThis.fetch = real; }
});
