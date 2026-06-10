const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Replace the suggestion CSS with larger, semi-transparent version
const old = `.search-suggestions {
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
  margin-top: 1px;
}
.search-suggestions.show { display: flex; flex-wrap: wrap; gap: 8px; padding: 12px; }
.suggestion-item {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  cursor: pointer;
  transition: all var(--transition);
  border-radius: var(--radius-sm);
  border: 1px solid var(--border-light);
  flex: 0 0 auto;
  min-width: 180px;
  max-width: 220px;
}
.suggestion-item:hover, .suggestion-item.active { background: var(--bg-light); border-color: var(--primary); }`;

const newer = `.search-suggestions {
  display: none;
  position: absolute;
  top: calc(100% + 8px);
  left: 50%;
  transform: translateX(-50%);
  width: 90%;
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: saturate(180%) blur(20px);
  -webkit-backdrop-filter: saturate(180%) blur(20px);
  border: 1px solid rgba(0,0,0,0.08);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-xl);
  z-index: 100;
  padding: 16px;
}
.search-suggestions.show { display: flex; flex-wrap: wrap; gap: 10px; }
.suggestion-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 16px;
  cursor: pointer;
  transition: all var(--transition);
  border-radius: var(--radius);
  background: rgba(255,255,255,0.6);
  border: 1px solid rgba(0,0,0,0.04);
  flex: 1 1 auto;
  min-width: 200px;
}
.suggestion-item:hover, .suggestion-item.active { background: rgba(255,255,255,0.9); border-color: var(--primary); box-shadow: var(--shadow-sm); }`;

css = css.replace(old, newer);

// Make avatar and text slightly bigger
css = css.replace(
  ".suggestion-item .sug-avatar {\n  width: 32px; height: 32px;",
  ".suggestion-item .sug-avatar {\n  width: 40px; height: 40px;"
);
css = css.replace(
  ".suggestion-item .sug-name { font-size: 0.85rem;",
  ".suggestion-item .sug-name { font-size: 0.92rem;"
);
css = css.replace(
  ".suggestion-item .sug-detail { font-size: 0.75rem;",
  ".suggestion-item .sug-detail { font-size: 0.8rem;"
);

fs.writeFileSync("css/main.css", css);
console.log("Done - larger, semi-transparent suggestions");
