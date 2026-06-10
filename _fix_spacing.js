const fs = require("fs");
let html = fs.readFileSync("index.html", "utf8");

// Add more top padding to the 系所与研究中心 section
html = html.replace(
  '<section class="section" style="background: var(--bg-white);">',
  '<section class="section" style="background: var(--bg-white); padding-top: 64px;">'
);

fs.writeFileSync("index.html", html);
console.log("Added 64px top padding to 系所与研究中心 section");
