p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()
start_marker = 'detail you did find. Keep the reply short.\\n\\n\\\nTool use rules.'
i = s.index(start_marker)
end_marker = 'Report the exact figure or name the tool returned.";'
j = s.index(end_marker, i) + len(end_marker)
s = s[:i] + 'detail you did find. Keep the reply short.";' + s[j:]
open(p, "w").write(s)
print("reverted")
