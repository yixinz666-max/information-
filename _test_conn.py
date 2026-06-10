import requests, re, json, os, time, urllib3
urllib3.disable_warnings()

# Test a few teacher pages directly
test_urls = [
    "https://grzy.hnu.edu.cn/site/index/fangzhi",
    "https://grzy.hnu.edu.cn/site/index/shaoxudong",
    "https://grzy.hnu.edu.cn/site/index/denglu",
]

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

for url in test_urls:
    try:
        r = requests.get(url, headers=headers, timeout=15, verify=False)
        print(f"\n{url}")
        print(f"  Status: {r.status_code}, Size: {len(r.text)}")
        # Find image URLs
        imgs = re.findall(r'<img[^>]+src="([^"]+)"', r.text)
        print(f"  Images: {len(imgs)}")
        for img in imgs[:5]:
            print(f"    {img[:120]}")
        # Check for avatar-like patterns
        for img in imgs:
            if any(kw in img.lower() for kw in ['avatar', 'photo', 'head', 'imggrzy', 'touxiang']):
                print(f"  >>> AVATAR CANDIDATE: {img}")
    except Exception as e:
        print(f"\n{url}")
        print(f"  FAIL: {e}")
