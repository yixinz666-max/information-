const fs = require("fs");
globalThis.window = globalThis;
globalThis.document = { getElementById: function() { return null; }, querySelectorAll: function() { return []; }, addEventListener: function() {} };
eval(fs.readFileSync("data/teachers.js", "utf8"));
eval(fs.readFileSync("js/main.js", "utf8"));

// Test search ranking
const t = window.__TEACHERS_DATA__.teachers;
App.teachers = t;
App.filters = { search: "桥梁", departments: [], titles: [], research: [] };
const results = searchTeachers("桥梁");
console.log("Search '桥梁' top 5:");
results.slice(0, 5).forEach(function(t) {
  console.log("  " + t.name + " | " + t.department + " | interests: " + (t.research_interests||[]).slice(0,2).join(", "));
});

// Test "混凝土"
App.filters.search = "混凝土";
const r2 = searchTeachers("混凝土");
console.log("\nSearch '混凝土' top 5:");
r2.slice(0, 5).forEach(function(t) {
  console.log("  " + t.name + " | " + t.department);
});
