p = "/opt/ditto118/ditto-subnet/miners/dittobench-starter-kit/src/hybrid.rs"
s = open(p).read()

old1 = '"This is a fact the user wants kept: save it with save_memory unless the notes already hold it, then confirm briefly."'
new1 = (
    '"This is a fact the user wants kept: save it with save_memory unless the notes already hold it, '
    'then confirm briefly. A statement about their own preferences or settings is not a request to '
    'change anything, so call no tool other than save_memory or search_memories."'
)
old2 = '"No action seems to be needed: answer from the notes unless the request clearly asks for one."'
new2 = (
    '"No action seems to be needed: answer from the notes unless the request clearly asks for one. '
    'A plain statement of a fact or preference is not a request to run a tool; only memory tools '
    'may be used to record or look it up."'
)
assert old1 in s and old2 in s, "anchors missing"
s = s.replace(old1, new1, 1).replace(old2, new2, 1)
open(p, "w").write(s)
print("patched")
