p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old1 = '("recall".into(), "A question answered from what the user told me before: their records, notes, people, plans, preferences or past events.".into()),'
new1 = '("recall".into(), "A question answered from what the user told me before: their records, notes, people, plans, preferences or past events. A question that asks what a value was, is, or was as of a date (a total, status, owner, email, date, order) is recall even when it mentions invoices, emails, accounts or records.".into()),'
old2 = '("act".into(), "A request to do or change something (send, create, schedule, delete, update, run) or to fetch fresh outside information (web, links, an app).".into()),'
new2 = '("act".into(), "A command to do or change something (send, create, schedule, delete, update, run) or to fetch fresh outside information (web, links, an app). A question about the user\'s own recorded facts is not act.".into()),'
assert s.count(old1)==1 and s.count(old2)==1
s = s.replace(old1,new1).replace(old2,new2)
open(p,"w").write(s)
print("ok")
