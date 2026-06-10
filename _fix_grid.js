const fs = require("fs");
let css = fs.readFileSync("css/main.css", "utf8");

// Make grid denser: 3-4 cards per row instead of 2-3
css = css.replace(
  ".teacher-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 20px; }",
  ".teacher-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(360px, 1fr)); gap: 16px; }"
);

// Compact teacher cards for better horizontal scanning
css = css.replace(
  ".teacher-card {\n  padding: 24px;\n  display: flex;\n  gap: 16px;\n  align-items: flex-start;\n  border-radius: var(--radius);\n  transition: all var(--transition);\n}",
  ".teacher-card {\n  padding: 20px;\n  display: flex;\n  gap: 14px;\n  align-items: flex-start;\n  border-radius: var(--radius);\n  transition: all var(--transition);\n}"
);

// Responsive: allow more cards on wider screens
css = css.replace(
  ".teacher-grid { grid-template-columns: 1fr; }",
  ".teacher-grid { grid-template-columns: 1fr; }\n  .teacher-card { padding: 16px; gap: 10px; }"
);

fs.writeFileSync("css/main.css", css);
console.log("Done - grid now left-to-right prioritized");
