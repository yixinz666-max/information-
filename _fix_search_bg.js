const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Make the search box semi-transparent (50%)
css = css.replace(
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  box-shadow: var(--shadow-lg);\n  border-radius: var(--radius-lg);\n  overflow: visible;\n  position: relative;\n}",
  ".search-box {\n  display: flex;\n  max-width: 640px;\n  margin: 0 auto;\n  box-shadow: var(--shadow-lg);\n  border-radius: var(--radius-lg);\n  overflow: visible;\n  position: relative;\n  background: rgba(255,255,255,0.5);\n  backdrop-filter: blur(10px);\n  -webkit-backdrop-filter: blur(10px);\n}"
);

// Make input transparent to show the search-box background
css = css.replace(
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  border-radius: var(--radius-lg) 0 0 var(--radius-lg);\n}",
  ".search-box input {\n  flex: 1;\n  padding: 16px 24px;\n  border: none;\n  font-size: 1rem;\n  font-family: var(--font);\n  outline: none;\n  border-radius: var(--radius-lg) 0 0 var(--radius-lg);\n  background: transparent;\n}"
);

fs.writeFileSync("css/main.css", css);
console.log("Search box now 50% transparent");
