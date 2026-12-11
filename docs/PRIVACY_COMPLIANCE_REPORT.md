# Admission Axis: privacy and DPDP implementation report

Website-level work only. **Installing a policy, banner or checkbox does not by itself make Admission Axis compliant with the DPDP Act, 2023 / DPDP Rules, 2025.** Compliance also needs operational steps (staff process, vendor contracts, retention and deletion routines, breach drill) that only the business can do. Phased commencement: Board provisions from Nov 2025, Consent Manager provisions after 12 months, remaining obligations from **13 May 2027**. Every legal statement below needs review by a qualified Indian privacy lawyer.

## 1. Audit findings (before changes)
| Area | Finding |
|---|---|
| Stack | Static HTML on Vercel (hash-routed `index.html`, 14 generated guide pages), one serverless function, Supabase REST. |
| Forms | One data-collecting form (`#enq`). The three "tool" forms only pre-fill it. |
| Tracking | Inline loader for GA4/GTM/Meta Pixel (IDs empty, so inactive) and **Vercel Speed Insights loaded unconditionally on every page**. |
| Third parties | Vercel, Supabase, Google Fonts (IP sent to Google), optional Resend and Cloudflare Turnstile, WhatsApp links. |
| Gaps | Consent was one bundled tick-box; no marketing consent, age handling, consent records, privacy-request route, CSP or cookie control. Old `/privacy/` page was brief. |

## 2. What was built
| Deliverable | Where |
|---|---|
| Privacy Policy (18 sections, version/effective/updated dates, sticky + collapsible TOC, breadcrumb, back-to-top, print CSS, JSON-LD) | `/privacy-policy` built from `scripts/privacy_content.py` + `scripts/build_guides.py`; styles in `guides/guide.css` |
| Old `/privacy` and `/privacy/` | 308 redirect to `/privacy-policy` (`vercel.json`); old folder removed |
| Footer legal links (Privacy Policy, Privacy Centre, Cookie Preferences, Contact Us) | `index.html` and every generated page. **Terms & Conditions omitted: none exists** |
| Form consent | Specific counselling-consent tick-box (required, unticked), separate optional marketing box (unticked), notice before submit, age-group selector |
| Parental workflow | Under-18 enquiries must be submitted by a parent/guardian (confirm box, audience forced to Parent, server enforces it). Row stored with `parental_status = pending_callback`; staff call back before processing. No child contact details or ID documents collected. |
| Cookie consent | `assets/consent.js`: equal-weight Accept all / Reject non-essential / Manage preferences; Essential, Functional, Analytics, Marketing; persists 12 months in localStorage; reopenable from footer; Google Consent Mode v2 defaults to denied; GA/GTM load only after Analytics, Meta Pixel only after Marketing; Speed Insights moved behind Analytics; withdrawal reloads the page; tracking events suppressed for under-18 enquiries |
| Privacy Centre | `/privacy-centre` + `assets/privacy-centre.js` + `api/privacy-request.js`: access, correct, delete, withdraw consent, unsubscribe, grievance, nominate, cookie preferences. Success is shown only when the server confirms the row was saved; otherwise it says nothing was recorded |
| Consent records | `consent_records` table (no name/phone/email, only lead id, purpose, status, notice version, source, parental status, timestamps) written on each enquiry; `privacy_requests` table. Internal records only: **not** a government-registered Consent Manager |
| SEO | Title, description, self-canonical, OG tags, breadcrumb + WebPage JSON-LD, one H1, sitemap entries |
| Security | CSP, HSTS kept, rate limit (5/hour/IP) on both APIs, honeypot, timing check, server-side validation, RLS with no policies on all tables, hashed IPs, secrets server-only |
| Tests | `npm test`: 30 passing (16 new) |

## 3. Files
**Created:** `api/_lib.js`, `api/privacy-request.js`, `assets/consent.js`, `assets/privacy-centre.js`, `scripts/privacy_content.py`, `tests/privacy-request.test.mjs`, `privacy-policy/index.html`, `privacy-centre/index.html`, `docs/PRIVACY_COMPLIANCE_REPORT.md`
**Modified:** `index.html`, `api/enquiry.js`, `scripts/build_guides.py`, `guides/guide.css`, all `guides/*/index.html` (regenerated: footer, consent script), `supabase/schema.sql`, `supabase/queries.sql`, `vercel.json`, `sitemap.xml`, `package.json`, `.vercelignore`, `tests/enquiry.test.mjs`, `README.md`
**Deleted:** `privacy/index.html`

## 4. Environment variables
No new ones. Existing: `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `IP_SALT` (required); `RESEND_API_KEY`, `NOTIFY_EMAIL`, `FROM_EMAIL`, `TURNSTILE_SECRET` (optional). If Turnstile is enabled, the Privacy Centre form also needs the widget and a `turnstileToken` field (not added: no Turnstile site key exists).

## 5. Missing business information (the policy shows yellow "[Owner to confirm: …]" markers; 22 at present)
Run `PRIVACY_STRICT=1 python3 scripts/build_guides.py` before launch: it **refuses to build while any marker remains**.
1. Legal entity name/type/registration, registered address, grievance contact name or role.
2. Whether DOB, academic documents, payments or Aadhaar-type IDs are really collected (policy currently claims none).
3. Other channels in use: Google Ads, Meta lead ads, offline sessions.
4. Retention period for each data type; Speed Insights retention.
5. Supabase region and each vendor's processing location (cross-border section).
6. Whether data is ever sold, or colleges pay referral fees (the "we do not sell" sentence is deliberately not asserted).
7. Real security measures beyond those listed (2FA, CRM roles, backups).
8. Acknowledgement and response times for requests and grievances.
9. CRM, SMS/WhatsApp business tools, payment gateway or call recording, if any.
10. Preferred domain: the site uses `admissionaxis.com` (apex) everywhere; your brief says `www`. Pick one and set `DOMAIN` in `scripts/build_guides.py` (plus canonical/sitemap) and the Vercel redirect.

## 6. Legal review checklist
- [ ] Parental consent: the call-back is an interim safeguard, **not** a claim that Rule 10 verifiable-consent is met. Decide the mechanism (details held by a reliable entity, DigiLocker token) and whether any Fourth Schedule exemption applies.
- [ ] Breach timelines (72 hour report) and grievance maximum (90 days).
- [ ] Retention and erasure rules versus tax/accounting law.
- [ ] Cross-border statement and any Government restrictions.
- [ ] Marketing: TRAI DND/TCCCPR rules for calls and SMS, WhatsApp opt-in evidence.
- [ ] Notice wording on the form against Rule 3 (itemised notice) and withdrawal mechanics.
- [ ] Whether Google Fonts (IP disclosure to Google) should be self-hosted.

## 7. Security audit and recommendations
Done: CSP (see below), validation, rate limits, RLS, hashing, no secrets in the browser. Recommended next:
1. **CSP still allows `'unsafe-inline'` scripts** because `index.html` has inline scripts. Move them to files and use nonces/hashes to remove it.
2. Rate limit is database-based per IP hash; add Vercel Firewall rate-limiting rules or Turnstile for volume attacks.
3. Self-host Google Fonts (removes a third-party IP disclosure and a CSP host).
4. Use a dedicated privacy mailbox on your own domain; enable 2FA on Supabase, Vercel, GitHub, Gmail, WhatsApp Business.
5. Rotate the Supabase service-role key if it was ever shared; keep `IP_SALT` secret and stable.
6. Document-upload handling does not exist and was not added. If documents are ever collected, use a private storage bucket with signed URLs and virus scanning first.
7. In Google and Meta ad accounts, switch off targeting of under-18s (cannot be done from the website).
8. Set a recurring task for the 12-month deletion/review of old leads (`supabase/queries.sql`).
9. Staff process for privacy requests: verify identity (call-back to the number on the original enquiry), set `identity_verified = true`, then act, then set status.

## 8. Testing report
- `npm test`: 30/30 pass (consent, age rules, ledger, marketing default, request API incl. no fake success).
- Browser tests (Chromium, local server applying `vercel.json` headers): banner appears; **no Speed Insights/GTM/GA/Meta request before consent**; Consent Mode default denied then updated; Meta loads only with Marketing; Reject persists; footer reopens preferences; withdrawal persisted; boxes never pre-ticked; submit blocked without age group, without consent, and for under-18 without guardian confirmation; payload correct for adult and under-18; direct URLs `/privacy-policy`, `/privacy-policy/`, `/privacy-centre`, guides all 200; in-page anchors resolve; sticky TOC (desktop), collapsible TOC (mobile); no horizontal overflow at 320/390/768 px; Privacy Centre shows success only on server confirmation and an honest failure otherwise; **no CSP violations logged**.
- **Not tested:** the live Vercel deployment, real Supabase/Resend calls, the redirect on Vercel (verify `/privacy` after deploy), real GA/Meta (IDs are empty), print preview by eye. There is no build step, so there was no "production build" to run beyond `python3 scripts/build_guides.py`.

## 9. Deployment steps (beginner friendly)
1. **Supabase:** SQL Editor, paste the new section at the bottom of `supabase/schema.sql` (from "Privacy & consent upgrade"), Run. Do this **before** deploying: the enquiry API now writes the new columns, and enquiries will fail if the columns do not exist.
2. Fill in the placeholders in `scripts/privacy_content.py`, then run `PRIVACY_STRICT=1 python3 scripts/build_guides.py` and commit the regenerated files.
3. Review the change on the branch `claude/stoic-johnson-1crcil` on GitHub. Open a pull request when you are happy; Vercel will create a **preview URL** for it. Test the form, the banner and `/privacy-centre` there.
4. Merge the pull request to deploy to production (only when you approve).
5. After deploy: submit an enquiry (adult, then under-18 test), a Privacy Centre request, confirm rows in Supabase, then check `/privacy` redirects. Resubmit `sitemap.xml` in Search Console.
6. If you ever add GA4/GTM/Meta IDs: edit the top of `assets/consent.js`, update the cookie table in `scripts/privacy_content.py`, rebuild, and bump `?v=` on the script tags.
