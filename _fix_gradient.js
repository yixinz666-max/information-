const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Add a counter for unique gradient IDs
let counter = 'var _avatarCounter = 0;';

// Modify generateAvatar to use unique IDs
js = js.replace(
  'function generateAvatar(name, size = 64) {',
  'var _avatarCounter = 0;\nfunction generateAvatar(name, size = 64) {\n  var gid = "bg" + (_avatarCounter++);'
);

// Replace id="bg" with dynamic id
js = js.replace(
  "<linearGradient id=\"bg\"",
  '<linearGradient id=\"" + gid + "\\"'
);
js = js.replace(
  "fill=\"url(#bg)\"",
  'fill="url(#" + gid + ")"'
);

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS syntax OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
