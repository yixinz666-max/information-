const fs = require("fs");
const base = "E:\\湖大2026\\6月\\土木院网站";

// 1. Add suggestion dropdown HTML to list.html
let html = fs.readFileSync(base + "\\list.html", "utf8");
html = html.replace(
  '<input type="text" id="list-search" placeholder="搜索教师姓名、研究方向、论文关键词...">',
  '<input type="text" id="list-search" placeholder="搜索教师姓名、研究方向、论文关键词..." autocomplete="off">\n        <div class="search-suggestions" id="search-suggestions"></div>'
);
// Wrap search-box for positioning
html = html.replace(
  '<div class="search-box">\n        <input type="text" id="list-search"',
  '<div class="search-box" style="position:relative;">\n        <input type="text" id="list-search"'
);
fs.writeFileSync(base + "\\list.html", html);

// 2. Add suggestion CSS
let css = fs.readFileSync(base + "\\css\\main.css", "utf8");
css += `
/* ===== 搜索建议下拉 ===== */
.search-suggestions {
  display: none;
  position: absolute;
  top: 100%;
  left: 0;
  right: 0;
  background: var(--bg-white);
  border: 1px solid var(--border);
  border-top: none;
  border-radius: 0 0 var(--radius) var(--radius);
  box-shadow: var(--shadow-lg);
  z-index: 100;
  max-height: 320px;
  overflow-y: auto;
  margin-top: 1px;
}
.search-suggestions.show { display: block; }
.suggestion-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 16px;
  cursor: pointer;
  transition: background var(--transition);
  border-bottom: 1px solid var(--border-light);
}
.suggestion-item:last-child { border-bottom: none; }
.suggestion-item:hover, .suggestion-item.active { background: var(--bg-light); }
.suggestion-item .sug-avatar {
  width: 36px; height: 36px; flex-shrink: 0; border-radius: 50%; overflow: hidden;
}
.suggestion-item .sug-avatar img { width: 100%; height: 100%; object-fit: cover; }
.suggestion-item .sug-info { flex: 1; min-width: 0; }
.suggestion-item .sug-name { font-size: 0.92rem; font-weight: 600; color: var(--text-primary); }
.suggestion-item .sug-detail { font-size: 0.8rem; color: var(--text-muted); }
.suggestion-item .sug-tag { 
  font-size: 0.72rem; padding: 2px 8px; border-radius: 10px;
  background: #e3edf7; color: var(--primary); white-space: nowrap;
}
`;
fs.writeFileSync(base + "\\css\\main.css", css);

console.log("HTML + CSS updated");
