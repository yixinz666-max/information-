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

# Target: teachers without avatar_local AND with grzy page
todo = [t for t in ts if not t.get("avatar_local") and "grzy.hnu.edu.cn" in t.get("personal_page","")]
print(f"Target teachers: {len(todo)}")

def parse_page(page, name):
    info = {"avatar":"", "email":"", "education":[], "work_experience":[],
            "academic_roles":[], "research_interests":[], "research_projects":[], "publications":[]}
    try:
        page.wait_for_timeout(4000)
    except:
        pass

    # Extract avatar - look for any img that looks like a photo
    try:
        imgs = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('img')).filter(i => {
                var w = i.naturalWidth || i.width || 0;
                var h = i.naturalHeight || i.height || 0;
                return w > 80 && h > 80;
            }).map(i => ({src: i.src, w: i.naturalWidth||i.width, h: i.naturalHeight||i.height, alt: i.alt||'', cls: i.className||''}));
        }""")
        # First priority: common avatar patterns
        for img in imgs:
            s = img.get("src","")
            if any(kw in s.lower() for kw in ["imggrzy", "avatar", "photo"]):
                info["avatar"] = s
                break
        # Second: any square-ish large image
        if not info["avatar"]:
            for img in imgs:
                s = img.get("src","")
                w, h = img.get("w",0), img.get("h",0)
                if w > 100 and h > 100 and not s.startswith("data:") and "logo" not in s.lower():
                    info["avatar"] = s
                    break
    except Exception as e:
        pass

    # Extract text sections
    try:
        text = page.inner_text("body")
        lines = [l.strip() for l in text.split("\n") if l.strip() and len(l.strip()) > 1]

        # Find section positions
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
    except Exception as e:
        pass

    return info

def download_avatar(url, name):
    try:
        r = requests.get(url, headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}, timeout=15, verify=False)
        if r.status_code != 200:
            return ""
        safe = re.sub(r'[\\/:*?"<>|]', '_', name)
        ct = r.headers.get('Content-Type','')
        ext = '.jpg'
        if 'png' in ct: ext = '.png'
        elif 'webp' in ct: ext = '.webp'
        if '.png' in url.lower(): ext = '.png'
        elif '.jpg' in url.lower() or '.jpeg' in url.lower(): ext = '.jpg'
        p = os.path.join(AVATAR_DIR, f"{safe}{ext}")
        with open(p, 'wb') as f:
            f.write(r.content)
        # Verify it's an actual image (> 1KB)
        if os.path.getsize(p) < 1024:
            os.remove(p)
            return ""
        return f"avatars/{safe}{ext}"
    except:
        return ""

# Try first with bundled Chromium (not system Chrome)
BATCH = 10
batches = [todo[i:i+BATCH] for i in range(0, len(todo), BATCH)]

with sync_playwright() as p:
    # Try bundled chromium first
    browser = p.chromium.launch(headless=True)
    print(f"Browser launched: {browser.version}")

    for bi, batch in enumerate(batches):
        print(f"\n=== Batch {bi+1}/{len(batches)} ===")
        ok = 0
        for i, t in enumerate(batch):
            name = t["name"]
            url = t.get("personal_page", "")
            print(f"  {i+1}. {name}", end=" ", flush=True)
            page = None
            try:
                page = browser.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=20000)
                info = parse_page(page, name)

                av_status = "--"
                if info["avatar"]:
                    local = download_avatar(info["avatar"], name)
                    if local:
                        info["avatar_local"] = local
                        av_status = "AV"

                # Update only missing fields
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
                err = str(e)[:60]
                print(f"-> skip ({err})")
            finally:
                if page:
                    try: page.close()
                    except: pass
            time.sleep(0.5)

        # Save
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
print(f"\n=== FINAL: avatar={av} email={em} files={len(os.listdir(AVATAR_DIR))} ===")
