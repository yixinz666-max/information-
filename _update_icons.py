import os

base = r"E:\湖大2026\6月\土木院网站"

# ===== Update index.html =====
with open(os.path.join(base, "index.html"), "r", encoding="utf-8") as f:
    html = f.read()

# Replace navbar brand icon
html = html.replace('🏛️ 湖南大学土木工程学院教师信息库',
    '<span class="icon icon-sm brand-icon">' + 
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M4 21V9l8-6 8 6v12"/><path d="M9 15v4h6v-4"/><rect x="10" y="11" width="4" height="4" rx="0.5"/></svg>' +
    '</span> 湖南大学土木工程学院教师信息库')

# Replace search button
html = html.replace('<button id="home-search-btn">🔍 搜索</button>',
    '<button id="home-search-btn"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg> 搜索</button>')

# Replace stats section with SVG icons
stats_replace = {
    'id="stat-teachers"': '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="9" cy="7" r="3"/><path d="M3 21v-2a4 4 0 014-4h4a4 4 0 014 4v2"/><circle cx="17" cy="7" r="3"/><path d="M15 15h1a4 4 0 014 4v2"/></svg></div>\n          <div class="stat-num" id="stat-teachers">0</div>',
    'id="stat-depts"': '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 21h18"/><path d="M5 21V7l4-3 3 2 5-4v19"/></svg></div>\n          <div class="stat-num" id="stat-depts">0</div>',
    'id="stat-profs"': '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg></div>\n          <div class="stat-num" id="stat-profs">0</div>',
    'id="stat-assoc"': '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 19.5A2.5 2.5 0 016.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 014 19.5v-15A2.5 2.5 0 016.5 2z"/></svg></div>\n          <div class="stat-num" id="stat-assoc">0</div>',
    'id="stat-interests"': '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 2a7 7 0 00-7 7c0 2.4 1.2 4.5 3 5.7V17a2 2 0 002 2h4a2 2 0 002-2v-2.3c1.8-1.2 3-3.3 3-5.7a7 7 0 00-7-7z"/><path d="M9 21h6M10 18h4"/></svg></div>\n          <div class="stat-num" id="stat-interests">0</div>',
    'id="stat-pubs"': '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><path d="M16 13H8M16 17H8M10 9H8"/></svg></div>\n          <div class="stat-num" id="stat-pubs">0</div>',
}

for old_id, new_block in stats_replace.items():
    # Find the stat-num div with this id and replace from stat-card start
    pattern = f'<div class="stat-card">\n          <div class="stat-num" {old_id}'
    if pattern in html:
        html = html.replace(pattern, f'<div class="stat-card">\n          {new_block}')
        print(f"  Replaced stat: {old_id}")
    else:
        print(f"  NOT FOUND: {old_id}")

# Navbar hamburger
html = html.replace('<button class="navbar-toggle" aria-label="菜单">☰</button>',
    '<button class="navbar-toggle" aria-label="菜单"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>')

# Footer icons replaced
html = html.replace('🔍', '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg>')

with open(os.path.join(base, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("index.html updated")

# ===== Update list.html =====
with open(os.path.join(base, "list.html"), "r", encoding="utf-8") as f:
    html = f.read()

# Navbar brand
html = html.replace('🏛️ 湖南大学土木工程学院教师信息库',
    '<span class="icon icon-sm brand-icon">' + 
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M4 21V9l8-6 8 6v12"/><path d="M9 15v4h6v-4"/><rect x="10" y="11" width="4" height="4" rx="0.5"/></svg>' +
    '</span> 湖南大学土木工程学院教师信息库')

html = html.replace('<button class="navbar-toggle" aria-label="菜单">☰</button>',
    '<button class="navbar-toggle" aria-label="菜单"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>')

html = html.replace('<h1>📋 教师名录</h1>', 
    '<h1><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="vertical-align:-5px"><path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.87M16 3.13a4 4 0 010 7.75"/></svg> 教师名录</h1>')

html = html.replace('<button class="btn btn-outline filter-toggle-btn" id="filter-toggle">⚙️ 筛选条件</button>',
    '<button class="btn btn-outline filter-toggle-btn" id="filter-toggle"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M7 12h10M10 18h4"/></svg> 筛选条件</button>')

html = html.replace('<h4>🏢 系所分类</h4>',
    '<h4><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="vertical-align:-3px"><path d="M3 21h18"/><path d="M5 21V7l4-3 3 2 5-4v19"/></svg> 系所分类</h4>')

html = html.replace('<h4>🎓 职称</h4>',
    '<h4><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="vertical-align:-3px"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg> 职称</h4>')

html = html.replace('<h4>🔬 研究方向</h4>',
    '<h4><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" style="vertical-align:-3px"><path d="M12 2a7 7 0 00-7 7c0 2.4 1.2 4.5 3 5.7V17a2 2 0 002 2h4a2 2 0 002-2v-2.3c1.8-1.2 3-3.3 3-5.7a7 7 0 00-7-7z"/><path d="M9 21h6M10 18h4"/></svg> 研究方向</h4>')

# Drawer header close
html = html.replace('<span class="drawer-close" id="drawer-close">✕</span>',
    '<span class="drawer-close" id="drawer-close"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M18 6L6 18M6 6l12 12"/></svg></span>')

# Empty state
html = html.replace('<div class="empty-state"><p>加载中...</p></div>',
    '<div class="empty-state"><div class="empty-icon"><svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/></svg></div><p>加载中...</p></div>')

with open(os.path.join(base, "list.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("list.html updated")

# ===== Update detail.html =====
detail_path = os.path.join(base, "detail.html")
if os.path.exists(detail_path):
    with open(detail_path, "r", encoding="utf-8") as f:
        html = f.read()
    html = html.replace('🏛️ 湖南大学土木工程学院教师信息库',
        '<span class="icon icon-sm brand-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M4 21V9l8-6 8 6v12"/><path d="M9 15v4h6v-4"/><rect x="10" y="11" width="4" height="4" rx="0.5"/></svg></span> 湖南大学土木工程学院教师信息库')
    html = html.replace('<button class="navbar-toggle" aria-label="菜单">☰</button>',
        '<button class="navbar-toggle" aria-label="菜单"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>')
    with open(detail_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("detail.html updated")

print("\nAll HTML files updated with SVG icons!")
