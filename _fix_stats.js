const fs = require("fs");
const html = fs.readFileSync("index.html", "utf8");

// Find and remove icon divs from the 4 specific stat cards
// Pattern: <div class="stat-icon"><svg...></svg></div> followed by stat-num with specific id

const statIds = ["stat-profs", "stat-assoc", "stat-interests", "stat-pubs"];

let result = html;
for (const id of statIds) {
  // Find the position of this stat-num
  const numIdx = result.indexOf(`id="${id}"`);
  if (numIdx < 0) { console.log(id + " not found"); continue; }
  
  // Look backwards for the start of the stat-card div
  const searchStart = Math.max(0, numIdx - 500);
  const before = result.substring(searchStart, numIdx);
  const cardStart = before.lastIndexOf('<div class="stat-card">');
  if (cardStart < 0) { console.log(id + " card start not found"); continue; }
  
  const absCardStart = searchStart + cardStart;
  // The icon div is between card start and stat-num
  const between = result.substring(absCardStart, numIdx);
  const iconIdx = between.indexOf('<div class="stat-icon">');
  if (iconIdx < 0) { console.log(id + " already no icon"); continue; }
  
  // Find the closing </div> of the stat-icon
  const iconStart = absCardStart + iconIdx;
  const iconEnd = result.indexOf('</div>', iconStart + 22);
  // Need to find the right closing div - count nested divs
  let depth = 1;
  let pos = iconStart + 22;
  while (depth > 0 && pos < result.length) {
    const nextOpen = result.indexOf('<div', pos);
    const nextClose = result.indexOf('</div>', pos);
    if (nextClose < 0) break;
    if (nextOpen >= 0 && nextOpen < nextClose) {
      depth++;
      pos = nextOpen + 4;
    } else {
      depth--;
      pos = nextClose + 6;
    }
  }
  const iconCloseEnd = pos; // end of the stat-icon closing </div>
  
  // Remove the icon div and any whitespace between it and stat-num
  result = result.substring(0, iconStart) + result.substring(iconCloseEnd);
  console.log(id + " icon removed (len=" + (iconCloseEnd - iconStart) + ")");
}

fs.writeFileSync("index.html", result);

// Verify
const vhtml = fs.readFileSync("index.html", "utf8");
for (const id of ["stat-teachers","stat-depts","stat-profs","stat-assoc","stat-interests","stat-pubs"]) {
  const idx = vhtml.indexOf(`id="${id}"`);
  if (idx < 0) { console.log(id + ": MISSING"); continue; }
  const before = vhtml.substring(Math.max(0,idx-100), idx);
  const hasIcon = before.includes("stat-icon");
  console.log(id + ": icon=" + hasIcon);
}
