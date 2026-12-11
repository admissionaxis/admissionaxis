// Vercel serverless function: GET /api/callback
// Step 2 of the GitHub sign-in for /admin. GitHub sends the editor back here with a one-time code;
// we swap it for an access token and hand the token ONLY to the /admin window on this site.
// The token is never stored or logged.
const SITE = 'https://admissionaxis.com';

function page(res, status, message, token) {
  res.status(status).setHeader('Content-Type', 'text/html; charset=utf-8');
  const payload = token
    ? 'authorization:github:success:' + JSON.stringify({ token, provider: 'github' })
    : 'authorization:github:error:' + JSON.stringify({ message });
  // "<" is escaped so a value can never end the script tag.
  const safe = JSON.stringify(payload).replace(/</g, '\\u003c');
  res.send('<!doctype html><meta charset="utf-8"><title>Signing in</title><p>' + (token ? 'Signed in. You can close this window.' : 'Sign-in failed. Close this window and try again.') + '</p><script>(function(){' +
    'var msg=' + safe + ';var site=' + JSON.stringify(SITE) + ';' +
    'function send(e){if(e.origin!==site)return;window.opener.postMessage(msg,e.origin);}' +
    'window.addEventListener("message",send,false);' +
    'if(window.opener){window.opener.postMessage("authorizing:github",site);}' +
    '})();</script>');
}

function cookie(req, name) {
  const m = (req.headers.cookie || '').split(/;\s*/).map(c => c.split('=')).find(c => c[0] === name);
  return m ? m[1] : '';
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('Set-Cookie', 'aa_oauth_state=; HttpOnly; Secure; SameSite=Lax; Path=/api; Max-Age=0');
  if (req.method !== 'GET') return res.status(405).end();
  const id = process.env.GITHUB_CLIENT_ID, secret = process.env.GITHUB_CLIENT_SECRET;
  if (!id || !secret) return page(res, 503, 'Content manager is not set up.');
  const q = req.query || {};
  const expected = cookie(req, 'aa_oauth_state');
  if (!q.code || !q.state || !expected || String(q.state) !== expected) return page(res, 400, 'Invalid sign-in request.');
  try {
    const r = await fetch('https://github.com/login/oauth/access_token', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ client_id: id, client_secret: secret, code: String(q.code), redirect_uri: SITE + '/api/callback' }),
    });
    const j = await r.json();
    if (!j.access_token) return page(res, 401, 'GitHub did not approve the sign-in.');
    return page(res, 200, '', j.access_token);
  } catch (e) {
    return page(res, 502, 'Could not reach GitHub.');
  }
};
