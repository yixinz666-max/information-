import requests, json, urllib3, re
urllib3.disable_warnings()

base = "https://grzy.hnu.edu.cn"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Accept": "application/json, text/plain, */*",
    "Referer": "https://grzy.hnu.edu.cn/site/index/fangzhi",
}

# Try the user info API (this is what the SPA calls to get teacher data)
apis = [
    "/user/info",
    "/user/user_info",
    "/user/user_list",
    "/user/user_list_filter",
    "/api/image/",
    "/site/complete",
]

for api in apis:
    try:
        url = base + api
        r = requests.get(url, headers=headers, timeout=10, verify=False)
        print(f"\n=== {api} ===")
        print(f"  Status: {r.status_code}, Size: {len(r.text)}")
        if len(r.text) < 2000:
            print(f"  Response: {r.text[:1000]}")
        else:
            print(f"  First 500 chars: {r.text[:500]}")
    except Exception as e:
        print(f"\n  {api}: FAIL - {e}")

# The SPA likely uses a teacher ID from the URL path
# Let's check if there's an ID in the URL structure
# Try: /site/index/fangzhi -> the key might be "fangzhi"
print("\n\n=== Testing with teacher ID parameter ===")
test_params = [
    {"username": "fangzhi"},
    {"id": "fangzhi"},
    {"userId": "fangzhi"},
    {"teacherId": "fangzhi"},
    {"name": "fangzhi"},
]

for params in test_params:
    try:
        r = requests.get(base + "/user/info", params=params, headers=headers, timeout=10, verify=False)
        if r.status_code == 200 and len(r.text) > 50:
            print(f"\n  /user/info?{list(params.keys())[0]}={list(params.values())[0]}")
            print(f"  Status: {r.status_code}, Size: {len(r.text)}")
            print(f"  Response: {r.text[:500]}")
    except:
        pass
