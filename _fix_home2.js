const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Find the exact line and replace from there
const anchor = 'if (searchInput) searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });';
const idx = js.indexOf(anchor);
console.log("Anchor found at:", idx);
if (idx < 0) { console.log("CANNOT FIND"); process.exit(1); }

const endAnchor = "\n\n  renderDeptCards();";
const endIdx = js.indexOf(endAnchor, idx);
console.log("End at:", endIdx);

const newCode = `if (searchInput) {
    searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });
    var homeSugBox = document.getElementById("home-suggestions");
    searchInput.addEventListener("input", debounce(function() {
      var q = searchInput.value.trim();
      if (!q || q.length < 1 || !homeSugBox) { if (homeSugBox) homeSugBox.classList.remove("show"); return; }
      var matches = searchTeachers(q).slice(0, 8);
      if (matches.length === 0) { if (homeSugBox) homeSugBox.classList.remove("show"); return; }
      homeSugBox.innerHTML = matches.map(function(t) {
        var av = getTeacherAvatar(t, 32);
        return '<div class="suggestion-item" data-id="' + t.id + '"><div class="sug-avatar">' + av + '</div><div class="sug-info"><div class="sug-name">' + t.name + '</div><div class="sug-detail">' + t.title + ' / ' + t.department + '</div></div></div>';
      }).join("");
      homeSugBox.classList.add("show");
      homeSugBox.querySelectorAll(".suggestion-item").forEach(function(item) {
        item.addEventListener("mousedown", function(e) { e.preventDefault(); window.location.href = "detail.html?id=" + this.getAttribute("data-id"); });
      });
    }, 150));
    searchInput.addEventListener("compositionend", function() { searchInput.dispatchEvent(new Event("input")); });
    searchInput.addEventListener("blur", function() { setTimeout(function() { if (homeSugBox) homeSugBox.classList.remove("show"); }, 200); });
    document.addEventListener("click", function(e) { if (homeSugBox && !searchInput.contains(e.target) && !homeSugBox.contains(e.target)) homeSugBox.classList.remove("show"); });
  }`;

js = js.substring(0, idx + anchor.length) + "\n  " + newCode + js.substring(endIdx);
fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
