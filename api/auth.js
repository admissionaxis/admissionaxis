// Vercel serverless function: GET /api/auth
// Step 1 of the GitHub sign-in for the /admin content manager (Decap CMS).
// Sends the editor to GitHub to approve access. It stores nothing and exposes no secrets.
// Needs env vars: GITHUB_CLIENT_ID, GITHUB_CLIENT_SECRET (see docs/CMS_SETUP.md).
const crypto = require('crypto');

const SITE = 'https://admissionaxis.com';

module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'GET') return res.status(405).end();
  const clientId = process.env.GITHUB_CLIENT_ID;
  if (!clientId || !process.env.GITHUB_CLIENT_SECRET) {
    return res.status(503).send('The content manager is not set up yet. See docs/CMS_SETUP.md.');
  }
  // Random value we get back from GitHub; stops someone else's login being pushed into this browser (CSRF).
  const state = crypto.randomBytes(16).toString('hex');
  res.setHeader('Set-Cookie', 'aa_oauth_state=' + state + '; HttpOnly; Secure; SameSite=Lax; Path=/api; Max-Age=600');
  const url = 'https://github.com/login/oauth/authorize?' + new URLSearchParams({
    client_id: clientId,
    redirect_uri: SITE + '/api/callback',
    scope: 'public_repo',   // the repository is public; use 'repo' only if it ever becomes private
    state,
  }).toString();
  res.redirect(302, url);
};
