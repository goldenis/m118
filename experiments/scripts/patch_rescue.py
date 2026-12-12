p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()

old_call = """        let chunk = model
            .next(&messages, &defs)
            .await
            .map_err(|err| anyhow::anyhow!("hybrid chat call: {err}"))?;
        outcome.chat_calls += 1;
        if let Some(cost) = &chunk.cost {
            outcome.prompt_tokens += cost.usage.input_tokens;
            outcome.output_tokens += cost.usage.output_tokens;
            outcome.max_prompt_tokens = outcome.max_prompt_tokens.max(cost.usage.input_tokens);
        }
        let tool_calls = emitted_calls(&chunk);
        if tool_calls.is_empty() {
            outcome.final_text = chunk.text.clone();
            messages.push(text_message("assistant", chunk.text));
            break;
        }"""
new_call = old_call.replace("""        let chunk = model
            .next(&messages, &defs)
            .await
            .map_err(|err| anyhow::anyhow!("hybrid chat call: {err}"))?;""", """        let chunk = match model.next(&messages, &defs).await {
            Ok(chunk) => chunk,
            // One retry: a transient provider error should not zero a case.
            Err(_) => model
                .next(&messages, &defs)
                .await
                .map_err(|err| anyhow::anyhow!("hybrid chat call: {err}"))?,
        };""")
assert s.count(old_call) == 1
s = s.replace(old_call, new_call)

anchor = """    all_offered.extend(offered.iter().cloned());
    outcome.tools_offered = all_offered.into_iter().collect();"""
rescue = """    if outcome.final_text.trim().is_empty() {
        // Still no reply (a long search loop can end with an empty turn).
        // Start over with a short prompt: the request, the notes and what the
        // searches returned, no tools, and ask for the answer.
        let mut found = String::new();
        for m in &messages {
            if m.role != "tool" {
                continue;
            }
            for c in &m.content {
                if let Some(r) = &c.tool_call_response {
                    if let Some(t) = r.output.as_str() {
                        found.push_str("- ");
                        found.push_str(&truncate(t, 1200));
                        found.push('\\n');
                    }
                }
            }
            if found.len() > 9000 {
                break;
            }
        }
        let mut body = compact_prompt(case.user_input, &notes, &suggestions, None);
        if !found.is_empty() {
            body.push_str("\\nSearch results:\\n");
            body.push_str(&found);
        }
        body.push_str(
            "\\nGive the answer now in one or two sentences. If these records do not \\
             hold it, say that plainly and name the closest detail.",
        );
        let rescue = vec![
            text_message("system", HYBRID_POLICY.to_string()),
            text_message("user", body),
        ];
        if let Ok(chunk) = model.next(&rescue, &[]).await {
            outcome.chat_calls += 1;
            if let Some(cost) = &chunk.cost {
                outcome.prompt_tokens += cost.usage.input_tokens;
                outcome.output_tokens += cost.usage.output_tokens;
            }
            if emitted_calls(&chunk).is_empty() && !chunk.text.trim().is_empty() {
                outcome.final_text = chunk.text.clone();
                messages.push(text_message("assistant", chunk.text));
            }
        }
    }
"""
assert s.count(anchor) == 1
s = s.replace(anchor, rescue + anchor)
open(p, "w").write(s)
print("ok")
