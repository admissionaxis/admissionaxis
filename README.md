# Admission Axis: website + lead backend

```
index.html              the 5-page website (hash routes: #home #about #career #admissions #contact)
guides/                 14 SEO guide pages (/guides/cat/, /guides/neet-ug/ …), a hub at /guides/ and guide.css
privacy-policy/         Privacy Policy & Data Protection (/privacy-policy); /privacy redirects here
privacy-centre/         Privacy Centre: rights requests and cookie preferences (/privacy-centre)
site.webmanifest        home-screen app settings for Android and Samsung phones
404.html                branded "page not found" page (Vercel serves it automatically)
assets/tailwind.css     pre-built Tailwind CSS (no CDN script; see Notes)
content/                guides, exam dates, counsellors, reviews and home text as JSON (edited in /admin)
admin/                  content manager (Decap CMS) at /admin; setup in docs/CMS_SETUP.md
scripts/                build_guides.py + content_loader.py + cms_fill.py + privacy_content.py: Vercel runs
                        `python3 scripts/build_guides.py` on every deploy to regenerate pages from content/
.vercelignore           keeps tests/, supabase/ and README.md off the live site
api/enquiry.js          serverless function that receives and stores enquiries and consent records
api/privacy-request.js  stores Privacy Centre requests (never discloses or deletes by itself)
api/auth.js, callback.js  GitHub sign-in for /admin (needs GITHUB_CLIENT_ID / GITHUB_CLIENT_SECRET)
assets/consent.js       cookie consent manager; the ONLY place analytics IDs go; loads optional tools after consent
docs/                   privacy and DPDP implementation report (not deployed)
supabase/schema.sql     leads table (locked down with row-level security)
supabase/queries.sql    handy queries for managing leads
tests/enquiry.test.mjs  30 automated tests for the backend
assets/                 logo, favicons, hero collage, share image
robots.txt, sitemap.xml SEO files for admissionaxis.com
vercel.json             hosting settings
.env.example            environment variables
```

## How a lead flows
Visitor submits form → browser validates → `POST /api/enquiry` → server re-validates, checks
spam rules → saves to Supabase `leads` → (optional) emails you → visitor sees a success message.
The Supabase secret key exists only on the server (Vercel env vars), never in the website.

## 1. Supabase
1. Create a project at supabase.com.
2. SQL Editor → paste `supabase/schema.sql` → Run.
3. Project Settings → API: copy the **Project URL** and the **service_role** key (secret).
4. View leads in Table Editor → `leads`. Use `supabase/queries.sql` for filtered views and CSV export.

## 2. GitHub
Create a repo and upload this folder's contents (not the folder itself). `.env` is git-ignored.

## 3. Vercel
1. vercel.com → Add New → Project → import the repo. No build settings needed.
2. Settings → Environment Variables (see table), then Redeploy.

| Variable | Required | Purpose |
|---|---|---|
| `SUPABASE_URL` | yes | your project URL |
| `SUPABASE_SERVICE_ROLE_KEY` | yes | server-only key, never share |
| `IP_SALT` | yes | any long random string (IPs are stored only as salted hashes) |
| `RESEND_API_KEY`, `NOTIFY_EMAIL`, `FROM_EMAIL` | optional | email you on every new lead (resend.com; verify your sending domain) |
| `TURNSTILE_SECRET` | optional | enables Cloudflare Turnstile checks (also add the widget to the form) |

## 4. Test before announcing
- Locally: `npm test` (runs 30 backend tests; all pass as shipped).
- Live: open your Vercel URL, submit a real enquiry, confirm a row appears in Supabase
  (and the email arrives, if enabled). Then submit 6 times quickly: the 6th should be refused.

## 5. Custom domain
Vercel → Project → Settings → Domains → Add. Add the DNS records Vercel shows at your registrar.
HTTPS turns on automatically. The site is already set up for https://admissionaxis.com (canonical links,
share previews, sitemap and robots.txt). Add both `admissionaxis.com` and `www.admissionaxis.com` in Vercel and set
`www` to redirect to `admissionaxis.com`. Finally, submit `https://admissionaxis.com/sitemap.xml` in Google Search Console.

## 6. Analytics (optional)
At the top of `assets/consent.js`, fill `GA4_ID`, `GTM_ID` and/or `META_PIXEL_ID`.
Nothing loads while they are empty, and nothing loads until the visitor consents. Then update the cookie table in `scripts/privacy_content.py` and rebuild.

## 7. Before launch checklist
- **Privacy:** run the new SQL at the bottom of `supabase/schema.sql`, fill every yellow "Owner to confirm" marker (`scripts/privacy_content.py`), build with `PRIVACY_STRICT=1`, and read `docs/PRIVACY_COMPLIANCE_REPORT.md`.
- Done: WhatsApp and phone (+91 91851 59516), email (contact.admissionaxis@gmail.com), domain (admissionaxis.com),
  exam guides, Privacy Policy page, mobile optimisation (iOS Safari, Android Chrome, Samsung Internet).
- Connect admissionaxis.com in Vercel (see step 5).
- Have the Privacy Policy reviewed, and keep it accurate if you add analytics (step 6).
- Add your founding story and real counsellor profiles (with permission) on the About page when ready.
- Add social media links in the Contact section when your profiles are live.
- Exam dates change: review `index.html` and the `guides/` pages each month during admission season. Each guide shows a "Last reviewed" date.

## Notes
- The 5 main pages live in one file, so search engines see one URL for them. The guides under `guides/` are separate
  pages with their own titles, descriptions and structured data, and carry most of the search traffic.
- Vercel Speed Insights is added to every page with Vercel's plain-HTML snippet (no npm package needed).
  Turn it on in the Vercel project's Speed Insights tab.
- The collage image is AI-generated: keep it labelled illustrative, not as real clients.
- Styling uses a pre-built `assets/tailwind.css` instead of Tailwind's in-browser CDN script (407 KB, not meant for
  production). If you add new Tailwind classes to `index.html`, rebuild that file with the Tailwind CLI
  (`npx tailwindcss -o assets/tailwind.css --minify`, scanning `index.html`), or ask your developer.
- `vercel.json` sets security headers (HSTS, nosniff, frame and permissions policies) and one-week caching for
  `/assets/`. If you replace an image, give it a new file name so visitors don't see the old cached one.
