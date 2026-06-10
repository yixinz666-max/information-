import json, re

base = r"E:\湖大2026\6月\土木院网站"

# Fix 1: Update avatar_local paths in teachers.json
with open(f"{base}\\data\\teachers.json", "r", encoding="utf-8") as f:
    data = json.load(f)

count = 0
for t in data["teachers"]:
    al = t.get("avatar_local", "")
    if al and al.startswith("avatars/") and not al.startswith("data/"):
        t["avatar_local"] = "data/" + al
        count += 1

with open(f"{base}\\data\\teachers.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# Update teachers.js
with open(f"{base}\\data\\teachers.js", "w", encoding="utf-8") as f:
    f.write("window.__TEACHERS_DATA__ = ")
    json.dump(data, f, ensure_ascii=False)
    f.write(";")

print(f"Fixed {count} avatar paths in data files")

# Fix 2: Update getTeacherAvatar in main.js to handle path
with open(f"{base}\\js\\main.js", "r", encoding="utf-8") as f:
    js = f.read()

# Ensure path is correct regardless of data format
old_fn = '''function getTeacherAvatar(t, size) {
  var url = t.avatar_local || t.avatar || "";
  if (url) {
    var fallback = generateAvatar(t.name, size);
    return '<img src="' + url + '" alt="' + t.name + '" style="width:100%;height:100%;object-fit:cover;border-radius:50%;" onerror="this.onerror=null;this.src=\\'' + fallback + '\\';">';
  }
  return '<img src="' + generateAvatar(t.name, size) + '" alt="' + t.name + '" style="width:100%;height:100%;object-fit:cover;border-radius:50%;">';
}'''

# Simpler approach: just normalize the path
old_pattern = "var url = t.avatar_local || t.avatar || \"\";"
new_pattern = "var url = t.avatar_local ? 'data/' + t.avatar_local.replace(/^data\\//, '') : (t.avatar || '');"

js = js.replace(old_pattern, new_pattern)
print("JS old pattern found:", old_pattern in js)

with open(f"{base}\\js\\main.js", "w", encoding="utf-8") as f:
    f.write(js)

print("main.js updated")
