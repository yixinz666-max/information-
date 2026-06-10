const fs = require("fs");
const base = "E:\\湖大2026\\6月\\土木院网站";
let js = fs.readFileSync(base + "\\js\\main.js", "utf8");

// Remove the IntersectionObserver scroll animation block
js = js.replace(/\n\/\/ ===== Scroll Animation Observer =====[\s\S]*?\n}\)\(\);\n/, "\n");

// Remove the stat counter animation code
js = js.replace(/\n\/\/ ===== Stat Number Counter Animation =====[\s\S]*$/, "\n");

// Remove the renderHome override
const overrideEnd = js.lastIndexOf("};");
if (overrideEnd > 0) {
  // Check if there's a renderHome override
  const overrideIdx = js.indexOf("const origRenderHome = renderHome;");
  if (overrideIdx > 0) {
    js = js.substring(0, overrideIdx);
    console.log("Removed renderHome override");
  }
}

// Verify syntax
try {
  new Function(js);
  console.log("JS syntax OK");
} catch(e) {
  console.log("JS syntax ERROR:", e.message);
}

fs.writeFileSync(base + "\\js\\main.js", js);
console.log("JS cleaned");
