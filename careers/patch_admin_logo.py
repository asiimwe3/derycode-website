p = "careers/admin/index.html"
s = open(p).read()
old = '<a class="brand" href="/careers/"><span class="mark">DC</span><span>DeryCode<small>Recruitment</small></span></a>'
new = ('<a class="brand" href="/careers/"><img class="brand-logo" src="/logo.webp" '
       'alt="DeryCode Technologies logo" width="36" height="36" decoding="async">'
       '<span class="brand-word">Dery<span>Code</span><small>Recruitment</small></span></a>')
if old in s:
    s = s.replace(old, new, 1)
    print("admin logo ok")
else:
    print("admin brand pattern missing")
open(p, "w").write(s)
