import glob, re

BAR = ('<div class="hiring-bar" style="background:#0B2A5B;color:#fff;font:600 14px/1.4 system-ui,Arial,sans-serif;'
       'text-align:center;padding:10px 14px;position:relative;z-index:70">'
       '<span style="display:inline-block;background:#1769D2;color:#fff;font-size:11.5px;letter-spacing:.08em;'
       'text-transform:uppercase;padding:3px 8px;border-radius:4px;margin-right:8px;vertical-align:middle">We are hiring</span>'
       '<span style="vertical-align:middle">71 roles open across 11 departments in Uganda.</span> '
       '<a href="/careers/" style="color:#A8C8FF;text-decoration:underline;margin-left:6px">See vacancies</a></div>')

changed = []
for f in sorted(glob.glob("*.html")):
    s = open(f, encoding="utf-8", errors="ignore").read()
    if "hiring-bar" in s or "<body" not in s:
        continue
    # insert right after the opening body tag
    s2 = re.sub(r"(<body[^>]*>)", r"\1\n" + BAR.replace("\\", "\\\\"), s, count=1)
    if s2 != s:
        open(f, "w", encoding="utf-8").write(s2)
        changed.append(f)
print("pages with hiring bar:", len(changed))

# home page: say it in the title and description too
s = open("index.html", encoding="utf-8").read()
s = s.replace("<title>DeryCode Technologies — eight systems built and operated for African schools, shops and SACCOs",
              "<title>DeryCode Technologies — We are hiring: 71 roles across Uganda", 1)
s = s.replace('content="DeryCode Technologies builds and runs software for African schools, shops and SACCOs: POS, school reports, payments and websites. Fort Portal, Uganda.',
              'content="DeryCode Technologies is hiring 71 roles across 11 departments in Uganda, from sales and engineering to finance and regional operations. We also build and run software for schools, shops and SACCOs.', 1)
open("index.html", "w", encoding="utf-8").write(s)
print("home title:", re.search(r"<title>([^<]*)", s).group(1))
