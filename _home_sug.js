const fs = require("fs");
const base = "E:\\湖大2026\\6月\\土木院网站";

// 1. Add suggestion dropdown to index.html
let html = fs.readFileSync(base + "\\index.html", "utf8");
html = html.replace(
  '<div class="search-box">\n      <input type="text" id="home-search"',
  '<div class="search-box" style="position:relative;">\n      <input type="text" id="home-search" autocomplete="off"'
);
html = html.replace(
  '<button id="home-search-btn">',
  '<div class="search-suggestions" id="home-suggestions"></div>\n      <button id="home-search-btn">'
);
fs.writeFileSync(base + "\\index.html", html);

// 2. Update CSS to allow search-box to be relative for positioning
// Already done - .search-box has position:relative inline

// 3. Update main.js home search to show suggestions
let js = fs.readFileSync(base + "\\js\\main.js", "utf8");

const oldHomeSearch = `const searchInput = document.getElementById("home-search");
  const searchBtn = document.getElementById("home-search-btn");
  const doSearch = () => { const q = searchInput.value.trim(); window.location.href = q ? "list.html?search=" + encodeURIComponent(q) : "list.html"; };
  if (searchBtn) searchBtn.addEventListener("click", doSearch);
  if (searchInput) {
    searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });
    // Quick search on homepage: show matching count hint
    searchInput.addEventListener("input", debounce(() => {
      var q = searchInput.value.trim();
      if (q && App.teachers.length > 0) {
        var count = App.teachers.filter(t => {
          return t.name.includes(q) || t.department.includes(q) || 
            (t.research_interests || []).some(r => r.includes(q));
        }).length;
        searchInput.setAttribute("data-count", count + " 位教师");
      }
    }, 200));
  }`;

const newHomeSearch = `const searchInput = document.getElementById("home-search");
  const searchBtn = document.getElementById("home-search-btn");
  const homeSugBox = document.getElementById("home-suggestions");
  const doSearch = () => { const q = searchInput.value.trim(); window.location.href = q ? "list.html?search=" + encodeURIComponent(q) : "list.html"; };
  if (searchBtn) searchBtn.addEventListener("click", doSearch);
  if (searchInput) {
    searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });
    // Real-time suggestions on homepage
    searchInput.addEventListener("input", debounce(() => {
      var q = searchInput.value.trim();
      if (!q || q.length < 1) { if (homeSugBox) homeSugBox.classList.remove("show"); return; }
      var matches = searchTeachers(q).slice(0, 8);
      if (!homeSugBox || matches.length === 0) { if (homeSugBox) homeSugBox.classList.remove("show"); return; }
      homeSugBox.innerHTML = matches.map(t => {
        var av = getTeacherAvatar(t, 32);
        return '<div class="suggestion-item" data-id="' + t.id + '">' +
          '<div class="sug-avatar">' + av + '</div>' +
          '<div class="sug-info">' +
            '<div class="sug-name">' + t.name + '</div>' +
            '<div class="sug-detail">' + t.title + ' · ' + t.department + '</div>' +
          '</div></div>';
      }).join("");
      homeSugBox.classList.add("show");
      homeSugBox.querySelectorAll(".suggestion-item").forEach(item => {
        item.addEventListener("mousedown", function(e) {
          e.preventDefault();
          window.location.href = "detail.html?id=" + this.getAttribute("data-id");
        });
      });
    }, 150));
    searchInput.addEventListener("compositionend", () => {
      searchInput.dispatchEvent(new Event("input"));
    });
    searchInput.addEventListener("blur", () => {
      setTimeout(function() { if (homeSugBox) homeSugBox.classList.remove("show"); }, 200);
    });
    document.addEventListener("click", function(e) {
      if (homeSugBox && !searchInput.contains(e.target) && !homeSugBox.contains(e.target)) {
        homeSugBox.classList.remove("show");
      }
    });
  }`;

js = js.replace(oldHomeSearch, newHomeSearch);
fs.writeFileSync(base + "\\js\\main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}

// Cache bust
const v = Date.now();
["index.html", "list.html"].forEach(f => {
  try {
    let h = fs.readFileSync(base + "\\" + f, "utf8");
    h = h.replace(/main\.js\?v=\d+/g, "main.js?v=" + v);
    fs.writeFileSync(base + "\\" + f, h);
  } catch(e) {}
});

console.log("Homepage search suggestions added");
