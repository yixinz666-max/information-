const fs = require("fs");
globalThis.window = globalThis;
eval(fs.readFileSync("data/teachers.js", "utf8"));
const data = window.__TEACHERS_DATA__;

// Find 张超 - there might be multiple, check the one in 岩土与地下工程系
const candidates = data.teachers.filter(t => t.name === "张超");
candidates.forEach(t => console.log(t.name + " | " + t.department + " | " + t.title + " | interests: " + JSON.stringify(t.research_interests)));
