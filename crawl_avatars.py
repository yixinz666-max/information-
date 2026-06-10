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

# Target: teachers without avatar_local
todo = [t for t in ts if not t.get("avatar_local")]
print(f"Teachers without avatar: {len(todo)}")

def parse_avatar_and_info(page):
    """Extract avatar URL and basic info from grzy page"""
    info = {"email":"","education":[],"work_experience":[],"academic_roles":[],
            "research_interests":[],"research_projects":[],"publications":[],"avatar":""}

    try:
        page.wait_for_timeout(3000)
    except:
        pass

    # Method 1: Look for profile photo image
    try:
        imgs = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('img')).filter(i => {
                var w = i.naturalWidth || i.width || 0;
                var h = i.naturalHeight || i.height || 0;
                return w > 100 && h > 100;
            }).map(i => ({
                src: i.src,
                w: i.naturalWidth || i.width || 0,
                h: i.naturalHeight || i.height || 0,
                alt: i.alt || '',
                cls: i.className || ''
            }));
        }""")
        for img in imgs:
            src = img.get("src","")
            alt = img.get("alt","")
            cls = img.get("cls","")
            # Profile photos usually have these patterns
            if any(kw in (src+alt+cls).lower() for kw in ["avatar","photo","imggrzy","head","touxiang"]):
                info["avatar"] = src
                break
            # Or it's a large image that's not a logo/chart
            w, h = img.get("w",0), img.get("h",0)
            if w > 120 and h > 120 and w/h > 0.5 and w/h < 1.5 and "logo" not in src.lower():
                if not any(bad in src.lower() for bad in ["banner","icon","bg","logo","qr","code"]):
                    if not info["avatar"]:
                        info["avatar"] = src
    except Exception as e:
        print(f"(img err: {e})", end=" ")

    # Method 2: If no avatar found, try getting it from page source
    if not info["avatar"]:
        try:
            html = page.content()
            # Look for img tags with common photo patterns
            patterns = [
                r'<img[^>]+src="([^"]*(?:avatar|photo|head|touxiang|imggrzy)[^"]*)"[^>]*>',
                r'<img[^>]+src="([^"]*)"[^>]+class="[^"]*(?:avatar|photo|head)[^"]*"[^>]*>',
            ]
            for pat in patterns:
                m = re.search(pat, html, re.IGNORECASE)
                if m:
                    info["avatar"] = m.group(1)
                    break
        except:
            pass

    # Extract sections from page text
    try:
        text = page.inner_text("body")
        lines = [l.strip() for l in text.split("\n") if l.strip() and len(l.strip()) > 1]
        sec = {}
        for i,l in enumerate(lines):
            if l in ["基本信息","教育背景","工作履历","学术兼职","研究领域","科研项目","学术成果"]:
                sec[l] = i

        def gs(name, nexts):
            if name not in sec: return []
            s = sec[name]
            e = min((sec[n] for n in nexts if n in sec and sec[n]>s), default=len(lines))
            return [l for l in lines[s+1:e] if len(l)>3][:10]

        info["education"] = gs("教育背景",["工作履历","学术兼职","研究领域"])
        info["work_experience"] = gs("工作履历",["学术兼职","研究领域"])
        info["academic_roles"] = gs("学术兼职",["研究领域"])
        info["research_projects"] = gs("科研项目",["学术成果"])
        info["publications"] = gs("学术成果",[])

        if "研究领域" in sec:
            s = sec["研究领域"]
            e = min((sec[n] for n in ["科研项目","学术成果"] if n in sec and sec[n]>s), default=len(lines))
            i2 = []
            for l in lines[s+1:e]:
                for p in re.split(r'[；;，,、]\s*', l):
                    p = p.strip()
                    if p and len(p)>3 and not p[0].isdigit():
                        i2.append(p)
            info["research_interests"] = i2[:10]

        if "基本信息" in sec:
            s = sec["基本信息"]
            e = min((sec[n] for n in ["教育背景","工作履历"] if n in sec and sec[n]>s), default=min(s+20,len(lines)))
            m = re.search(r'[\w.+-]+@[\w.-]+', "\n".join(lines[s:e]))
            if m: info["email"] = m.group(0)
    except:
        pass

    return info

def download_avatar(url, name):
    """Download avatar image"""
    try:
        r = requests.get(url, headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}, timeout=15, verify=False)
        if r.status_code != 200:
            return ""
        safe = re.sub(r'[\\/:*?"<>|]', '_', name)
        # Determine extension
        ct = r.headers.get('Content-Type','')
        ext = '.jpg'
        if 'png' in ct: ext = '.png'
        elif 'gif' in ct: ext = '.gif'
        elif 'webp' in ct: ext = '.webp'

        # Also check URL for extension
        url_lower = url.lower()
        if '.png' in url_lower: ext = '.png'
        elif '.jpg' in url_lower or '.jpeg' in url_lower: ext = '.jpg'

        p = os.path.join(AVATAR_DIR, f'{safe}{ext}')
        with open(p, 'wb') as f:
            f.write(r.content)
        return f'avatars/{safe}{ext}'
    except:
        return ""

# Process in smaller batches
BATCH = 10
batches = [todo[i:i+BATCH] for i in range(0, len(todo), BATCH)]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True, args=["--disable-blink-features=AutomationControlled"])

    for bi, batch in enumerate(batches):
        print(f"\n=== Batch {bi+1}/{len(batches)} ===")
        ok = 0
        for i, t in enumerate(batch):
            name = t["name"]
            url = t.get("personal_page", "")
            if not url or "grzy.hnu.edu.cn" not in url:
                print(f"  {i+1}. {name} -> skip (no grzy page)")
                continue

            print(f"  {i+1}. {name}", end=" ", flush=True)
            page = None
            try:
                page = browser.new_page()
                page.goto(url, wait_until="domcontentloaded", timeout=15000)
                info = parse_avatar_and_info(page)

                av_status = "--"
                if info["avatar"]:
                    local = download_avatar(info["avatar"], name)
                    if local:
                        info["avatar_local"] = local
                        av_status = "AV"

                # Update teacher data
                t["avatar"] = info.get("avatar", t.get("avatar",""))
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

                em_part = (info.get("email","") or "")[:15]
                print(f"-> [{av_status}] [{em_part}]")
                ok += 1
                page.close()
                page = None
            except Exception as e:
                err_msg = str(e)[:50]
                print(f"-> skip ({err_msg})")
            finally:
                if page:
                    try: page.close()
                    except: pass
            time.sleep(0.3)  # Polite delay

        # Save after each batch
        output = {
            "metadata": {**data["metadata"], "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S")},
            "teachers": ts
        }
        with open(os.path.join(DATA_DIR,"teachers.json"),"w",encoding="utf-8") as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        with open(os.path.join(DATA_DIR,"teachers.js"),"w",encoding="utf-8") as f:
            f.write("window.__TEACHERS_DATA__ = ")
            json.dump(output, f, ensure_ascii=False)
            f.write(";")
        print(f"  [Saved] batch: {ok}/{len(batch)}")

    browser.close()

av = sum(1 for t in ts if t.get("avatar_local"))
em = sum(1 for t in ts if t.get("email"))
print(f"\n=== FINAL ===")
print(f"Teachers with avatar: {av}/{len(ts)}")
print(f"Teachers with email: {em}/{len(ts)}")
print(f"Avatar files: {len(os.listdir(AVATAR_DIR))}")
