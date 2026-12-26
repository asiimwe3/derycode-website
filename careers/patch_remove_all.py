import re

p = "careers/build.py"
s = open(p).read()
removed = []

# 1) drop the two FAQ entries that are disclaimers
for needle in ["Does applying guarantee a job?", "Are the roles currently open?"]:
    i = s.find(needle)
    if i == -1:
        continue
    start = s.rfind("(", 0, i)
    # find the end of this tuple: the closing "),\n"
    end = s.find('"),', i)
    if end == -1:
        end = s.find('",', i)
    end = s.find("\n", end)
    s = s[:start] + s[end + 1:]
    removed.append(needle)

# 2) remove the note under the recruitment process
i = s.find('<div class="note" style="margin-top:20px"><strong>Submitting an application does not guarantee employment.')
if i != -1:
    end = s.find("</div>", i) + len("</div>")
    s = s[:i] + s[end:]
    removed.append("process note")

# 3) remove the expression-of-interest note on every job page
i = s.find('<div class="note"><strong>Expression of interest.</strong>')
if i != -1:
    end = s.find("</div>", i) + len("</div>")
    s = s[:i] + s[end:]
    removed.append("job page note")

# 4) remove the hint under the submit button
i = s.find('<p class="hint" style="margin-top:10px">Submitting an application does not guarantee employment.</p>')
if i != -1:
    s = s[:i] + s[i:].replace('<p class="hint" style="margin-top:10px">Submitting an application does not guarantee employment.</p>', "", 1)
    removed.append("form hint")

open(p, "w").write(s)
print("removed:", removed)
