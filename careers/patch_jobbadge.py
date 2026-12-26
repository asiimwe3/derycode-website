p = "careers/build.py"
s = open(p).read()

# job page: show the status next to the title so the page states it plainly
old = '<div class="actions"><a class="btn light" href="/careers/?role=__SLUG__#apply">Apply for this role</a>'
new = ('<div class="meta"><span class="tag open">Open</span>'
       '<span class="tag">Deadline: __DEADLINE_PRETTY__</span></div>\n'
       '<div class="actions"><a class="btn light" href="/careers/?role=__SLUG__#apply">Apply for this role</a>')
if old in s:
    s = s.replace(old, new, 1)
    print("job page badge added")
else:
    print("job actions pattern missing")

open(p, "w").write(s)
