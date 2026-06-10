const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// 1. Replace searchTeachers with scored+ranked version
const oldSearch = `function searchTeachers(query) {
  if (!query || !query.trim()) return App.teachers;
  const q = query.trim().toLowerCase();
  return App.teachers.filter(t => {
    const fields = [t.name, t.department, t.title, t.intro, ...(t.research_interests || []), ...(t.research_projects || []), ...(t.publications || []), ...(t.awards || []), t.position || "", t.email || ""];
    return fields.some(f => f && f.toLowerCase().includes(q));
  });
}`;

const newSearch = `function searchTeachers(query) {
  if (!query || !query.trim()) return App.teachers;
  var q = query.trim().toLowerCase();
  var qChars = q.replace(/\\s/g, "");

  // Score each teacher by relevance priority: 姓名 > 研究方向 > 学术成果 > 其他
  var scored = [];
  App.teachers.forEach(function(t) {
    var score = 0;
    var name = (t.name || "").toLowerCase();
    var interests = (t.research_interests || []).map(function(r) { return r.toLowerCase(); });
    var pubs = (t.publications || []).map(function(p) { return p.toLowerCase(); });
    var awards = (t.awards || []).map(function(a) { return a.toLowerCase(); });
    var projects = (t.research_projects || []).map(function(p) { return p.toLowerCase(); });
    var dept = (t.department || "").toLowerCase();
    var title = (t.title || "").toLowerCase();

    // Tier 1: 姓名完全匹配 (100分)
    if (name === q) score += 100;
    // 姓名以搜索词开头 (80分)
    else if (name.indexOf(q) === 0) score += 80;
    // 姓名包含搜索词 (60分) - 每个字符匹配加分
    else if (name.indexOf(q) >= 0) score += 60;

    // Tier 2: 研究方向匹配 (40分/项)
    interests.forEach(function(r) {
      if (r.indexOf(q) >= 0) score += 40;
    });

    // Tier 3: 学术成果匹配 (25分/项)
    pubs.forEach(function(p) {
      if (p.indexOf(q) >= 0) score += 25;
    });
    awards.forEach(function(a) {
      if (a.indexOf(q) >= 0) score += 25;
    });

    // Tier 4: 科研项目匹配 (20分/项)
    projects.forEach(function(p) {
      if (p.indexOf(q) >= 0) score += 20;
    });

    // Tier 5: 系所/职称匹配 (10分)
    if (dept.indexOf(q) >= 0) score += 10;
    if (title.indexOf(q) >= 0) score += 10;

    // 简介匹配 (5分)
    if ((t.intro || "").toLowerCase().indexOf(q) >= 0) score += 5;

    if (score > 0) scored.push({ teacher: t, score: score });
  });

  // Sort by score descending
  scored.sort(function(a, b) { return b.score - a.score; });
  return scored.map(function(s) { return s.teacher; });
}`;

js = js.replace(oldSearch, newSearch);

// 2. Update showSuggestions to use same scoring
const oldShowSug = `function showSuggestions(query) {
      if (!query || query.length < 1) { hideSuggestions(); return; }
      const q = query.toLowerCase();
      // Match teacher names, departments, research interests
      const matches = App.teachers.filter(t => {
        if (t.name.toLowerCase().includes(q)) return true;
        if (t.department.toLowerCase().includes(q)) return true;
        if ((t.research_interests || []).some(r => r.toLowerCase().includes(q))) return true;
        if ((t.title || "").toLowerCase().includes(q)) return true;
        return false;
      }).slice(0, 8); // Max 8 suggestions`;

const newShowSug = `function showSuggestions(query) {
      if (!query || query.length < 1) { hideSuggestions(); return; }
      // Use scored search to get relevance-ranked results
      const matches = searchTeachers(query).slice(0, 8); // Max 8 suggestions`;

js = js.replace(oldShowSug, newShowSug);

// 3. In renderTeacherCards, sort by relevance when searching (before title sort)
const oldRenderSort = `  let teachers = getFilteredTeachers();
  console.log("renderTeacherCards: total=" + App.teachers.length + ", filtered=" + teachers.length + ", search=" + JSON.stringify(App.filters.search) + ", depts=" + JSON.stringify(App.filters.departments));
  const sortSelect = document.getElementById("sort-select");
  if (sortSelect && sortSelect.value === "title") {`;

const newRenderSort = `  let teachers = getFilteredTeachers();
  // 搜索时按相关性排序（姓名>研究方向>学术成果），职称排序时覆盖此顺序
  if (App.filters.search && teachers.length > 0) {
    teachers = searchTeachers(App.filters.search).filter(function(t) { return teachers.indexOf(t) >= 0; });
  }
  const sortSelect = document.getElementById("sort-select");
  if (sortSelect && sortSelect.value === "title") {`;

js = js.replace(oldRenderSort, newRenderSort);

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
