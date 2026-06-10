const fs = require("fs");
let html = fs.readFileSync("index.html", "utf8");

// Add back icon for stat-teachers
const teachersSvg = '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="9" cy="7" r="3"/><path d="M3 21v-2a4 4 0 014-4h4a4 4 0 014 4v2"/><circle cx="17" cy="7" r="3"/><path d="M15 15h1a4 4 0 014 4v2"/></svg></div>';

html = html.replace('<div class="stat-num" id="stat-teachers">', teachersSvg + '\n          <div class="stat-num" id="stat-teachers">');

// Add back icon for stat-depts
const deptsSvg = '<div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 21h18"/><path d="M5 21V7l4-3 3 2 5-4v19"/></svg></div>';

html = html.replace('<div class="stat-num" id="stat-depts">', deptsSvg + '\n          <div class="stat-num" id="stat-depts">');

fs.writeFileSync("index.html", html);

// Final verify
const vhtml = fs.readFileSync("index.html", "utf8");
for (const id of ["stat-teachers","stat-depts","stat-profs","stat-assoc","stat-interests","stat-pubs"]) {
  const idx = vhtml.indexOf('id="' + id + '"');
  if (idx < 0) continue;
  const before = vhtml.substring(Math.max(0,idx-200), idx);
  const hasIcon = before.includes("stat-icon");
  console.log(id + ": icon=" + hasIcon);
}
