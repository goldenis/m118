p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = """    } else {
        for name in &jev_top {
            offer(name, &mut offered);
        }
    }
"""
new = """    } else {
        for name in &jev_top {
            offer(name, &mut offered);
        }
        if plan.route == "recall" {
            // Not confident enough to withhold anything, but a recall question
            // is answered from the user's own records, not another service.
            hint = Some(
                "This looks like a question about the user's own records: answer from the notes, or call search_memories if they fall short. Do not look in another app or search the web for it unless the request names that service."
                    .to_string(),
            );
        }
    }
"""
assert s.count(old) == 1
open(p, "w").write(s.replace(old, new))
print("ok")
