const fs = require("fs");
const html = fs.readFileSync("index.html", "utf8");
// Show stats section
const start = html.indexOf('<div class="stats-grid">');
const end = html.indexOf('<!-- 系所分类 -->', start);
console.log(html.substring(start, end));
