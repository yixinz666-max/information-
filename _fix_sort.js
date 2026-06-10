const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");
js = js.replace(
  'const order = ["教授", "副教授", "助理教授", "讲师", "高级工程师", "工程师"];',
  'const order = ["教授", "副教授", "助理教授", "研究员", "高级工程师", "工程师"];'
);
fs.writeFileSync("js/main.js", js);
console.log("Title sort order updated");
