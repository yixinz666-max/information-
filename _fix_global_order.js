const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Define title order globally at the top (after DEPT_ICONS)
const globalOrder = '\nconst TITLE_ORDER = ["教授", "副教授", "助理教授", "研究员", "高级工程师", "工程师"];\n';
js = js.replace("const DEPT_ICONS = {", globalOrder + "const DEPT_ICONS = {");

// Update sidebar to use TITLE_ORDER
js = js.replace(
  "const titleOrder2 = [\"教授\", \"副教授\", \"助理教授\", \"研究员\", \"高级工程师\", \"工程师\"]; const titles = [...new Set(App.teachers.map(t => t.title))].sort((a,b) => { var ai = titleOrder2.indexOf(a), bi = titleOrder2.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; });",
  "const titles = [...new Set(App.teachers.map(t => t.title))].sort((a,b) => { var ai = TITLE_ORDER.indexOf(a), bi = TITLE_ORDER.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; });"
);

// Update mobile to use TITLE_ORDER
js = js.replace(
  "sort((a,b) => { var ai = titleOrder2.indexOf(a), bi = titleOrder2.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; }), countFn: (v) => App.teachers.filter(t => t.title === v).length },",
  "sort((a,b) => { var ai = TITLE_ORDER.indexOf(a), bi = TITLE_ORDER.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; }), countFn: (v) => App.teachers.filter(t => t.title === v).length },"
);

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
