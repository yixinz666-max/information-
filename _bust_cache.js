const fs = require("fs");
const files = ["index.html", "list.html", "detail.html", "about.html"];
const v = Date.now();

files.forEach(f => {
  try {
    let html = fs.readFileSync(f, "utf8");
    html = html.replace(/src="js\/main\.js"/g, 'src="js/main.js?v=' + v + '"');
    html = html.replace(/src="data\/teachers\.js"/g, 'src="data/teachers.js?v=' + v + '"');
    fs.writeFileSync(f, html);
    console.log(f + ": cache-busted");
  } catch(e) {
    console.log(f + ": not found, skip");
  }
});
console.log("Done - version: " + v);
