const fs = require("fs");
const base = "E:\\湖大2026\\6月\\土木院网站";
let css = fs.readFileSync(base + "\\css\\main.css", "utf8");

// Add scroll animation styles before the @keyframes section
const animCSS = `
/* ===== Scroll Animations ===== */
.fade-up {
  opacity: 0;
  transform: translateY(24px);
  transition: opacity 0.7s cubic-bezier(0.25, 0.1, 0.25, 1),
              transform 0.7s cubic-bezier(0.25, 0.1, 0.25, 1);
}
.fade-up.visible {
  opacity: 1;
  transform: translateY(0);
}

/* Stagger children */
.stats-grid .stat-card:nth-child(1) { transition-delay: 0.05s; }
.stats-grid .stat-card:nth-child(2) { transition-delay: 0.1s; }
.stats-grid .stat-card:nth-child(3) { transition-delay: 0.15s; }
.stats-grid .stat-card:nth-child(4) { transition-delay: 0.2s; }
.stats-grid .stat-card:nth-child(5) { transition-delay: 0.25s; }
.stats-grid .stat-card:nth-child(6) { transition-delay: 0.3s; }

.dept-grid .dept-card { transition-delay: calc(var(--i, 0) * 0.06s); }
`;

// Insert before @keyframes section
const keyframesIdx = css.indexOf("/* ===== Animations ===== */");
if (keyframesIdx > 0) {
  css = css.slice(0, keyframesIdx) + animCSS + "\n" + css.slice(keyframesIdx);
} else {
  css += "\n" + animCSS;
}

fs.writeFileSync(base + "\\css\\main.css", css);
console.log("CSS updated with scroll animations");
