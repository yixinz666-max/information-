const fs = require("fs");
const path = require("path");
const base = "E:\\湖大2026\\6月\\土木院网站";

let js = fs.readFileSync(path.join(base, "js", "main.js"), "utf8");

// 1. Replace DEPT_ICONS with SVG versions
const deptSvgs = {
  "建筑工程系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M4 21V9l8-6 8 6v12"/><path d="M9 15v4h6v-4"/><rect x="10" y="11" width="4" height="4" rx="0.5"/><path d="M7 5h2M15 5h2"/></svg>',
  "桥梁工程系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M2 12h20"/><path d="M6 12v-3a3 3 0 013-3h6a3 3 0 013 3v3"/><path d="M6 12v5M18 12v5"/></svg>',
  "水工程与科学系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M12 2c-3 4-8 7-8 12a8 8 0 0016 0c0-5-5-8-8-12z"/><path d="M12 14a2 2 0 100-4 2 2 0 000 4z"/></svg>',
  "建筑环境与能源应用工程系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>',
  "岩土与地下工程系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M3 21l9-15 9 15"/><path d="M6 15h12"/><path d="M8 18h8"/><path d="M10 21h4"/></svg>',
  "建造管理与防灾工程系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><path d="M12 22s-8-4.5-8-11.8A8 8 0 0112 2a8 8 0 018 8.2c0 7.3-8 11.8-8 11.8z"/><path d="M9 12l2 2 4-4"/></svg>',
  "道路与交通工程系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/><path d="M6 12h12"/></svg>',
  "智能建造系": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><circle cx="6" cy="6" r="1" fill="currentColor"/><circle cx="6" cy="18" r="1" fill="currentColor"/></svg>',
  "建筑材料研究中心": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="8" y="14" width="8" height="7" rx="1"/></svg>',
  "default": '<svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18"/><path d="M4 21V7l8-6 8 6v12"/></svg>',
};

// Replace DEPT_ICONS object
const oldDeptIcons = /const DEPT_ICONS = \{[^}]+\};/s;
const newDeptIcons = `const DEPT_ICONS = {\n` +
  Object.entries(deptSvgs).map(([k,v]) => `  "${k}": \`${v}\``).join(",\n") +
  `\n};`;
js = js.replace(oldDeptIcons, newDeptIcons);

// Replace deptIconMap inline in renderDeptCards
const oldMap = /const deptIconMap = \{[^}]+\}; const icon = deptIconMap\[dept\] \|\| "[^"]+";/;
js = js.replace(oldMap, 'const icon = DEPT_ICONS[dept] || DEPT_ICONS["default"];');

// Replace → arrow with SVG in button
js = js.replace(/查看教师 →/g, '查看教师 <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" style="vertical-align:-2px"><path d="M5 12h14M13 6l6 6-6 6"/></svg>');

// 2. Add scroll-triggered animation observer at end of file
const animCode = `
// ===== Scroll Animation Observer =====
(function() {
  if (!("IntersectionObserver" in window)) return;
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.1, rootMargin: "0px 0px -40px 0px" });

  document.addEventListener("DOMContentLoaded", () => {
    // Animate stat cards
    setTimeout(() => {
      document.querySelectorAll(".stat-card, .dept-card, .teacher-card, .detail-section").forEach(el => {
        el.classList.add("fade-up");
        observer.observe(el);
      });
    }, 100);
  });
})();

// ===== Stat Number Counter Animation =====
function animateStats() {
  document.querySelectorAll(".stat-num").forEach(el => {
    const target = parseInt(el.textContent) || 0;
    if (target === 0 || el.dataset.animated) return;
    el.dataset.animated = "1";
    const duration = 1200;
    const start = performance.now();
    const animate = (now) => {
      const elapsed = now - start;
      const progress = Math.min(elapsed / duration, 1);
      // Ease out cubic
      const eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = Math.floor(eased * target);
      if (progress < 1) requestAnimationFrame(animate);
      else el.textContent = target;
    };
    requestAnimationFrame(animate);
  });
}

// Hook into renderHome - run stat animation after stats are set
const origRenderHome = renderHome;
renderHome = async function() {
  await origRenderHome();
  setTimeout(animateStats, 200);
};
`;

js += "\n" + animCode;

fs.writeFileSync(path.join(base, "js", "main.js"), js);
console.log("main.js updated with SVG dept icons + animations");

// Verify syntax
try {
  new Function(js);
  console.log("JS syntax: OK");
} catch(e) {
  console.log("JS syntax ERROR: " + e.message);
}
