import json, os, re, shutil, glob
SRC="/opt/ditto118"; DST="/opt/m118/experiments"
for d in ("scripts","reports","logs","usage"): os.makedirs(f"{DST}/{d}", exist_ok=True)
for f in glob.glob(f"{SRC}/*.sh")+glob.glob(f"{SRC}/*.py"): shutil.copy(f, f"{DST}/scripts/")
for f in glob.glob(f"{SRC}/*.json"): shutil.copy(f, f"{DST}/reports/")
for f in glob.glob(f"{SRC}/usage*.jsonl"): shutil.copy(f, f"{DST}/usage/")
for f in glob.glob(f"{SRC}/*.log"):
    out=[l for l in open(f, errors="replace") if not re.match(r"^(running|seeding|scoring|generating): ", l)]
    open(f"{DST}/logs/{os.path.basename(f)}","w").writelines(out)
rows=[]
chg={5:"notes 8->24, note chars 400->1500, declarative hint",6:"+ retry, empty-reply rescue",7:"+ remember hint restates the value",8:"+ policy: records questions answered from notes",9:"+ stronger recall hint (confident route)",10:"+ recall hint on uncertain route",11:"+ act instead of ask",12:"+ search_memories before acting/asking",13:"same code as 12, other seed",14:"+ system-level memory-only rule on non-act",15:"+ acknowledge stated facts",16:"same code as 15 (route logging)",17:"+ route option wording (recall vs act)"}
for n in range(5,18):
    p=f"{SRC}/r{n}_full.json"
    if not os.path.exists(p): continue
    j=json.load(open(p)); r=j["report"]; d=r["details"]
    rows.append((n,j.get("seed"),r["composite"],r["tool_mean"],r["memory_mean"],d.get("memory_over_call"),d.get("conversational_sanity"),d["metamorphic"]["factor"] if d.get("metamorphic") else None,chg.get(n,"")))
tbl="| run | seed | composite | tool | memory | over-call | sanity | metamorphic | change |\n|---|---|---|---|---|---|---|---|---|\n"
for r in rows:
    f=lambda x: "-" if x is None else (f"{x:.3f}" if isinstance(x,float) else str(x))
    tbl+=f"| r{r[0]} | {r[1]} | {f(r[2])} | {f(r[3])} | {f(r[4])} | {f(r[5])} | {f(r[6])} | {f(r[7])} | {r[8]} |\n"
open("/tmp/results_table.md","w").write(tbl)
print(tbl)
