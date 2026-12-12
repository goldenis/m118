p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = "unless the notes already hold it, then confirm briefly. A statement"
new = "unless the notes already hold it, then confirm in one sentence that restates the fact with its exact value (the name, email, number or colour), never just \\\"saved\\\". A statement"
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))
print("ok")
