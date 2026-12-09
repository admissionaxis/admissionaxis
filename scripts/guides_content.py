# Content for the Admission Axis guides. Facts reflect official notices as reported up to 8 December 2026.
# Every page tells readers to confirm on the official website.

REVIEWED = '8 December 2026'
REVIEWED_ISO = '2026-12-08'

def table(head, rows):
    h = ''.join('<th>%s</th>' % c for c in head)
    b = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows)
    return '<table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (h, b)

def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)

def steps(items):
    return '<ol class="steps">%s</ol>' % ''.join('<li>%s</li>' % i for i in items)

def note(t):
    return '<p class="note">%s</p>' % t

G = []   # list of guide dicts

# ---------------------------------------------------------------- CAT
G.append(dict(
 slug='cat', kind='exam', group='MBA', short='CAT',
 title='CAT 2026: Pattern, Eligibility, Result and What to Do Next',
 h1='CAT 2026: exam pattern, eligibility, result and next steps',
 desc='CAT 2026 was held on 29 November 2026. Understand the pattern, marking scheme, eligibility, result timeline, IIM shortlisting and what to do before interview calls.',
 lede='The Common Admission Test is the main entrance exam for the IIMs and is accepted by many other B-schools. CAT 2026 was held on 29 November 2026. This guide covers the pattern, scoring, results and the steps that matter now.',
 facts=[('Conducted by','IIM Indore (for 2026)'),('Exam date','29 November 2026 (held)'),('Mode','Computer-based, 3 slots'),('Duration','120 minutes'),('Questions','68 (204 marks)'),('Official website','iimcat.ac.in')],
 sections=[
  ('What is CAT?', '<p>CAT is a computer-based aptitude test run each year by one of the IIMs on a rotating basis. Its percentile is the first filter for admission to the IIMs’ flagship MBA and PGP programmes, and hundreds of other management institutes use the same score for shortlisting.</p><p>The test measures verbal ability, data interpretation and logical reasoning, and quantitative aptitude. A good percentile gets you shortlisted; the final offer depends on later rounds such as a written ability test (WAT), group discussion (GD) and personal interview (PI), plus your academics and work experience.</p>'),
  ('CAT 2026 exam pattern', table(['Section','Questions','Time'],[['Verbal Ability and Reading Comprehension (VARC)','24','40 minutes'],['Data Interpretation and Logical Reasoning (DILR)','22','40 minutes'],['Quantitative Ability (QA)','22','40 minutes'],['<strong>Total</strong>','<strong>68</strong>','<strong>120 minutes</strong>']]) + '<p>Sections appear in a fixed order and each has its own 40-minute timer, so you cannot move between sections. Questions are a mix of multiple-choice (MCQ) and type-in-the-answer (TITA).</p><h3>Marking scheme</h3>' + ul(['+3 for every correct answer','−1 for a wrong MCQ','No negative marking for wrong TITA answers','No marks for unattempted questions']) + note('The IIMs convert raw scores into scaled scores and then percentiles, so the same raw score can map to different percentiles in different slots. Use your raw score only as a rough guide.')),
  ('Eligibility', '<p>You need a bachelor’s degree with at least 50% marks or equivalent CGPA (45% for SC, ST and PwD candidates) from a recognised university. Final-year students and candidates awaiting results can apply. There is no age limit and no limit on the number of attempts.</p>'),
  ('Answer key, result and scorecard', steps(['<strong>Response sheet and provisional key.</strong> After the exam, the IIMs publish each candidate’s responses and a provisional answer key on iimcat.ac.in, with a short window to raise objections for a fee.','<strong>Final key and result.</strong> The result is expected in early January 2027. Your scorecard shows section-wise and overall scaled scores and percentiles.','<strong>Download and save.</strong> Keep a PDF of your scorecard; colleges ask for it during applications and verification.'])),
  ('How IIMs shortlist after CAT', '<p>Each IIM publishes its own admission policy. Most use a two-step process: a <strong>shortlist</strong> based on minimum overall and sectional percentiles plus a composite score, and a <strong>final selection</strong> after WAT, GD or PI. Composite scores typically weight your CAT percentile, Class 10 and 12 marks, graduation marks, work experience and diversity factors such as gender or academic background.</p><p>Because weights differ, two candidates with the same percentile can get very different calls. Read each IIM’s policy on its own website before you decide where to apply.</p>'),
  ('Colleges beyond the IIMs', '<p>Many well-known institutes accept CAT, including the IITs’ management schools, FMS Delhi, MDI Gurgaon, SPJIMR, IMT and others. Most run separate applications with their own deadlines, so track them from December onwards. If your percentile is moderate, a balanced list of target and safe colleges protects you from ending the season without an offer.</p>'),
  ('What to do now: WAT, GD and PI preparation', ul(['Read two quality newspapers daily and keep short notes on business, economy and policy.','Practise timed essays of 300–400 words on abstract and current topics.','Prepare clear answers about your background, academics, work experience and why you want an MBA now.','Take mock interviews and ask for direct feedback.','Keep a backup plan: XAT (3 January 2027), CMAT (11 February 2027) and MAH-MBA CET (January 2027) are still ahead.'])),
 ],
 faq=[('When is the CAT 2026 result?','The result is expected in early January 2027 on iimcat.ac.in. Watch the official website for the exact date.'),
      ('Is there negative marking for TITA questions in CAT?','No. Wrong MCQ answers lose 1 mark, but there is no negative marking for type-in-the-answer questions.'),
      ('Can final-year students take CAT?','Yes. Students in the final year of their degree, or awaiting results, can apply, provided they meet the minimum marks requirement when they complete the degree.'),
      ('What CAT percentile do I need for an IIM?','There is no single number. Each IIM sets minimum overall and sectional percentiles and then uses a composite score that includes academics and work experience. Check each IIM’s admission policy.'),
      ('Which colleges accept CAT apart from the IIMs?','Many institutes, including IIT management schools, FMS Delhi, MDI Gurgaon, SPJIMR and IMT, accept CAT scores. Most need a separate application.')],
 sources=[('CAT official website','https://iimcat.ac.in')],
 related=['xat','snap','nmat','cmat','mba-admissions'],
))

# ---------------------------------------------------------------- XAT
G.append(dict(
 slug='xat', kind='exam', group='MBA', short='XAT',
 title='XAT 2027: Exam Date, Pattern, Marking Scheme and Preparation',
 h1='XAT 2027: date, pattern, marking scheme and preparation',
 desc='XAT 2027 is on 3 January 2027. See the section-wise pattern, negative marking, the skipped-question rule, colleges that accept XAT and a last-month preparation plan.',
 lede='The Xavier Aptitude Test is conducted by XLRI Jamshedpur and accepted by XLRI and many other B-schools. XAT 2027 is scheduled for Sunday, 3 January 2027.',
 facts=[('Conducted by','XLRI Jamshedpur'),('Exam date','3 January 2027'),('Timing','2:00 pm to 5:00 pm'),('Mode','Computer-based'),('Duration','3 hours'),('Official website','xatonline.in')],
 sections=[
  ('What is XAT?', '<p>XAT is one of India’s oldest MBA entrance tests. It is the gateway to XLRI’s programmes and is accepted by a large group of other institutes. Its Decision Making section, which tests how you reason through business and ethical situations, makes it different from CAT.</p>'),
  ('XAT 2027 exam pattern', table(['Part','Section','Questions (as reported)'],[['Part 1','Verbal and Logical Ability','26'],['Part 1','Decision Making','21'],['Part 1','Quantitative Ability and Data Interpretation','28'],['Part 2','General Knowledge','20']]) + '<p>Part 1 has a combined 170 minutes, and you can move between its three sections in any order. Part 2, General Knowledge, has 10 minutes.</p><h3>Marking scheme</h3>' + ul(['Part 1: −0.25 for each wrong answer','Unanswered questions: no penalty for the first 12 skipped questions; −0.10 for each one after that (the limit was raised from 8 to 12 for 2027, as reported)','General Knowledge marks are not used for the percentile, but some institutes, including XLRI, may consider them at a later stage']) + note('These figures are from the XAT 2027 notice as reported by education news sites. Confirm the final pattern on xatonline.in.')),
  ('Eligibility', '<p>Candidates with a bachelor’s degree of at least three years, or those in the final year of their degree, can apply. XAT does not set a minimum percentage for the exam itself, but individual institutes may set their own cut-offs.</p>'),
  ('Colleges that accept XAT', '<p>XLRI Jamshedpur and XLRI Delhi-NCR use XAT for their flagship programmes. Many other institutes, including XIM University, IMT, GIM Goa, TAPMI and SPJIMR (for some programmes), accept XAT scores. Each institute has its own application process.</p>'),
  ('Last-month preparation plan', ul(['Take full-length mocks in the exam slot (2 to 5 pm) so your energy peaks at the right time.','Practise Decision Making daily: read every option, identify the stakeholder, and choose the answer that is fair and practical.','Because skips beyond 12 now cost marks, plan which questions to attempt and which to leave before the exam.','Revise the last six months of current affairs for General Knowledge.'])),
  ('After XAT: next steps', '<p>XLRI publishes the provisional answer key and responses after the exam, followed by results in January. Shortlisted candidates then go through XLRI’s own rounds. Other institutes send their own interview calls. Use the time to prepare for essays, group discussions and interviews.</p>'),
 ],
 faq=[('When is XAT 2027?','XAT 2027 is on Sunday, 3 January 2027, from 2:00 pm to 5:00 pm.'),
      ('Is there negative marking in XAT?','Yes. Wrong answers in Part 1 lose 0.25 marks. After the first 12 unanswered questions, each further unanswered question loses 0.10 marks.'),
      ('Is General Knowledge counted in the XAT percentile?','No. GK is not used to calculate the percentile, although some institutes may look at it during final selection.'),
      ('Can I take both CAT and XAT?','Yes. Many candidates take both, because the exams open different sets of colleges.')],
 sources=[('XAT official website','https://xatonline.in'),('XLRI Jamshedpur','https://xlri.ac.in')],
 related=['cat','snap','nmat','mba-admissions'],
))

# ---------------------------------------------------------------- SNAP
G.append(dict(
 slug='snap', kind='exam', group='MBA', short='SNAP',
 title='SNAP 2026: Test Dates, Pattern, Attempts and GE-PIWAT',
 h1='SNAP 2026: dates, pattern, attempts and the GE-PIWAT round',
 desc='SNAP 2026 runs on 13, 19 and 26 December 2026. Learn the 60-question pattern, how multiple attempts work, the result date and how Symbiosis selects students.',
 lede='The Symbiosis National Aptitude Test is the entrance exam for MBA programmes at Symbiosis International University’s institutes, including SIBM Pune, SCMHRD and SIIB.',
 facts=[('Conducted by','Symbiosis International University'),('Test dates','13, 19 and 26 December 2026'),('Duration','60 minutes'),('Questions','60'),('Attempts','Up to 3, best score counts'),('Official website','snaptest.org')],
 sections=[
  ('What is SNAP?', '<p>SNAP is a short, fast-paced online test. After the result, each Symbiosis institute shortlists candidates for its own Group Exercise, Personal Interaction and Written Ability Test (GE-PIWAT).</p>'),
  ('SNAP 2026 exam pattern', '<p>SNAP has 60 questions in 60 minutes, covering English, analytical and logical reasoning, and quantitative ability with data interpretation. There are no sectional time limits.</p>' + ul(['+1 for each correct answer','−0.25 for each wrong answer']) + note('Check the 2026 information bulletin on snaptest.org for the exact section split and any changes this year.')),
  ('How multiple attempts work', '<p>You can register for one, two or all three test dates. If you take more than one, Symbiosis uses your best score for the final percentile. A second attempt is useful if the first did not go well, but each one costs a separate fee.</p>'),
  ('Eligibility', '<p>You need a bachelor’s degree with at least 50% marks (45% for SC and ST candidates) from a recognised university. Final-year students can apply.</p>'),
  ('Result and GE-PIWAT', steps(['<strong>Result.</strong> The SNAP 2026 result is expected on 12 January 2027 on snaptest.org.','<strong>Register for programmes.</strong> Register separately for each Symbiosis programme you want, before the deadline.','<strong>GE-PIWAT.</strong> Shortlisted candidates attend a group exercise, an interview and a written test. Your final score combines SNAP, GE-PIWAT and your profile.'])),
  ('Preparation tips', ul(['Speed matters more than depth: aim to attempt most questions with good accuracy.','Practise 60-minute mocks to build pacing.','Brush up on vocabulary, grammar and quick arithmetic.','Shortlist Symbiosis programmes early by specialisation, fees and placement record.'])),
 ],
 faq=[('How many times can I take SNAP 2026?','Up to three times, on 13, 19 and 26 December 2026. Your best score is used.'),
      ('When is the SNAP 2026 result?','The result is expected on 12 January 2027 on snaptest.org.'),
      ('Is there negative marking in SNAP?','Yes. Each wrong answer loses 0.25 marks.'),
      ('What is GE-PIWAT?','It is Symbiosis’s selection round after SNAP: a Group Exercise, a Personal Interaction and a Written Ability Test, run separately by each institute.')],
 sources=[('SNAP official website','https://snaptest.org')],
 related=['cat','nmat','xat','mba-admissions'],
))

# ---------------------------------------------------------------- NMAT
G.append(dict(
 slug='nmat', kind='exam', group='MBA', short='NMAT',
 title='NMAT 2026: Testing Window, Pattern, Scores and Retakes',
 h1='NMAT 2026: testing window, pattern, scores and retakes',
 desc='NMAT 2026 runs until 20 December 2026. See the three-section pattern, scaled scores from 36 to 360, retake rules and how NMIMS and other schools select students.',
 lede='NMAT by GMAC is the entrance exam for NMIMS and is accepted by several other B-schools in India and abroad. You choose your test date and centre within the testing window.',
 facts=[('Conducted by','GMAC'),('Testing window','2 November to 20 December 2026'),('Duration','120 minutes'),('Questions','108'),('Score range','36 to 360'),('Official website','mba.com/exams/nmat')],
 sections=[
  ('What is NMAT?', '<p>NMAT is a computer-based test that you schedule yourself. It is known for having no negative marking and for letting you retake the exam within the same testing window.</p>'),
  ('NMAT 2026 exam pattern', table(['Section','Questions','Time'],[['Language Skills','36','28 minutes'],['Quantitative Skills','36','52 minutes'],['Logical Reasoning','36','40 minutes'],['<strong>Total</strong>','<strong>108</strong>','<strong>120 minutes</strong>']]) + '<p>You choose the order of the sections before you start. Each section is timed separately.</p>' + ul(['No negative marking','Scaled scores: each section is scored, and the total ranges from 36 to 360'])),
  ('Retakes', '<p>You can take NMAT up to three times in a testing year, with at least 15 days between attempts. A no-show counts as an attempt. Retakes need separate registration and payment; for the 2026 window, retake registration runs until 17 December 2026 as reported.</p>' + note('Some schools, including NMIMS for certain programmes, may consider only specific attempts. Check each school’s admission policy before planning a retake.')),
  ('Eligibility', '<p>You need a bachelor’s degree with at least 50% marks, or must be in the final year of your degree. Individual schools may set different criteria.</p>'),
  ('After NMAT: next steps', ul(['Send your scores to the schools you want before their deadlines, through your NMAT account.','NMIMS runs its own shortlisting, followed by competency assessments and interviews.','Prepare for these rounds early, and keep backup exams in view.'])),
 ],
 faq=[('Is there negative marking in NMAT?','No. There is no penalty for wrong answers, so attempt every question.'),
      ('How many times can I take NMAT?','Up to three times in a testing year, with at least 15 days between attempts.'),
      ('What is a good NMAT score?','It depends on the school and programme. Check each school’s published cut-offs and admission policy.'),
      ('Can I choose the order of sections in NMAT?','Yes. You select the order of the three sections before you begin.')],
 sources=[('NMAT by GMAC','https://www.mba.com/exams/nmat'),('NMIMS','https://nmims.edu')],
 related=['cat','snap','cmat','mba-admissions'],
))

# ---------------------------------------------------------------- CMAT
G.append(dict(
 slug='cmat', kind='exam', group='MBA', short='CMAT',
 title='CMAT 2027: Exam Date, Pattern, Eligibility and Colleges',
 h1='CMAT 2027: exam date, pattern, eligibility and colleges',
 desc='CMAT 2027 is on 11 February 2027. Registration closes 20 December 2026. See the five-section pattern, marking scheme, eligibility and how AICTE colleges use CMAT.',
 lede='The Common Management Admission Test is conducted by the National Testing Agency for admission to AICTE-approved MBA and PGDM programmes across India.',
 facts=[('Conducted by','National Testing Agency (NTA)'),('Exam date','11 February 2027'),('Registration closes','20 December 2026'),('Duration','180 minutes'),('Questions','100 (400 marks)'),('Official website','cmat.nta.nic.in')],
 sections=[
  ('What is CMAT?', '<p>CMAT is a national-level test accepted by a large number of AICTE-approved institutes. It is a practical option for candidates who want a wider list of colleges or a backup to CAT.</p>'),
  ('CMAT 2027 exam pattern', table(['Section','Questions','Marks'],[['Quantitative Techniques and Data Interpretation','20','80'],['Logical Reasoning','20','80'],['Language Comprehension','20','80'],['General Awareness','20','80'],['Innovation and Entrepreneurship','20','80'],['<strong>Total</strong>','<strong>100</strong>','<strong>400</strong>']]) + ul(['+4 for each correct answer','−1 for each wrong answer','180 minutes, computer-based'])),
  ('Important dates', table(['Event','Date (as notified)'],[['Registration','23 November to 20 December 2026'],['Exam','11 February 2027'],['Answer key and result','February 2027']]) + note('NTA first listed 7 February 2027 in its calendar and later notified 11 February 2027. Always check cmat.nta.nic.in for the latest notice.')),
  ('Eligibility', '<p>Graduates in any discipline can apply, and final-year students whose results will be declared before admission are also eligible. There is no age limit.</p>'),
  ('How colleges use CMAT', '<p>Many AICTE-approved institutes shortlist directly on CMAT scores and then hold group discussions and interviews. Some states also use CMAT in their own MBA admission processes. Ask each college how it uses CMAT before you apply.</p>'),
  ('Preparation tips', ul(['General Awareness and Innovation and Entrepreneurship reward regular reading: keep short notes on business news, schemes and start-up terms.','Because wrong answers cost marks, attempt only when you can eliminate options.','Use NTA’s practice tests to get used to the interface.'])),
 ],
 faq=[('When is CMAT 2027?','CMAT 2027 is scheduled for 11 February 2027.'),
      ('What is the last date to apply for CMAT 2027?','Registration closes on 20 December 2026, as per the NTA notice.'),
      ('Is there negative marking in CMAT?','Yes. Each wrong answer loses 1 mark; a correct answer earns 4.'),
      ('Can final-year students apply for CMAT?','Yes, if their results will be declared before admission begins.')],
 sources=[('CMAT official website','https://cmat.nta.nic.in')],
 related=['cat','mah-mba-cet','nmat','mba-admissions'],
))

# ---------------------------------------------------------------- MAH-MBA CET
G.append(dict(
 slug='mah-mba-cet', kind='exam', group='MBA', short='MAH-MBA CET',
 title='MAH-MBA/MMS CET 2027: Dates, Two Attempts, Pattern and CAP',
 h1='MAH-MBA/MMS CET 2027: dates, two attempts, pattern and CAP',
 desc='MAH-MBA CET 2027 attempts are on 28–30 January and 1–3 April 2027. Learn how the two attempts work, the pattern, and how CAP rounds fill Maharashtra MBA seats.',
 lede='MAH-MBA/MMS CET is run by the Maharashtra State CET Cell for admission to MBA and MMS colleges in Maharashtra, including well-known institutes in Mumbai and Pune.',
 facts=[('Conducted by','State CET Cell, Maharashtra'),('Attempt 1','28–30 January 2027'),('Attempt 2','1–3 April 2027'),('Negative marking','None'),('Admission route','CAP rounds'),('Official website','cetcell.mahacet.org')],
 sections=[
  ('What is MAH-MBA CET?', '<p>MAH-MBA/MMS CET is the state entrance exam for management programmes in Maharashtra. Seats at government, aided and private colleges are allotted through the Centralised Admission Process (CAP), based on your CET percentile and preferences.</p>'),
  ('2027 dates and the two attempts', '<p>The CET Cell’s tentative calendar for 2027-28 lists two attempts: 28–30 January 2027 and 1–3 April 2027. Reports say the higher percentile of the two will be used for CAP merit lists. Registration dates were not yet announced at the time of writing.</p>' + note('Check cetcell.mahacet.org for registration dates, the final schedule and the attempt rules.')),
  ('Exam pattern', '<p>The test covers logical reasoning, abstract reasoning, quantitative aptitude, and verbal ability and reading comprehension. Earlier editions had 200 questions in 150 minutes with no negative marking. Education news sites report that the 2027 pattern has been revised to fewer questions in a shorter time, so wait for the official notice before you plan your pacing.</p>'),
  ('Eligibility', '<p>You need a bachelor’s degree of at least three years with at least 50% marks (45% for reserved categories of Maharashtra state candidates). Final-year students can apply. Domicile affects which seats you can claim, so keep your domicile certificate ready.</p>'),
  ('CAP: how seats are allotted', steps(['<strong>Register for CAP</strong> after the result and upload documents.','<strong>Document verification</strong> online or at a facilitation centre.','<strong>Provisional and final merit lists</strong> are published.','<strong>Option form</strong>: list colleges in your order of preference. Order matters.','<strong>Allotment rounds</strong>: accept, report and pay fees, or try for a better seat in the next round as the rules allow.'])),
  ('Tips', ul(['Reasoning carries the most weight in this exam; practise speed and accuracy.','There is no negative marking, so attempt every question.','Research colleges by fees and placements before filling your option form.'])),
 ],
 faq=[('When is MAH-MBA CET 2027?','The tentative dates are 28–30 January 2027 for the first attempt and 1–3 April 2027 for the second.'),
      ('Is there negative marking in MAH-MBA CET?','No.'),
      ('Which score is used if I take both attempts?','Reports say the higher percentile will be used for CAP. Confirm this in the official notice.'),
      ('Do I need a Maharashtra domicile?','Not to take the exam, but domicile decides which seat categories you can claim during CAP.')],
 sources=[('State CET Cell, Maharashtra','https://cetcell.mahacet.org')],
 related=['cmat','cat','mba-admissions','college-admissions'],
))

# ---------------------------------------------------------------- JEE Main
G.append(dict(
 slug='jee-main', kind='exam', group='Engineering', short='JEE Main',
 title='JEE Main 2027: Session Dates, Pattern, Eligibility and JoSAA',
 h1='JEE Main 2027: session dates, pattern, eligibility and JoSAA',
 desc='JEE Main 2027 Session 1 is on 20–24 and 28 January 2027, Session 2 on 2–7 April 2027. See the pattern, marking scheme, eligibility and how JoSAA admission works.',
 lede='JEE Main is the national engineering entrance exam conducted by the National Testing Agency. It is the route to NITs, IIITs and other central institutes, and the qualifying exam for JEE Advanced.',
 facts=[('Conducted by','National Testing Agency (NTA)'),('Session 1','20–24 and 28 January 2027'),('Session 2','2–7 April 2027'),('Session 2 registration','5 January to 3 February 2027'),('Mode','Computer-based'),('Official website','jeemain.nta.nic.in')],
 sections=[
  ('What is JEE Main?', '<p>JEE Main has Paper 1 for B.E./B.Tech and Paper 2 for B.Arch and B.Planning. It is held in two sessions; if you take both, your better NTA score is used for your rank.</p>'),
  ('Exam pattern (Paper 1)', '<p>In recent sessions, Paper 1 had 75 questions, 25 each in Physics, Chemistry and Mathematics, for 300 marks in 3 hours. Each subject has multiple-choice and numerical-answer questions.</p>' + ul(['+4 for each correct answer','−1 for each wrong answer']) + note('Confirm the 2027 pattern and marking in the NTA information bulletin before your final revision.')),
  ('Important dates', table(['Event','Date (as notified)'],[['Session 1 exam','20, 21, 22, 23, 24 and 28 January 2027'],['Session 1 admit card','Around 13 January 2027'],['Session 1 result','February 2027'],['Session 2 registration','5 January to 3 February 2027'],['Session 2 exam','2–7 April 2027']])),
  ('Eligibility', ul(['You must have passed Class 12 or be appearing in 2027, with Physics and Mathematics, plus Chemistry or another permitted subject for B.Tech.','There is no age limit; the number of years you can appear is set by the bulletin.','For admission to NITs, IIITs and CFTIs through JoSAA, you generally need at least 75% in Class 12 (65% for SC and ST) or a place in the top 20 percentile of your board.'])),
  ('From JEE Main to a seat', steps(['<strong>JEE Advanced:</strong> the top 2,50,000 candidates in Paper 1 (across categories) can register for JEE Advanced, the route to the IITs.','<strong>JoSAA:</strong> seats at NITs, IIITs and other central institutes are allotted through JoSAA counselling, usually from June.','<strong>CSAB:</strong> seats left vacant after JoSAA are filled through CSAB special rounds.','<strong>State counselling:</strong> many states also admit through JEE Main or their own CET.'])),
  ('Preparation tips', ul(['Finish the full syllabus once before January, then revise from your own notes.','Analyse every mock: note the topic, the reason for the mistake and the fix.','Use Session 1 as a real attempt, and Session 2 to improve.'])),
 ],
 faq=[('When is JEE Main 2027 Session 1?','Session 1 is on 20, 21, 22, 23, 24 and 28 January 2027.'),
      ('When is JEE Main 2027 Session 2?','Session 2 is on 2–7 April 2027. Registration runs from 5 January to 3 February 2027.'),
      ('Which score counts if I take both sessions?','Your better NTA score of the two sessions is used for your rank.'),
      ('How many candidates qualify for JEE Advanced?','The top 2,50,000 candidates in JEE Main Paper 1, across all categories, who meet the other criteria.')],
 sources=[('JEE Main official website','https://jeemain.nta.nic.in'),('JoSAA','https://josaa.nic.in'),('CSAB','https://csab.nic.in')],
 related=['jee-advanced','mht-cet','college-admissions'],
))

# ---------------------------------------------------------------- JEE Advanced
G.append(dict(
 slug='jee-advanced', kind='exam', group='Engineering', short='JEE Advanced',
 title='JEE Advanced 2027: Date, Eligibility, Pattern and IIT Admission',
 h1='JEE Advanced 2027: date, eligibility, pattern and IIT admission',
 desc='JEE Advanced 2027 is on 23 May 2027, organised by IIT Delhi. Check eligibility, attempt limits, the two-paper format, the AAT and how IIT seats are allotted.',
 lede='JEE Advanced is the entrance exam for the IITs. It is organised by one IIT each year; for 2027, IIT Delhi is the organising institute.',
 facts=[('Organising institute','IIT Delhi'),('Exam date','23 May 2027'),('Papers','Two, 3 hours each, both compulsory'),('Who can apply','Top 2,50,000 in JEE Main Paper 1'),('Attempts','Two, in consecutive years'),('Official website','jeeadv.ac.in')],
 sections=[
  ('What is JEE Advanced?', '<p>JEE Advanced decides admission to undergraduate programmes at all IITs. Only candidates who qualify through JEE Main Paper 1 can register.</p>'),
  ('Eligibility', ul(['Rank among the top 2,50,000 candidates (across categories) in JEE Main 2027 Paper 1.','Appear at most twice, in two consecutive years.','Meet the Class 12 year and subject conditions in the official brochure.','Candidates already admitted to an IIT through JoSAA may not be eligible; read the brochure for exceptions.'])),
  ('Exam pattern', '<p>There are two papers of 3 hours each, and both are compulsory. Each covers Physics, Chemistry and Mathematics. Question types and marking change from year to year and are explained in the brochure. For 2027, IIT Delhi has announced that an on-screen basic calculator will be available, as reported.</p>' + note('Read the JEE Advanced 2027 information brochure on jeeadv.ac.in for the final pattern and rules.')),
  ('After the result', steps(['<strong>JoSAA:</strong> register and fill choices of IITs and branches in order of preference. JoSAA also covers NITs, IIITs and other institutes.','<strong>Architecture Aptitude Test (AAT):</strong> needed for B.Arch at IITs that offer it; register after the result.','<strong>Seat acceptance:</strong> follow each round’s instructions to accept, freeze, float or slide your seat.'])),
  ('Preparation tips', ul(['Focus on concepts and multi-step problems rather than speed alone.','Practise full mock papers in two sittings on the same day.','Revise JEE Main topics too: they form the base for Advanced.'])),
 ],
 faq=[('When is JEE Advanced 2027?','On 23 May 2027, organised by IIT Delhi.'),
      ('Who can take JEE Advanced 2027?','The top 2,50,000 candidates in JEE Main 2027 Paper 1 who meet the other eligibility conditions.'),
      ('How many times can I take JEE Advanced?','At most twice, in two consecutive years.'),
      ('How are IIT seats allotted?','Through JoSAA counselling, based on your JEE Advanced rank and choices.')],
 sources=[('JEE Advanced official website','https://jeeadv.ac.in'),('JoSAA','https://josaa.nic.in')],
 related=['jee-main','college-admissions','mht-cet'],
))

# ---------------------------------------------------------------- MHT-CET
G.append(dict(
 slug='mht-cet', kind='exam', group='Engineering', short='MHT-CET',
 title='MHT-CET 2027: Dates, PCM and PCB Pattern, CAP Rounds',
 h1='MHT-CET 2027: dates, PCM and PCB pattern, and CAP rounds',
 desc='MHT-CET 2027: PCB on 8–13 April and PCM on 16–26 April 2027. See the pattern, marking scheme with no negative marking, and how CAP fills Maharashtra seats.',
 lede='MHT-CET is the Maharashtra state entrance test for engineering, pharmacy and agriculture courses. It is run by the State CET Cell.',
 facts=[('Conducted by','State CET Cell, Maharashtra'),('PCB group','8–13 April 2027'),('PCM group','16–26 April 2027'),('Duration','3 hours'),('Negative marking','None'),('Official website','cetcell.mahacet.org')],
 sections=[
  ('What is MHT-CET?', '<p>MHT-CET is taken by students seeking admission to engineering (PCM) or pharmacy and allied courses (PCB, and PCM for some) in Maharashtra. Seats are allotted through the Centralised Admission Process (CAP).</p>'),
  ('MHT-CET exam pattern', table(['Group','Subjects','Questions','Marks'],[['PCM','Physics 50, Chemistry 50 (1 mark each); Mathematics 50 (2 marks each)','150','200'],['PCB','Physics 50, Chemistry 50, Biology 100 (1 mark each)','200','200']]) + '<p>Physics and Chemistry share the first 90 minutes; Mathematics or Biology gets the next 90 minutes. There is no negative marking.</p>'),
  ('2027 dates', table(['Group','First attempt','Second attempt (tentative)'],[['PCB','8–13 April 2027','6–8 May 2027'],['PCM','16–26 April 2027','10–15 May 2027']]) + note('These dates are from the CET Cell’s tentative calendar released on 16 November 2026. Confirm on cetcell.mahacet.org.')),
  ('Eligibility', '<p>You must have passed or be appearing for Class 12 with Physics and Chemistry, plus Mathematics for engineering or Biology for pharmacy and allied courses. Admission criteria, including minimum marks and domicile, are set in the CAP information brochure.</p>'),
  ('CAP: from result to seat', steps(['<strong>Registration</strong> and document upload for CAP.','<strong>Verification</strong> of documents such as domicile, category and income certificates.','<strong>Merit lists</strong>, provisional and final.','<strong>Option form</strong>: list colleges and branches in order of preference.','<strong>Allotment rounds</strong>: accept your seat or wait for a better option as the rules allow.'])),
  ('Preparation tips', ul(['The syllabus is mainly Class 12 (with some Class 11 topics): use the State Board textbooks thoroughly.','Speed matters: aim to finish Physics and Chemistry well within 90 minutes.','No negative marking, so attempt every question.'])),
 ],
 faq=[('When is MHT-CET 2027?','PCB is on 8–13 April 2027 and PCM on 16–26 April 2027, as per the tentative calendar.'),
      ('Is there negative marking in MHT-CET?','No.'),
      ('Is there a second attempt in MHT-CET 2027?','The tentative calendar lists a second attempt in May 2027. Check the official notice for the rules.'),
      ('How are seats allotted after MHT-CET?','Through CAP rounds run by the State CET Cell, based on your merit and option form.')],
 sources=[('State CET Cell, Maharashtra','https://cetcell.mahacet.org')],
 related=['jee-main','college-admissions','neet-ug'],
))

# ---------------------------------------------------------------- NEET UG
G.append(dict(
 slug='neet-ug', kind='exam', group='Medical', short='NEET UG',
 title='NEET UG 2027: Expected Date, Pattern, Eligibility and Counselling',
 h1='NEET UG 2027: expected date, pattern, eligibility and counselling',
 desc='NEET UG 2027 is expected in early May 2027. Understand the 720-mark pattern, eligibility, and how MCC and state counselling fill MBBS and BDS seats.',
 lede='NEET UG is the single national entrance exam for MBBS, BDS and AYUSH courses in India, conducted by the National Testing Agency.',
 facts=[('Conducted by','National Testing Agency (NTA)'),('Exam date','Expected early May 2027'),('Questions to attempt','180'),('Total marks','720'),('Marking','+4 / −1'),('Official website','neet.nta.nic.in')],
 sections=[
  ('What is NEET UG?', '<p>NEET UG scores are used for admission to MBBS, BDS, BAMS, BHMS, BUMS and BSMS seats across India, including government, private and deemed universities.</p>'),
  ('Exam pattern', table(['Subject','Questions','Marks'],[['Physics','45','180'],['Chemistry','45','180'],['Biology (Botany and Zoology)','90','360'],['<strong>Total</strong>','<strong>180</strong>','<strong>720</strong>']]) + ul(['+4 for each correct answer','−1 for each wrong answer']) + note('The NEET UG 2027 notification had not been published at the time of writing. Reports differ on whether the 2027 exam will move to computer-based testing, so wait for the official bulletin on neet.nta.nic.in.')),
  ('Eligibility', ul(['Passed or appearing in Class 12 with Physics, Chemistry, Biology/Biotechnology and English.','Minimum aggregate in PCB: 50% for general category, 40% for SC, ST and OBC, 45% for general PwD candidates.','Minimum age of 17 years by 31 December of the admission year.'])),
  ('Counselling after NEET', steps(['<strong>MCC counselling</strong> covers 15% all-India quota seats in government colleges, plus deemed and central universities, AIIMS and JIPMER.','<strong>State counselling</strong> covers the remaining state quota seats and many private colleges. Register with your state’s authority separately.','<strong>Rounds:</strong> several rounds, followed by a stray vacancy round. Track every round, because seats open up late.'])),
  ('Preparation tips', ul(['NCERT Biology is the foundation: read it line by line and revise often.','Practise timed full-length papers to build stamina for the full 3-hour paper.','Because of negative marking, skip questions you cannot narrow down.'])),
 ],
 faq=[('When is NEET UG 2027?','The official date is awaited. NEET UG is usually held in early May.'),
      ('How many questions are there in NEET UG?','Candidates attempt 180 questions for 720 marks: 45 Physics, 45 Chemistry and 90 Biology.'),
      ('Is there negative marking in NEET?','Yes. A correct answer earns 4 marks and a wrong answer loses 1.'),
      ('What is the difference between MCC and state counselling?','MCC fills all-India quota and central or deemed university seats. State authorities fill state quota seats. You can register for both.')],
 sources=[('NEET UG official website','https://neet.nta.nic.in'),('Medical Counselling Committee (MCC)','https://mcc.nic.in'),('National Medical Commission','https://www.nmc.org.in')],
 related=['college-admissions','mht-cet','career-counselling'],
))

# ---------------------------------------------------------------- Topic guides
G.append(dict(
 slug='mba-admissions', kind='topic', group='Guides', short='MBA admissions',
 title='MBA Admissions 2027: Exams, Timeline, Shortlists and Interviews',
 h1='MBA admissions 2027: the complete Admission Axis guide',
 desc='Plan MBA admissions for 2027: which exams to take, the season timeline, how B-schools shortlist, WAT-GD-PI preparation and how to choose between offers.',
 lede='MBA admission in India is a sequence: entrance exams, a realistic shortlist, separate applications, then written tests and interviews. This guide puts the 2027 season in order.',
 facts=[('Main exams','CAT, XAT, SNAP, NMAT, CMAT, MAH-MBA CET'),('Exam season','November to April'),('Selection rounds','WAT, GD, PI'),('Offers','February to May')],
 sections=[
  ('Choose your exams', '<p>Pick exams by the colleges you want, not by popularity. The IIMs need CAT; XLRI needs XAT; Symbiosis needs SNAP; NMIMS uses NMAT; many AICTE colleges accept CMAT; Maharashtra colleges use MAH-MBA CET. Most aspirants combine two or three.</p>' + table(['Exam','Date for the 2027 intake'],[['CAT 2026','29 November 2026 (held)'],['NMAT 2026','Until 20 December 2026'],['SNAP 2026','13, 19 and 26 December 2026'],['XAT 2027','3 January 2027'],['MAH-MBA CET 2027','28–30 January and 1–3 April 2027'],['CMAT 2027','11 February 2027']])),
  ('Build a realistic shortlist', '<p>Group colleges into three bands: <strong>dream</strong> (just above your expected score), <strong>target</strong> (your score fits their recent shortlists) and <strong>safe</strong> (comfortably within reach). Compare fees, placements, location, specialisations and return on investment, using each college’s official placement report where available.</p>'),
  ('Applications and deadlines', '<p>Most B-schools run their own applications, separate from exam registration. Deadlines cluster between December and February. Keep a tracker with each college’s fee, deadline, documents and login details.</p>'),
  ('WAT, GD and PI', ul(['<strong>WAT:</strong> a short essay on a current or abstract topic. Practise structure: a clear position, two arguments, a counterpoint and a conclusion.','<strong>GD:</strong> listen first, add one strong point with evidence, and help the group reach a conclusion.','<strong>PI:</strong> know your own story: academics, work, gaps, goals and why this college. Expect questions on your graduation subject and current affairs.'])),
  ('Choosing between offers', '<p>Compare the total cost, placement record (median, not just the highest package), batch profile, location and specialisation strengths. Check refund rules before paying acceptance fees to more than one college.</p>'),
 ],
 faq=[('Which MBA entrance exams should I take?','Choose by the colleges you want: CAT for the IIMs, XAT for XLRI, SNAP for Symbiosis, NMAT for NMIMS, and CMAT or MAH-MBA CET for many state and AICTE colleges.'),
      ('Can I get a good MBA without CAT?','Yes. XAT, SNAP, NMAT, CMAT and MAH-MBA CET lead to many respected programmes.'),
      ('When do MBA interviews happen?','Mostly between January and April, after exam results.')],
 sources=[('CAT','https://iimcat.ac.in'),('XAT','https://xatonline.in'),('SNAP','https://snaptest.org'),('NMAT','https://www.mba.com/exams/nmat'),('CMAT','https://cmat.nta.nic.in'),('State CET Cell','https://cetcell.mahacet.org')],
 related=['cat','xat','snap','nmat','cmat','mah-mba-cet'],
))

G.append(dict(
 slug='college-admissions', kind='topic', group='Guides', short='Counselling rounds',
 title='Counselling Rounds Explained: JoSAA, CSAB, MCC and State CAP',
 h1='Counselling rounds explained: JoSAA, CSAB, MCC and state CAP',
 desc='How engineering and medical counselling works in India: registration, choice filling, seat allotment, documents and rounds in JoSAA, CSAB, MCC and Maharashtra CAP.',
 lede='In India, most engineering and medical seats are allotted through counselling, not direct applications. Missing one registration window can cost a seat. This guide explains how each process works.',
 facts=[('Engineering (central)','JoSAA, then CSAB'),('Engineering (Maharashtra)','CAP via State CET Cell'),('Medical (all-India)','MCC'),('Medical (state)','State authorities')],
 sections=[
  ('How counselling works', steps(['<strong>Register</strong> on the counselling portal and pay the fee, if any.','<strong>Fill choices</strong>: colleges and courses in your order of preference. Order is everything; the system gives you the highest choice your rank allows.','<strong>Seat allotment</strong> in rounds, based on rank, category, quota and choices.','<strong>Accept and report</strong>: upload documents, pay the seat fee and report as instructed.','<strong>Later rounds</strong>: improve your seat if the rules allow, or exit before deadlines to avoid losing fees.'])),
  ('JoSAA and CSAB (engineering)', '<p>JoSAA allots seats at IITs, NITs, IIITs and other central institutes using JEE Advanced and JEE Main ranks. After JoSAA, CSAB runs special rounds for seats left vacant at NITs, IIITs and other institutes. Past opening and closing ranks are published on josaa.nic.in and are the best guide to where you may get a seat.</p>'),
  ('MCC and state counselling (medical)', '<p>MCC runs counselling for 15% all-India quota seats in government medical colleges, deemed and central universities, AIIMS and JIPMER. State authorities run counselling for state quota seats. You can, and usually should, register for both. Rounds continue up to a stray vacancy round, so keep tracking.</p>'),
  ('Maharashtra CAP', '<p>The State CET Cell runs CAP for engineering, pharmacy and MBA seats in Maharashtra, using MHT-CET or MAH-MBA CET scores. Steps include registration, document verification, merit lists, option forms and allotment rounds.</p>'),
  ('Documents to keep ready', ul(['Class 10 and 12 marksheets and certificates','Entrance exam admit card and scorecard','Photo ID such as Aadhaar or passport','Category, caste validity and non-creamy layer certificates, if applicable','Domicile certificate for state quota seats','Income certificate, if applicable','Passport-size photographs and transfer or migration certificate'])),
 ],
 faq=[('Can I register for both MCC and state counselling?','Yes. Most NEET candidates register for both to maximise their options.'),
      ('Does the order of choices matter?','Yes. The system allots the highest choice your rank allows, so list colleges in your true order of preference.'),
      ('What happens if I miss a counselling round?','You may lose the chance to get or upgrade a seat in that round. Track every schedule on the official portal.')],
 sources=[('JoSAA','https://josaa.nic.in'),('CSAB','https://csab.nic.in'),('MCC','https://mcc.nic.in'),('State CET Cell, Maharashtra','https://cetcell.mahacet.org')],
 related=['jee-main','jee-advanced','neet-ug','mht-cet'],
))

G.append(dict(
 slug='career-counselling', kind='topic', group='Guides', short='Choosing a career',
 title='How to Choose a Stream and Career After Class 10 and 12',
 h1='How to choose a stream and career after Class 10 and 12',
 desc='A practical guide to choosing a stream after Class 10 and a course after Class 12: compare interests, aptitude, options and outcomes, and avoid common mistakes.',
 lede='Choosing a stream or a course is a big decision, but it is a next step, not a lifelong sentence. This guide gives a simple way to decide with clarity.',
 facts=[('Who it is for','Students, parents and professionals'),('Time needed','A few focused weeks'),('Key inputs','Interests, aptitude, options, outcomes')],
 sections=[
  ('Start with you', ul(['<strong>Interests:</strong> which subjects and activities do you enjoy enough to do every day?','<strong>Aptitude:</strong> where do your marks, projects and feedback show strength?','<strong>Values:</strong> what matters most to you: stability, creativity, impact or income?'])),
  ('Map the options', '<p>After Class 10, the main streams are Science (PCM or PCB), Commerce and Humanities, each opening different degrees. After Class 12, list the courses each stream allows, the entrance exams they need and the colleges that offer them. Talk to students currently in those courses.</p>'),
  ('Check the outcomes', '<p>For every option, look at the typical first job, further study, the cost of the course and the time it takes. Avoid choosing only by what friends or relatives are doing.</p>'),
  ('Common mistakes', ul(['Choosing a stream only for its perceived status.','Ignoring the entrance exams a course requires.','Leaving the decision until after board results, when application windows are already open.'])),
  ('For working professionals', '<p>If you are planning a career change or further study, start with the skills you already have, the roles they transfer to, and whether you need a degree, a certification or experience. An MBA, a specialised master’s or upskilling courses each suit different goals.</p>'),
 ],
 faq=[('Is it too late to change my stream after Class 11?','Not always. Many students switch, but it means extra effort to catch up. Talk to your school and a counsellor early.'),
      ('Do aptitude tests decide my career?','They are one input. Combine them with your interests, marks and the realities of each career.')],
 sources=[('National Career Service (Government of India)','https://www.ncs.gov.in')],
 related=['college-admissions','mba-admissions','neet-ug','jee-main'],
))

G.append(dict(
 slug='study-abroad', kind='topic', group='Guides', short='Study abroad',
 title='Study Abroad: How to Shortlist Countries and Universities',
 h1='Study abroad: how to shortlist countries and universities',
 desc='A step-by-step guide to studying abroad: choosing a country, shortlisting universities, tests such as IELTS, GRE and GMAT, applications, funding and visas.',
 lede='Choosing where to study abroad depends on your course, marks, budget, test scores and intake, not on what is popular this year. Use this process to build a sound shortlist.',
 facts=[('Common tests','IELTS, TOEFL, PTE, GRE, GMAT, SAT'),('Main intakes','Autumn and spring'),('Start planning','12–18 months ahead')],
 sections=[
  ('Step-by-step process', steps(['<strong>Define the course</strong> and the career it should lead to.','<strong>Set a budget</strong> for tuition and living costs, and decide how you will fund it.','<strong>Choose countries</strong> by course strength, cost, work rights after study and visa rules.','<strong>Shortlist universities</strong> in three bands: ambitious, target and safe.','<strong>Take the tests</strong> your universities require: English language tests and, for some courses, GRE, GMAT or SAT.','<strong>Apply</strong> with a strong statement of purpose, recommendations and a CV.','<strong>Visa and travel</strong>: follow the official immigration website of your chosen country.'])),
  ('Check everything on official sources', '<p>Entry requirements, deadlines, fees and visa rules change often. Always verify on the university’s own website and the country’s official immigration website before you apply or pay.</p>'),
  ('Funding', '<p>Look for university scholarships, government scholarships and education loans. Read eligibility and repayment terms carefully, and plan for living costs, not just tuition.</p>'),
 ],
 faq=[('When should I start planning to study abroad?','Ideally 12 to 18 months before your intended intake, to leave time for tests, applications and visas.'),
      ('Do I need the GRE or GMAT?','It depends on the course and university. Many master’s programmes need them; some waive them. Check each university’s requirements.')],
 sources=[('GMAC (GMAT)','https://www.mba.com'),('ETS (GRE and TOEFL)','https://www.ets.org')],
 related=['mba-admissions','career-counselling'],
))
