# Content manager (CMS) setup and editor guide

Your site now has a content manager at **https://admissionaxis.com/admin** (Decap CMS, free and open source).
Staff edit text in simple forms. Each save becomes a **draft pull request** on GitHub. When someone
approves ("merges") it, Vercel rebuilds the site and the change goes live in about a minute.
Nothing goes live by accident, and every change has a history you can undo.

## What can be edited
| Menu | What it changes |
|---|---|
| Guides and FAQs | All 20 guides: text, key facts, FAQs, official links, related guides, "last reviewed" date. Add a new guide with "+ Guide". |
| Dates, people and home page → Exam dates | The Deadlines page table and the "Upcoming exams" card on the home page (one place for both). |
| … → Counsellor profiles | Cards on /counsellors. Shown only when "Confirmed" is ticked. |
| … → Reviews | A "What families say" section on the home page. Shown only when written permission is ticked. Empty today, so the section is hidden. |
| … → Home page text | Hero badge and sub-heading, the two service cards, the "Not sure where to start?" heading. |

Not editable here (ask a developer): page layouts, the privacy policy wording, stream-page text (/mba, /medical …),
colours, forms. The privacy policy has placeholders that must be completed in `scripts/privacy_content.py`.

## One-time setup (about 10 minutes, you need to be an owner of the GitHub repository)
1. **Create the GitHub OAuth app.** On GitHub: your profile picture → Settings → Developer settings → OAuth Apps → **New OAuth App**.
   - Application name: `Admission Axis CMS`
   - Homepage URL: `https://admissionaxis.com`
   - Authorization callback URL: `https://admissionaxis.com/api/callback`
   - Click Register, then **Generate a new client secret**. Keep this page open.
2. **Add two environment variables in Vercel** (Project → Settings → Environment Variables, for *Production*):
   - `GITHUB_CLIENT_ID` = the Client ID
   - `GITHUB_CLIENT_SECRET` = the client secret
   Never put these in GitHub, an email or a chat. Then **redeploy** (Deployments → the latest → ⋯ → Redeploy).
3. **Give each editor access.** GitHub repository → Settings → Collaborators → Add people (role **Write**). Editors sign in with their own GitHub account (free). Anyone without write access cannot save anything, even if they reach /admin.
4. **Branch protection (recommended).** Repository → Settings → Branches → protect `main` so changes need a pull-request review. Then an editor drafts, and an owner approves.

## Editing day to day
1. Go to `https://admissionaxis.com/admin` → **Login with GitHub** → Authorize.
2. Pick **Guides and FAQs**, open a guide, change the text, click **Save** (creates a draft).
3. Open the **Workflow** tab. Move the card to **Ready**, then an owner clicks **Publish** (or merges the pull request on GitHub).
4. Wait about a minute and check the live page. A hard refresh (Ctrl+Shift+R) helps.

### Text boxes accept simple Markdown
`**bold**`, `*italic*`, `[link text](https://example.com)`, a line starting with `- ` for bullets, `1. ` for numbered steps,
`> ` for a highlighted note, `### ` for a sub-heading, and `| a | b |` rows (with a `|---|---|` line under the header) for tables.
Raw HTML is deliberately ignored. Leave a blank line between paragraphs.

### Rules for staying accurate and safe
- Dates, fees and rules change. Confirm on the official website, then set **Last reviewed on** to today.
- Do not promise admission, seats, ranks or fees. Do not use another site's logos or copy their text.
- Only add a review or counsellor profile with the person's permission, and never invent either.
- Do not change a guide's **Address (slug)** once it is live: links and Google rankings would break.

## How it works (for developers)
- Content lives in `content/` as JSON. `scripts/build_guides.py` reads it and writes the HTML pages; Vercel runs
  `python3 scripts/build_guides.py` on every deploy (see `buildCommand` in `vercel.json`), so editors never run anything.
  To refresh the committed HTML locally: `python3 scripts/build_guides.py`.
- Home-page text sits between `<!--cms:key-->…<!--/cms-->` markers in `index.html`; the build fills them. Do not delete the markers.
- All CMS text is escaped; Markdown is rendered by `scripts/mini_md.py` which never passes raw HTML through.
- Sign-in uses `api/auth.js` and `api/callback.js` (GitHub OAuth with a random `state` cookie against forgery; the token
  is handed only to the /admin window on this site and is never stored or logged). The access token belongs to the editor,
  so GitHub itself enforces who may write. Scope is `public_repo` because the repository is public; change it to `repo` if it ever becomes private.
- `/admin` has its own stricter Content-Security-Policy and `noindex`; the editor application is vendored in `admin/vendor/`
  (Decap CMS 3.19.0, MIT) so no third-party script loads. To upgrade, replace the files from the `decap-cms` npm package `dist/` folder.
- `admin/config.yml` defines the forms. Try changes locally with `npx decap-server` plus `local_backend: true` in that file (do not commit that line).

## Limits worth knowing
- Tables are written in Markdown (no visual table editor).
- Stream-page wording and the privacy policy are still edited in Python files by a developer.
- Editing the same guide in two drafts at once can conflict; finish one draft before starting another.
