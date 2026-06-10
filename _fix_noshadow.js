const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Remove box-shadow entirely from search-box
css = css.replace(
  "box-shadow: 0 0 0 1px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.06);",
  "box-shadow: none;"
);

fs.writeFileSync("css/main.css", css);
console.log("Removed box-shadow from search box");
