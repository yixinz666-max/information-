const fs = require("fs");
const v = Date.now();
["index.html", "list.html", "detail.html", "about.html"].forEach(f => {
  try {
    let h = fs.readFileSync(f, "utf8");
    h = h.replace(/js\/main\.js\?v=\d+/g, "js/main.js?v=" + v);
    h = h.replace(/data\/teachers\.js\?v=\d+/g, "data/teachers.js?v=" + v);
    fs.writeFileSync(f, h);
  } catch(e) {}
});
console.log("v=" + v);
