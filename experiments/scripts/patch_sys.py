p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = """    let system = if case.system_prompt.trim().is_empty() {
        HYBRID_POLICY.to_string()
    } else {
        format!("{}\\n\\n{HYBRID_POLICY}", case.system_prompt.trim_end())
    };"""
assert s.count(old) == 1, s.count(old)
new = """    let mut policy = HYBRID_POLICY.to_string();
    if plan.act_unlikely {
        // Confident this is not an action request: say so in the system turn
        // too. The tool list is unchanged; this is guidance only.
        policy.push_str(
            "\\n\\nFor this request only memory tools (search_memories, save_memory, \\
             update_memory, delete_memory) may be called; calling any other tool is wrong.",
        );
    }
    let system = if case.system_prompt.trim().is_empty() {
        policy
    } else {
        format!("{}\\n\\n{policy}", case.system_prompt.trim_end())
    };"""
open(p, "w").write(s.replace(old, new))
print("ok")
