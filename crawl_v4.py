import json, os, re, time, sys, io, requests, urllib3
from datetime import datetime
from playwright.sync_api import sync_playwright

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
urllib3.disable_warnings()

DATA_DIR = "data"
AVATAR_DIR = os.path.join(DATA_DIR, "avatars")
os.makedirs(AVATAR_DIR, exist_ok=True)

with open(os.path.join(DATA_DIR,"teachers.json"),"r",encoding="utf-8") as f:
    data = json.load(f)
ts = data["teachers"]

# Target: all teachers without avatar_local that have grzy pages
todo = [t for t in ts if not t.get("avatar_local") and "grzy.hnu.edu.cn" in t.get("personal_page","")]
print(f"Target: {len(todo)} teachers")

def parse_page_v2(page, name):
    """Better photo detection with longer wait"""
    info = {"avatar":"", "email":"", "education":[], "work_experience":[],
            "academic_roles":[], "research_interests":[], "research_projects":[], "publications":[]}
    
    # Wait longer for Vue to render and images to load
    try:
        page.wait_for_timeout(5000)
        # Also wait for network to be mostly idle
        page.wait_for_load_state("networkidle", timeout=10000)
    except:
        pass

    # Look for teacher photo - specifically targeting imggrzy pattern
    try:
        imgs = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('img.el-image__inner, img[src*="imggrzy"]')).map(i => ({
                src: i.src,
                w: i.naturalWidth || i.width || 0,
                h: i.naturalHeight || i.height || 0
            }));
        }""")
        
        for img in imgs:
            src = img.get("src","")
            w, h = img.get("w",0), img.get("h",0)
            if w > 100 and h > 100 and "imggrzy" in src:
                info["avatar"] = src
                break
        
        # Fallback: any large non-placeholder image
        if not info["avatar"]:
            imgs = page.evaluate("""() => {
                return Array.from(document.querySelectorAll('img')).filter(i => {
                    var w = i.naturalWidth || i.width || 0;
                    var h = i.naturalHeight || i.height || 0;
                    return w > 150 && h > 150;
                }).map(i => ({src: i.src, w: i.naturalWidth||i.width, h: i.naturalHeight||i.height}));
            }""")
            for img in imgs:
                src = img.get("src","")
                if not src.startswith("data:") and "male_detail" not in src and "qrCode" not in src:
                    info["avatar"] = src
                    break
    except:
        pass

    # Extract text
    try:
        text = page.inner_text("body")
        lines = [l.strip() for l in text.split("\n") if l.strip() and len(l.strip()) > 1]
        
        sec = {}
        for i, l in enumerate(lines):
            if l in ["基本信息","教育背景","工作履历","学术兼职","研究领域","科研项目","学术成果"]:
                sec[l] = i

        def get_section(name, next_sections):
            if name not in sec: return []
            s = sec[name]
            e = min((sec[n] for n in next_sections if n in sec and sec[n] > s), default=len(lines))
            return [l for l in lines[s+1:e] if len(l) > 3][:10]

        info["education"] = get_section("教育背景", ["工作履历","学术兼职","研究领域"])
        info["work_experience"] = get_section("工作履历", ["学术兼职","研究领域"])
        info["academic_roles"] = get_section("学术兼职", ["研究领域"])
        info["research_projects"] = get_section("科研项目", ["学术成果"])
        info["publications"] = get_section("学术成果", [])

        if "研究领域" in sec:
            s = sec["研究领域"]
            e = min((sec[n] for n in ["科研项目","学术成果"] if n in sec and sec[n] > s), default=len(lines))
            interests = []
            for l in lines[s+1:e]:
                for p in re.split(r'[；;，,、]\s*', l):
                    p = p.strip()
                    if p and len(p) > 3 and not p[0].isdigit():
                        interests.append(p)
            info["research_interests"] = interests[:10]

        if "基本信息" in sec:
            s = sec["基本信息"]
            e = min((sec[n] for n in ["教育背景","工作履历"] if n in sec and sec[n] > s), default=min(s+20, len(lines)))
            m = re.search(r'[\w.+-]+@[\w.-]+', "\n".join(lines[s:e]))
            if m: info["email"] = m.group(0)
    except:
        pass

    return info

def download_avatar(url, name):
    try:
        r = requests.get(url, headers={"User-Agent":"Mozilla/5.0"}, timeout=15, verify=False)
        if r.status_code != 200: return ""
        safe = re.sub(r'[\\/:*?"<>|]', '_', name)
        ext = '.jpg' if '.png' not in url.lower() else '.png'
        p = os.path.join(AVATAR_DIR, f"{safe}{ext}")
        with open(p, 'wb') as f: f.write(r.content)
        if os.path.getsize(p) < 1024: os.remove(p); return ""
        return f"avatars/{safe}{ext}"
    except: return ""

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    new_avatars = 0
    
    for t in todo:
        name = t["name"]
        url = t.get("personal_page", "")
        print(f"  {name}", end=" ", flush=True)
        page = None
        try:
            page = browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=20000)
            info = parse_page_v2(page, name)
            
            if info["avatar"]:
                local = download_avatar(info["avatar"], name)
                if local:
                    info["avatar_local"] = local
                    print(f"-> [AV!]")
                    new_avatars += 1
                else:
                    print(f"-> [dl fail]")
            else:
                print(f"-> [no photo]")
            
            # Update teacher data
            if info.get("avatar") and not t.get("avatar"):
                t["avatar"] = info["avatar"]
            if info.get("avatar_local"):
                t["avatar_local"] = info["avatar_local"]
            if info.get("email") and not t.get("email"):
                t["email"] = info["email"]
            if info.get("education") and not t.get("education"):
                t["education"] = info["education"]
            if info.get("research_interests") and not t.get("research_interests"):
                t["research_interests"] = info["research_interests"]
            
            t["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            page.close()
            page = None
        except Exception as e:
            print(f"-> skip ({str(e)[:50]})")
        finally:
            if page:
                try: page.close()
                except: pass
        time.sleep(0.5)
    
    browser.close()

# Save
output = {"metadata": {**data["metadata"], "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}, "teachers": ts}
with open(os.path.join(DATA_DIR,"teachers.json"),"w",encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)
with open(os.path.join(DATA_DIR,"teachers.js"),"w",encoding="utf-8") as f:
    f.write("window.__TEACHERS_DATA__ = ")
    json.dump(output, f, ensure_ascii=False)
    f.write(";")

av = sum(1 for t in ts if t.get("avatar_local"))
print(f"\nNew avatars this run: {new_avatars}")
print(f"Total with avatar: {av}/{len(ts)}")
print(f"Avatar files: {len(os.listdir(AVATAR_DIR))}")
