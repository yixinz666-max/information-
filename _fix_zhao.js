const fs = require("fs");
globalThis.window = globalThis;
eval(fs.readFileSync("data/teachers.js", "utf8"));
const data = window.__TEACHERS_DATA__;
const t = data.teachers.find(t => t.name === "赵明华");
if (t) { t.title = "教授"; console.log("赵明华: '' -> 教授"); }
fs.writeFileSync("data/teachers.json", JSON.stringify(data, null, 2));
fs.writeFileSync("data/teachers.js", "window.__TEACHERS_DATA__ = " + JSON.stringify(data) + ";");
console.log("Saved");
