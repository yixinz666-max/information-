import requests, re, json, urllib3
urllib3.disable_warnings()

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
base = "https://grzy.hnu.edu.cn"

# Download the app JS to find API endpoints
r = requests.get(f"{base}/static/js/app.e5ec38.js?v=1778776117267", headers=headers, timeout=10, verify=False)
js = r.text
print(f"App JS size: {len(js)} bytes")

# Search for API routes/paths
api_patterns = [
    r'baseURL:"([^"]+)"',
    r'baseURL:\s*"([^"]+)"',
    r'("(?:/api/[^"]+)")',
    r'url:"([^"]+)"',
    r'path:"([^"]+)"',
    r'"((?:/api|/teacher|/user|/info|/homepage)/[^"]+)"',
]

found = set()
for pat in api_patterns:
    matches = re.findall(pat, js)
    for m in matches:
        if len(m) > 4 and m not in found:
            found.add(m)

print(f"\nAPI paths found: {len(found)}")
for f in sorted(found):
    print(f"  {f}")

# Also check the vendors JS
r2 = requests.get(f"{base}/static/js/chunk-vendors.2ffcbc.js?v=1778776117267", headers=headers, timeout=10, verify=False)
print(f"\nVendors JS size: {len(r2.text)} bytes")

# Search for data fetching patterns
data_patterns = r'((?:get|post|axios)\([^)]*\))|((?:teacher|user|info|homepage|avatar|photo|head|img)[^"\']*"[^"]*")'
matches = re.findall(data_patterns, js)
relevant = []
for m in matches:
    s = m[0] or m[1]
    if any(kw in s.lower() for kw in ['teacher', 'user', 'info', 'avatar', 'photo', 'head', 'img', 'api', 'data']):
        relevant.append(s)

print(f"\nRelevant API calls: {len(relevant)}")
for r in relevant[:20]:
    print(f"  {r[:150]}")
