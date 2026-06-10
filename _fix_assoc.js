const fs = require("fs");
globalThis.window = globalThis;
eval(fs.readFileSync("data/teachers.js", "utf8"));
const data = window.__TEACHERS_DATA__;

const names = ["曹亮","陈晖","周政","尹华伟","刘艳芝","彭飞","蒋德松","谭鑫","孟凡衍","黄明华","周苏华","程红战","吴红华","熊辉","姜早龙","文学章","涂文戈","曾令宏","王家","李成谦","郭晶晶","王然","许曦","黎莉","余加勇","李洁","赵衡","杨树","王敏","张桂芳","金波","周芬","曹然","蒋正文","王维","杨鸥","邹丹","王文熙","陈超","陈孛","谭承君","张弘毅","方亚威","王超群","刘忠兵","曹静宇","何颖东","李厚培","邹斌","李凯","郭帅成","张朝阳","胡翔"];

let changed = 0;
let notFound = [];

names.forEach(name => {
  const t = data.teachers.find(t => t.name === name);
  if (t) {
    const old = t.title;
    t.title = "副教授";
    changed++;
  } else {
    notFound.push(name);
  }
});

// Also try fuzzy match for typos
const typos = { "周政尹": "周政", "培邹斌": "邹斌" };
Object.entries(typos).forEach(([typo, correct]) => {
  if (notFound.includes(correct)) return;
});

fs.writeFileSync("data/teachers.json", JSON.stringify(data, null, 2));
fs.writeFileSync("data/teachers.js", "window.__TEACHERS_DATA__ = " + JSON.stringify(data) + ";");

console.log("Changed: " + changed);
if (notFound.length > 0) console.log("Not found: " + notFound.join(", "));

// Show updated title counts
const titles = {};
data.teachers.forEach(t => { titles[t.title] = (titles[t.title]||0)+1; });
Object.entries(titles).sort((a,b)=>b[1]-a[1]).forEach(([t,c]) => console.log("  " + t + ": " + c));
