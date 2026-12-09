"""Builds /guides/*, /guides/index.html and /privacy/index.html from guides_content.py.
Run from anywhere:  python3 scripts/build_guides.py
"""
import json, os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from guides_content import G, REVIEWED, REVIEWED_ISO

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # site folder
DOMAIN = 'https://admissionaxis.com'
PHONE_LINK = 'https://wa.me/919185159516'
BY = {g['slug']: g for g in G}

def slugify(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

def head(title, desc, path, extra_ld):
    ld = ''.join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False, separators=(',', ':')) for x in extra_ld)
    return f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Admission Axis">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="color-scheme" content="light only">
<meta name="format-detection" content="telephone=no">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Poppins:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/guides/guide.css">
{ld}<!-- Vercel Speed Insights (HTML version; enable Speed Insights in the Vercel project first) -->
<script>window.si=window.si||function(){{(window.siq=window.siq||[]).push(arguments)}};</script>
<script defer src="/_vercel/speed-insights/script.js"></script>
</head>
<body>
<header class="top"><div class="wrap">
  <a href="/" aria-label="Admission Axis home"><img src="/assets/logo-header.png" alt="Admission Axis" width="200" height="129"></a>
  <nav aria-label="Main"><a href="/">Home</a><a href="/#career">Career Counselling</a><a href="/#admissions">College Admissions</a><a href="/guides/">Guides</a><a href="/#contact">Contact</a></nav>
  <a class="btn" href="/#contact">Book a consultation</a>
</div></header>
'''

FOOT = f'''<footer><div class="wrap">
  <p>© 2026 Admission Axis. Your Future. Your Direction.<br>Admission decisions are made only by institutes and official counselling authorities.</p>
  <p><a href="/guides/">All guides</a> · <a href="/#contact">Contact</a> · <a href="/privacy/">Privacy Policy</a><br>+91 91851 59516 · contact.admissionaxis@gmail.com</p>
</div></footer>
</body>
</html>
'''

ORG = {"@type": "Organization", "name": "Admission Axis", "url": DOMAIN + "/",
       "logo": {"@type": "ImageObject", "url": DOMAIN + "/assets/logo-transparent.png"}}

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]}

def text_of(h):
    return html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h))).strip()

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
    crumb_name = g['short'] + (' guide' if g['kind'] == 'exam' else '')
    pick = {'MBA': 'MBA', 'Engineering': 'Engineering (JEE / state CET)', 'Medical': 'Medical (NEET)'}.get(g['group'], 'Career Counselling')
    article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": g['h1'], "description": g['desc'],
                  "datePublished": REVIEWED_ISO, "dateModified": REVIEWED_ISO, "inLanguage": "en-IN",
                  "author": {"@type": "Organization", "name": "Admission Axis counselling team", "url": DOMAIN + "/"},
                  "publisher": ORG, "mainEntityOfPage": DOMAIN + path, "image": DOMAIN + "/assets/og-image.png"}
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": text_of(q), "acceptedAnswer": {"@type": "Answer", "text": text_of(a)}} for q, a in g['faq']]}
    bc = crumbs_ld([('Home', '/'), ('Guides', '/guides/'), (crumb_name, path)])
    out = head(g['title'], g['desc'], path, [article_ld, bc, faq_ld])
    out += f'''<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/guides/">Guides</a> › <span>{crumb_name}</span></nav>
  <p class="eyebrow" style="margin-top:22px">{g['group']} guide</p>
  <h1>{g['h1']}</h1>
  <p class="lede">{g['lede']}</p>
  <p class="byline"><span>By the Admission Axis counselling team</span><span>Last reviewed {REVIEWED}</span><span>{mins} min read</span></p>
  <ul class="facts">{facts}</ul>
  <div class="layout">
    <article>
{body}
      <h2 id="faqs">Frequently asked questions</h2>
      <div class="faq">{faq_html}</div>
      <section class="cta"><h2>Talk to an Admission Axis counsellor</h2><p>Get a realistic plan for your exam, colleges and counselling rounds. We guide, you decide.</p><div class="row"><a class="btn" href="/#contact">Book a consultation</a><a class="btn ghost" href="{PHONE_LINK}" target="_blank" rel="noopener">WhatsApp us</a></div></section>
      <h2 id="sources">Official sources</h2>
      <ul class="sources">{src}</ul>
      <p class="note">Dates, patterns and rules change every year. This guide reflects official notices as reported up to {REVIEWED}. Always confirm on the official website before you register or pay.</p>
      <h2>Related guides</h2>
      <ul class="related">{rel}</ul>
    </article>
    <aside><div class="toc"><p>On this page</p><ol>{toc}</ol><a class="btn" href="/#contact">Get a counselling call</a></div></aside>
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
    out = head('Admission Axis Guides: MBA, JEE and NEET Exams and Admissions', desc, path, ld)
    out += f'''<main class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>Guides</span></nav>
  <p class="eyebrow" style="margin-top:22px">Admission Axis guides</p>
  <h1>Exam and admission guides, in plain language</h1>
  <p class="lede">Dates, patterns, eligibility, results and counselling for India’s main entrance exams, checked against official notices. Last reviewed {REVIEWED}.</p>
  {blocks}
  <section class="cta"><h2>Not sure which exam or college fits you?</h2><p>Share your scores and goals, and a counsellor will help you build a realistic plan.</p><div class="row"><a class="btn" href="/#contact">Book a consultation</a><a class="btn ghost" href="{PHONE_LINK}" target="_blank" rel="noopener">WhatsApp us</a></div></section>
</main>
'''
    out += FOOT
    os.makedirs(os.path.join(ROOT, 'guides'), exist_ok=True)
    open(os.path.join(ROOT, 'guides', 'index.html'), 'w', encoding='utf-8').write(out)
    return path

def build_privacy():
    path = '/privacy/'
    desc = 'How Admission Axis collects, uses and protects the personal information you share through our enquiry form, phone, WhatsApp and email.'
    out = head('Privacy Policy | Admission Axis', desc, path, [crumbs_ld([('Home', '/'), ('Privacy Policy', path)])]).replace('content="article"', 'content="website"')
    out += f'''<main class="wrap" style="max-width:820px">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <span>Privacy Policy</span></nav>
  <h1>Privacy Policy</h1>
  <p class="byline"><span>Last updated {REVIEWED}</span></p>
  <p>This policy explains what information Admission Axis collects when you contact us, why we collect it and how we protect it. If you have any questions, email <a href="mailto:contact.admissionaxis@gmail.com">contact.admissionaxis@gmail.com</a>.</p>
  <h2>What we collect</h2>
  <ul><li>Details you enter in the enquiry form: name, phone number, email address, whether you are a student, parent or working professional, education level, the service you need, a preferred course and your message.</li><li>Your consent to be contacted about your enquiry.</li><li>Basic technical data to prevent spam: a one-way scrambled (hashed) version of your IP address and your browser’s user-agent. We do not store your IP address itself.</li><li>Anything you choose to share with us by phone, WhatsApp or email.</li></ul>
  <h2>How we use it</h2>
  <ul><li>To reply to your enquiry and provide the counselling you ask for.</li><li>To prevent spam and abuse of our enquiry form.</li></ul>
  <p>We do not sell your information. We do not share it with colleges or other organisations without your permission.</p>
  <h2>Where it is stored</h2>
  <p>Enquiries are stored in a secured database run by our hosting and database providers, which process the data on our behalf. Access is limited to the Admission Axis team.</p>
  <h2>How long we keep it</h2>
  <p>We keep enquiry details only as long as needed to respond and to support you through your admission process, and then delete them. You can ask us to delete them sooner.</p>
  <h2>Your choices</h2>
  <p>You can ask to see, correct or delete the information we hold about you, or withdraw your consent to be contacted, by emailing <a href="mailto:contact.admissionaxis@gmail.com">contact.admissionaxis@gmail.com</a>.</p>
  <h2>Website performance measurement</h2>
  <p>We use Vercel Speed Insights to measure how quickly our pages load, so we can keep the site fast. It collects anonymous performance data such as load times, page address, device type and browser. It does not use cookies and does not identify you.</p>
  <p>If we add other analytics tools in future, we will update this policy to describe them and how to opt out.</p>
  <h2>Changes to this policy</h2>
  <p>We may update this policy from time to time. The date at the top shows the latest version.</p>
</main>
'''
    out += FOOT
    os.makedirs(os.path.join(ROOT, 'privacy'), exist_ok=True)
    open(os.path.join(ROOT, 'privacy', 'index.html'), 'w', encoding='utf-8').write(out)
    return path

paths = []
total = 0
for g in G:
    p, w = build_guide(g); paths.append(p); total += w
paths.append(build_hub())
paths.append(build_privacy())
print(len(G), 'guides,', total, 'words;', 'pages:', ' '.join(paths))
