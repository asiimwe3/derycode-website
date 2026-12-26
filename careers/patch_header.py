import re
p = "careers/build.py"
s = open(p).read()

# 1) put the site header (with the real logo) on the careers home page, before <main>
marker = '<body>\n<main id="main">'
if marker in s:
    s = s.replace(marker, '<body>\n{NAV}\n<main id="main">', 1)
    print("header injected into home page")
else:
    print("home body marker missing")

# 2) brand styles so the logo renders like the main site
css_add = """
/* brand lockup */
.brand{display:inline-flex;align-items:center;gap:10px;text-decoration:none}
.brand-logo{width:36px;height:36px;border-radius:9px;object-fit:cover;display:block;background:#101D35;box-shadow:0 0 0 1px rgba(255,255,255,.14)}
.brand-word{font-weight:750;font-size:1.06rem;letter-spacing:-.03em;color:var(--ink);line-height:1.05}
.brand-word span{color:var(--blue)}
.brand-word small{display:block;font-size:.66rem;letter-spacing:.16em;text-transform:uppercase;color:var(--muted);font-weight:600;margin-top:3px}
header.site .brand-word{color:#fff}
header.site .brand-word small{color:#8FA4C4}
footer.site .brand-word{color:#fff}
@media(max-width:520px){.brand-logo{width:32px;height:32px}.brand-word{font-size:1rem}}
"""
css_path = "careers/careers.css"
c = open(css_path).read()
if ".brand-logo" not in c:
    open(css_path, "a").write(css_add)
    print("brand css added")
else:
    print("brand css already present")

open(p, "w").write(s)
