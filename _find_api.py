import requests, re, json, urllib3
urllib3.disable_warnings()

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

# Get the page and look for API endpoints or embedded data
r = requests.get("https://grzy.hnu.edu.cn/site/index/fangzhi", headers=headers, timeout=10, verify=False)
html = r.text

# Search for API-like patterns
patterns = [
    r'(/api/[^\s"''<>]+)',
    r'(https?://[^\s"''<>]+api[^\s"''<>]+)',
    r'window\.__INITIAL_STATE__\s*=\s*({.+?});',
    r'window\.__DATA__\s*=\s*({.+?});',
    r'"teacherId"\s*:\s*"(\d+)"',
]

for pat in patterns:
    matches = re.findall(pat, html, re.IGNORECASE)
    if matches:
        print(f"Pattern: {pat}")
        for m in matches[:5]:
            print(f"  -> {str(m)[:200]}")

# Look for JavaScript files that might contain API routes
scripts = re.findall(r'<script[^>]+src="([^"]+)"', html)
print(f"\nScript files: {len(scripts)}")
for s in scripts:
    print(f"  {s}")

# Try common API endpoints
api_base = "https://grzy.hnu.edu.cn"
api_urls = [
    "/api/teacher/info",
    "/site/index/fangzhi/api",
    "/api/user/info",
]
for url in api_urls:
    try:
        r2 = requests.get(f"https://grzy.hnu.edu.cn{url}" if not url.startswith("http") else url, headers=headers, timeout=5, verify=False)
        if r2.status_code == 200 and len(r2.text) > 50:
            print(f"\nAPI HIT: {url} -> {r2.status_code}, {len(r2.text)} bytes")
            print(r2.text[:500])
    except:
        pass
