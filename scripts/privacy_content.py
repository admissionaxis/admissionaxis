"""Privacy Policy + Privacy Centre content for Admission Axis.

Anything only the business owner can supply is wrapped in tbc(...). It renders as a visible
highlighted "[Owner to confirm: ...]" marker and is counted by the build script.
Set PRIVACY_STRICT=1 when building for production: the build then FAILS while any marker remains.
"""
import html

POLICY_VERSION = '1.0'          # keep in step with NOTICE_VERSION in api/_lib.js
EFFECTIVE = '11 December 2026'
UPDATED = '18 December 2026'
UPDATED_ISO = '2026-12-18'

TBC_LOG = []
def tbc(what):
    TBC_LOG.append(what)
    return '<mark class="tbc">[Owner to confirm: %s]</mark>' % html.escape(what)

EMAIL = 'contact.admissionaxis@gmail.com'
PHONE = '+91 91851 59516'
ENTITY = 'Vivek Gore, owner of Admission Axis'
ADDRESS = 'Admission Axis Office, 3rd Floor, Carrier Solution, Dhananjay Plaza, Near Bakaji Corner, Bavdhan, Pune, Maharashtra 411021'
OFFICER = 'Vivek Gore, Grievance Officer'

def ul(items): return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)
def table(head, rows, cls='ptbl'):
    h = ''.join('<th scope="col">%s</th>' % c for c in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td data-label="%s">%s</td>' % (head[i], c) for i, c in enumerate(r)) for r in rows)
    return '<div class="tblwrap"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cls, h, b)
def callout(t, kind='info'): return '<div class="callout %s">%s</div>' % (kind, t)

def sections():
    S = []
    S.append(('Introduction', f'''
<p>Admission Axis helps students, parents and working professionals in India choose courses, prepare for entrance examinations, shortlist colleges and complete admission steps. Doing that means handling personal information, and we take that responsibility seriously. We collect only what we need, tell you plainly what we do with it, and give you real control over it.</p>
<p>This website and the Admission Axis service are operated by: {ENTITY}. In this policy, “Admission Axis”, “we”, “us” and “our” mean that entity. Under India’s Digital Personal Data Protection Act, 2023 (“DPDP Act”) we act as a <strong>Data Fiduciary</strong>: we decide why and how your personal data is used.</p>
{callout('<strong>Legal status of this policy.</strong> The DPDP Act, 2023 and the Digital Personal Data Protection Rules, 2025 are being brought into force in phases. The Data Protection Board provisions took effect on notification of the Rules (November 2025); the Consent Manager provisions follow after 12 months; and most other obligations, including notice, consent, children’s data, security safeguards and data-principal rights, are scheduled to apply from <strong>13 May 2027</strong>. We are preparing for those dates and already follow them as good practice. This page describes our practices and is not a guarantee of full legal compliance, which also depends on how we operate day to day.')}'''))
    S.append(('Scope of this Privacy Policy', '''
<p>This policy applies to personal data we handle about:</p>''' + ul(['visitors to this website;','students, and parents or lawful guardians, who contact us or use our counselling and admission guidance;','counselling and admission applicants;','anyone who contacts us by phone, WhatsApp, email or in person; and','anyone who submits our digital enquiry form or a Privacy Centre request.']) + '''
<p>It does not cover other organisations’ websites that we link to (see section 16).</p>'''))
    S.append(('Information We Collect', f'''
<p>We separate what the website form <em>requires</em> from what you may <em>choose</em> to share.</p>
<h3>Collected through the website enquiry form</h3>''' + table(['Information','Required?','Why we need it'], [
 ['Full name','Required','To address you and record who we are speaking to.'],
 ['Mobile number','Required','To call or WhatsApp you about your enquiry.'],
 ['Email address','Required','To reply to you and send what you ask for.'],
 ['Whether you are a student, parent or working professional','Required','To tailor the conversation. For under-18 students, the enquiry must come from a parent or guardian (see section 7).'],
 ['Age group (under 18 or 18 and above)','Required','To apply the extra protections for children’s data.'],
 ['Current education level and service required','Required','To route you to the right counsellor.'],
 ['Preferred course and message','Optional','To prepare for your session. Please do not include sensitive details you do not want us to hold.'],
 ['Your consent choices, notice version and time','Recorded automatically','To keep a record of what you agreed to.'],
 ['A scrambled (hashed) form of your IP address, and your browser’s user-agent text','Recorded automatically','To block spam and abuse. We do not store your IP address in readable form.']]) + f'''
<h3>Information you may share during counselling</h3>
<p>If you choose to continue with counselling, we may ask for, or you may tell us, further details such as your city and state, qualifications, entrance exam scores and ranks, and course and college preferences, and a parent or guardian’s contact details. We collect these <strong>only if they are needed</strong> for the service you asked for, and only for that purpose. {'This website does not take payments, and it does not ask for your date of birth or for Aadhaar or other identity documents. If you choose to share academic or admission documents with us during counselling, we use them only to help with the application you asked us to assist with.'}</p>
<p><strong>We do not ask you for Aadhaar numbers, passwords or one-time passwords (OTPs) through this website.</strong> If a document is ever needed, we will tell you exactly which one and why, and you should send nothing more than that.</p>
<h3>Collected automatically by the website</h3>
<p>Your device and browser send technical data when you visit any website. If you allow analytics, Vercel Speed Insights also measures page speed (see section 9). We do not build profiles of visitors.</p>'''))
    S.append(('How We Collect Information', '''
<p>We collect personal data from you directly, through:</p>''' + ul(['our website enquiry form and the Privacy Centre;','WhatsApp messages you send to our official number (+91 91851 59516);','telephone calls and calls you ask us to make;','email sent to ' + EMAIL + ';','counselling sessions you book with us.']) + '<p>' + 'If we run advertising or social media campaigns that bring you to us, any enquiry you send is covered by this policy and used only for the purpose it states.' + '</p>'))
    S.append(('Purpose of Data Collection', '''
<p>We use personal data only for the purposes below, and not for unrelated purposes.</p>
<h3>Essential service purposes</h3>''' + ul(['career counselling, college shortlisting and admission guidance;','entrance examination counselling and checking eligibility for courses you ask about;','helping you with applications and counselling rounds;','talking to you and your parent or guardian about your enquiry (<strong>service communication</strong>), and customer support;','payment processing and record keeping, if you pay us for a service;','keeping our website secure, preventing spam and fraud; and','meeting legal obligations.']) + '''
<h3>Optional purposes (only if you say yes)</h3>
<p><strong>Promotional communication</strong> (admission updates, educational opportunities and offers by WhatsApp, email, SMS or phone) is separate from service communication. We send it only if you tick the separate, unticked-by-default promotional box. Saying no never affects the counselling you receive.</p>
<h3>Improving the website</h3>
<p>If you allow analytics, we use performance measurements to make the site faster and easier to use.</p>'''))
    S.append(('Consent and Lawful Processing', '''
<p>Under the DPDP Act we may process personal data with your <strong>consent</strong>, or for limited “legitimate uses” the Act lists, such as complying with a law or responding to a medical emergency.</p>
<p>For our enquiry form and counselling, the ground we rely on is your consent. Our requests for consent are designed to be:</p>''' + ul(['<strong>free</strong>: you can still browse the site and contact us another way if you decline;','<strong>specific and informed</strong>: the notice beside each tick-box says what we collect and why;','<strong>unconditional</strong>: you do not have to agree to promotions to get counselling;','<strong>unambiguous, by clear affirmative action</strong>: tick-boxes are never pre-ticked; and','<strong>withdrawable</strong>: see below.']) + '''
<h3>Withdrawing consent</h3>
<p>You can withdraw consent at any time, as easily as you gave it: use the <a href="/privacy-centre">Privacy Centre</a>, reply “STOP” to a WhatsApp or SMS promotion, use the unsubscribe link in an email, tell us on a call, or email us. Withdrawal does not affect what we did lawfully before you withdrew. If you withdraw consent for a service, we will stop processing and delete the data unless a law requires us to keep it.</p>
<p>We never treat agreement to this Privacy Policy as blanket consent for unrelated purposes.</p>'''))
    S.append(('Children’s Privacy and Parental Consent', f'''
<p>Many of our users are under 18. The DPDP Act treats anyone below 18 as a child and requires verifiable consent from a parent or lawful guardian before a child’s personal data is processed. It also prohibits tracking or behavioural monitoring of children and advertising directed at them. We do <strong>not</strong> assume that an education consultancy is automatically exempt from these rules.</p>
<h3>How we handle this today</h3>''' + ul(['Our enquiry form asks whether the enquiry concerns someone under 18. If so, <strong>a parent or lawful guardian must submit it</strong> and confirm they are the guardian. We take the parent or guardian’s own contact details and do not collect the child’s phone number or email through the form.','A tick-box is not proof of parental consent, and we do not treat it as such. Before we process a child’s details or hold a session about the child, we call the parent or guardian on the number they gave to confirm who they are and that they agree. Until then the enquiry is marked “pending guardian call-back”.','We collect the least information needed, and we do not ask children for identity documents through the website.','We do not track or monitor children’s behaviour, and we do not run advertising aimed at children. Conversion and advertising events are switched off for under-18 enquiries.','Parents and guardians can exercise every right in section 13 for their child through the <a href="/privacy-centre">Privacy Centre</a>.']) + '<p>' + 'We will review this process as the Digital Personal Data Protection Rules come fully into force on 13 May 2027, and update it if the Rules require a different way of verifying a parent or guardian.' + '</p>'))
    S.append(('Data Sharing and Third-Party Services', f'''
<p>We share personal data only where needed, with limited information, and under contracts or terms that restrict how it may be used.</p>''' + table(['Who','What for','What they receive'],[
 ['Vercel Inc.','Hosts this website and runs our enquiry form code; Speed Insights (if you allow analytics)','Technical request data, form contents while in transit, performance measurements'],
 ['Supabase','Secure database where enquiries, consent records and privacy requests are stored','Everything you submit through our forms'],
 ['Google Fonts (Google)','Delivers the website’s typefaces','Your IP address and browser details, when a page loads'],
 ['Google Tag Manager and Google Analytics (Google), only if you allow Analytics','Measure how the site is used so we can improve it','Your IP address, device and browser details, pages viewed and a pseudonymous identifier'],
 ['WhatsApp (Meta)','When you choose to message or call us on WhatsApp','What you send us, under WhatsApp’s own privacy terms'],
 ['Email provider (Resend), if enabled','Alerts our team to a new enquiry','Your enquiry details'],
 ['Cloudflare Turnstile, if enabled','Spam protection on forms','A challenge token and IP address'],
 ['Colleges, institutions and counselling partners','Only if you ask us to forward your details or apply on your behalf','Only the details you approve'],
 ['Government or law-enforcement authorities','Only when a law, court order or lawful request requires it','Only what is legally required']]) + f'''
<p>{'We use only the providers named above to run this website. Any other tool we use to talk to you, such as WhatsApp, email or SMS services, handles your details only on our instructions and only to deal with your enquiry.'}</p>
<p>{'We do not sell or rent your personal data. We do not share your details with colleges or other institutions unless you ask us to or agree to it first.'}</p>
<p>Google Tag Manager and Google Analytics 4 are installed on this site and load only if you allow Analytics (see section 9). Meta Pixel is not currently active.</p>'''))
    S.append(('Cookies and Tracking Technologies', f'''
<p id="cookies-intro">Cookies are small files stored on your device; similar technologies include local storage and tracking scripts. You choose which optional categories we may use through the banner on your first visit, and you can change your mind at any time with <a href="/privacy-centre#cookies" data-cookie-prefs>Cookie Preferences</a>. Nothing in the Analytics or Marketing categories loads until you allow it.</p>''' + table(['Name or tool','Provider','Category','Purpose','Retention','Status'],[
 ['aa_consent_v1 (browser local storage)','Admission Axis','Essential','Remembers your cookie choices','Up to 12 months, then we ask again','Active'],
 ['aa_lead_done (browser local storage)','Admission Axis','Essential','Remembers that you already sent a call-back request, so we do not show the call-back pop-up again','12 months','Active'],
 ['aa_lead_prompts (browser session storage)','Admission Axis','Essential','Counts how many times the call-back pop-up was shown in this visit, so it appears at most three times','Until you close the browser tab','Active'],
 ['Form anti-spam checks (no cookie)','Admission Axis','Essential','Hidden field and timing check that blocks bots','Not stored on your device','Active'],
 ['Vercel Speed Insights','Vercel Inc.','Analytics','Measures page speed and web vitals. Does not use cookies. Collects page address, device type, browser and country-level location','Per Vercel’s retention settings ' + '(see Vercel’s privacy policy)','Active only if you allow Analytics'],
 ['Google Analytics 4 (G-D5MFTBPYPW)','Google','Analytics','Measures how many people visit, which pages they read and how they found us. Uses cookies such as _ga. We switch off Google signals and ad personalisation for this property','Cookies last up to about 2 years; stored reports are kept for the period set in the Analytics property ' + '(up to 14 months)','Active only if you allow Analytics'],
 ['Google Tag Manager (container GTM-KLC954FZ)','Google','Analytics','Loads and manages measurement tags for this site. Collects page address, device and browser details, and a pseudonymous identifier, depending on the tags set up in the container ' + '(the tags are measurement tags only)','Set by the tags in the container ' + '(per each tag’s own settings)','Active only if you allow Analytics'],
 ['Meta Pixel','Meta Platforms','Marketing','Advertising measurement','—','Not in use'],
 ['Functional storage','—','Functional','No functional cookies are used today','—','Not in use']]) + '''
<p>If we start using a tool marked “Not in use”, we will update this table first, load it only after the relevant consent, and never use it for under-18 enquiries. Under Google Consent Mode, Google tags start in a “denied” state and are updated from your choice. Our choice banner treats “Reject non-essential” and “Accept all” as equals.</p>'''))
    S.append(('Data Storage and Retention', f'''
<p>Your enquiry, consent records and privacy requests are stored in a Supabase database. The database is hosted in Tokyo, Japan (Supabase region ap-northeast-1), so your data is stored outside India. Access to the database is limited to the Admission Axis team through server-side credentials.</p>
<p>We keep personal data only as long as the purpose requires. Our planned periods are:</p>''' + table(['Data','Retention','Status'],[
 ['Enquiries that do not become a counselling engagement','12 months from your last contact, then deleted or anonymised','Our current policy'],
 ['Counselling and admission records for active students','Until the end of the admission cycle we help you with, plus 12 months','Our current policy'],
 ['Payment and invoice records','For the period Indian tax and accounting law requires','Set by law'],
 ['Consent records (contain no name, phone or email)','While we hold your data, plus 3 years as evidence of consent','Our current policy'],
 ['Privacy requests and grievances','3 years from closure','Our current policy']]) + '''
<p>When a period ends, or you validly ask us to erase your data, we delete it from the database and from our working files, unless a law requires us to keep it. Inactive student records are reviewed on a regular schedule and removed. Backups are overwritten in the provider’s normal cycle.</p>'''))
    S.append(('Data Security', '''
<p>We use reasonable safeguards to protect personal data. Measures we have in place include:</p>''' + ul(['HTTPS for the whole website, with strict transport security and other protective browser headers;','server-side validation of every form and automatic spam and rate-limit checks;','a database that cannot be read or written from the public website: only our server code, using a secret key kept in protected environment settings and never in the website, can store enquiries;','IP addresses stored only as salted one-way hashes;','a restricted-access team and a policy to collect the minimum data needed.']) + '<p>' + 'We review who can access enquiry data and remove access when it is no longer needed.' + '</p><p>No system is perfectly secure, and we do not claim any security certification. Please do not send passwords or OTPs to us.</p>'))
    S.append(('Personal Data Breaches', '''
<p>If we discover a personal data breach, we will:</p>''' + ul(['identify and contain it quickly, for example by revoking access and rotating credentials;','assess what data and which people are affected, and the likely harm;','tell the Data Protection Board of India and each affected person without delay, and give the Board a detailed report within the time the Rules require (currently 72 hours); and','fix the cause and review our practices to prevent a repeat.']) + '<p>' + 'Vivek Gore is responsible for responding to any personal data breach.' + '</p>'))
    S.append(('Your Data Protection Rights', '''
<p>As a “Data Principal” you have these rights under the DPDP Act:</p>''' + ul(['<strong>Access:</strong> a summary of the personal data we process, what processing we do, and who we have shared it with;','<strong>Correction, completion and updating</strong> of inaccurate or incomplete data;','<strong>Erasure</strong> of data you no longer want us to hold, unless the law requires us to keep it;','<strong>Withdraw consent</strong> at any time;','<strong>Grievance redressal:</strong> to have a complaint about our handling of your data answered;','<strong>Nominate</strong> another person to exercise your rights if you die or become unable to do so; and','to approach the <strong>Data Protection Board of India</strong> if you are not satisfied, but only after you have first used our grievance process in section 18.']) + '''
<h3>How to exercise them</h3>
<p>Use the <a href="/privacy-centre">Privacy Centre</a> or email us. For a child’s data, the parent or guardian makes the request. <strong>To protect you, we verify identity before we disclose, change or delete anything</strong>, for example by calling back the number or emailing the address you gave us on your original enquiry. We will not ask for Aadhaar or other identity documents for this. A request is not treated as complete until we have verified you.</p>
<p>We will respond within the period set out in section 18. Some of these rights are scheduled to take full legal effect on 13 May 2027, but we will handle requests now.</p>'''))
    S.append(('Marketing Communications', '''
<p>We send promotional messages only to people who ticked the separate marketing box. Service messages about your own enquiry or counselling session are different and may be sent without it.</p>
<p>You can stop promotions at any time:</p>''' + ul(['<strong>WhatsApp and SMS:</strong> reply “STOP”, or tell us in chat;','<strong>Email:</strong> use the unsubscribe link, or write to us;','<strong>Phone calls:</strong> tell the caller, or ask us to add you to our do-not-call list;','<strong>Any channel:</strong> the “Unsubscribe from marketing” option in the <a href="/privacy-centre">Privacy Centre</a>.']) + '<p>' + 'We send promotional messages only to people who have agreed to them, and we follow India’s do-not-disturb rules for promotional calls and SMS.' + '</p>'))
    S.append(('Cross-Border Data Processing', f'''
<p>Some of our technology providers, such as Vercel, Supabase, Google and Meta, run global infrastructure, so your personal data may be processed or stored outside India. The DPDP Act allows transfers outside India except to countries the Central Government restricts by notification, and other Indian laws may impose stricter rules for particular sectors. We will not transfer personal data to a restricted country, and we will update this section if the rules change. {'Section 8 lists the providers we use, and section 10 says where our database is hosted.'}</p>'''))
    S.append(('External Websites and Links', '''
<p>This site links to official exam bodies, colleges, universities and other third-party websites, and to WhatsApp. They have their own privacy policies and we are not responsible for how they handle your data. Please read their policies before sharing personal information with them.</p>'''))
    S.append(('Changes to This Privacy Policy', f'''
<p>We may update this policy when our practices or the law change. The current version number and dates are shown at the top of this page (this is version {POLICY_VERSION}). For material changes we will show a notice on the website, and where the change affects how we use data you gave us, we will ask for fresh consent. Earlier versions are available on request.</p>'''))
    S.append(('Grievance Redressal and Contact Information', f'''
<div class="contact-card">
<dl>
<dt>Legal entity</dt><dd>{ENTITY}</dd>
<dt>Registered address</dt><dd>{ADDRESS}</dd>
<dt>Privacy contact email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a> {''}</dd>
<dt>Official contact number</dt><dd><a href="tel:+919185159516">{PHONE}</a> (also on WhatsApp)</dd>
<dt>Grievance contact</dt><dd>{OFFICER}</dd>
</dl></div>
<h3>How to raise a grievance</h3>
''' + '<ol class="steps"><li>Submit the “Submit a privacy grievance” option in the <a href="/privacy-centre">Privacy Centre</a>, or email us with the subject “Privacy grievance”. Say what happened and what you would like us to do.</li><li>You will get a reference number and an acknowledgement ' + 'within 7 days' + '.</li><li>We will investigate and reply ' + 'within 30 days' + '.</li><li>If you are still not satisfied after this process, you may complain to the <a href="https://www.dpb.gov.in" target="_blank" rel="noopener">Data Protection Board of India</a>.</li></ol>'))
    return S

# ---- Quick summary shown at the top of the policy ----
SUMMARY = [
 ('We ask for little', 'Name, phone and email, plus a few choices so we can help you.'),
 ('Promotions are optional', 'A separate, unticked box. Saying no never affects your counselling.'),
 ('Children are protected', 'Under-18 enquiries come from a parent or guardian, with a call-back.'),
 ('You are in control', 'Access, correct, delete or withdraw through the Privacy Centre.'),
]
