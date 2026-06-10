const fs = require("fs");
const v = Date.now();
["index.html", "list.html", "detail.html", "about.html"].forEach(f => {
  try {
    let h = fs.readFileSync(f, "utf8");
    h = h.replace(/main\.js\?v=\d+/g, "main.js?v=" + v);
    fs.writeFileSync(f, h);
  } catch(e) {}
});
console.log("v=" + v);
