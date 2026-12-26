import json

# ---------- 1) richer JobPosting schema so Google for Jobs can index every role ----------
p = "careers/build.py"
s = open(p).read()

old = '''    ld=json.dumps({"@context":"https://schema.org","@type":"JobPosting","title":p["title"],
      "description":p["summary"],"employmentType":p["employment_type"],
      "hiringOrganization":{"@type":"Organization","name":"DeryCode Technologies","sameAs":"https://derycode.online"},
      "jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"Fort Portal","addressRegion":p["region"],"addressCountry":"UG"}},
      "url":f"https://derycode.online/careers/{p['slug']}/","directApply":True})'''

new = '''    import datetime as _dt
    _types={"Full-time":"FULL_TIME","Part-time":"PART_TIME","Contract-based":"CONTRACTOR",
            "Commission-based":"OTHER","Freelance and project-based":"CONTRACTOR","Internship":"INTERN"}
    _desc=(f"{p['summary']}\\n\\nResponsibilities:\\n{p['responsibilities']}\\n\\n"
           f"Qualifications:\\n{p['qualifications']}\\n\\nExperience: {p['experience_required']}\\n\\n"
           f"Skills: {p['skills']}\\n\\nEngagement: {p['employment_type']}. {p['compensation']}")
    ld=json.dumps({"@context":"https://schema.org","@type":"JobPosting","title":p["title"],
      "description":_desc,"datePosted":"2026-12-26",
      "validThrough":(p["deadline"]+"T23:59:59+03:00") if p.get("deadline") else "2027-12-26T23:59:59+03:00",
      "employmentType":_types.get(p["employment_type"],"OTHER"),
      "identifier":{"@type":"PropertyValue","name":"DeryCode Technologies","value":p["slug"]},
      "industry":"Information Technology",
      "hiringOrganization":{"@type":"Organization","name":"DeryCode Technologies",
        "sameAs":"https://derycode.online","logo":"https://derycode.online/logo.webp"},
      "jobLocation":{"@type":"Place","address":{"@type":"PostalAddress","addressLocality":"Fort Portal",
        "addressRegion":"Western Region","addressCountry":"UG"}},
      "applicantLocationRequirements":{"@type":"Country","name":"Uganda"},
      "url":f"https://derycode.online/careers/{p['slug']}/","directApply":True})'''

if old in s:
    s = s.replace(old, new, 1)
    print("schema upgraded")
else:
    print("schema pattern missing")

open(p, "w").write(s)
