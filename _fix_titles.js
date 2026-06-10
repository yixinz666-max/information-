const fs = require("fs");

// Read teachers data
globalThis.window = globalThis;
eval(fs.readFileSync("data/teachers.js", "utf8"));
const data = window.__TEACHERS_DATA__;

const names = ["何纬坤", "伍洋涛", "庄宇", "曾裕林", "杜攀峰", "彭文哲", "刘兴彦", "黄湘湘", "刘文尧", "刘佳静"];
let changed = 0;

for (const name of names) {
  const t = data.teachers.find(t => t.name === name);
  if (t) {
    const old = t.title;
    t.title = "助理教授";
    console.log(`  ${name}: ${old} -> 助理教授`);
    changed++;
  } else {
    console.log(`  ${name}: NOT FOUND`);
  }
}

// Save both files
fs.writeFileSync("data/teachers.json", JSON.stringify(data, null, 2));
fs.writeFileSync("data/teachers.js", "window.__TEACHERS_DATA__ = " + JSON.stringify(data) + ";");

// Check updated stats
const titles = {};
data.teachers.forEach(t => { titles[t.title] = (titles[t.title]||0)+1; });
console.log("\nUpdated titles:");
Object.entries(titles).sort((a,b)=>b[1]-a[1]).forEach(([t,c]) => console.log(`  ${t}: ${c}`));
console.log(`\nTotal changed: ${changed}`);
