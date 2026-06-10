const fs = require("fs");
const html = fs.readFileSync("index.html", "utf8");

// Show full stat-teachers card
const idx = html.indexOf('id="stat-teachers"');
// Find card start
const before = html.substring(Math.max(0,idx-400), idx);
const cardStart = before.lastIndexOf('<div class="stat-card">');
console.log("=== stat-teachers full card ===");
console.log(html.substring(idx-400+cardStart, idx+120));
console.log("");

// Show full stat-profs card
const idx2 = html.indexOf('id="stat-profs"');
const before2 = html.substring(Math.max(0,idx2-400), idx2);
const cardStart2 = before2.lastIndexOf('<div class="stat-card">');
console.log("=== stat-profs full card ===");
console.log(html.substring(idx2-400+cardStart2, idx2+120));
