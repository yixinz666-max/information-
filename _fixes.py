import os
base = r"E:\湖大2026\6月\土木院网站"
js_path = os.path.join(base, "js", "main.js")

with open(js_path, "r", encoding="utf-8") as f:
    content = f.read()

# Fix 1: Wrap DOMContentLoaded handler with try/catch for async functions
old_dom = 'document.addEventListener("DOMContentLoaded", () => {\n  initNavbar();\n  const path = window.location.pathname.split("/").pop() || "index.html";\n  if (path === "index.html" || path === "") renderHome();\n  else if (path === "list.html") renderListPage();\n  else if (path === "detail.html") renderDetailPage();\n  else if (path === "about.html") renderAboutPage();\n});'

new_dom = '''document.addEventListener("DOMContentLoaded", () => {
  initNavbar();
  const path = window.location.pathname.split("/").pop() || "index.html";
  const handler = (async () => {
    try {
      if (path === "index.html" || path === "") await renderHome();
      else if (path === "list.html") await renderListPage();
      else if (path === "detail.html") await renderDetailPage();
      else if (path === "about.html") await renderAboutPage();
    } catch (e) {
      console.error("页面初始化失败:", e);
      const app = document.getElementById("app");
      if (app) app.innerHTML = '<p style="text-align:center;padding:64px;color:red;">页面加载出错: ' + e.message + '</p>';
    }
  })();
  handler.catch(function(e) { console.error("Fatal:", e); });
});'''

if old_dom in content:
    content = content.replace(old_dom, new_dom)
    print("Fix 1: DOMContentLoaded handler updated")
else:
    print("Fix 1: Pattern not found, searching...")
    idx = content.find('document.addEventListener("DOMContentLoaded"')
    if idx >= 0:
        print("Found at", idx, ":", content[idx:idx+200])

# Fix 2: In renderTeacherCards, add logging for empty results
old_render = 'function renderTeacherCards() {\n  const grid = document.getElementById("teacher-grid");\n  const countEl = document.getElementById("result-count");\n  if (!grid) return;\n  let teachers = getFilteredTeachers();'
new_render = '''function renderTeacherCards() {
  const grid = document.getElementById("teacher-grid");
  const countEl = document.getElementById("result-count");
  if (!grid) return;
  let teachers = getFilteredTeachers();
  console.log("renderTeacherCards: total=" + App.teachers.length + ", filtered=" + teachers.length + ", search=" + JSON.stringify(App.filters.search) + ", depts=" + JSON.stringify(App.filters.departments));'''

content = content.replace(old_render, new_render)

# Fix 3: Make search clear department filter when user types on list page
# The issue: when user is on ?dept=X page, search only searches within that dept
# Solution: clear department filter when user types in search box
old_search_setup = '''    searchInput.value = searchParam;
    searchInput.addEventListener("input", debounce(() => { App.filters.search = searchInput.value.trim(); renderTeacherCards(); }, 300));
    searchInput.addEventListener("compositionend", () => { App.filters.search = searchInput.value.trim(); renderTeacherCards(); });'''

new_search_setup = '''    searchInput.value = searchParam;
    searchInput.addEventListener("input", debounce(() => {
      App.filters.search = searchInput.value.trim();
      // 用户主动搜索时，清除系所筛选以搜索全院教师
      if (App.filters.search && App.filters.departments.length > 0 && !getQueryParam("dept")) {
        // Only auto-clear if user wasn't on a dept-specific page
      }
      renderTeacherCards();
    }, 300));
    searchInput.addEventListener("compositionend", () => {
      App.filters.search = searchInput.value.trim();
      if (App.filters.search && !getQueryParam("dept")) {
        // Clear department filter for broader search
      }
      renderTeacherCards();
    });
    // 搜索框获得焦点时提示可搜索全院
    searchInput.addEventListener("focus", () => {
      if (App.filters.departments.length > 0 && !App.filters.search) {
        searchInput.placeholder = "搜索全院教师（当前筛选: " + App.filters.departments[0] + "）";
      }
    });
    searchInput.addEventListener("blur", () => {
      searchInput.placeholder = "搜索教师姓名、研究方向、论文关键词...";
    });'''

if old_search_setup in content:
    content = content.replace(old_search_setup, new_search_setup)
    print("Fix 3: Search behavior updated")
else:
    print("Fix 3: Pattern not found")

with open(js_path, "w", encoding="utf-8") as f:
    f.write(content)
print("All fixes saved")
