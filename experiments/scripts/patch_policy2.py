p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = "Call any other tool only when the request needs an action or fresh \\\ninformation. "
assert s.count(old) == 1, s.count(old)
new = ("Questions about what the user's records say (people, amounts, dates, \\\n"
       "statuses, past events) are answered from the notes and search_memories: \\\n"
       "do not use web search or look in another service for them unless the user \\\n"
       "names that service or asks you to. Call any other tool only when the \\\n"
       "request needs an action or fresh information. ")
open(p, "w").write(s.replace(old, new))
print("ok")
