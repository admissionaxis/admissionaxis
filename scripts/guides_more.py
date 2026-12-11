# Evergreen parent and student guides. These avoid fees, dates and cut-offs that change every year.
# Every guide tells readers to confirm on the official website or regulator.
from guides_content import G, ul, steps, note

G.append(dict(
 slug='which-stream-after-class-10', kind='topic', group='Guides', short='Stream after Class 10',
 title='Which Stream After Class 10? Science, Commerce or Arts',
 h1='Which stream after Class 10? Science, commerce or arts',
 desc='A calm guide for students and parents to choose between science, commerce and arts after Class 10: what each stream keeps open, common mistakes and questions to ask.',
 lede='The stream you choose in Class 11 shapes which entrance exams you can write later. It does not decide your whole life, but a few doors do close if you choose without information. This guide helps you decide with facts, not pressure.',
 facts=[('Decision point','End of Class 10'),('Main streams','Science, Commerce, Arts / Humanities'),('Open to any stream','Law (CLAT), civil services after graduation, design, journalism'),('Needs Physics, Chemistry, Biology','NEET (medical)')],
 sections=[
  ('Decide with three questions', steps(['<strong>What do you enjoy?</strong> Look at the subjects you read without being told to, not only the ones with high marks.','<strong>What are you good at?</strong> Compare your Class 9 and 10 marks by subject. Maths and Science marks matter most if you are leaning towards Science.','<strong>What do you want to keep open?</strong> Write down two or three careers you might like and check what each one needs after Class 12.'])),
  ('What each stream keeps open', ul(['<strong>Science (PCM):</strong> engineering and architecture entrances such as JEE Main, plus pure sciences, data and computing courses.','<strong>Science (PCB):</strong> medical entrance through NEET, and biology and life-science degrees.','<strong>Commerce:</strong> B.Com, BBA, economics, chartered accountancy and company secretary routes, and many management degrees.','<strong>Arts / Humanities:</strong> law, psychology, journalism, design, languages, social sciences and, after graduation, civil services.']) + note('Rules differ by board and state. Confirm the exact eligibility for any exam you are aiming at on its official website.')),
  ('Common mistakes to avoid', ul(['Choosing Science only because friends or relatives did, without checking if you enjoy Physics and Maths.','Treating Commerce or Arts as a “second choice”. Each leads to strong careers when chosen deliberately.','Deciding from a single result. Look at your interests and your marks over a longer period.','Ignoring the daily workload. Science with coaching can mean long hours, so plan for it honestly.'])),
  ('Questions to ask before you finalise', ul(['Which Class 12 subjects do the courses I like require?','Can I change stream later? Ask the school, since rules and seats differ.','What will this stream mean for my daily schedule and my family’s budget?','Who can give me an unbiased view? A school counsellor or a career counsellor can help.'])),
 ],
 faq=[('Can I change my stream after starting Class 11?','It depends on the board and the school. Some schools allow a change within the first weeks, others do not. Ask your school before you choose, not after.'),
      ('Can I study engineering after Commerce or Arts?','Most engineering courses need Physics and Maths in Class 12, so these streams usually do not lead there directly. Check the eligibility of the exact course you want.'),
      ('Can I become a doctor without Biology?','NEET for MBBS requires Physics, Chemistry and Biology or Biotechnology in Classes 11 and 12, so Biology is needed.'),
      ('Is Science the best stream?','No. The best stream is the one that fits your interests and strengths, and keeps your preferred careers open.')],
 sources=[('CBSE','https://www.cbse.gov.in'),('NTA (NEET, JEE Main, CUET)','https://nta.ac.in')],
 related=['career-counselling','college-admissions','neet-ug','jee-main'],
))

G.append(dict(
 slug='college-selection-checklist', kind='topic', group='Guides', short='College checklist',
 title='How to Choose a College: A Checklist Before You Pay Any Fee',
 h1='How to choose a college: a checklist before you pay any fee',
 desc='A practical checklist for students and parents: verify recognition, read placement claims carefully, add up the full cost and get refund terms in writing before paying.',
 lede='Brochures show the best photographs and the highest salaries. Use this checklist to look past the brochure before you commit your money or your years.',
 facts=[('Check first','Recognition of the college and the course'),('Ask for in writing','Total fees and refund policy'),('Be careful with','Highest-package claims and “guaranteed” promises'),('Official sources','UGC, AICTE, NMC, NIRF')],
 sections=[
  ('1. Is the college and the course recognised?', '<p>Do not rely on the brochure or a consultant’s word. Check the regulator for your field on its own website:</p>' + ul(['<strong>UGC</strong> for universities and most degree courses.','<strong>AICTE</strong> for engineering, management and other technical programmes.','<strong>NMC</strong> for MBBS and other medical programmes.','<strong>Bar Council of India</strong> for law degrees.']) + '<p>Check the course name as well as the college name. A college can be recognised while one specific course is not.</p>'),
  ('2. Read placement claims carefully', ul(['Ask how many students were eligible and how many were placed, not only the highest package.','Look for the median salary, which is more honest than the maximum.','Ask for the list of recruiters and the roles offered.','Speak to current students or recent alumni, not only the admissions office.'])),
  ('3. Add up the full cost', '<p>Tuition is only part of it. Add hostel and food, exam and lab fees, deposits, travel and books, then multiply by the length of the course. Ask the college for a year-wise fee schedule on paper.</p>'),
  ('4. Get refund terms in writing', '<p>Before paying a large amount, ask for the refund and withdrawal policy in writing, with dates. Pay only to the institution’s official account and keep the receipt. If a counselling process decides your seat, do not pay a private person to “block” it.</p>'),
  ('5. Use rankings as one input', '<p>The National Institutional Ranking Framework (NIRF) publishes government rankings. A ranking is useful, but it is one input. Course fit, location, cost and your own goals matter just as much.</p>'),
 ],
 faq=[('How do I check if a college is approved?','Search for the college on the relevant regulator’s official website, such as UGC, AICTE or NMC, and confirm that the specific course is listed.'),
      ('Is a high NIRF rank enough to choose a college?','No. It is one input. Also check the course, the faculty, the total cost, the location and the outcomes for students like you.'),
      ('Should I trust the highest-package claim in a brochure?','Treat it with caution. Ask for the median package and for how many students were placed out of how many eligible.'),
      ('Can I get my fee back if I withdraw?','It depends on the college and the rules that apply to it. Ask for the refund policy in writing before you pay.')],
 sources=[('UGC','https://www.ugc.gov.in'),('AICTE','https://www.aicte-india.org'),('NMC','https://www.nmc.org.in'),('NIRF','https://www.nirfindia.org')],
 related=['college-admissions','mba-admissions','admission-scams-warning-signs','admission-documents-checklist'],
))

G.append(dict(
 slug='admission-scams-warning-signs', kind='topic', group='Guides', short='Admission scams',
 title='Admission Scams: Warning Signs Every Parent Should Know',
 h1='Admission scams: warning signs every parent should know',
 desc='How to spot fake admission guarantees, unofficial payment requests and phishing before you lose money, and where to report fraud in India.',
 lede='Every admission season, families lose money to people who promise seats they cannot give. Knowing a few warning signs can protect your savings and your child’s year.',
 facts=[('Rule one','No one can guarantee a seat in a counselling-based course'),('Rule two','Pay only through official portals or the institution’s account'),('Rule three','Never share an OTP or portal password'),('Report fraud','cybercrime.gov.in or helpline 1930')],
 sections=[
  ('Warning signs', ul(['<strong>A guaranteed seat or rank.</strong> Seats in counselling-based courses are allotted by merit through the official process, not by a person.','<strong>“Management quota” in a government college.</strong> Government seats are filled through official counselling.','<strong>Pressure to pay today</strong> “before the seat is gone”.','<strong>Cash to an individual</strong>, or a request to pay into a personal account, with no proper receipt.','<strong>A request for your OTP, password or exam-portal login.</strong> No genuine helper needs these.','<strong>A lookalike website</strong> with a slightly different address from the official one.','<strong>Promises to “improve” your marks, rank or paper.</strong> These are illegal and unsafe.'])),
  ('How to stay safe', steps(['<strong>Find the official website yourself</strong>, by searching or from a trusted notice. Official education sites often end in .nic.in, .gov.in or .ac.in.','<strong>Pay only on the official payment page</strong> or to the institution’s own account, and keep the receipt.','<strong>Ask for everything in writing</strong>: fees, services and refund terms.','<strong>Do not hand over your login.</strong> Do the registration yourself or with a parent beside you.','<strong>Take your time.</strong> A genuine seat survives a day of checking.'])),
  ('If you have already paid', ul(['Keep every receipt, message, call number and screenshot.','Tell your bank at once and ask them to act on the transaction.','Report the fraud on the National Cyber Crime Reporting Portal (cybercrime.gov.in) or call helpline 1930.','Inform the college or counselling authority if your admission is affected.'])),
  ('How Admission Axis works', '<p>Admission Axis does not guarantee seats, ranks or results, and does not ask for your OTP or your portal passwords. Colleges and counselling authorities decide admissions. We explain the process and point you to the official source. Read more on our <a href="/privacy-policy">Privacy Policy</a> page.</p>'),
 ],
 faq=[('Can a consultant guarantee me a seat?','No. In counselling-based courses seats are allotted by the official authority based on rank, category, choices and availability. Be careful about anyone who promises otherwise.'),
      ('Is it safe to share my OTP with a counsellor?','No. Never share an OTP or password with anyone. You should register and fill choices yourself, or with a parent beside you.'),
      ('What is “management quota”?','Some private institutions have a management or institute quota under rules set by their state or regulator. It should appear in the official brochure or counselling notice, and fees should be paid to the institution’s own account against a receipt.'),
      ('Where do I report an online fraud in India?','Report it on the National Cyber Crime Reporting Portal at cybercrime.gov.in or call 1930, and inform your bank immediately.')],
 sources=[('National Cyber Crime Reporting Portal','https://cybercrime.gov.in'),('UGC (list of fake universities)','https://www.ugc.gov.in')],
 related=['college-selection-checklist','college-admissions','admission-documents-checklist'],
))

G.append(dict(
 slug='admission-documents-checklist', kind='topic', group='Guides', short='Documents checklist',
 title='Documents Needed for College Admission: A Practical Checklist',
 h1='Documents needed for college admission: a practical checklist',
 desc='A checklist of the documents commonly asked for during college admission and counselling in India, with tips to avoid last-minute problems.',
 lede='Missing or mismatched documents cause more last-minute stress than almost anything else in admissions. Start collecting early and keep three copies of everything.',
 facts=[('Start collecting','As soon as results are out, or earlier'),('Keep','Originals, self-attested copies and scans'),('Always check','The exact list in the official counselling notice'),('Digital copies','DigiLocker, where accepted')],
 sections=[
  ('Commonly required documents', ul(['Class 10 and Class 12 marksheets and certificates.','Entrance exam admit card and scorecard or rank letter.','Photo ID proof, as asked by the portal (for example Aadhaar, passport or another government ID).','Recent passport-size photographs and a scanned signature.','Category certificate (SC, ST, OBC-NCL or EWS) in the prescribed format, if you are claiming a reservation.','Domicile or residence certificate, if you are applying for a state quota.','Transfer or migration certificate from your last school or board.','Income certificate, if you are applying for a scholarship or fee concession.','Medical fitness certificate, where the course requires it.']) + note('The exact list differs for each exam, state and college. The official counselling notice is the only list that counts.')),
  ('Avoid last-minute problems', ul(['Check that your name, date of birth and parents’ names match on every document. Fix mismatches early, because corrections can take weeks.','Apply for category, domicile and income certificates early. Certificates can take time, and some have a validity rule in the notice.','Keep scans in the file size and format the portal asks for.','Use DigiLocker for digital copies of marksheets, if the authority accepts them.'])),
  ('Keep your documents safe', '<p>Upload documents only on the official portal or hand them to the institution you are admitted to. Do not send marksheets or ID proofs over chat to people you do not know. The enquiry forms on the Admission Axis website do not ask for documents.</p>'),
 ],
 faq=[('Do I need original documents?','Usually you must show the originals when you report to the college, and submit self-attested copies. Check the notice for the exact rule.'),
      ('What if my name is different on two documents?','Correct it with the issuing authority as early as possible, and ask the admission authority what proof they accept while it is pending.'),
      ('Which documents does an OBC-NCL or EWS candidate need?','The category or EWS certificate in the prescribed format, with the validity rule stated in the official notice. Read the notice carefully.'),
      ('Can I use DigiLocker?','Many authorities accept documents from DigiLocker, but not all. Confirm this in the official notice for your exam or counselling.')],
 sources=[('DigiLocker','https://www.digilocker.gov.in'),('NTA','https://nta.ac.in')],
 related=['college-admissions','college-selection-checklist','admission-scams-warning-signs','neet-ug'],
))

G.append(dict(
 slug='mba-vs-pgdm', kind='topic', group='Guides', short='MBA vs PGDM',
 title='MBA vs PGDM: What Is the Difference and Which Should You Choose?',
 h1='MBA vs PGDM: what is the difference and which should you choose?',
 desc='MBA and PGDM are both management programmes in India. Learn how they differ in recognition and structure, what matters more than the name, and how to choose.',
 lede='Applicants often ask whether an MBA is better than a PGDM. The honest answer is that the label matters less than the institute’s approval, teaching quality and outcomes. Here is how they differ.',
 facts=[('MBA','A degree, awarded by a university or its affiliated college'),('PGDM','A postgraduate diploma, awarded by an autonomous institute'),('Typical duration','Two years for both'),('Check','AICTE approval and equivalence if you need it')],
 sections=[
  ('The basic difference', '<p>An <strong>MBA</strong> is a degree awarded by a university or one of its affiliated colleges, so it follows the university’s syllabus. A <strong>PGDM</strong> is a postgraduate diploma awarded by an autonomous institute, which can update its curriculum quickly. Many well-known institutes award a PGDM, and many universities award an MBA.</p>'),
  ('What matters more than the name', ul(['<strong>Approval:</strong> check that the programme is approved by AICTE, or recognised by the relevant authority.','<strong>Faculty and curriculum:</strong> look at who teaches and what is covered.','<strong>Placements:</strong> ask for median salaries and the number of students placed, not only the highest package.','<strong>Alumni and industry links:</strong> speak to recent graduates.','<strong>Total cost:</strong> compare fees against realistic outcomes.'])),
  ('When the label can matter', '<p>If you plan to apply for some government jobs, a PhD or a teaching post, check whether a PGDM is accepted as equivalent to an MBA for that purpose. The Association of Indian Universities (AIU) handles equivalence, and each employer or university sets its own rule. Ask before you decide.</p>'),
  ('How to apply', '<p>Most good programmes use a national or state entrance such as CAT, XAT, SNAP, NMAT or CMAT, followed by a group discussion or interview. Read our guides for each exam and shortlist institutes that match your score and your goals.</p>'),
 ],
 faq=[('Is a PGDM valid for government jobs and PhD?','It depends on the recruiting body or university. Many accept an approved PGDM as equivalent to an MBA, but you should check the exact rule before you apply.'),
      ('Is an MBA better than a PGDM?','Not by default. The institute’s approval, teaching and placement record matter more than the name of the qualification.'),
      ('Do both need an entrance exam?','Most good programmes in both categories use an entrance exam such as CAT, XAT, SNAP, NMAT or CMAT, followed by a group discussion or interview.'),
      ('How do I check AICTE approval?','Search for the institute on the AICTE website and confirm that the specific programme is listed.')],
 sources=[('AICTE','https://www.aicte-india.org'),('Association of Indian Universities','https://aiu.ac.in')],
 related=['cat','xat','snap','nmat','cmat','mba-admissions'],
))

G.append(dict(
 slug='exam-result-stress-parents', kind='topic', group='Guides', short='Result stress',
 title='When Results Disappoint: How Parents Can Support Their Child',
 h1='When results disappoint: how parents can support their child',
 desc='A gentle guide for parents on supporting a child after a disappointing exam or board result, what options remain open and when to seek professional help.',
 lede='A low result can feel like the end of everything for a teenager, and for a parent too. In almost every case it is not. This guide shows what helps in the first days and how to look at the options calmly.',
 facts=[('First step','Listen before you plan'),('Remember','Most exams have more than one route'),('Avoid','Comparisons with other children'),('Urgent help','Call 112 if someone is in danger')],
 sections=[
  ('The first 24 hours', ul(['Sit with your child. Do not start with the marks or with the future.','Say what you feel and ask how they feel. Listen without fixing.','Avoid comparisons with cousins, friends or classmates.','Take a day before you discuss options.'])),
  ('What is still open', '<p>One result rarely closes every door. Depending on the exam, a student may have a re-attempt, a different entrance exam, state or private counselling, another course in the same field, a bridge or foundation programme, or a diploma. A counsellor can help list the options, so the conversation starts from choices and not from loss.</p>'),
  ('What helps, and what hurts', ul(['<strong>Helps:</strong> “I am proud that you tried. Let’s see what we can do together.”','<strong>Helps:</strong> keeping routines such as meals, sleep, and time with friends.','<strong>Hurts:</strong> “After all we spent on you.” Money and sacrifice make the pressure heavier.','<strong>Hurts:</strong> making the decision for them without asking.'])),
  ('When to ask for professional help', '<p>Watch for changes that last more than a couple of weeks: not eating or sleeping, withdrawing from family and friends, losing interest in everything, or talking about hopelessness or about not wanting to live. If you see these, speak to a doctor, a school counsellor or a mental health professional. In India, Tele-MANAS (14416) is a free government mental health helpline. If someone is in immediate danger, call 112.</p>' + note('Career counsellors, including ours, are not therapists. We can help with options and decisions, and we will point you to qualified professionals for mental health concerns.')),
 ],
 faq=[('Should my child take a drop year?','It depends on how far the result is from the goal, your child’s motivation and health, and the family’s situation. Discuss the alternatives first. A drop year is one option, not the only one.'),
      ('Is one exam the end of the road?','No. Most careers can be reached by more than one route, and many students succeed through a second attempt, another exam or another course.'),
      ('What should I say to my child after a poor result?','Start with support and listening. Say that you are on their side and that you will look at the options together, once everyone has had time to settle.'),
      ('Where can we get free mental health support in India?','Tele-MANAS (14416) is a free government helpline. You can also speak to your doctor or a school counsellor. In an emergency call 112.')],
 sources=[('Tele-MANAS (Government of India)','https://telemanas.mohfw.gov.in')],
 related=['career-counselling','college-admissions','which-stream-after-class-10'],
))

# Cross-link the new guides from related existing guides.
_ADD = {
 'college-admissions': ['college-selection-checklist','admission-scams-warning-signs','admission-documents-checklist'],
 'career-counselling': ['which-stream-after-class-10','exam-result-stress-parents'],
 'mba-admissions': ['mba-vs-pgdm','college-selection-checklist'],
 'neet-ug': ['admission-documents-checklist'],
 'jee-main': ['which-stream-after-class-10'],
}
for g in G:
    for r in _ADD.get(g['slug'], []):
        if r not in g['related']:
            g['related'].append(r)
