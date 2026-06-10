const fs = require("fs");
let html = fs.readFileSync("index.html", "utf8");

// Find the stats grid section and replace it completely
const gridStart = html.indexOf('<div class="stats-grid">');
const gridEnd = html.indexOf('</div>\n        </div>\n      </section>\n\n      <!-- 系所分类 -->', gridStart);
// Fallback
const gridEnd2 = html.indexOf('<!-- 系所分类 -->', gridStart);
const endMarker = gridEnd > 0 ? gridEnd + 7 : html.indexOf('</section>', gridEnd2);

// Build clean stats grid
const statsHtml = `<div class="stats-grid">
        <div class="stat-card">
          <div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="9" cy="7" r="3"/><path d="M3 21v-2a4 4 0 014-4h4a4 4 0 014 4v2"/><circle cx="17" cy="7" r="3"/><path d="M15 15h1a4 4 0 014 4v2"/></svg></div>
          <div class="stat-num" id="stat-teachers">0</div>
          <div class="stat-label">教师总数</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M3 21h18"/><path d="M5 21V7l4-3 3 2 5-4v19"/></svg></div>
          <div class="stat-num" id="stat-depts">0</div>
          <div class="stat-label">系所数量</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" id="stat-profs">0</div>
          <div class="stat-label">教授人数</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" id="stat-assoc">0</div>
          <div class="stat-label">副教授人数</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" id="stat-interests">0</div>
          <div class="stat-label">研究方向</div>
        </div>
        <div class="stat-card">
          <div class="stat-num" id="stat-pubs">0</div>
          <div class="stat-label">学术成果</div>
        </div>
      </div>`;

// Find and replace the stats grid
const sectionStart = html.substring(0, gridStart).lastIndexOf('<section class="section">');
const sectionEnd = html.indexOf('</section>', gridStart) + 10;

if (sectionStart > 0 && sectionEnd > 0) {
  html = html.substring(0, gridStart) + statsHtml + html.substring(sectionEnd);
  console.log("Stats section rebuilt");
} else {
  console.log("Could not find section boundaries");
}

fs.writeFileSync("index.html", html);

// Verify
const vhtml = fs.readFileSync("index.html", "utf8");
console.log("stat-teachers icon:", vhtml.includes('id="stat-teachers"') && vhtml.substring(vhtml.indexOf('id="stat-teachers"')-200, vhtml.indexOf('id="stat-teachers"')).includes("stat-icon"));
console.log("stat-profs icon:", vhtml.substring(vhtml.indexOf('id="stat-profs"')-200, vhtml.indexOf('id="stat-profs"')).includes("stat-icon"));
