const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Remove the heavy shadow and use a cleaner border approach
css = css.replace(
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  box-shadow: var(--shadow-lg);\n  border-radius: var(--radius-lg);\n  overflow: visible;\n  position: relative;\n  background: rgba(255,255,255,1);\n}",
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  border-radius: var(--radius-lg);\n  overflow: hidden;\n  position: relative;\n  background: #fff;\n  box-shadow: 0 2px 12px rgba(0,0,0,0.08), 0 0 0 1px rgba(0,0,0,0.04);\n}"
);

// Remove individual border-radius from input/button since overflow:hidden handles it
css = css.replace(
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  border-radius: var(--radius-lg) 0 0 var(--radius-lg);\n  background: #fff;\n}",
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  background: #fff;\n}"
);

css = css.replace(
  ".search-box button {\n  padding: 16px 32px;\n  background: var(--primary);\n  color: #fff;\n  border: none;\n  font-size: 1rem;\n  font-weight: 600;\n  cursor: pointer;\n  transition: background var(--transition);\n  border-radius: 0 var(--radius-lg) var(--radius-lg) 0;\n}",
  ".search-box button {\n  padding: 16px 32px;\n  background: var(--primary);\n  color: #fff;\n  border: none;\n  font-size: 1rem;\n  font-weight: 600;\n  cursor: pointer;\n  transition: background var(--transition);\n}"
);

// Update suggestion box z-index to be above search box
css = css.replace(
  ".search-suggestions {\n  display: none;\n  position: absolute;\n  top: calc(100% + 8px);",
  ".search-suggestions {\n  display: none;\n  position: absolute;\n  top: calc(100% + 8px);\n  overflow: visible;"
);

fs.writeFileSync("css/main.css", css);
console.log("Fixed search box border artifact");
