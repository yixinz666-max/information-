const fs = require("fs");
const base = "E:\\湖大2026\\6月\\土木院网站";

// Fix index.html: add position:relative and remove overflow
let html = fs.readFileSync(base + "\\index.html", "utf8");
html = html.replace(
  '<div class="search-box">',
  '<div class="search-box" style="position:relative;overflow:visible;">'
);
fs.writeFileSync(base + "\\index.html", html);

// Fix list.html too
let list = fs.readFileSync(base + "\\list.html", "utf8");
// Find the search-box in list.html and fix it
list = list.replace(
  '<div class="search-box" style="position:relative;">',
  '<div class="search-box" style="position:relative;overflow:visible;">'
);
list = list.replace(
  '<div class="search-box">\n        <input type="text" id="list-search"',
  '<div class="search-box" style="position:relative;overflow:visible;">\n        <input type="text" id="list-search"'
);
fs.writeFileSync(base + "\\list.html", list);

// Also update CSS to not clip search box
let css = fs.readFileSync(base + "\\css\\main.css", "utf8");
css = css.replace(
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  box-shadow: var(--shadow-lg);\n  border-radius: var(--radius-lg);\n  overflow: hidden;\n}",
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  box-shadow: var(--shadow-lg);\n  border-radius: var(--radius-lg);\n  overflow: visible;\n  position: relative;\n}"
);
// Update inner input border-radius
css = css.replace(
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n}",
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  border-radius: var(--radius-lg) 0 0 var(--radius-lg);\n}"
);
css = css.replace(
  ".search-box button {\n  padding: 16px 32px;\n  background: var(--primary);\n  color: #fff;\n  border: none;\n  font-size: 1rem;\n  font-weight: 600;\n  cursor: pointer;\n  transition: background var(--transition);\n}",
  ".search-box button {\n  padding: 16px 32px;\n  background: var(--primary);\n  color: #fff;\n  border: none;\n  font-size: 1rem;\n  font-weight: 600;\n  cursor: pointer;\n  transition: background var(--transition);\n  border-radius: 0 var(--radius-lg) var(--radius-lg) 0;\n}"
);
fs.writeFileSync(base + "\\css\\main.css", css);

// Cache bust
["index.html", "list.html"].forEach(f => {
  try {
    let h = fs.readFileSync(base + "\\" + f, "utf8");
    h = h.replace(/main\.js\?v=\d+/g, "main.js?v=" + Date.now());
    fs.writeFileSync(base + "\\" + f, h);
  } catch(e) {}
});

console.log("Fixed overflow + positioning");
