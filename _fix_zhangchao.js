const fs = require("fs");
globalThis.window = globalThis;
eval(fs.readFileSync("data/teachers.js", "utf8"));
const data = window.__TEACHERS_DATA__;

const t = data.teachers.find(t => t.name === "张超" && t.department === "岩土与地下工程系");
if (t) {
  t.research_interests = [
    "非饱和多孔介质物理与力学",
    "复杂介质中装备动力学建模及智能控制",
    "地下空间开发数字孪生技术与试验方法"
  ];
  console.log("Updated 张超 research interests");
} else {
  console.log("NOT FOUND");
}

fs.writeFileSync("data/teachers.json", JSON.stringify(data, null, 2));
fs.writeFileSync("data/teachers.js", "window.__TEACHERS_DATA__ = " + JSON.stringify(data) + ";");
console.log("Saved");
