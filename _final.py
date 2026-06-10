import json, os
with open("data/teachers.json","r",encoding="utf-8") as f: d=json.load(f)
ts=d["teachers"]
av=sum(1 for t in ts if t.get("avatar_local"))
no=sum(1 for t in ts if not t.get("avatar"))
af=len(os.listdir("data/avatars")) if os.path.exists("data/avatars") else 0
print(f"Teachers: {len(ts)} | avatars: {av} | none: {no} | files: {af}")
print()
for dept in sorted(set(t["department"] for t in ts)):
    dt=[t for t in ts if t["department"]==dept]
    la=sum(1 for t in dt if t.get("avatar_local"))
    pct=f"{la/len(dt)*100:.0f}%" if dt else "0%"
    bar="█"*int(la/len(dt)*20) if dt else ""
    print(f"  {dept}: {la}/{len(dt)} {pct} {bar}")

# Cleanup
for f in ["_chk.py","_av2.py","_av3.py","_av4.py","_debug.py","_test3.py","_f.py"]:
    p = f"E:/湖大2026/6月/土木院网站/{f}"
    if os.path.exists(p): os.remove(p)
print("\nCleaned up")
