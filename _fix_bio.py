import os, re

# Use CWD-based path resolution
base = r"E:\湖大2026\6月\土木院网站"
js_path = os.path.join(base, "js", "main.js")
print("Reading:", js_path)

with open(js_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Replace bio line
old_bio = 'const bio = t.intro || (t.education && t.education[0]) || "";'
new_bio_lines = [
    'const bio = t.intro || (t.education && t.education[0]) || "";',
    '  // \u65e0 intro \u4e5f\u65e0\u6559\u80b2\u80cc\u666f\u65f6\uff0c\u7528\u53ef\u7528\u5b57\u6bb5\u751f\u6210\u9ed8\u8ba4\u7b80\u4ecb',
    '  const defaultBio = bio || [',
    '    t.department || "",',
    '    t.title || "",',
    '    t.position || "",',
    '    (t.research_interests && t.research_interests.length ? "\u7814\u7a76\u65b9\u5411\uff1a" + t.research_interests.slice(0, 3).join("\u3001") : "")',
    '  ].filter(Boolean).join(" \u00b7 ") || "\u6682\u65e0\u7b80\u4ecb";'
]
new_bio = "\n".join(new_bio_lines)
content = content.replace(old_bio, new_bio, 1)
print("Bio replacement done:", old_bio in content)

# 2. Replace bio -> defaultBio in template
old_tpl = "\"teacher-bio\">' + bio + '<"
new_tpl = "\"teacher-bio\">' + defaultBio + '<"
if old_tpl in content:
    content = content.replace(old_tpl, new_tpl)
    print("Template replacement done")
else:
    print("Template pattern not found, searching...")
    idx = content.find("teacher-bio")
    if idx >= 0:
        snippet = content[idx:idx+80]
        print(f"Found: {repr(snippet)}")

with open(js_path, "w", encoding="utf-8") as f:
    f.write(content)
print("Saved OK")
