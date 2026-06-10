const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

css = css.replace(
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  border-radius: var(--radius-lg);\n  overflow: hidden;\n  position: relative;\n  background: #fff;\n  box-shadow: 0 2px 12px rgba(0,0,0,0.08), 0 0 0 1px rgba(0,0,0,0.04);\n}",
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  border-radius: var(--radius-lg);\n  overflow: visible;\n  position: relative;\n  background: #fff;\n  box-shadow: 0 0 0 1px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.06);\n}"
);

// Re-add border-radius to input and button
css = css.replace(
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  background: #fff;\n}",
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  background: #fff;\n  border-radius: var(--radius-lg) 0 0 var(--radius-lg);\n}"
);

css = css.replace(
  ".search-box button {\n  padding: 16px 32px;\n  background: var(--primary);\n  color: #fff;\n  border: none;\n  font-size: 1rem;\n  font-weight: 600;\n  cursor: pointer;\n  transition: background var(--transition);\n}",
  ".search-box button {\n  padding: 16px 32px;\n  background: var(--primary);\n  color: #fff;\n  border: none;\n  font-size: 1rem;\n  font-weight: 600;\n  cursor: pointer;\n  transition: background var(--transition);\n  border-radius: 0 var(--radius-lg) var(--radius-lg) 0;\n}"
);

fs.writeFileSync("css/main.css", css);
console.log("Fixed - kept overflow:visible, used subtle shadow");
