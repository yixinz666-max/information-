const fs = require("fs");
const files = ["index.html", "list.html", "detail.html", "about.html"];
const v = Date.now();

files.forEach(f => {
  try {
    let html = fs.readFileSync(f, "utf8");
    html = html.replace(/js\/main\.js\?v=\d+/g, "js/main.js?v=" + v);
    html = html.replace(/data\/teachers\.js\?v=\d+/g, "data/teachers.js?v=" + v);
    fs.writeFileSync(f, html);
  } catch(e) {}
});
console.log("Cache version: " + v);
