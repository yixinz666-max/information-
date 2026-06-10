const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");
css = css.replace("background: rgba(255, 255, 255, 0.92);", "background: rgba(255, 255, 255, 0.5);");
fs.writeFileSync("css/main.css", css);
console.log("Changed to 50% opacity");
