const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");
css = css.replace("background: rgba(255,255,255,0.5);\n  backdrop-filter: blur(10px);\n  -webkit-backdrop-filter: blur(10px);", "background: rgba(255,255,255,1);");
css = css.replace("background: transparent;", "background: #fff;");
fs.writeFileSync("css/main.css", css);
console.log("Search box back to 100%");
