p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = "Ask \\\nthe user only when a required detail is truly missing: first call \\\nsearch_memories, then ask, and name a specific detail you found (a name, \\\ndate or value) in the question."
assert s.count(old) == 1, s.count(old)
new = ("Before changing a setting or sending something whose value or \\\n"
       "recipient the request does not state, call search_memories for it: if a \\\n"
       "record gives the value, use it and do the action. Ask \\\n"
       "the user only when a required detail is still missing after that, and \\\n"
       "quote the exact name, date or value you found in the records in the \\\n"
       "question.")
open(p, "w").write(s.replace(old, new))
print("ok")
