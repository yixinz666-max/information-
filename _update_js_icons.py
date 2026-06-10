import os, re

base = r"E:\湖大2026\6月\土木院网站"
with open(os.path.join(base, "js", "main.js"), "r", encoding="utf-8") as f:
    js = f.read()

# Helper: icon function for JS
icon_svg = {
    "building": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M4 21V9l8-6 8 6v12"/><path d="M9 15v4h6v-4"/><rect x="10" y="11" width="4" height="4" rx="0.5"/></svg>',
    "search": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>',
    "link": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6M15 3h6v6M10 14L21 3"/></svg>',
    "eye": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>',
    "info": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/></svg>',
    "education": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M2 3h6a4 4 0 014 4v14a3 3 0 00-3-3H2z"/><path d="M22 3h-6a4 4 0 00-4 4v14a3 3 0 013-3h7z"/></svg>',
    "briefcase": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v2"/></svg>',
    "users": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75"/></svg>',
    "flask": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M9 3h6M9 3v7.5L4.5 16a4 4 0 003.5 6h8a4 4 0 003.5-6L15 10.5V3"/></svg>',
    "clipboard": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M16 4h2a2 2 0 012 2v14a2 2 0 01-2 2H6a2 2 0 01-2-2V6a2 2 0 012-2h2"/><rect x="8" y="2" width="8" height="4" rx="1"/></svg>',
    "award": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89L17 22l-5-3-5 3 1.523-9.11"/></svg>',
    "mail": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 4l-10 7L2 4"/></svg>',
    "mapPin": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/></svg>',
}

# 1. Update renderDeptCards - use SVG icons
old_dept = "const icon = DEPT_ICONS[dept] || \"📚\";"
new_dept = "const deptIconMap = {\"建筑工程系\":\"🏗️\",\"桥梁工程系\":\"🌉\",\"水工程与科学系\":\"💧\",\"建筑环境与能源应用工程系\":\"🏠\",\"岩土与地下工程系\":\"⛰️\",\"建造管理与防灾工程系\":\"🛡️\",\"道路与交通工程系\":\"🛣️\",\"智能建造系\":\"🤖\",\"建筑材料研究中心\":\"🧱\"}; const icon = deptIconMap[dept] || \"📚\";"
js = js.replace(old_dept, new_dept)

# 2. Update detail page icons - replace emoji in renderDetailPage
replacements = [
    ("基本信息", icon_svg["info"] + " 基本信息"),
    ("教育背景", icon_svg["education"] + " 教育背景"),
    ("工作履历", icon_svg["briefcase"] + " 工作履历"),
    ("学术兼职", icon_svg["users"] + " 学术兼职"),
    ("研究领域", icon_svg["flask"] + " 研究领域"),
    ("科研项目", icon_svg["clipboard"] + " 科研项目"),
    ("学术成果", icon_svg["award"] + " 学术成果"),
    ("奖励与荣誉", icon_svg["award"] + " 奖励与荣誉"),
    ("招生信息", icon_svg["users"] + " 招生信息"),
]

# In JS template strings, these appear as regular text in the HTML output
for old_title, new_title in replacements:
    # Match in renderSection calls
    old_str = f"renderSection(\"{old_title}\""
    new_str = f"renderSection(\"{new_title}\""
    js = js.replace(old_str, new_str)
    # Match in renderCollapsible calls  
    old_str2 = f"renderCollapsible(\"{old_title}\""
    new_str2 = f"renderCollapsible(\"{new_title}\""
    js = js.replace(old_str2, new_str2)

print(f"  Updated {len(replacements)} section titles with icons")

# 3. Update profile meta icons (email, office)
old_email = "📧 " + " + t.email + "
new_email = icon_svg["mail"] + " " + " + t.email + " if icon_svg["mail"] not in js else old_email
js = js.replace("'<span>📧 ' + t.email + '</span>'", f"'<span>{icon_svg['mail']} ' + t.email + '</span>'")

old_office = "📍 " + " + t.office + "
js = js.replace("'<span>📍 ' + t.office + '</span>'", f"'<span>{icon_svg['mapPin']} ' + t.office + '</span>'")

# 4. Update teacher card buttons with icons
old_view = "查看详情"
new_view = icon_svg["eye"] + " 查看详情"
js = js.replace(f"'>" + old_view + "<", f"'>" + new_view + "<")

old_link = "官网链接"
new_link = icon_svg["link"] + " 官网链接"
js = js.replace(f"'>" + old_link + "<", f"'>" + new_link + "<")

# 5. Update empty state search icon
old_empty = "🔍"
new_empty = '<svg width=\"48\" height=\"48\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.2\" stroke-linecap=\"round\"><circle cx=\"11\" cy=\"11\" r=\"7\"/><path d=\"M16.5 16.5L21 21\"/></svg>'
js = js.replace("'<div class=\"empty-icon\">" + old_empty + "</div>'", f"'<div class=\"empty-icon\">{new_empty}</div>'")

# 6. Update source bar icon
old_source = "📌"
new_source = '<svg width=\"16\" height=\"16\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"M12 16v-4M12 8h.01\"/></svg>'
if old_source in js:
    js = js.replace(old_source, new_source)

# 7. Update profile detail actions
old_action_dept = "📋 同系所教师"
new_action_dept = '<svg width=\"14\" height=\"14\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2\"/><circle cx=\"9\" cy=\"7\" r=\"4\"/><path d=\"M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75\"/></svg> 同系所教师'
js = js.replace(old_action_dept, new_action_dept)

old_action_link = "🔗 官网页面"
new_action_link = icon_svg["link"] + " 官网页面"
js = js.replace(old_action_link, new_action_link)

with open(os.path.join(base, "js", "main.js"), "w", encoding="utf-8") as f:
    f.write(js)

# Verify syntax
import subprocess
result = subprocess.run(["node", "-e", "require('fs').readFileSync('js/main.js','utf8'); var f=new Function(require('fs').readFileSync('js/main.js','utf8')); console.log('OK')"], 
                       capture_output=True, text=True, cwd=base, timeout=5)
if "OK" in result.stdout or result.returncode == 0:
    print("JS syntax: OK")
else:
    print(f"JS check: {result.stdout} {result.stderr}")

print("main.js updated with SVG icons!")
