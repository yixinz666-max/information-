const fs = require("fs");
const base = "E:\\湖大2026\\6月\\土木院网站";
let html = fs.readFileSync(base + "\\index.html", "utf8");

// Revert stat-profs
html = html.replace(
  '<div class="stat-card">\n          <div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg></div>\n          <div class="stat-num" id="stat-profs">',
  '<div class="stat-card">\n          <div class="stat-num" id="stat-profs">');

// Revert stat-assoc
html = html.replace(
  '<div class="stat-card">\n          <div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M4 19.5A2.5 2.5 0 016.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 014 19.5v-15A2.5 2.5 0 016.5 2z"/></svg></div>\n          <div class="stat-num" id="stat-assoc">',
  '<div class="stat-card">\n          <div class="stat-num" id="stat-assoc">');

// Revert stat-interests
html = html.replace(
  '<div class="stat-card">\n          <div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M12 2a7 7 0 00-7 7c0 2.4 1.2 4.5 3 5.7V17a2 2 0 002 2h4a2 2 0 002-2v-2.3c1.8-1.2 3-3.3 3-5.7a7 7 0 00-7-7z"/><path d="M9 21h6M10 18h4"/></svg></div>\n          <div class="stat-num" id="stat-interests">',
  '<div class="stat-card">\n          <div class="stat-num" id="stat-interests">');

// Revert stat-pubs
html = html.replace(
  '<div class="stat-card">\n          <div class="stat-icon"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M14 2H6a2 2 0 00-2 2v16a2 2 0 002 2h12a2 2 0 002-2V8z"/><polyline points="14 2 14 8 20 8"/><path d="M16 13H8M16 17H8M10 9H8"/></svg></div>\n          <div class="stat-num" id="stat-pubs">',
  '<div class="stat-card">\n          <div class="stat-num" id="stat-pubs">');

fs.writeFileSync(base + "\\index.html", html);
console.log("Done - 4 stat cards reverted to simple style (no icons)");
