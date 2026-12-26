p = "careers/build.py"
s = open(p).read()

old = '{extra}</head><body>"""'
new = '{extra}</head><body>{NAV}"""'
if old in s:
    s = s.replace(old, new, 1)
    print("head() now emits the header on every careers page")
else:
    print("head tail pattern missing")

open(p, "w").write(s)

# header styling for the careers pages
css = """
/* site header */
header.site{position:sticky;top:0;z-index:60;background:#fff;border-bottom:1px solid var(--line);box-shadow:0 1px 2px rgba(16,29,53,.05)}
header.site .bar{display:flex;align-items:center;gap:14px;max-width:1180px;margin:0 auto;padding:12px 20px}
header.site nav.main{margin-left:auto;display:flex;align-items:center;gap:4px;flex-wrap:wrap}
header.site nav.main a{color:#33415C;font-size:14.5px;font-weight:600;padding:9px 12px;border-radius:8px;text-decoration:none}
header.site nav.main a:hover{background:var(--blue-soft);color:var(--blue)}
header.site nav.main a.cta{background:var(--blue);color:#fff;margin-left:6px}
header.site nav.main a.cta:hover{background:var(--blue-d);color:#fff}
.burger{display:none;margin-left:auto;background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px 11px;font-size:18px;cursor:pointer}
@media(max-width:860px){
  .burger{display:block}
  header.site nav.main{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:1px solid var(--line);flex-direction:column;align-items:stretch;padding:8px 14px 14px;gap:2px}
  header.site nav.main.open{display:flex}
  header.site nav.main a{padding:12px 10px}
}
"""
c = open("careers/careers.css").read()
if "header.site" not in c:
    open("careers/careers.css", "a").write(css)
    print("header css added")
else:
    print("header css present")
