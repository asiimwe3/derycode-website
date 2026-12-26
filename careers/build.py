import json, os, html, re
API="https://solene-aed9a259.base44.app/functions/careersApi"
D=json.load(open("careers/positions.json"))
DEPTS=D["departments"]; POS=D["positions"]
NAV="""<header class="site"><div class="bar">
<a class="brand" href="/"><img class="brand-logo" src="/logo.webp" alt="DeryCode Technologies logo" width="36" height="36" decoding="async"><span class="brand-word">Dery<span>Code</span><small>Careers</small></span></a>
<button class="burger" id="burger" aria-label="Open menu" aria-expanded="false">&#9776;</button>
<nav class="main" id="nav" aria-label="Main">
<a href="/">Main site</a><a href="#departments">Departments</a><a href="#positions">Open positions</a>
<a href="#process">Process</a><a href="#faq">Questions</a>
<a class="cta" href="#apply">Apply now</a></nav></div></header>"""
FOOT="""<footer class="site"><div class="wrap">
<div class="cols">
<div><a class="brand" href="/" style="color:#fff"><img class="brand-logo" src="/logo.webp" alt="DeryCode Technologies logo" width="36" height="36" decoding="async"><span class="brand-word">Dery<span>Code</span><small style="color:#8FA4C4">Careers</small></span></a>
<p style="margin-top:12px;max-width:32ch">Innovate | Build | Transform. DeryCode Technologies, Fort Portal, Uganda.</p></div>
<div><h4>Careers</h4><a href="/careers/">All vacancies</a><a href="/careers/#departments">Departments</a><a href="/careers/#process">Recruitment process</a><a href="/careers/#faq">Questions</a></div>
<div><h4>Company</h4><a href="/about.html">About DeryCode</a><a href="/work.html">Our work</a><a href="/team.html">Team</a><a href="/contact.html">Contact</a></div>
<div><h4>Support</h4><a href="https://wa.me/256762306675">WhatsApp recruitment</a><a href="/careers/#apply">Apply</a><a href="/privacy.html">Privacy</a></div>
</div>
<div class="base"><span>&copy; 2026 DeryCode Technologies. All rights reserved.</span><span>Submitting an application does not guarantee employment.</span></div>
</div></footer>"""
def esc(s): return html.escape(s, quote=True)

def head(title, desc, canonical, extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#101D35">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="https://derycode.online/og-image.jpg">
<meta property="og:site_name" content="DeryCode Technologies">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<link rel="icon" href="/favicon.png" sizes="any">
<link rel="apple-touch-icon" href="/logo.webp">
<link rel="stylesheet" href="/careers/careers.css">
{extra}</head><body>{NAV}"""

dept_cards="".join(f"""<a class="card dept" href="#dept-{d['code']}">
<div class="code">{d['code']}</div><h3>{esc(d['name'])}</h3>
<p>{esc(d['responsibilities'])}</p>
<span class="count">{sum(1 for p in POS if p['department']==d['name'])} positions</span></a>""" for d in DEPTS)

job_select="".join(f'<option value="{esc(p["slug"])}">{esc(p["title"])} &middot; {esc(p["department"])}</option>' for p in POS)

def dept_sections():
    out=[]
    for d in DEPTS:
        items=[p for p in POS if p["department"]==d["name"]]
        rows="".join(f"""<a class="job" href="/careers/{p['slug']}/" data-job data-dept="{esc(d['name'])}" data-type="{esc(p['employment_type'])}" data-title="{esc(p['title'].lower())}">
<div><h3>{esc(p['title'])}</h3>
<div class="meta"><span class="tag grey" data-status="{esc(p['slug'])}">Expression of interest</span>
<span>{esc(p['employment_type'])}</span><span>&middot;</span><span>{esc(p['location'])}</span></div></div>
<span class="btn ghost sm">View role</span></a>""" for p in items)
        out.append(f"""<div id="dept-{d['code']}" data-deptblock data-dept="{esc(d['name'])}">
<div class="dept-head"><h3>{d['code']}. {esc(d['name'])}</h3><span>{len(items)} positions</span></div>
<p class="muted" style="margin:0 0 12px">{esc(d['responsibilities'])}</p>
<div class="jobs">{rows}</div></div>""")
    return "".join(out)

CATS=[("Full-time employment","A permanent role with a defined scope, reporting line and review cycle."),
("Part-time employment","A permanent role on reduced hours, suited to candidates with other commitments."),
("Contract-based work","Fixed-term engagement for a defined deliverable or period."),
("Commission-based opportunities","Paid on results. Common in sales and client acquisition roles."),
("Freelance and project-based work","Scoped projects for specialists who work independently."),
("Internship and graduate opportunities","Structured placement with supervision for students and recent graduates.")]
cat_cards="".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a,b in CATS)

STEPS=[("Application","Send the form with your CV."),("Initial review","We check the basics against the role."),
("Shortlisting","The strongest files reach the department."),("Interview","A conversation, in person or by call."),
("Selection","Offer, references and start date."),("Onboarding","Induction into the team and tools.")]
step_html="".join(f'<div class="step"><b>{esc(a)}</b><span>{esc(b)}</span></div>' for a,b in STEPS)

FAQS=[("Does applying guarantee a job?","No. An application enters the recruitment process. Submitting one does not guarantee employment, an interview or a reply beyond the acknowledgement."),
("Are these positions salaried?","Not all of them. Each role states its engagement type. Some are full-time, some are contract, some are commission-based, and the advert for a published vacancy states the compensation structure before you apply."),
("Are the roles currently open?","Roles marked Expression of interest are being prepared and are not yet published as open vacancies. When an administrator publishes one, it is marked Open with an application deadline."),
("How long does it take?","You get an acknowledgement immediately with a reference number. Shortlisting depends on the department; we aim to respond to shortlisted candidates within three weeks."),
("Can I apply for more than one position?","Yes, but send a separate application for each role so each is assessed on its own merits."),
("What happens to my CV and data?","It is stored securely, used only for recruitment, and shared only with the people assessing your application. Ask us to delete it at any time."),
("Do you accept walk-ins?","Applications are made through this page so every candidate is recorded the same way. For questions, use the WhatsApp contact below.")]
faq_html="".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in FAQS)

BODY=f"""
<main id="main">
<section class="hero"><div class="inner">
<div>
<div class="eyebrow">Careers at DeryCode Technologies</div>
<h1>WE ARE <span>HIRING!</span></h1>
<p class="sub">Build Your Career. Grow Your Skills. Make an Impact.</p>
<p>DeryCode Technologies is expanding. We are looking for talented, passionate and goal-oriented individuals to join our growing team and contribute to building innovative technology solutions across Uganda and beyond.</p>
<div class="actions"><a class="btn light" href="#apply">APPLY NOW</a><a class="btn outline" href="#positions">See open positions</a></div>
</div>
<div class="facts">
<div class="fact"><b>{len(POS)}</b><span>roles across {len(DEPTS)} departments</span></div>
<div class="fact"><b>5</b><span>regions covered, from Fort Portal</span></div>
<div class="fact"><b>6</b><span>engagement types, disclosed per role</span></div>
<div class="fact"><b>1</b><span>application form, one reference number</span></div>
</div>
</div></section>

<section class="tight"><div class="wrap"><div class="info"><strong>Read this before you apply.</strong> These roles are being prepared for DeryCode's expansion. Positions marked <em>Expression of interest</em> are not yet published as open vacancies: your application is recorded and considered when the role opens. Only vacancies published by an administrator appear as Open, and every one states its engagement type and compensation structure.</div></div></section>

<section id="about"><div class="wrap">
<div class="eyebrow">About DeryCode</div>
<h2>We build the systems businesses here actually run on.</h2>
<p class="lede">DeryCode Technologies builds, owns and operates software for schools, shops, SACCOs and hotels: a school report maker, a point of sale, an accounts platform, a market place and more. The work is practical. A shop in Fort Portal, a school in Kyenjojo and a SACCO in Kampala depend on what we ship, which is a harder test than a demo.</p>
<div class="grid g3" style="margin-top:22px">
<div class="card"><div class="num">WHO WE ARE</div><h3>Engineering in Uganda</h3><p>Founded and directed by Asiimwe Derick, DeryCode builds products for the East African market and supports them in the field, not only from an office.</p></div>
<div class="card"><div class="num">HOW WE WORK</div><h3>Small teams, real ownership</h3><p>People own a product area end to end. You will speak to the client, build the thing and see whether it works in the shop.</p></div>
<div class="card"><div class="num">WHERE WE ARE GOING</div><h3>Expanding across Uganda</h3><p>Regional operations in Central, Western, Eastern, Northern Uganda and West Nile, with products sold beyond Uganda.</p></div>
</div>
</div></section>

<section class="alt" id="why"><div class="wrap">
<div class="eyebrow">Why work with us</div>
<h2>What we can honestly promise.</h2>
<p class="lede" style="margin-bottom:22px">No bean bags and no invented perks. These are the things that are true of working here.</p>
<div class="grid g3">
<div class="card"><h3>Work that ships</h3><p>Every role connects to a product in use. You will see your work running in a real business within weeks, not filed away.</p></div>
<div class="card"><h3>Skills you keep</h3><p>Training is on the job and specific: how to run a deployment, close a contract, reconcile a ledger, test a release.</p></div>
<div class="card"><h3>Room to grow</h3><p>We are expanding into five regions. New departments mean new senior roles, and we promote from inside where the evidence supports it.</p></div>
<div class="card"><h3>Straight dealing</h3><p>Engagement type, reporting line and how you are paid are stated before you accept, in writing.</p></div>
<div class="card"><h3>Field exposure</h3><p>Technical and commercial staff spend time with the schools, shops and SACCOs using the products.</p></div>
<div class="card"><h3>National reach</h3><p>Work that touches clients from Fort Portal to West Nile, with the chance to lead a territory.</p></div>
</div>
</div></section>

<section id="departments"><div class="wrap">
<div class="eyebrow">Department directory</div>
<h2>Eleven departments, {len(POS)} roles.</h2>
<p class="lede" style="margin-bottom:22px">Choose a department to see its positions. Every role has its own page with responsibilities, requirements and the application route.</p>
<div class="grid g3">{dept_cards}</div>
</div></section>

<section class="alt" id="positions"><div class="wrap">
<div class="eyebrow">Open positions</div>
<h2>Find your role.</h2>
<div class="filters">
<div><label for="q">Search</label><input id="q" type="search" placeholder="Job title, e.g. developer"></div>
<div><label for="fdept">Department</label><select id="fdept"><option value="">All departments</option>{''.join(f'<option>{esc(d["name"])}</option>' for d in DEPTS)}</select></div>
<div><label for="ftype">Engagement</label><select id="ftype"><option value="">All types</option><option>Full-time</option><option>Part-time</option><option>Contract-based</option><option>Commission-based</option><option>Freelance and project-based</option><option>Internship and graduate</option></select></div>
</div>
<p class="hint" id="count">{len(POS)} positions listed</p>
<div id="list">{dept_sections()}</div>
<p class="hint" id="none" style="display:none">No positions match that search. Try a different word or clear the filters.</p>
</div></section>

<section id="categories"><div class="wrap">
<div class="eyebrow">Employment opportunities</div>
<h2>Six ways to work with us.</h2>
<p class="lede" style="margin-bottom:22px">Not every role is a salaried job, and we will not pretend otherwise. Each vacancy states its engagement type and how it pays.</p>
<div class="grid g3">{cat_cards}</div>
</div></section>

<section class="alt" id="process"><div class="wrap">
<div class="eyebrow">Recruitment process</div>
<h2>Six steps, no mystery.</h2>
<div class="steps">{step_html}</div>
<div class="note" style="margin-top:20px"><strong>Submitting an application does not guarantee employment.</strong> It enters the process above. We acknowledge every application with a reference number, and we contact shortlisted candidates directly.</div>
</div></section>

<section id="training"><div class="wrap">
<div class="eyebrow">Training and professional development</div>
<h2>We teach the parts that are specific to this market.</h2>
<div class="grid g2" style="margin-top:20px">
<div class="card"><h3>Onboarding</h3><p>Two weeks with the tools you will actually use: our products, our deployment process, our client records and how we handle money and data.</p></div>
<div class="card"><h3>Role-specific training</h3><p>Sales staff learn the product catalogue and quoting. Technical staff shadow a live deployment before owning one. Finance staff learn our reconciliation cycle.</p></div>
<div class="card"><h3>Professional development</h3><p>Support for recognised certifications where they improve your work, agreed with your manager and reviewed each quarter.</p></div>
<div class="card"><h3>Performance conversations</h3><p>Clear targets, a monthly check-in and an honest review. If something is not working, you will hear it early rather than at the end of the year.</p></div>
</div>
</div></section>

<section class="alt" id="faq"><div class="wrap">
<div class="eyebrow">Frequently asked questions</div>
<h2>Straight answers.</h2>
<div style="margin-top:20px">{faq_html}</div>
</div></section>

<section id="apply"><div class="wrap">
<div class="eyebrow">Application form</div>
<h2>Apply in one sitting.</h2>
<p class="lede" style="margin-bottom:20px">Fields marked required must be completed. Your CV can be a PDF, DOC or DOCX up to 5 MB. You will get a reference number the moment it is received.</p>
<form class="formcard" id="appform" novalidate>
<div class="formgrid">
<div class="field"><label for="position_slug">Position applying for *</label><select id="position_slug" name="position_slug" required>{job_select}</select></div>
<div class="field"><label for="employment_preference">Employment preference *</label><select id="employment_preference" name="employment_preference" required>
<option>Full-time</option><option>Part-time</option><option>Contract-based</option><option>Commission-based</option><option>Freelance and project-based</option><option>Internship and graduate</option></select></div>
<div class="field"><label for="full_name">Full name *</label><input id="full_name" name="full_name" autocomplete="name" required></div>
<div class="field"><label for="email">Email address *</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="phone">Telephone number *</label><input id="phone" name="phone" autocomplete="tel" placeholder="+256 7xx xxx xxx" required></div>
<div class="field"><label for="district">District *</label><input id="district" name="district" required></div>
<div class="field"><label for="region">Region *</label><select id="region" name="region" required><option>Central Uganda</option><option>Western Uganda</option><option>Eastern Uganda</option><option>Northern Uganda</option><option>West Nile</option><option>Outside Uganda</option></select></div>
<div class="field"><label for="education_level">Highest education level *</label><select id="education_level" name="education_level" required>
<option>Certificate</option><option>Diploma</option><option>Bachelor's degree</option><option>Master's degree</option><option>PhD</option><option>Professional qualification</option><option>Secondary / A-level</option></select></div>
<div class="field"><label for="professional_qualifications">Professional qualifications</label><input id="professional_qualifications" name="professional_qualifications" placeholder="e.g. CPA, CCNA, none"></div>
<div class="field"><label for="portfolio_url">Portfolio or LinkedIn (optional)</label><input id="portfolio_url" name="portfolio_url" type="url" placeholder="https://"></div>
<div class="field full"><label for="experience_summary">Relevant experience *</label><textarea id="experience_summary" name="experience_summary" required placeholder="Where you worked, what you did, and for how long."></textarea></div>
<div class="field full"><label for="introduction">Short personal introduction *</label><textarea id="introduction" name="introduction" required placeholder="A few lines about you. At least 40 characters."></textarea></div>
<div class="field full"><label for="why_join">Why you want to join DeryCode *</label><textarea id="why_join" name="why_join" required></textarea></div>
<div class="field full"><label for="cv">CV upload (PDF, DOC or DOCX, max 5 MB) *</label>
<div class="drop" id="drop"><b>Choose a file or drop it here</b><span id="cvname">No file selected</span></div>
<input id="cv" type="file" accept=".pdf,.doc,.docx,application/pdf" hidden></div>
</div>
<label class="consent"><input type="checkbox" id="consent" required><span>I consent to DeryCode Technologies processing my application and CV for recruitment purposes. I understand that submitting an application does not guarantee employment. *</span></label>
<button class="btn primary" id="send" type="submit" style="width:100%">Submit application</button>
<div class="result" id="result"></div>
</form>
</div></section>

<section class="alt" id="contact"><div class="wrap">
<div class="eyebrow">Contact and recruitment support</div>
<h2>Questions before you apply?</h2>
<div class="grid g3" style="margin-top:20px">
<div class="card"><h3>WhatsApp</h3><p>Fastest route for application questions.</p><p style="margin-top:10px"><a class="btn ghost sm" href="https://wa.me/256762306675?text=Hi%20DeryCode%2C%20I%20have%20a%20question%20about%20a%20career%20opportunity">Message recruitment</a></p></div>
<div class="card"><h3>Office</h3><p>DeryCode Technologies, Fort Portal, Western Uganda. Visits by appointment.</p></div>
<div class="card"><h3>Main website</h3><p>Products, case studies and company information.</p><p style="margin-top:10px"><a class="btn ghost sm" href="/">derycode.online</a></p></div>
</div>
</div></section>

<section class="tight"><div class="wrap"><div class="note"><strong>At DeryCode Technologies, we believe in talent, innovation, teamwork and continuous development.</strong> We welcome professionals who are passionate about technology, business growth and creating meaningful impact.</div></div></section>
</main>
{FOOT}
<script>window.CAREERS_API={json.dumps(API)};window.CAREERS_POSITIONS={json.dumps([{"slug":p["slug"],"title":p["title"],"department":p["department"],"employment_type":p["employment_type"]} for p in POS])};</script>
<script src="/careers/careers.js"></script>
</body></html>"""

os.makedirs("careers",exist_ok=True)
open("careers/index.html","w").write(head("Careers at DeryCode Technologies | We are hiring",
 "DeryCode Technologies is hiring across eleven departments in Uganda. Explore roles in sales, technology, operations, finance, marketing and more, and apply with one form.",
 "https://derycode.online/careers/",
 '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Careers at DeryCode Technologies","description":"Recruitment portal for DeryCode Technologies, Uganda.","url":"https://derycode.online/careers/","publisher":{"@type":"Organization","name":"DeryCode Technologies"}})+'</script>')+BODY)

# ---- individual job pages ----
JOB=f"""<main id="main">
<section class="hero" style="padding:0"><div class="inner" style="grid-template-columns:1fr;padding:44px 22px 38px">
<div>
<div class="eyebrow" style="color:#7FB6FF">__DEPT__ &middot; __CODE__</div>
<h1 style="font-size:clamp(30px,4.6vw,46px)">__TITLE__</h1>
<p class="sub" style="font-size:17px">__TYPE__ &middot; __LOCATION__ &middot; __REGION__</p>
<div class="actions"><a class="btn light" href="/careers/?role=__SLUG__#apply">Apply for this role</a><a class="btn outline" href="/careers/#positions">All positions</a></div>
</div></div></section>
<section class="tight"><div class="wrap"><div class="note"><strong>Expression of interest.</strong> This role is being prepared and is not yet published as an open vacancy. Your application is recorded now and considered when the department opens the position. Engagement type: __TYPE__.</div></div></section>
<section><div class="wrap"><div class="grid g2" style="align-items:start">
<div>
<h2>About the role</h2><p>__SUMMARY__</p>
<h3 style="margin-top:24px">Responsibilities</h3><p style="white-space:pre-line">__RESP__</p>
<h3 style="margin-top:24px">Required qualifications</h3><p>__QUAL__</p>
<h3 style="margin-top:24px">Experience</h3><p>__EXP__</p>
<h3 style="margin-top:24px">Skills</h3><p>__SKILLS__</p>
</div>
<div class="card" style="position:sticky;top:86px">
<h3>At a glance</h3>
<dl class="kv">
<dt>Department</dt><dd>__DEPT__</dd>
<dt>Location</dt><dd>__LOCATION__</dd>
<dt>Region</dt><dd>__REGION__</dd>
<dt>Engagement</dt><dd>__TYPE__</dd>
<dt>Compensation</dt><dd>__COMP__</dd>
<dt>Deadline</dt><dd>__DEADLINE__</dd>
<dt>Reference</dt><dd>__SLUG__</dd>
</dl>
<a class="btn primary" style="width:100%;margin-top:8px" href="/careers/?role=__SLUG__#apply">Apply now</a>
<p class="hint" style="margin-top:10px">Submitting an application does not guarantee employment.</p>
</div>
</div></div></section>
</main>"""
for p in POS:
    body=(JOB.replace("__TITLE__",esc(p["title"])).replace("__DEPT__",esc(p["department"]))
        .replace("__CODE__",p["dept_code"]).replace("__TYPE__",esc(p["employment_type"]))
        .replace("__LOCATION__",esc(p["location"])).replace("__REGION__",esc(p["region"]))
        .replace("__SLUG__",p["slug"]).replace("__SUMMARY__",esc(p["summary"]))
        .replace("__RESP__",esc(p["responsibilities"])).replace("__QUAL__",esc(p["qualifications"]))
        .replace("__EXP__",esc(p["experience_required"])).replace("__SKILLS__",esc(p["skills"]))
        .replace("__COMP__",esc(p["compensation"])).replace("__DEADLINE__",esc(p["deadline"])))
    d=f"careers/{p['slug']}"; os.makedirs(d,exist_ok=True)
    ld=json.dumps({"@context":"https://schema.org","@type":"JobPosting","title":p["title"],
      "description":p["summary"],"employmentType":p["employment_type"],
      "hiringOrganization":{"@type":"Organization","name":"DeryCode Technologies","sameAs":"https://derycode.online"},
      "jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"Fort Portal","addressRegion":p["region"],"addressCountry":"UG"}},
      "url":f"https://derycode.online/careers/{p['slug']}/","directApply":True})
    open(f"{d}/index.html","w").write(head(f"{p['title']} — DeryCode Technologies Careers",
      f"{p['title']} in the {p['department']} department at DeryCode Technologies, {p['location']}. {p['employment_type']}. Responsibilities, requirements and how to apply.",
      f"https://derycode.online/careers/{p['slug']}/",
      '<script type="application/ld+json">'+ld+'</script>')+body+FOOT+"""
<script>document.getElementById('burger').addEventListener('click',function(){document.getElementById('nav').classList.toggle('open')});</script>
</body></html>""")
print("index + job pages:",1+len(POS))
