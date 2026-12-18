# SEO automation and raising Domain Rating (DR)

## What is automated now

| What | How | When it runs |
|---|---|---|
| Sitemap (`sitemap.xml`), search index, canonicals, JSON-LD (Organization, WebSite, Breadcrumb, FAQ), titles, descriptions | Generated from `content/` by `scripts/build_guides.py` | Every Vercel deploy |
| SEO audit: title ≤ 60, description ≤ 160, one H1, self canonical, no `noindex`, valid JSON-LD, image alt text, no broken internal links, no duplicate titles or descriptions, sitemap matches real pages | `python3 scripts/seo_audit.py` (or `npm run seo`) | Part of `npm test`, so a bad page fails the check before you merge |
| Bing / Yandex notification of new pages | `python3 scripts/indexnow.py` (key file `<key>.txt` is in the site root) | Run once after a deploy goes live. Use `--dry-run` first. Google does not use IndexNow |
| Fresh review dates, share buttons, related links | Built into the guide template | Every guide you publish in `/admin` |

Not automated, and cannot be from code: Google Search Console "Request indexing" (do this for each new guide), and anything that needs a person to say yes.

## Weekly routine (about 2 hours)
1. Publish one guide in `/admin`. Answer a real question families ask you.
2. Merge. When Vercel shows the deploy is Ready, run `python3 scripts/indexnow.py /guides/<new-guide>/` and click "Request indexing" in Search Console for the same URL.
3. Share it (WhatsApp groups, Instagram, LinkedIn) with a `?utm_source=...` link.
4. Friday: Search Console → Performance. Write the top 3 queries. Turn the best into next week's guide.
5. Before any release run `npm run build && npm run seo && npm test`.

## About DR (Ahrefs Domain Rating)
DR is a score of how many *other* sites link to you, and how strong those sites are. Code cannot raise it: only
new links from real, relevant websites can. A new site normally starts at 0 to 5 and reaches 15 to 30 in 6 to 12
months of steady work. It is not a Google ranking factor itself; it only estimates the link strength Google may see.

Things that work, in order of effort:
1. **Claim your profiles** (a link each, and they build trust): Google Business Profile, LinkedIn, Instagram, YouTube, Facebook page, Justdial, Sulekha.
2. **Education directories and counsellor listings** that accept free listings. Use identical name, address and phone everywhere.
3. **Partnerships**: coaching centres, school counsellors and parent groups link to your free guides (give them the guide and a short description).
4. **Be the source**: quote-ready explainers (dates, eligibility, fee ranges with official links) get cited by bloggers and journalists. Reply to journalists' requests with real, checkable answers.
5. **Guest articles** on education blogs and student communities, with a link back to the matching guide. Write them for readers, not for the link.
6. **Local news and college events**: webinars with schools; event pages and press mentions usually link back.

Do not: buy links, join link exchanges or private blog networks, or spam comments. Google penalises these, and a
penalty is far worse than a low DR.

Track it: Ahrefs Webmaster Tools (free for your own site) shows DR, new backlinks and broken links. Check monthly.
