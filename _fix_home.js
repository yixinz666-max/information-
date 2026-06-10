const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Find the exact current home search block
const currentBlock = `  const searchInput = document.getElementById("home-search");
  const searchBtn = document.getElementById("home-search-btn");
  const doSearch = () => { const q = searchInput.value.trim(); window.location.href = q ? "list.html?search=" + encodeURIComponent(q) : "list.html"; };
  if (searchBtn) searchBtn.addEventListener("click", doSearch);
  if (searchInput) searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });`;

const newBlock = `  const searchInput = document.getElementById("home-search");
  const searchBtn = document.getElementById("home-search-btn");
  const homeSugBox = document.getElementById("home-suggestions");
  const doSearch = () => { var q = searchInput.value.trim(); window.location.href = q ? "list.html?search=" + encodeURIComponent(q) : "list.html"; };
  if (searchBtn) searchBtn.addEventListener("click", doSearch);
  if (searchInput) {
    searchInput.addEventListener("keydown", function(e) { if (e.key === "Enter") doSearch(); });
    // Real-time suggestions
    searchInput.addEventListener("input", debounce(function() {
      var q = searchInput.value.trim();
      if (!q || q.length < 1 || !homeSugBox) { if (homeSugBox) homeSugBox.classList.remove("show"); return; }
      var matches = searchTeachers(q).slice(0, 8);
      if (matches.length === 0) { homeSugBox.classList.remove("show"); return; }
      homeSugBox.innerHTML = matches.map(function(t) {
        var av = getTeacherAvatar(t, 32);
        return '<div class="suggestion-item" data-id="' + t.id + '"><div class="sug-avatar">' + av + '</div><div class="sug-info"><div class="sug-name">' + t.name + '</div><div class="sug-detail">' + t.title + ' / ' + t.department + '</div></div></div>';
      }).join("");
      homeSugBox.classList.add("show");
      homeSugBox.querySelectorAll(".suggestion-item").forEach(function(item) {
        item.addEventListener("mousedown", function(e) {
          e.preventDefault();
          window.location.href = "detail.html?id=" + this.getAttribute("data-id");
        });
      });
    }, 150));
    searchInput.addEventListener("compositionend", function() {
      searchInput.dispatchEvent(new Event("input"));
    });
    searchInput.addEventListener("blur", function() {
      setTimeout(function() { if (homeSugBox) homeSugBox.classList.remove("show"); }, 200);
    });
  }
  // Click outside closes suggestions
  document.addEventListener("click", function(e) {
    if (homeSugBox && searchInput && !searchInput.contains(e.target) && !homeSugBox.contains(e.target)) {
      homeSugBox.classList.remove("show");
    }
  });`;

js = js.replace(currentBlock, newBlock);
fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}

// Cache bust
const v = Date.now();
let idx = fs.readFileSync("index.html", "utf8");
idx = idx.replace(/main\.js\?v=\d+/g, "main.js?v=" + v);
fs.writeFileSync("index.html", idx);

let lst = fs.readFileSync("list.html", "utf8");
lst = lst.replace(/main\.js\?v=\d+/g, "main.js?v=" + v);
fs.writeFileSync("list.html", lst);

console.log("Home search suggestions added. v=" + v);
