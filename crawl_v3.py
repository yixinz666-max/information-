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

# Target teachers missing avatar_local
todo = [t for t in ts if not t.get("avatar_local") and "grzy.hnu.edu.cn" in t.get("personal_page","")]
print(f"Target teachers: {len(todo)}")
print(f"Currently have avatar: {sum(1 for t in ts if t.get('avatar_local'))}")

def parse_page(page, name):
    info = {"avatar":"", "email":"", "education":[], "work_experience":[],
            "academic_roles":[], "research_interests":[], "research_projects":[], "publications":[]}
    
    try:
        page.wait_for_timeout(3000)
    except:
        pass

    # Look for teacher photo
    try:
        imgs = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('img')).filter(i => {
                var w = i.naturalWidth || i.width || 0;
                var h = i.naturalHeight || i.height || 0;
                return w > 100 && h > 100;
            }).map(i => ({src: i.src, w: i.naturalWidth||i.width, h: i.naturalHeight||i.height}));
        }""")
        
        for img in imgs:
            src = img.get("src","")
            w, h = img.get("w",0), img.get("h",0)
            # Teacher photos are typically square-ish: ratio 0.6-1.5
            if w > 120 and h > 120 and not src.startswith("data:"):
                ratio = w/h if h > 0 else 0
                if 0.5 < ratio < 2.0 and not any(bad in src.lower() for bad in ["logo","icon","banner","bg","qr"]):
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
            if name not in sec:
                return []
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
            if m:
                info["email"] = m.group(0)
    except:
        pass

    return info

def download_avatar(url, name):
    try:
        r = requests.get(url, headers={"User-Agent":"Mozilla/5.0"}, timeout=15, verify=False)
        if r.status_code != 200:
            return ""
        safe = re.sub(r'[\\/:*?"<>|]', '_', name)
        ct = r.headers.get('Content-Type','')
        ext = '.jpg'
        if 'png' in ct: ext = '.png'
        if '.png' in url.lower(): ext = '.png'
        p = os.path.join(AVATAR_DIR, f"{safe}{ext}")
        with open(p, 'wb') as f:
            f.write(r.content)
        if os.path.getsize(p) < 1024:
            os.remove(p)
            return ""
        return f"avatars/{safe}{ext}"
    except:
        return ""

BATCH = 20
batches = [todo[i:i+BATCH] for i in range(0, len(todo), BATCH)]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    print(f"Browser: {browser.version}")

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
                page.goto(url, wait_until="domcontentloaded", timeout=15000)
                info = parse_page(page, name)

                av_status = "--"
                if info["avatar"]:
                    local = download_avatar(info["avatar"], name)
                    if local:
                        info["avatar_local"] = local
                        av_status = "AV"

                # Update only empty fields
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
                if info.get("publications") and not t.get("publications"):
                    t["publications"] = info["publications"]

                t["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                em = (info.get("email","") or "")[:15]
                print(f"-> [{av_status}] [{em}]")
                ok += 1
                page.close()
                page = None
            except Exception as e:
                err = str(e)[:70]
                print(f"-> skip ({err})")
            finally:
                if page:
                    try: page.close()
                    except: pass
            time.sleep(0.3)

        # Save batch
        output = {"metadata": {**data["metadata"], "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}, "teachers": ts}
        with open(os.path.join(DATA_DIR,"teachers.json"),"w",encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        with open(os.path.join(DATA_DIR,"teachers.js"),"w",encoding="utf-8") as f:
            f.write("window.__TEACHERS_DATA__ = ")
            json.dump(output, f, ensure_ascii=False)
            f.write(";")
        print(f"  [Saved] {ok}/{len(batch)}")

    browser.close()

av = sum(1 for t in ts if t.get("avatar_local"))
em = sum(1 for t in ts if t.get("email"))
print(f"\n=== DONE: avatar={av}/{len(ts)} email={em}/{len(ts)} files={len(os.listdir(AVATAR_DIR))} ===")
