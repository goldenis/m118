p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
old = 'detail you did find. Keep the reply short.";'
new = (
    'detail you did find. Keep the reply short.\\n\\n\\\n'
    'Tool use rules. Requests may contain typos; read them for their meaning. \\\n'
    'When the user asks to look something up on the web, call search_web; when \\\n'
    'they also ask to open, follow or read a result, then call read_links on the \\\n'
    'result link, and report the value from the page itself. When the user asks \\\n'
    "to post, send, create or run something in a named app or workflow, call that \\\n"
    "app's own tool for it even if it was never mentioned before; do not say it is \\\n"
    'unavailable without calling it, and do not ask the user for details a tool \\\n'
    'can look up. When a request has several steps, do every step in order and \\\n'
    'finish them all before you reply. Search the user\'s memory at most twice; \\\n'
    'if it holds nothing, move on to the other tools instead of repeating it. \\\n'
    'Report the exact figure or name the tool returned.";'
)
assert old in s, "anchor missing"
open(p, "w").write(s.replace(old, new, 1))
print("patched")
