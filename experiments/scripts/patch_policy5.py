p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = "Keep the reply short.\";"
assert s.count(old) == 1, s.count(old)
new = ("When the user only states a fact or preference and asks nothing, reply \\\n"
       "with a short acknowledgement such as \\\"Got it\\\" that restates just that fact; \\\n"
       "never quote or list other records. Keep the reply short.\";")
open(p, "w").write(s.replace(old, new))
print("ok")
