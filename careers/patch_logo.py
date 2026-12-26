import re
p = "careers/build.py"
s = open(p).read()

old = '<a class="brand" href="/"><span class="mark">DC</span><span>DeryCode<small>Careers</small></span></a>'
new = ('<a class="brand" href="/"><img class="brand-logo" src="/logo.webp" alt="DeryCode Technologies logo" '
       'width="36" height="36" decoding="async"><span class="brand-word">Dery<span>Code</span>'
       '<small>Careers</small></span></a>')
if old in s:
    s = s.replace(old, new, 1)
    print("header logo ok")
else:
    print("header pattern missing")

oldf = ('<a class="brand" href="/" style="color:#fff"><span class="mark" style="background:#1769D2">DC</span>'
        '<span>DeryCode<small style="color:#8FA4C4">Careers</small></span></a>')
newf = ('<a class="brand" href="/" style="color:#fff"><img class="brand-logo" src="/logo.webp" '
        'alt="DeryCode Technologies logo" width="36" height="36" decoding="async">'
        '<span class="brand-word">Dery<span>Code</span><small style="color:#8FA4C4">Careers</small></span></a>')
if oldf in s:
    s = s.replace(oldf, newf, 1)
    print("footer logo ok")
else:
    print("footer pattern missing")

fav = '<link rel="icon" href="/favicon.png">'
if fav in s:
    s = s.replace(fav, '<link rel="icon" href="/favicon.png" sizes="any">\n'
                       '<link rel="apple-touch-icon" href="/logo.webp">', 1)
    print("icons ok")

open(p, "w").write(s)
