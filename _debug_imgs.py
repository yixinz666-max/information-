import requests, json, urllib3, re, sys, io
from playwright.sync_api import sync_playwright
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
urllib3.disable_warnings()

# Debug the 9 teachers who have grzy pages but no photo found
debug_list = [
    ("邵旭东","https://grzy.hnu.edu.cn/site/index/shaoxudong"),
    ("蒋德松","https://grzy.hnu.edu.cn/site/index/jiangdesong"),
    ("邓露","https://grzy.hnu.edu.cn/site/index/denglu"),
    ("姜早龙","https://grzy.hnu.edu.cn/site/index/jiangzaolong"),
    ("张桂芳","https://grzy.hnu.edu.cn/site/index/zhangguifang"),
    ("金波","https://grzy.hnu.edu.cn/site/index/jinbo"),
    ("何伟","http://grzy.hnu.edu.cn/site/index/hewei"),
    ("卢继龙","http://grzy.hnu.edu.cn/site/index/lujilong"),
    ("周翠竹","http://grzy.hnu.edu.cn/site/index/zhoucuizhu"),
]

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=True)
    
    for name, url in debug_list:
        print(f"\n=== {name} ===")
        print(f"URL: {url}")
        page = None
        try:
            page = browser.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=15000)
            page.wait_for_timeout(3000)
            
            # Get ALL images with sizes
            imgs = page.evaluate("""() => {
                return Array.from(document.querySelectorAll('img')).map(i => ({
                    src: i.src.substring(0,120),
                    w: i.naturalWidth || i.width || 0,
                    h: i.naturalHeight || i.height || 0,
                    alt: (i.alt||'').substring(0,50),
                    cls: (i.className||'').substring(0,50),
                    visible: i.offsetParent !== null
                }));
            }""")
            
            print(f"  Total img tags: {len(imgs)}")
            for img in imgs:
                print(f"    [{img['w']}x{img['h']}] visible={img['visible']} cls={img['cls']} src={img['src'][:80]}")
            
            # Also check page title
            title = page.title()
            print(f"  Page title: {title}")
            
            page.close()
        except Exception as e:
            print(f"  ERROR: {e}")
            if page:
                try: page.close()
                except: pass
    
    browser.close()
