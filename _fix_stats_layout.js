const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Change stat card to horizontal layout
css = css.replace(
  ".stat-card {\n  background: var(--bg-white);\n  border-radius: var(--radius);\n  padding: 24px 16px;\n  text-align: center;\n  box-shadow: var(--shadow);\n  transition: all var(--transition);\n}",
  ".stat-card {\n  background: var(--bg-white);\n  border-radius: var(--radius);\n  padding: 18px 20px;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n  gap: 10px;\n  box-shadow: var(--shadow);\n  transition: all var(--transition);\n}"
);

// Adjust stat-icon
css = css.replace(
  ".stat-card .stat-icon { margin-bottom: 8px; opacity: 0.65; display: flex; justify-content: center; }",
  ".stat-card .stat-icon { opacity: 0.65; display: flex; align-items: center; flex-shrink: 0; }"
);

// Adjust stat-num
css = css.replace(
  ".stat-card .stat-num {\n  font-size: 2rem;\n  font-weight: 700;\n  color: var(--primary-dark);\n  line-height: 1.2;\n}",
  ".stat-card .stat-num {\n  font-size: 1.6rem;\n  font-weight: 700;\n  color: var(--primary-dark);\n  line-height: 1;\n}"
);

// Adjust stat-label - now inline with number
css = css.replace(
  ".stat-card .stat-label {\n  font-size: 0.85rem;\n  color: var(--text-secondary);\n  margin-top: 4px;\n}",
  ".stat-card .stat-label {\n  font-size: 0.85rem;\n  color: var(--text-secondary);\n  white-space: nowrap;\n}"
);

fs.writeFileSync("css/main.css", css);
console.log("Stats now horizontal layout");
