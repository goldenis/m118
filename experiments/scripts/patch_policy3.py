p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = "If nothing you found answers it, say so and name the closest \\\ndetail you did find. Keep the reply short.\";"
assert s.count(old) == 1, s.count(old)
new = ("If nothing you found answers it, say so and name the closest \\\n"
       "detail you did find. When the user asks you to do something, do it with \\\n"
       "the details given and the notes; use a tool call, not a question. Ask \\\n"
       "the user only when a required detail is truly missing: first call \\\n"
       "search_memories, then ask, and name a specific detail you found (a name, \\\n"
       "date or value) in the question. Keep the reply short.\";")
open(p, "w").write(s.replace(old, new))
print("ok")
