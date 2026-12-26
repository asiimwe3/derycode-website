import json, re

# 1) compensation wording: roles are now open, so the old sentence contradicts the page
p = "careers/positions.json"
D = json.load(open(p))
OLD = "Not published. The engagement type and compensation structure are disclosed in the published advert before applications open."
NEW = "Engagement type is stated above. The salary or commission structure is confirmed in writing with shortlisted candidates."
n = 0
for pos in D["positions"]:
    if pos.get("compensation") == OLD:
        pos["compensation"] = NEW
        n += 1
json.dump(D, open(p, "w"), indent=1, ensure_ascii=False)
print("compensation text updated:", n)

# 2) job page: friendly deadline + badge that reflects publication
b = "careers/build.py"
s = open(b).read()

old_dl = "<dt>Deadline</dt><dd>__DEADLINE__</dd>"
new_dl = "<dt>Application deadline</dt><dd>__DEADLINE_PRETTY__</dd>"
if old_dl in s:
    s = s.replace(old_dl, new_dl, 1)
    print("deadline label ok")

old_rep = '.replace("__DEADLINE__",esc(p["deadline"])))'
new_rep = ('.replace("__DEADLINE_PRETTY__",esc(__import__("datetime").datetime.strptime(p["deadline"],"%Y-%m-%d")'
           '.strftime("%d %B %Y") if p.get("deadline") else "Open until filled")))')
if old_rep in s:
    s = s.replace(old_rep, new_rep, 1)
    print("deadline formatting ok")

old_tag = '<span class="tag grey" data-status="{esc(p[\'slug\'])}">Expression of interest</span>'
new_tag = '<span class="tag open" data-status="{esc(p[\'slug\'])}">Open</span>'
if old_tag in s:
    s = s.replace(old_tag, new_tag, 1)
    print("badge ok")

open(b, "w").write(s)
