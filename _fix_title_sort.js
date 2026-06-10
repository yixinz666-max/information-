const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

const titleOrder = '["教授", "副教授", "助理教授", "研究员", "高级工程师", "工程师"]';

// Fix sidebar titles sort
js = js.replace(
  "const titles = [...new Set(App.teachers.map(t => t.title))].sort();",
  "const titleOrder2 = " + titleOrder + "; const titles = [...new Set(App.teachers.map(t => t.title))].sort((a,b) => { var ai = titleOrder2.indexOf(a), bi = titleOrder2.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; });"
);

// Fix mobile filter titles sort
js = js.replace(
  "{ el: \"mobile-filter-titles\", type: \"titles\", items: [...new Set(App.teachers.map(t => t.title))].sort(),",
  "{ el: \"mobile-filter-titles\", type: \"titles\", items: [...new Set(App.teachers.map(t => t.title))].sort((a,b) => { var ai = titleOrder2.indexOf(a), bi = titleOrder2.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; }),"
);

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
