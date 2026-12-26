"""Builds /guides/*, stream pages and privacy pages from /content/*.json and the python page modules.
Run from anywhere:  python3 scripts/build_guides.py
"""
import json, os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
import content_loader as CL
import cms_fill as CF
G = CL.load_guides()   # guides are edited as JSON in /content/guides (see admin/)
REVIEWED, REVIEWED_ISO = CL.latest_updated(G)
import privacy_content as PC
import stream_pages as SP

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # site folder
DOMAIN = 'https://admissionaxis.com'
PHONE_LINK = 'https://wa.me/919185159516'
BY = {g['slug']: g for g in G}

def table(head, rows):
    h = ''.join('<th>%s</th>' % c for c in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)
    return '<table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (h, b)

import hashlib
FONTS_STYLE = '<style>' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts.css'), encoding='utf-8').read().strip().replace('\n', '') + '</style>'

def ver(rel):
    # Content hash used as ?v= so browsers and the CDN fetch a fresh file whenever it changes.
    return hashlib.md5(open(os.path.join(ROOT, rel), 'rb').read()).hexdigest()[:8]

def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def head(title, desc, path, extra_ld, robots=None):
    robots_tag = '<meta name="robots" content="%s">' % robots if robots else ''
    ld = ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in extra_ld)
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
{robots_tag}
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Admission Axis">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/icon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/assets/icon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="color-scheme" content="light only">
<meta name="format-detection" content="telephone=no">
<link rel="preload" href="/assets/fonts/inter-latin-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/poppins-latin-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/poppins-latin-500.woff2" as="font" type="font/woff2" crossorigin>
{FONTS_STYLE}
<link rel="stylesheet" href="/guides/guide.css?v={ver('guides/guide.css')}">
{ld}{CF.lead_meta()}
<!-- Consent manager: loads optional tools (incl. Vercel Speed Insights) only after the visitor allows them -->
<script defer src="/assets/consent.js?v={ver('assets/consent.js')}"></script>
<script defer src="/assets/helper.js?v={ver('assets/helper.js')}"></script>
<script defer src="/assets/exam-dates.js?v={ver('assets/exam-dates.js')}"></script>
<script defer src="/assets/thanks.js?v={ver('assets/thanks.js')}"></script>
<script defer src="/assets/lead-modal.js?v={ver('assets/lead-modal.js')}"></script>
</head>
<body id="top">
{CF.notice_html()}
<header class="top"><div class="wrap">
  <a href="/" aria-label="Admission Axis home"><img src="/assets/logo-header-124.webp" alt="Admission Axis" width="200" height="129"></a>
  <nav aria-label="Main"><a href="/">Home</a><a href="/#career">Career Counselling</a><a href="/#admissions">College Admissions</a><a href="/guides/">Guides</a><a href="/#contact">Contact</a></nav>
  <a class="btn" href="/#contact" data-lead>Book a consultation</a>
</div></header>
'''

STREAM_LI = ''.join('<li><a href="/%s">%s</a></li>' % (x['slug'], x['name']) for x in SP.PAGES)
FOOT = f'''<footer><div class="wrap foot">
  <div class="foot-brand"><p class="foot-name">Admission Axis</p><p>Your Future. Your Direction.</p><p class="foot-fine">Admission decisions are made only by institutes and official counselling authorities.</p></div>
  <div><p class="foot-h">Streams</p><ul class="foot-2">{STREAM_LI}</ul></div>
  <div><p class="foot-h">Resources</p><ul><li><a href="/guides/">All guides</a></li><li><a href="/#contact">Contact Us</a></li></ul></div>
  <div><p class="foot-h">Legal</p><ul><li><a href="/privacy-policy">Privacy Policy</a></li><li><a href="/privacy-centre">Privacy Centre</a></li><li><a href="/privacy-centre#cookies" data-cookie-prefs>Cookie Preferences</a></li></ul></div>
  <div><p class="foot-h">Contact</p><ul><li class="foot-addr">Admission Axis Office,<br>3rd Floor, Carrier Solution,<br>Dhananjay Plaza, Near Bakaji Corner,<br>Bavdhan, Pune, Maharashtra 411021</li><li><a href="tel:+919185159516"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="si"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>+91 91851 59516</a></li><li><a href="mailto:contact.admissionaxis@gmail.com"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="si"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>contact.admissionaxis@gmail.com</a></li><li><a href="https://wa.me/919185159516" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="si"><path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.3z"/><path d="M9.2 8.8c.2 2.5 3 5.3 5.7 5.6l1.1-1.2-2-1-.9.8a4.5 4.5 0 0 1-2.1-2.1l.8-.9-1-2z"/></svg>WhatsApp us</a></li><li><a href="https://www.instagram.com/admission.axis/" target="_blank" rel="me noopener noreferrer"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="si"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/></svg>Instagram</a></li><li><a href="https://www.linkedin.com/in/admissionaxis/" target="_blank" rel="me noopener noreferrer"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="si"><rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V16M8 7.8v.1M11.5 16v-3.2a2.3 2.3 0 0 1 4.6 0V16M11.5 10.5V16"/></svg>LinkedIn</a></li></ul></div>
</div>
<div class="wrap foot-bot"><span>© 2026 Admission Axis. All rights reserved.</span></div>
</footer>
</body>
</html>
'''

ORG = {"@type": ["Organization", "EducationalOrganization"], "@id": DOMAIN + "/#organization", "name": "Admission Axis", "url": DOMAIN + "/",
       "logo": {"@type": "ImageObject", "@id": DOMAIN + "/#logo", "url": DOMAIN + "/assets/admissionaxis-logo.png", "width": 512, "height": 512},
       "sameAs": ["https://www.instagram.com/admission.axis/", "https://www.linkedin.com/in/admissionaxis/"]}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]}

def text_of(h):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))).strip()

GUIDE_STREAM = {'education-loan-basics-india': 'colleges', 'scholarships-for-students-india': 'colleges', 'gap-year-after-class-12': 'counsellors', 'MBA': 'mba', 'Engineering': 'engineering', 'Medical': 'medical', 'study-abroad': 'study-abroad', 'college-admissions': 'colleges', 'career-counselling': 'counsellors', 'which-stream-after-class-10': 'counsellors', 'college-selection-checklist': 'colleges', 'admission-scams-warning-signs': 'colleges', 'admission-documents-checklist': 'colleges', 'mba-vs-pgdm': 'mba', 'exam-result-stress-parents': 'counsellors'}

import urllib.parse
def share_row(title, path):
    # Plain link to WhatsApp's own share screen. No third-party script, no tracking, nothing sent until the reader taps it.
    text = urllib.parse.quote('%s %s' % (title, DOMAIN + path), safe='')
    return '<p class="share"><span>Found this useful? Pass it on to another parent or student.</span><a href="https://wa.me/?text=%s" target="_blank" rel="noopener">Share on WhatsApp</a></p>' % text

def build_guide(g):
    path = '/guides/%s/' % g['slug']
    secs = g['sections']
    body = ''.join('<h2 id="%s">%s</h2>\n%s\n' % (slugify(h), h, c) for h, c in secs)
    words = len(text_of(body + ' '.join(q + a for q, a in g['faq'])).split())
    mins = max(3, round(words / 200))
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (slugify(h), h) for h, _ in secs) + '<li><a href="#faqs">FAQs</a></li><li><a href="#sources">Official sources</a></li>'
    facts = ''.join('<li><span>%s</span><b>%s</b></li>' % f for f in g['facts'])
    faq_html = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in g['faq'])
    src = ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a> <span>(%s)</span></li>' % (u, n, u.replace('https://', '')) for n, u in g['sources'])
    rel = ''.join('<li><a href="/guides/%s/">%s<span>%s</span></a></li>' % (r, BY[r]['short'] + (' guide' if BY[r]['kind'] == 'exam' else ''), html.escape(BY[r]['h1'][:60] + ('…' if len(BY[r]['h1']) > 60 else ''))) for r in g['related'] if r in BY)
    sp = GUIDE_STREAM.get(g['slug']) or GUIDE_STREAM.get(g['group'])
    stream_box = ('<p class="note">Want to talk it through? See our <a href="/%s">%s counselling page</a> for official links and a free counselling call.</p>' % (sp, next(x['name'] for x in SP.PAGES if x['slug'] == sp))) if sp else ''
    crumb_name = g['short'] + (' guide' if g['kind'] == 'exam' else '')
    pick = {'MBA': 'MBA', 'Engineering': 'Engineering (JEE / state CET)', 'Medical': 'Medical (NEET)'}.get(g['group'], 'Career Counselling')
    article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": g['h1'], "description": g['desc'],
                  "datePublished": g['updated_iso'], "dateModified": g['updated_iso'], "inLanguage": "en-IN",
                  "author": {"@type": "Organization", "name": "Admission Axis counselling team", "url": DOMAIN + "/"},
                  "publisher": ORG, "mainEntityOfPage": DOMAIN + path, "image": DOMAIN + "/assets/og-image.png"}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": text_of(q), "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}} for q, a in g['faq']]}
    bc = crumbs_ld([('Home', '/'), ('Guides', '/guides/'), (crumb_name, path)])
    out = head(g['title'], g['desc'], path, [article_ld, bc, faq_ld])
    out += f'''<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/guides/">Guides</a> › <span>{crumb_name}</span></nav>
  <p class="eyebrow ey22">{g['group']} guide</p>
  <h1>{g['h1']}</h1>
  <p class="lede">{g['lede']}</p>
  <p class="byline"><span>By the Admission Axis counselling team</span><span>Last reviewed {g['updated']}</span><span>{mins} min read</span></p>
  <ul class="facts">{facts}</ul>
  <div class="layout">
    <article>
{body}
      <h2 id="faqs">Frequently asked questions</h2>
      <div class="faq">{faq_html}</div>
      {share_row(g['h1'], path)}
      <section class="cta"><h2>Talk to an Admission Axis counsellor</h2><p>Get a realistic plan for your exam, colleges and counselling rounds. We guide, you decide.</p><div class="row"><a class="btn" href="/#contact" data-lead>Book a consultation</a><a class="btn ghost" href="{PHONE_LINK}" target="_blank" rel="noopener">WhatsApp us</a></div></section>
      <h2 id="sources">Official sources</h2>
      <ul class="sources">{src}</ul>
      <p class="note">Dates, patterns and rules change every year. This guide reflects official notices as reported up to {g['updated']}. Always confirm on the official website before you register or pay.</p>
      <h2>Related guides</h2>
      <ul class="related">{rel}</ul>
      {stream_box}
    </article>
    <aside><div class="toc"><p>On this page</p><ol>{toc}</ol><a class="btn" href="/#contact" data-lead>Get a counselling call</a></div></aside>
  </div>
</main>
'''
    out += FOOT
    d = os.path.join(ROOT, 'guides', g['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    return path, words

def build_hub():
    path = '/guides/'
    groups = [('MBA entrance exams', 'MBA'), ('Engineering entrance exams', 'Engineering'), ('Medical entrance exams', 'Medical'), ('Admission Axis guides', 'Guides')]
    blocks = ''
    for title, key in groups:
        cards = ''.join('<a class="card" href="/guides/%s/"><b>%s</b>%s<small>Read the guide →</small></a>' % (g['slug'], g['short'] + (' guide' if g['kind'] == 'exam' else ''), html.escape(g['desc'])) for g in G if g['group'] == key)
        blocks += '<h2 id="%s">%s</h2><div class="grid">%s</div>' % (slugify(title), title, cards)
    desc = 'Free guides to CAT, XAT, SNAP, NMAT, CMAT, MAH-MBA CET, JEE Main, JEE Advanced, MHT-CET and NEET UG, plus counselling rounds and MBA admissions.'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Admission Axis Guides", "description": desc, "url": DOMAIN + path, "publisher": ORG,
           "hasPart": [{"@type": "Article", "headline": g['h1'], "url": DOMAIN + '/guides/%s/' % g['slug']} for g in G]},
          crumbs_ld([('Home', '/'), ('Guides', path)])]
    out = head('Free MBA, JEE and NEET Exam Guides | Admission Axis', desc, path, ld)
    out += f'''<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>Guides</span></nav>
  <p class="eyebrow ey22">Admission Axis guides</p>
  <h1>Exam and admission guides, in plain language</h1>
  <p class="lede">Dates, patterns, eligibility, results and counselling for India’s main entrance exams, checked against official notices. Last reviewed {REVIEWED}.</p>
  {blocks}
  <section class="cta"><h2>Not sure which exam or college fits you?</h2><p>Share your scores and goals, and a counsellor will help you build a realistic plan.</p><div class="row"><a class="btn" href="/#contact" data-lead>Book a consultation</a><a class="btn ghost" href="{PHONE_LINK}" target="_blank" rel="noopener">WhatsApp us</a></div></section>
</main>
'''
    out += FOOT
    os.makedirs(os.path.join(ROOT, 'guides'), exist_ok=True)
    open(os.path.join(ROOT, 'guides', 'index.html'), 'w', encoding='utf-8').write(out)
    return path

ICON_SHIELD = '<svg class="ico" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.2-7 10-4-1.8-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>'
ICON_LOCK = '<svg class="ico" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/></svg>'
ICON_USER = '<svg class="ico" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/></svg>'
ICON_EYE = '<svg class="ico" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>'
SUM_ICONS = [ICON_EYE, ICON_USER, ICON_SHIELD, ICON_LOCK]
SEC_IDS = {'Cookies and Tracking Technologies': 'cookies', 'Children’s Privacy and Parental Consent': 'children', 'Your Data Protection Rights': 'your-rights', 'Grievance Redressal and Contact Information': 'grievance'}

def build_privacy_policy():
    path = '/privacy-policy'
    title = 'Privacy Policy & Data Protection | Admission Axis'
    desc = 'Learn how Admission Axis collects, uses and protects student and parent information, manages consent and respects your data privacy rights.'
    secs = PC.sections()
    ids = [SEC_IDS.get(t, slugify(t)) for t, _ in secs]
    body = ''.join('<section class="psec" aria-labelledby="%s"><h2 id="%s"><span class="num" aria-hidden="true">%02d</span>%s</h2>%s</section>\n' % (i, i, n, t, c) for n, ((t, c), i) in enumerate(zip(secs, ids), 1))
    toc = ''.join('<li><a href="#%s"><span>%02d</span>%s</a></li>' % (i, n, t) for n, ((t, _), i) in enumerate(zip(secs, ids), 1))
    summ = ''.join('<li>%s<div><b>%s</b><span>%s</span></div></li>' % (ic, a, b) for ic, (a, b) in zip(SUM_ICONS, PC.SUMMARY))
    ld = [crumbs_ld([('Home', '/'), ('Privacy Policy & Data Protection', path)]),
          {"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy Policy & Data Protection", "url": DOMAIN + path,
           "description": desc, "inLanguage": "en-IN", "dateModified": PC.UPDATED_ISO, "isPartOf": {"@type": "WebSite", "name": "Admission Axis", "url": DOMAIN + "/"}, "publisher": ORG}]
    out = head(title, desc, path, ld).replace('content="article"', 'content="website"')
    out += f"""<main class="wrap policy-page">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span aria-current="page">Privacy Policy &amp; Data Protection</span></nav>
  <header class="phero">
    <span class="badge">{ICON_SHIELD}</span>
    <p class="eyebrow">Privacy &amp; trust</p>
    <h1>Privacy Policy &amp; Data Protection</h1>
    <p class="lede">Your privacy matters. Understand how Admission Axis collects, uses and protects your personal information.</p>
    <dl class="vmeta"><div><dt>Version</dt><dd>{PC.POLICY_VERSION}</dd></div><div><dt>Effective date</dt><dd><time datetime="{PC.UPDATED_ISO}">{PC.EFFECTIVE}</time></dd></div><div><dt>Last updated</dt><dd><time datetime="{PC.UPDATED_ISO}">{PC.UPDATED}</time></dd></div></dl>
    <ul class="psum">{summ}</ul>
    <p class="row-links"><a class="btn" href="/privacy-centre">Open the Privacy Centre</a><a class="btn ghost" href="/privacy-centre#cookies" data-cookie-prefs>Cookie Preferences</a></p>
  </header>
  <details class="toc-m"><summary>Contents</summary><ol class="ptoc">{toc}</ol></details>
  <div class="layout">
    <article class="policy">
{body}    </article>
    <aside class="toc-d" aria-label="Contents"><div class="toc"><p>Contents</p><ol class="ptoc">{toc}</ol></div></aside>
  </div>
  <a class="totop" href="#top" aria-label="Back to top">↑ Top</a>
</main>
"""
    out += FOOT
    os.makedirs(os.path.join(ROOT, 'privacy-policy'), exist_ok=True)
    open(os.path.join(ROOT, 'privacy-policy', 'index.html'), 'w', encoding='utf-8').write(out)
    return path

REQ = [('access', 'Access my information', 'Get a summary of the personal data we hold about you and who it is shared with.', ICON_EYE),
       ('correct', 'Correct my information', 'Fix or complete details that are wrong or missing.', ICON_USER),
       ('delete', 'Delete my information', 'Ask us to erase your personal data (unless a law requires us to keep it).', ICON_LOCK),
       ('withdraw_consent', 'Withdraw my consent', 'Stop us processing your data where you had given consent.', ICON_SHIELD),
       ('unsubscribe_marketing', 'Unsubscribe from marketing', 'Stop WhatsApp, email, SMS and phone promotions. Counselling is not affected.', ICON_LOCK),
       ('grievance', 'Submit a privacy grievance', 'Tell us about a concern with how your data is handled.', ICON_SHIELD),
       ('nominate', 'Nominate a person', 'Name someone to exercise your rights if you die or cannot act yourself.', ICON_USER)]

def build_privacy_centre():
    path = '/privacy-centre'
    title = 'Privacy Centre: Manage Your Data | Admission Axis'
    desc = 'Access, correct or delete your data, withdraw consent, unsubscribe from marketing or raise a privacy grievance at Admission Axis.'
    cards = ''.join('<label class="rq"><input type="radio" name="type" value="%s" required><span>%s<b>%s</b><small>%s</small></span></label>' % (v, ic, n, d) for v, n, d, ic in REQ)
    ld = [crumbs_ld([('Home', '/'), ('Privacy Policy', '/privacy-policy'), ('Privacy Centre', path)])]
    out = head(title, desc, path, ld).replace('content="article"', 'content="website"')
    out += f"""<main class="wrap policy-page">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/privacy-policy">Privacy Policy</a> › <span aria-current="page">Privacy Centre</span></nav>
  <header class="phero">
    <span class="badge">{ICON_USER}</span>
    <p class="eyebrow">Privacy Centre</p>
    <h1>Manage your data and consent</h1>
    <p class="lede">Use your rights under the Digital Personal Data Protection Act, 2023. Read how we handle data in our <a href="/privacy-policy">Privacy Policy</a>.</p>
  </header>
  <section class="psec pc" aria-labelledby="pc-req">
    <h2 id="pc-req">Make a privacy request</h2>
    <p>Choose what you need and tell us who you are. <strong>We will verify your identity before we show, change or delete anything</strong>, by contacting you on the phone number or email you gave us earlier. We will never ask for Aadhaar or other identity documents for this. If you are a parent or guardian acting for a child under 18, choose that option below.</p>
    <form id="pcf" class="pc-form" novalidate>
      <fieldset class="rqs"><legend class="lbl">What would you like to do? *</legend>{cards}</fieldset>
      <p class="err" data-for="type"></p>
      <div class="grid2">
        <div class="full"><label class="lbl" for="pc-on">This request is *</label><select id="pc-on" name="on_behalf" class="fld"><option value="self">About my own data</option><option value="child">About my child’s data (I am the parent or lawful guardian)</option></select></div>
        <div><label class="lbl" for="pc-name">Full name *</label><input id="pc-name" name="name" class="fld" autocomplete="name" maxlength="100"><p class="err"></p></div>
        <div><label class="lbl" for="pc-email">Email address *</label><input id="pc-email" name="email" type="email" class="fld" autocomplete="email" maxlength="120"><p class="err"></p></div>
        <div class="full"><label class="lbl" for="pc-phone">Phone number you used with us (optional, helps us verify you)</label><input id="pc-phone" name="phone" type="tel" inputmode="tel" class="fld" autocomplete="tel" maxlength="20"><p class="err"></p></div>
        <div class="full"><label class="lbl" for="pc-details" id="pc-dl">Details (optional)</label><textarea id="pc-details" name="details" rows="4" maxlength="2000" class="fld"></textarea><p class="err"></p></div>
        <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
      </div>
      <p class="fine">We use what you enter here only to handle this request. See the <a href="/privacy-policy#your-rights">rights section</a> of our Privacy Policy.</p>
      <button type="submit" id="pc-sub" class="btn">Submit request</button>
      <div id="pc-st" role="status" aria-live="polite" class="pc-st"></div>
    </form>
    <p class="fine">Prefer not to use the form? Email <a href="mailto:{PC.EMAIL}">{PC.EMAIL}</a> or message us on <a href="{PHONE_LINK}" target="_blank" rel="noopener">WhatsApp</a>. For promotions you can also reply “STOP”.</p>
  </section>
  <section class="psec pc" id="cookies" aria-labelledby="pc-ck">
    <h2 id="pc-ck">Cookie preferences</h2>
    <p>Essential storage keeps the site working. Analytics and marketing tools stay off unless you allow them, and you can change your choice whenever you like.</p>
    <p><button type="button" class="btn" data-cookie-prefs>Manage cookie preferences</button></p>
    <p class="fine">Details of every tool are in the <a href="/privacy-policy#cookies">cookie table</a> of the Privacy Policy.</p>
  </section>
  <section class="psec pc" aria-labelledby="pc-gr">
    <h2 id="pc-gr">Grievances and the Data Protection Board</h2>
    <p>Choose “Submit a privacy grievance” above and we will acknowledge and answer it as described in the <a href="/privacy-policy#grievance">Privacy Policy</a>. If you are not satisfied after that, you may approach the <a href="https://www.dpb.gov.in" target="_blank" rel="noopener">Data Protection Board of India</a>.</p>
  </section>
</main>
<script defer src="/assets/privacy-centre.js?v={ver('assets/privacy-centre.js')}"></script>
"""
    out += FOOT
    os.makedirs(os.path.join(ROOT, 'privacy-centre'), exist_ok=True)
    open(os.path.join(ROOT, 'privacy-centre', 'index.html'), 'w', encoding='utf-8').write(out)
    return path

BADGE = {'MAH-MBA/MMS CET': 'MAH CET', 'MHT-CET / CAP': 'MHT-CET', 'NMAT by GMAC': 'NMAT', 'TOEFL and GRE (ETS)': 'ETS', 'CLAT (Consortium of NLUs)': 'CLAT',
         'Study UK (British Council)': 'UK', 'Study in Australia': 'AUS', 'EducationUSA': 'USA', 'EduCanada': 'CAN', 'DAAD': 'DAAD',
         'Data Protection Board of India': 'DPB', 'National Medical Commission': 'NMC', 'Bar Council of India': 'BCI', 'NIRF rankings': 'NIRF'}

def link_card(name, anchor, note):
    url = re.search(r'href="([^"]+)"', anchor).group(1)
    host = text_of(anchor)
    return ('<a class="sp-lk" href="%s" target="_blank" rel="noopener"><span class="sp-bd">%s</span>'
            '<span class="sp-lt"><b>%s</b><small>%s</small><em>Official site ↗ %s</em></span></a>') % (url, html.escape(BADGE.get(name, name)[:10]), html.escape(name), html.escape(note), html.escape(host))

def KW(pg):
    h = pg['h1']
    if 'counselling' not in h.lower(): return ''
    return h if h[:2].isupper() else h[0].lower() + h[1:]
def build_stream(pg):
    path = '/' + pg['slug']
    sym = re.search(r'<symbol id="i-%s"[^>]*>(.*?)</symbol>' % pg['icon'], open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read(), re.S).group(1)
    icon = '<span class="sp-ic"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true">%s</svg></span>' % sym
    ld = [crumbs_ld([('Home', '/'), (pg['name'], path)])]
    sfaq = []
    if pg.get('faq'):
        # This page chooses its own questions, so the answer matches the page's subject.
        # An entry is (guide, index) or an inline (question, answer, guide).
        for it in pg['faq']:
            if isinstance(it[1], int):
                q, a = BY[it[0]]['faq'][it[1]]; sfaq.append((q, a, it[0]))
            else:
                sfaq.append(it)
    else:
        for gs in pg['guides']:
            if gs in BY and BY[gs]['faq'] and len(sfaq) < 4:
                q, a = BY[gs]['faq'][0]
                sfaq.append((q, a, gs))
    if sfaq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": text_of(q), "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}} for q, a, _ in sfaq]})
    # Service markup: what this page offers, who provides it, where. No price is stated because none is published.
    ld.append({"@context": "https://schema.org", "@type": "Service", "@id": DOMAIN + path + "#service",
               "name": pg['name'] + " admission counselling", "serviceType": "Education and admission counselling",
               "description": text_of(pg['desc']), "url": DOMAIN + path,
               "provider": {"@id": DOMAIN + "/#organization"}, "areaServed": {"@type": "Country", "name": "India"}})
    out = head(pg['title'], pg['desc'], path, ld).replace('content="article"', 'content="website"')
    glance = ''.join('<div class="sp-g"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in pg['glance'])
    sections = ''
    if pg.get('table'):
        sections += '<section class="sp-sec" aria-labelledby="sp-t"><h2 id="sp-t">Upcoming dates</h2><div class="tblwrap">%s</div><p class="fine">Checked %s. Dates can change. Always confirm on the exam’s official website.</p></section>' % (table(pg['table'][0], CF.exams_table_rows()), CF.exams_checked_long())
    if pg['slug'] == 'counsellors' and CF.counsellors_html():
        sections += CF.counsellors_html()
    if pg['links']:
        sections += '<section class="sp-sec" aria-labelledby="sp-l"><h2 id="sp-l">Official websites@@KW@@</h2><p>Always register and read notices on the official site. Admission Axis is not affiliated with any of these bodies, and the names below are shown only so you can find the right site.</p><div class="sp-links">%s</div><p class="fine">Checked %s. These are links to external websites that run under their own privacy policies.</p></section>' % (''.join(link_card(*l) for l in pg['links']), SP.CHECKED)
    sections += '<section class="sp-sec" aria-labelledby="sp-h"><h2 id="sp-h">How Admission Axis helps@@KW@@</h2>%s%s<p class="note">We guide and explain. Seats, results, visas and approvals are decided only by colleges, exam bodies and governments. We never guarantee admission.</p></section>' % ('<ul class="sp-ul">%s</ul>' % ''.join('<li>%s</li>' % h for h in pg['help']), ('' if (pg['slug'] == 'counsellors' and CF.counsellors_html()) else pg.get('extra', '')))
    if sfaq:
        sections += '<section class="sp-sec" aria-labelledby="sp-f"><h2 id="sp-f">Common questions@@KW@@</h2><div class="faq">%s</div></section>' % ''.join('<details><summary>%s</summary><p>%s <a href="/guides/%s/#faqs">More in the guide →</a></p></details>' % (q, a, gs) for q, a, gs in sfaq)
    rel = ''.join('<a class="card" href="/guides/%s/"><b>%s</b>%s<small>Read the guide →</small></a>' % (g, BY[g]['short'], html.escape(BY[g]['title'].split(':')[0])) for g in pg['guides'] if g in BY)
    if rel:
        sections += '<section class="sp-sec" aria-labelledby="sp-r"><h2 id="sp-r">Related guides</h2><div class="grid">%s</div></section>' % rel
    others = ''.join('<a class="card" href="/%s"><b>%s</b>%s<small>Open page →</small></a>' % (o['slug'], o['name'], html.escape(o['tag'])) for o in SP.PAGES if o['slug'] != pg['slug'])
    sections += '<section class="sp-sec" aria-labelledby="sp-o"><h2 id="sp-o">Explore other streams</h2><div class="grid">%s</div></section>' % others
    form = f"""<form id="spf" class="sp-form" novalidate data-service="{pg['service']}" data-edu="{pg['edu']}" data-course="{html.escape(pg['course'])}" aria-labelledby="spf-h">
      <h2 id="spf-h">Free counselling call</h2>
      <p class="fine">Tell us a little and we will call you. No fee is charged for this call.</p>
      <div class="grid2">
        <div><label class="lbl" for="sp-name">Full name *</label><input id="sp-name" name="name" class="fld" autocomplete="name" maxlength="100"><p class="err"></p></div>
        <div><label class="lbl" for="sp-phone">Phone number *</label><input id="sp-phone" name="phone" type="tel" inputmode="tel" class="fld" autocomplete="tel" maxlength="20"><p class="err"></p></div>
        <div class="full"><label class="lbl" for="sp-email">Email address *</label><input id="sp-email" name="email" type="email" class="fld" autocomplete="email" maxlength="120"><p class="err"></p></div>
        <div class="full"><fieldset class="sp-fs"><legend class="lbl">I am a *</legend><div class="opts"><label class="opt"><input type="radio" name="audience" value="Student"><span>Student</span></label><label class="opt"><input type="radio" name="audience" value="Parent"><span>Parent</span></label><label class="opt"><input type="radio" name="audience" value="Working Professional"><span>Professional</span></label></div></fieldset><p class="err"></p></div>
        <div class="full"><fieldset class="sp-fs"><legend class="lbl">This enquiry is for someone who is *</legend><div class="opts two"><label class="opt"><input type="radio" name="age_group" value="18_or_above"><span>18 or above</span></label><label class="opt"><input type="radio" name="age_group" value="under_18"><span>Under 18</span></label></div></fieldset><p class="err"></p></div>
        <div id="sp-minor" class="full sp-minor" hidden><label><input type="checkbox" name="guardian"> <span><strong>I am the parent or lawful guardian</strong> of this student, and I am sending this form on their behalf. Please enter <em>your own</em> contact details above.</span></label><p class="err"></p></div>
        <div class="full"><label class="lbl" for="sp-msg">Additional message (optional)</label><textarea id="sp-msg" name="message" rows="3" maxlength="1000" class="fld"></textarea></div>
        <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hp">
        <div class="full"><label class="chk"><input type="checkbox" name="consent"> <span>I agree to the processing of my personal information for education counselling and admission assistance, as described in the <a href="/privacy-policy">Privacy Policy</a>. *</span></label><p class="err"></p></div>
        <div class="full"><label class="chk"><input type="checkbox" name="marketing"> <span>I would like to receive admission updates, educational opportunities and promotional communications from Admission Axis via WhatsApp, email, SMS or telephone.</span></label></div>
      </div>
      <p class="fine">Used only to reply to you. Manage your data any time in the <a href="/privacy-centre">Privacy Centre</a>.</p>
      <button type="submit" id="sp-sub" class="btn">Request a free call</button>
      <div id="sp-st" role="status" aria-live="polite" class="pc-st"></div>
    </form>"""
    out += f"""<main>
<section class="sp-hero"><div class="wrap">
  <nav class="crumbs sp-crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span aria-current="page">{pg['name']}</span></nav>
  <div class="sp-hero-in">
  <div>
    {icon}
    <h1>{pg['h1']}</h1>
    <p class="lede">{pg['lede']}</p>
    <div class="sp-glance">{glance}</div>
  </div>
  {form}
  </div>
</div></section>
<div class="wrap sp-body">{sections}
<section class="sp-cta"><h2>Not sure where to start?</h2><p>Message us on WhatsApp or <a href="/#contact">use the full enquiry form</a>. We reply with honest, official-source guidance.</p><a class="btn" href="{PHONE_LINK}" target="_blank" rel="noopener">Chat on WhatsApp</a></section>
</div></main>

<script defer src="/assets/stream-form.js?v={ver('assets/stream-form.js')}"></script>
"""
    out += FOOT
    os.makedirs(os.path.join(ROOT, pg['slug']), exist_ok=True)
    kw = KW(pg)
    out = out.replace('Official websites@@KW@@', 'Official websites for ' + kw if kw else 'Official websites').replace('How Admission Axis helps@@KW@@', 'How Admission Axis helps with ' + kw if kw else 'How Admission Axis helps').replace('Common questions@@KW@@', 'Common questions about ' + kw if kw else 'Common questions')
    open(os.path.join(ROOT, pg['slug'], 'index.html'), 'w', encoding='utf-8').write(out)
    return path

def stamp_assets():
    """Adds a content hash (?v=) to local /assets/ references in src, href and srcset attributes, so files can be cached for a year."""
    pages = [os.path.join(ROOT, 'index.html'), os.path.join(ROOT, '404.html')]
    for d, _, fs in os.walk(ROOT):
        if any(x in d for x in ('node_modules', os.sep + 'admin', os.sep + '.git', 'design-source')): continue
        pages += [os.path.join(d, f) for f in fs if f == 'index.html']
    tok_re = re.compile(r'^(/?)(assets/[\w./-]+?\.(?:css|js|png|webp|jpg|jpeg|svg))(?:\?v=[0-9a-f]+)?(,?)$')
    def stamp_value(v):
        out = []
        for tok in re.split(r'(\s+)', v):
            m = tok_re.match(tok)
            if m and os.path.exists(os.path.join(ROOT, m.group(2))):
                tok = '%s%s?v=%s%s' % (m.group(1), m.group(2), ver(m.group(2)), m.group(3))
            out.append(tok)
        return ''.join(out)
    n = 0
    for fp in sorted(set(pages)):
        t = open(fp, encoding='utf-8').read()
        t2 = re.sub(r'\b(src|href|srcset)="([^"]*)"', lambda m: '%s="%s"' % (m.group(1), stamp_value(m.group(2))), t)
        if t2 != t:
            open(fp, 'w', encoding='utf-8').write(t2); n += 1
    return n

def build_sitemap():
    """Keeps every guide in sitemap.xml (with its CMS 'last reviewed' date); other URLs are kept as they are."""
    path = os.path.join(ROOT, 'sitemap.xml')
    xml = open(path, encoding='utf-8').read()
    lines = [l for l in xml.split('\n') if '<url>' in l and '/guides/' not in l.replace(DOMAIN + '/guides/</loc>', '')]
    head, tail = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">', '</urlset>'
    guide_lines = ['  <url><loc>%s/guides/%s/</loc><lastmod>%s</lastmod></url>' % (DOMAIN, g['slug'], g['updated_iso']) for g in G]
    out = []
    for l in lines:
        out.append(l)
        if l.strip().startswith('<url><loc>%s/guides/</loc>' % DOMAIN):
            out += guide_lines
    open(path, 'w', encoding='utf-8').write(head + '\n' + '\n'.join(out) + '\n' + tail + '\n')
    return len(out)

def build_search_index():
    """Writes assets/search-index.json: every guide, section, FAQ and stream page, for the home search box."""
    def cap(t, n): 
        t = re.sub(r'\s+', ' ', t).strip()
        return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + '…'
    E = []   # [type, title, snippet, url, keywords, body]
    for g in G:
        base = '/guides/%s/' % g['slug']
        name = g['short'] + (' guide' if g['kind'] == 'exam' else '')
        facts = ' '.join('%s %s' % f for f in g['facts'])
        E.append(['Guide', g['h1'], cap(g['desc'], 150), base, ' '.join([g['short'], g['group'], g['slug'].replace('-', ' ')]), cap(text_of(g['lede']) + ' ' + facts, 700)])
        for h, c in g['sections']:
            t = text_of(c)
            E.append(['Section', '%s: %s' % (name, h), cap(t, 140), base + '#' + slugify(h), g['short'], cap(t, 900)])
        for q, a in g['faq']:
            E.append(['Answer', text_of(q), cap(text_of(a), 140), base + '#faqs', g['short'], cap(text_of(a), 500)])
    for pg in SP.PAGES:
        links = ' '.join('%s %s' % (l[0], l[2]) for l in pg['links'])
        E.append(['Stream', pg['h1'], cap(pg['lede'], 150), '/' + pg['slug'], ' '.join([pg['name'], pg['course'], pg['tag']]), cap(' '.join(pg['help']) + ' ' + links, 900)])
    E.append(['Page', 'Privacy Policy and data protection', 'How we collect, use and protect personal information.', '/privacy-policy', 'privacy data consent cookies children parents delete retention rights dpdp', ''])
    E.append(['Page', 'Privacy Centre: access, correct or delete your data', 'Make a privacy request, withdraw consent or manage cookies.', '/privacy-centre', 'privacy delete correct access withdraw consent unsubscribe grievance cookies', ''])
    out = os.path.join(ROOT, 'assets', 'search-index.json')
    open(out, 'w', encoding='utf-8').write(json.dumps(E, ensure_ascii=False, separators=(',', ':')))
    h = ver('assets/search-index.json')
    ip = os.path.join(ROOT, 'index.html'); t = open(ip, encoding='utf-8').read()
    t2 = re.sub(r'/assets/search-index\.json\?v=[a-f0-9]*', '/assets/search-index.json?v=' + h, t)
    if t2 != t: open(ip, 'w', encoding='utf-8').write(t2)
    return len(E)


paths = []
total = 0
for g in G:
    p, w = build_guide(g); paths.append(p); total += w
paths.append(build_hub())
paths.append(build_privacy_policy())
paths.append(build_privacy_centre())
for _pg in SP.PAGES:
    paths.append(build_stream(_pg))
CF.fill_home(os.path.join(ROOT, 'index.html'), G)
# llms.txt: a plain-text map of the site for AI tools (optional; no AI company has confirmed it affects results).
_l = ['# Admission Axis', '',
      '> Education and career counselling for students and parents in India: MBA (CAT, XAT, SNAP, NMAT, CMAT), engineering (JEE, MHT-CET), medical (NEET), law, study abroad and college admissions. Office in Bavdhan, Pune. Admission Axis guides and explains; seats, results and approvals are decided only by institutes and official authorities. Guides cite official websites and show when they were last checked.', '',
      '## Stream pages']
for _p in SP.PAGES:
    _l.append('- [%s](%s/%s): %s' % (_p['title'].split(' | ')[0], DOMAIN, _p['slug'], text_of(_p['desc'])))
_l += ['', '## Guides']
for _g in G:
    _l.append('- [%s](%s/guides/%s/): %s' % (_g['title'], DOMAIN, _g['slug'], text_of(_g['desc'])))
_l += ['', '## Policies', '- [Privacy Policy](%s/privacy-policy)' % DOMAIN, '- [Privacy Centre](%s/privacy-centre)' % DOMAIN, '']
open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8').write('\n'.join(_l))
# Inline the Tailwind stylesheet in the home page head so the first paint does not wait for a CSS request.
_hp = os.path.join(ROOT, 'index.html')
_h = open(_hp, encoding='utf-8').read()
_css = open(os.path.join(ROOT, 'assets', 'tailwind.css'), encoding='utf-8').read().strip()
assert '</style' not in _css
_h = re.sub(r'<!--tw:start-->.*?<!--tw:end-->', lambda m: '<!--tw:start--><style>' + _css + '</style><!--tw:end-->', _h, flags=re.S)
open(_hp, 'w', encoding='utf-8').write(_h)
print('pages with stamped asset links:', stamp_assets())
print('sitemap urls:', build_sitemap())
print('search index entries:', build_search_index())
if PC.TBC_LOG:
    print('\n%d owner-to-confirm placeholders remain in the privacy pages:' % len(PC.TBC_LOG))
    for t in PC.TBC_LOG: print(' -', t[:110])
    if os.environ.get('PRIVACY_STRICT') == '1': sys.exit('PRIVACY_STRICT=1: refusing to build with placeholders. Fill them in scripts/privacy_content.py.')
print(len(G), 'guides,', total, 'words;', 'pages:', ' '.join(paths))
