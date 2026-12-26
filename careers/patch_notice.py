p = "careers/build.py"
s = open(p).read()
start = '<section class="tight"><div class="wrap"><div class="info"><strong>Read this before you apply.'
i = s.find(start)
if i == -1:
    print("notice box not found")
else:
    end = s.find("</section>", i) + len("</section>")
    removed = s[i:end]
    s = s[:i] + s[end:]
    open(p, "w").write(s)
    print("removed", len(removed), "chars of notice box")
