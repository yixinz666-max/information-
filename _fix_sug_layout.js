const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Make search suggestions show in a wider, more horizontal layout
const oldSug = `.search-suggestions {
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
}`;

const newSug = `.search-suggestions {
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
.suggestion-item:hover, .suggestion-item.active { background: var(--bg-light); border-color: var(--primary); }
.suggestion-item .sug-avatar {
  width: 32px; height: 32px; flex-shrink: 0; border-radius: 50%; overflow: hidden;
}
.suggestion-item .sug-avatar img { width: 100%; height: 100%; object-fit: cover; }
.suggestion-item .sug-info { flex: 1; min-width: 0; }
.suggestion-item .sug-name { font-size: 0.85rem; font-weight: 600; color: var(--text-primary); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.suggestion-item .sug-detail { font-size: 0.75rem; color: var(--text-muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.suggestion-item .sug-tag { 
  font-size: 0.7rem; padding: 2px 6px; border-radius: 10px;
  background: #e3edf7; color: var(--primary); white-space: nowrap;
}`;

css = css.replace(oldSug, newSug);
fs.writeFileSync("css/main.css", css);
console.log("Suggestion dropdown now horizontal card layout");
