const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Add department order constant alongside TITLE_ORDER
const deptOrder = '\nconst DEPT_ORDER = ["建筑工程系", "桥梁工程系", "水工程与科学系", "建筑环境与能源应用工程系", "岩土与地下工程系", "建造管理与防灾工程系", "道路与交通工程系", "智能建造系", "建筑材料研究中心", "土木工程学院"];\n';
js = js.replace("const TITLE_ORDER = ", deptOrder + "const TITLE_ORDER = ");

// Update initAppData to sort departments by DEPT_ORDER
js = js.replace(
  "App.departments = [...deptSet].sort();",
  "App.departments = [...deptSet].sort(function(a,b) { var ai = DEPT_ORDER.indexOf(a), bi = DEPT_ORDER.indexOf(b); if (ai < 0) ai = 99; if (bi < 0) bi = 99; return ai - bi; });"
);

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
