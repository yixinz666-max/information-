const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Remove the broken code we just added - find the anchor and restore original
const anchor = 'if (searchInput) searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });';
const idx = js.indexOf(anchor);
if (idx > 0) {
  // Find the next occurrence of renderDeptCards 
  const nextFunc = js.indexOf("renderDeptCards();", idx);
  if (nextFunc > 0) {
    // Restore to original: anchor + newline + renderDeptCards
    js = js.substring(0, idx + anchor.length) + "\n\n  renderDeptCards();" + js.substring(js.indexOf("renderResearchTags();", nextFunc) + "renderResearchTags();".length);
    console.log("Restored renderHome");
  }
}

// Now append a clean home search setup at the end of file
const homeSearchCode = `
// Homepage search suggestions
(function initHomeSearch() {
  if (window.location.pathname.indexOf("index.html") < 0 && window.location.pathname !== "/" && window.location.pathname !== "") return;
  var tries = 0;
  var timer = setInterval(function() {
    tries++;
    var input = document.getElementById("home-search");
    if (input && App.teachers && App.teachers.length > 0) {
      clearInterval(timer);
      setupHomeSuggestions(input);
    }
    if (tries > 50) clearInterval(timer);
  }, 200);

  function setupHomeSuggestions(searchInput) {
    var box = document.getElementById("home-suggestions");
    if (!box) return;

    searchInput.addEventListener("input", debounce(function() {
      var q = searchInput.value.trim();
      if (!q || q.length < 1) { box.classList.remove("show"); return; }
      var matches = searchTeachers(q).slice(0, 8);
      if (matches.length === 0) { box.classList.remove("show"); return; }
      box.innerHTML = matches.map(function(t) {
        var av = getTeacherAvatar(t, 32);
        return '<div class="suggestion-item" data-id="' + t.id + '"><div class="sug-avatar">' + av + '</div><div class="sug-info"><div class="sug-name">' + t.name + '</div><div class="sug-detail">' + t.title + ' / ' + t.department + '</div></div></div>';
      }).join("");
      box.classList.add("show");
      box.querySelectorAll(".suggestion-item").forEach(function(item) {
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
      setTimeout(function() { box.classList.remove("show"); }, 200);
    });

    document.addEventListener("click", function(e) {
      if (!searchInput.contains(e.target) && !box.contains(e.target)) {
        box.classList.remove("show");
      }
    });
  }
})();
`;

js += homeSearchCode;

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
