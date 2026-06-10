const fs = require("fs");
const html = fs.readFileSync("index.html", "utf8");

// Show context around stat-teachers
const idx = html.indexOf('id="stat-teachers"');
console.log("stat-teachers context:");
console.log(html.substring(idx-50, idx+80));
console.log("---");

const idx2 = html.indexOf('id="stat-profs"');
console.log("stat-profs context:");
console.log(html.substring(idx2-50, idx2+80));
