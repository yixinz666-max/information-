import os

base = r"E:\湖大2026\6月\土木院网站"
with open(os.path.join(base, "js", "main.js"), "r", encoding="utf-8") as f:
    js = f.read()

# Fix the quote issue - SVGs in JS strings need single-quoted attributes
# The problem: renderSection("SVG with "quotes"", ...) 
# Solution: Use template literals instead of double-quoted strings for sections with icons

# Let's revert the section title changes and use cleaner approach
# Define icon HTML snippets with single quotes
icons = {
    "info": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><circle cx='12' cy='12' r='10'/><path d='M12 16v-4M12 8h.01'/></svg>",
    "education": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><path d='M2 3h6a4 4 0 014 4v14a3 3 0 00-3-3H2z'/><path d='M22 3h-6a4 4 0 00-4 4v14a3 3 0 013-3h7z'/></svg>",
    "briefcase": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><rect x='2' y='7' width='20' height='14' rx='2'/><path d='M16 7V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v2'/></svg>",
    "users": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><path d='M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2'/><circle cx='9' cy='7' r='4'/><path d='M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75'/></svg>",
    "flask": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><path d='M9 3h6M9 3v7.5L4.5 16a4 4 0 003.5 6h8a4 4 0 003.5-6L15 10.5V3'/></svg>",
    "clipboard": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><path d='M16 4h2a2 2 0 012 2v14a2 2 0 01-2 2H6a2 2 0 01-2-2V6a2 2 0 012-2h2'/><rect x='8' y='2' width='8' height='4' rx='1'/></svg>",
    "award": "<svg width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><circle cx='12' cy='8' r='6'/><path d='M15.477 12.89L17 22l-5-3-5 3 1.523-9.11'/></svg>",
    "mail": "<svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><rect x='2' y='4' width='20' height='16' rx='2'/><path d='M22 4l-10 7L2 4'/></svg>",
    "mapPin": "<svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><path d='M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z'/><circle cx='12' cy='10' r='3'/></svg>",
    "link": "<svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2.5' stroke-linecap='round'><path d='M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6M15 3h6v6M10 14L21 3'/></svg>",
    "eye": "<svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2.5' stroke-linecap='round'><path d='M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z'/><circle cx='12' cy='12' r='3'/></svg>",
}

# Fix section titles in renderDetailPage
section_fixes = [
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"M12 16v-4M12 8h.01\"/></svg> 基本信息\"", 
     f"renderSection(\"{icons['info']} 基本信息\""),
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M2 3h6a4 4 0 014 4v14a3 3 0 00-3-3H2z\"/><path d=\"M22 3h-6a4 4 0 00-4 4v14a3 3 0 013-3h7z\"/></svg> 教育背景\"",
     f"renderSection(\"{icons['education']} 教育背景\""),
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><rect x=\"2\" y=\"7\" width=\"20\" height=\"14\" rx=\"2\"/><path d=\"M16 7V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v2\"/></svg> 工作履历\"",
     f"renderSection(\"{icons['briefcase']} 工作履历\""),
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2\"/><circle cx=\"9\" cy=\"7\" r=\"4\"/><path d=\"M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75\"/></svg> 学术兼职\"",
     f"renderSection(\"{icons['users']} 学术兼职\""),
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M9 3h6M9 3v7.5L4.5 16a4 4 0 003.5 6h8a4 4 0 003.5-6L15 10.5V3\"/></svg> 研究领域\"",
     f"renderSection(\"{icons['flask']} 研究领域\""),
    ("renderCollapsible(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M16 4h2a2 2 0 012 2v14a2 2 0 01-2 2H6a2 2 0 01-2-2V6a2 2 0 012-2h2\"/><rect x=\"8\" y=\"2\" width=\"8\" height=\"4\" rx=\"1\"/></svg> 科研项目\"",
     f"renderCollapsible(\"{icons['clipboard']} 科研项目\""),
    ("renderCollapsible(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><circle cx=\"12\" cy=\"8\" r=\"6\"/><path d=\"M15.477 12.89L17 22l-5-3-5 3 1.523-9.11\"/></svg> 学术成果\"",
     f"renderCollapsible(\"{icons['award']} 学术成果\""),
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><circle cx=\"12\" cy=\"8\" r=\"6\"/><path d=\"M15.477 12.89L17 22l-5-3-5 3 1.523-9.11\"/></svg> 奖励与荣誉\"",
     f"renderSection(\"{icons['award']} 奖励与荣誉\""),
    ("renderSection(\"<svg width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\"><path d=\"M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2\"/><circle cx=\"9\" cy=\"7\" r=\"4\"/><path d=\"M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75\"/></svg> 招生信息\"",
     f"renderSection(\"{icons['users']} 招生信息\""),
]

for old, new in section_fixes:
    if old in js:
        js = js.replace(old, new)
        print(f"  Fixed section icon")
    else:
        print(f"  NOT FOUND section: {old[:50]}...")

# Fix email icon
old_email = "<span><svg width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round'><rect x='2' y='4' width='20' height='16' rx='2'/><path d='M22 4l-10 7L2 4'/></svg>"
if old_email in js:
    print("  Email icon already fixed")
else:
    # Fix
    js = js.replace("'<span>\U0001f4e7 ' + t.email + '</span>'", 
                     f"'<span>{icons['mail']} ' + t.email + '</span>'")
    js = js.replace("'<span>📧 ' + t.email + '</span>'", 
                     f"'<span>{icons['mail']} ' + t.email + '</span>'")

# Fix office icon
js = js.replace("'<span>📍 ' + t.office + '</span>'", 
                 f"'<span>{icons['mapPin']} ' + t.office + '</span>'")

# Fix empty state icon
old_empty_icon = "<svg width=\"48\" height=\"48\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.2\" stroke-linecap=\"round\"><circle cx=\"11\" cy=\"11\" r=\"7\"/><path d=\"M16.5 16.5L21 21\"/></svg>"
new_empty_icon = "<svg width='48' height='48' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.2' stroke-linecap='round'><circle cx='11' cy='11' r='7'/><path d='M16.5 16.5L21 21'/></svg>"
js = js.replace(old_empty_icon, new_empty_icon)

with open(os.path.join(base, "js", "main.js"), "w", encoding="utf-8") as f:
    f.write(js)

# Verify syntax
import subprocess
result = subprocess.run(
    ["node", "-e", "new Function(require('fs').readFileSync('js/main.js','utf8')); console.log('OK')"],
    capture_output=True, text=True, cwd=base, timeout=5
)
if result.returncode == 0:
    print("\nJS syntax: OK")
else:
    print(f"\nJS syntax ERROR:\n{result.stderr[:500]}")

print("Done!")
