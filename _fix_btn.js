const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Fix: profile action buttons need transparent background
css = css.replace(
  ".profile-actions .btn-outline { color: #fff; border-color: rgba(255,255,255,0.4); }",
  ".profile-actions .btn-outline { color: #fff; border-color: rgba(255,255,255,0.4); background: transparent; }"
);

fs.writeFileSync("css/main.css", css);
console.log("Fixed - profile buttons now transparent bg");
