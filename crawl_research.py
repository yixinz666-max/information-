import json, os, re, time, sys, io, urllib3
from datetime import datetime
from playwright.sync_api import sync_playwright

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
urllib3.disable_warnings()

DATA_DIR = "data"
with open(os.path.join(DATA_DIR, "teachers.json"), "r", encoding="utf-8") as f:
    data = json.load(f)
ts = data["teachers"]

todo = [t for t in ts if (not t.get("research_interests") or len(t.get("research_interests",[])) == 0) 
        and t.get("personal_page","") and "grzy.hnu.edu.cn" in t.get("personal_page","")]
print(f"Target: {len(todo)} teachers")

def extract_research(page, name):
    interests = []
    try:
        page.wait_for_timeout(5000)
        try:
            page.wait_for_load_state("networkidle", timeout=8000)
        except:
            pass
        
        text = page.inner_text("body")
        lines = [l.strip() for l in text.split("\n") if l.strip() and len(l.strip()) > 1]
        
        sec = {}
        for i, l in enumerate(lines):
            if l in ["基本信息","教育背景","工作履历","学术兼职","研究领域","研究方向","科研项目","学术成果","奖励荣誉"]:
                sec[l] = i
        
        for section_name in ["研究领域", "研究方向"]:
            if section_name in sec:
                s = sec[section_name]
                next_sections = ["科研项目","学术成果","奖励荣誉","教育背景","工作履历"]
                e = min((sec[n] for n in next_sections if n in sec and sec[n] > s), default=min(s+30, len(lines)))
                
                for l in lines[s+1:e]:
                    if len(l) < 3:
                        continue
                    parts = re.split(r'[；;，,、]\s*', l)
                    for p in parts:
                        p = p.strip()
                        if p and len(p) > 3 and not p[0].isdigit():
                            interests.append(p)
                
                if interests:
                    break
        
        if not interests and "基本信息" in sec:
            s = sec["基本信息"]
            e = min((sec[n] for n in ["教育背景","工作履历","学术兼职","研究领域"] if n in sec and sec[n] > s), default=min(s+20, len(lines)))
            for l in lines[s+1:e]:
                m = re.match(r'(?:研究方向|研究领域|Research\s*(?:Interests?|Areas?|Fields?))\s*[：:]\s*(.+)', l, re.IGNORECASE)
                if m:
                    parts = re.split(r'[；;，,、]\s*', m.group(1))
                    for p in parts:
                        p = p.strip()
                        if p and len(p) > 2:
                            interests.append(p)
        
        if not interests:
            try:
                vue_data = page.evaluate("""() => {
                    var el = document.querySelector('#app');
                    if (el && el.__vue__) {
                        var vm = el.__vue__;
                        if (vm.userInfo && vm.userInfo.researchFields) return vm.userInfo.researchFields;
                        if (vm.$store && vm.$store.state && vm.$store.state.userInfo) return vm.$store.state.userInfo.researchFields;
                    }
                    return null;
                }""")
                if vue_data and isinstance(vue_data, list):
                    interests = [str(x) for x in vue_data if str(x).strip() and len(str(x).strip()) > 2]
            except:
                pass
        
    except:
        pass
    
    seen = set()
    cleaned = []
    for interest in interests:
        interest = interest.strip().rstrip('。，；;、,.')
        if len(interest) > 2 and interest not in seen:
            seen.add(interest)
            cleaned.append(interest)
    
    return cleaned[:15]

BATCH = 15
batches = [todo[i:i+BATCH] for i in range(0, len(todo), BATCH)]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    new_count = 0
    
    for bi, batch in enumerate(batches):
        print(f"\n--- Batch {bi+1}/{len(batches)} ---")
        ok = 0
        for i, t in enumerate(batch):
            name = t["name"]
            url = t.get("personal_page", "")
            print(f"  {i+1}. {name}", end=" ", flush=True)
            page = None
            try:
                page = browser.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=20000)
                interests = extract_research(page, name)
                
                if interests:
                    t["research_interests"] = interests
                    t["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    print(f"-> {len(interests)} fields: {', '.join(interests[:3])}")
                    ok += 1
                    new_count += 1
                else:
                    print("-> [empty]")
                
                page.close()
                page = None
            except Exception as e:
                print(f"-> skip ({str(e)[:50]})")
            finally:
                if page:
                    try: page.close()
                    except: pass
            time.sleep(0.4)
        
        output = {"metadata": {**data["metadata"], "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}, "teachers": ts}
        with open(os.path.join(DATA_DIR, "teachers.json"), "w", encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        with open(os.path.join(DATA_DIR, "teachers.js"), "w", encoding="utf-8") as f:
            f.write("window.__TEACHERS_DATA__ = ")
            json.dump(output, f, ensure_ascii=False)
            f.write(";")
        print(f"  [Saved] {ok}/{len(batch)}")
    
    browser.close()

with_ri = sum(1 for t in ts if t.get("research_interests") and len(t["research_interests"]) > 0)
print(f"\n=== DONE: Added {new_count} research interest sets ===")
print(f"Teachers with research interests: {with_ri}/{len(ts)}")
