import json, os, re, time, sys, io, requests, urllib3
from datetime import datetime
from playwright.sync_api import sync_playwright

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
urllib3.disable_warnings()
DATA_DIR = "data"; AVATAR_DIR = os.path.join(DATA_DIR, "avatars")
os.makedirs(AVATAR_DIR, exist_ok=True)

with open(os.path.join(DATA_DIR,"teachers.json"),"r",encoding="utf-8") as f: data = json.load(f)
ts = data["teachers"]

# All non-enriched grzy teachers
todo = [t for t in ts if "grzy.hnu.edu.cn" in t.get("personal_page","") and not t.get("education") and not t.get("email")]
print(f"Remaining: {len(todo)}")

def parse_one(page):
    info = {"email":"","education":[],"work_experience":[],"academic_roles":[],
            "research_interests":[],"research_projects":[],"publications":[],"avatar":""}
    page.wait_for_timeout(2000)
    text = page.inner_text("body")
    lines = [l.strip() for l in text.split("\n") if l.strip() and len(l.strip()) > 1]
    sec = {}
    for i,l in enumerate(lines):
        if l in ["基本信息","教育背景","工作履历","学术兼职","研究领域","科研项目","学术成果"]: sec[l] = i
    def gs(name,nexts):
        if name not in sec: return []
        s=sec[name]; e=min((sec[n] for n in nexts if n in sec and sec[n]>s),default=len(lines))
        return [l for l in lines[s+1:e] if len(l)>3][:10]
    info["education"]=gs("教育背景",["工作履历","学术兼职","研究领域"])
    info["work_experience"]=gs("工作履历",["学术兼职","研究领域"])
    info["academic_roles"]=gs("学术兼职",["研究领域"])
    info["research_projects"]=gs("科研项目",["学术成果"])
    info["publications"]=gs("学术成果",[])
    if "研究领域" in sec:
        s=sec["研究领域"]; e=min((sec[n] for n in ["科研项目","学术成果"] if n in sec and sec[n]>s),default=len(lines))
        i2=[]; 
        for l in lines[s+1:e]:
            for p in re.split(r'[；;，,、]\s*',l):
                p=p.strip()
                if p and len(p)>3 and not p[0].isdigit(): i2.append(p)
        info["research_interests"]=i2[:10]
    try:
        imgs=page.evaluate("() => Array.from(document.querySelectorAll('img')).filter(i=>i.naturalWidth>150&&i.naturalHeight>150).map(i=>i.src)")
        for s in imgs:
            if "avatar" in s.lower() or "imggrzy" in s.lower(): info["avatar"]=s; break
    except: pass
    if "基本信息" in sec:
        s=sec["基本信息"]; e=min((sec[n] for n in ["教育背景","工作履历"] if n in sec and sec[n]>s),default=min(s+20,len(lines)))
        m=re.search(r'[\w.+-]+@[\w.-]+',"\n".join(lines[s:e]))
        if m: info["email"]=m.group(0)
    return info

def dl(url,name):
    try:
        r=requests.get(url,headers={"User-Agent":"Mozilla/5.0"},timeout=15,verify=False)
        if r.status_code!=200: return ""
        safe=re.sub(r'[\\/:*?"<>|]','_',name); ext='.png' if 'png' in r.headers.get('Content-Type','') else '.jpg'
        p=os.path.join(AVATAR_DIR,f'{safe}{ext}')
        with open(p,'wb') as f: f.write(r.content)
        return f'avatars/{safe}{ext}'
    except: return ""

BATCH=30
batches=[todo[i:i+BATCH] for i in range(0,len(todo),BATCH)]

with sync_playwright() as p:
    browser=p.chromium.launch(channel="chrome",headless=True)
    
    for bi,batch in enumerate(batches):
        print(f"\n--- Batch {bi+1}/{len(batches)} ---")
        ok=0
        for i,t in enumerate(batch):
            name=t["name"]; url=t.get("personal_page","")
            print(f"  {i+1}. {name}",end=" ",flush=True)
            try:
                page=browser.new_page()
                page.goto(url,wait_until="load",timeout=20000)
                info=parse_one(page)
                if info["avatar"]:
                    local=dl(info["avatar"],name)
                    if local: info["avatar_local"]=local
                t.update({k:v for k,v in info.items() if v})
                t["last_updated"]=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                av="AV" if info.get("avatar_local") else "--"; em=info.get("email","")[:20]
                print(f"-> [{av}] [{em}]")
                ok+=1; page.close()
            except Exception as e:
                print(f"-> skip"); 
                try: page.close()
                except: pass
            time.sleep(0.15)
        
        # Save
        output={"metadata":{**data["metadata"],"last_updated":datetime.now().strftime("%Y-%m-%d %H:%M:%S")},"teachers":ts}
        with open(os.path.join(DATA_DIR,"teachers.json"),"w",encoding="utf-8") as f: json.dump(output,f,ensure_ascii=False,indent=2)
        with open(os.path.join(DATA_DIR,"teachers.js"),"w",encoding="utf-8") as f: f.write("window.__TEACHERS_DATA__ = "); json.dump(output,f,ensure_ascii=False); f.write(";")
        print(f"  Saved. batch ok:{ok}/{len(batch)}")
    
    browser.close()

av=sum(1 for t in ts if t.get("avatar_local"))
em=sum(1 for t in ts if t.get("email"))
print(f"\nFINAL: avatar:{av} email:{em} files:{len(os.listdir(AVATAR_DIR))}")
