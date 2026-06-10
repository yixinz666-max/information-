const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");
css = css.replace(
  "padding: 18px 20px;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n  gap: 10px;\n  box-shadow: var(--shadow);\n  transition: all var(--transition);",
  "padding: 28px 20px;\n  display: flex;\n  align-items: center;\n  justify-content: center;\n  gap: 12px;\n  box-shadow: var(--shadow);\n  transition: all var(--transition);"
);
fs.writeFileSync("css/main.css", css);
console.log("Stats height +33%");
