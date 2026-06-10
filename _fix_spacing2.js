const fs = require("fs");
let html = fs.readFileSync("index.html", "utf8");

html = html.replace(
  '<section class="section" style="background: var(--bg-white); padding-top: 64px;">',
  '<section class="section" style="background: var(--bg-white); margin-top: 48px;">'
);

fs.writeFileSync("index.html", html);
console.log("Changed to margin-top: 48px");
