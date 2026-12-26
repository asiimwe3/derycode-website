p = "careers/build.py"
s = open(p).read()
old = "I consent to DeryCode Technologies processing my application and CV for recruitment purposes. I understand that submitting an application does not guarantee employment."
new = "I consent to DeryCode Technologies processing my application and CV for recruitment purposes."
if old in s:
    s = s.replace(old, new, 1)
    open(p, "w").write(s)
    print("consent line cleaned")
else:
    print("consent pattern missing")
