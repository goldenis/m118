p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = "No action seems to be needed: answer from the notes unless the request clearly asks for one. A plain statement"
new = ("No action seems to be needed. The answer is in the user's own records: answer from the notes, or call search_memories if they fall short. "
       "Never query a database, search the web or open another app to answer a question about their records, even if such a tool looks relevant; if the records do not hold it, say so. "
       "Unless the request clearly asks for an action, a plain statement")
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))
print("ok")
