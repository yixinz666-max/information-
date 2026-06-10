const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Find the old function and replace it
const oldStart = js.indexOf("function generateAvatar(name, size = 64) {");
const oldEnd = js.indexOf("function searchTeachers(query)", oldStart);

if (oldStart < 0 || oldEnd < 0) {
  console.log("Cannot find function boundaries");
  process.exit(1);
}

// New avatar function: simple person silhouette with gradient bg
const newFn = `function generateAvatar(name, size = 64) {
  var hash = 0;
  for (var i = 0; i < name.length; i++) {
    hash = name.charCodeAt(i) + ((hash << 5) - hash);
  }
  var hue = Math.abs(hash % 360);
  var bg1 = 'hsl(' + hue + ', 22%, 68%)';
  var bg2 = 'hsl(' + (hue + 20) + ', 25%, 58%)';
  var iconC = 'hsl(' + hue + ', 28%, 42%)';
  var half = size / 2;
  var hR = size * 0.14;
  var bW = size * 0.26;
  var gid = 'g' + (Math.random() * 1e6 | 0);
  var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + size + '" height="' + size + '" viewBox="0 0 ' + size + ' ' + size + '">';
  svg += '<defs><linearGradient id="' + gid + '" x1="0%" y1="0%" x2="100%" y2="100%">';
  svg += '<stop offset="0%" stop-color="' + bg1 + '"/><stop offset="100%" stop-color="' + bg2 + '"/>';
  svg += '</linearGradient></defs>';
  svg += '<circle cx="' + half + '" cy="' + half + '" r="' + half + '" fill="url(#' + gid + ')"/>';
  // person: head circle
  svg += '<circle cx="' + half + '" cy="' + (half - hR * 1.2) + '" r="' + hR + '" fill="' + iconC + '" opacity="0.5"/>';
  // person: body arc
  svg += '<path d="M' + (half - bW) + ' ' + (half + bW * 0.9) + ' Q' + half + ' ' + (half - hR * 2) + ' ' + (half + bW) + ' ' + (half + bW * 0.9) + '" fill="' + iconC + '" opacity="0.35"/>';
  svg += '</svg>';
  return 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
}

`;

js = js.substring(0, oldStart) + newFn + js.substring(oldEnd);
fs.writeFileSync("js/main.js", js);

// Verify
try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR: " + e.message);
}
