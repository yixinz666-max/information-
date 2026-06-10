const fs = require("fs");
let js = fs.readFileSync("js/main.js", "utf8");

// Find the search input setup in renderListPage and add suggestion logic
const searchSetup = `searchInput.addEventListener("input", debounce(() => {
      App.filters.search = searchInput.value.trim();
      // 用户主动搜索时，清除系所筛选以搜索全院教师
      if (App.filters.search && App.filters.departments.length > 0 && !getQueryParam("dept")) {
        // Only auto-clear if user wasn't on a dept-specific page
      }
      renderTeacherCards();
    }, 300));
    searchInput.addEventListener("compositionend", () => {
      App.filters.search = searchInput.value.trim();
      if (App.filters.search && !getQueryParam("dept")) {
        // Clear department filter for broader search
      }
      renderTeacherCards();
    });
    // 搜索框获得焦点时提示可搜索全院
    searchInput.addEventListener("focus", () => {
      if (App.filters.departments.length > 0 && !App.filters.search) {
        searchInput.placeholder = "搜索全院教师（当前筛选: " + App.filters.departments[0] + "）";
      }
    });
    searchInput.addEventListener("blur", () => {
      searchInput.placeholder = "搜索教师姓名、研究方向、论文关键词...";
    });`;

const newSearchSetup = `// 搜索建议
    const suggestionBox = document.getElementById("search-suggestions");
    let suggestionIndex = -1;

    function showSuggestions(query) {
      if (!query || query.length < 1) { hideSuggestions(); return; }
      const q = query.toLowerCase();
      // Match teacher names, departments, research interests
      const matches = App.teachers.filter(t => {
        if (t.name.toLowerCase().includes(q)) return true;
        if (t.department.toLowerCase().includes(q)) return true;
        if ((t.research_interests || []).some(r => r.toLowerCase().includes(q))) return true;
        if ((t.title || "").toLowerCase().includes(q)) return true;
        return false;
      }).slice(0, 8); // Max 8 suggestions

      if (matches.length === 0) {
        hideSuggestions();
        return;
      }

      suggestionIndex = -1;
      suggestionBox.innerHTML = matches.map((t, i) => {
        var av = getTeacherAvatar(t, 36);
        var deptTag = t.department.length > 8 ? t.department.substring(0, 6) + "..." : t.department;
        return '<div class="suggestion-item" data-id="' + t.id + '" data-index="' + i + '">' +
          '<div class="sug-avatar">' + av + '</div>' +
          '<div class="sug-info">' +
            '<div class="sug-name">' + t.name + '</div>' +
            '<div class="sug-detail">' + t.title + ' · ' + t.department + '</div>' +
          '</div>' +
          '</div>';
      }).join("");
      suggestionBox.classList.add("show");

      // Click handler
      suggestionBox.querySelectorAll(".suggestion-item").forEach(item => {
        item.addEventListener("mousedown", function(e) {
          e.preventDefault();
          var id = this.getAttribute("data-id");
          window.location.href = "detail.html?id=" + id;
        });
      });
    }

    function hideSuggestions() {
      suggestionBox.classList.remove("show");
      suggestionIndex = -1;
    }

    searchInput.addEventListener("input", debounce(() => {
      var val = searchInput.value.trim();
      App.filters.search = val;
      showSuggestions(val);
      renderTeacherCards();
    }, 200));
    searchInput.addEventListener("compositionend", () => {
      var val = searchInput.value.trim();
      App.filters.search = val;
      showSuggestions(val);
      renderTeacherCards();
    });
    searchInput.addEventListener("keydown", function(e) {
      var items = suggestionBox.querySelectorAll(".suggestion-item");
      if (e.key === "ArrowDown") {
        e.preventDefault();
        suggestionIndex = Math.min(suggestionIndex + 1, items.length - 1);
        items.forEach(function(it, i) {
          it.classList.toggle("active", i === suggestionIndex);
        });
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        suggestionIndex = Math.max(suggestionIndex - 1, -1);
        items.forEach(function(it, i) {
          it.classList.toggle("active", i === suggestionIndex);
        });
      } else if (e.key === "Enter" && suggestionIndex >= 0) {
        e.preventDefault();
        var sel = items[suggestionIndex];
        if (sel) {
          window.location.href = "detail.html?id=" + sel.getAttribute("data-id");
        }
      } else if (e.key === "Escape") {
        hideSuggestions();
      }
    });
    searchInput.addEventListener("focus", () => {
      if (App.filters.departments.length > 0 && !App.filters.search) {
        searchInput.placeholder = "搜索全院教师（当前筛选: " + App.filters.departments[0] + "）";
      }
      if (searchInput.value.trim()) showSuggestions(searchInput.value.trim());
    });
    searchInput.addEventListener("blur", () => {
      searchInput.placeholder = "搜索教师姓名、研究方向、论文关键词...";
      setTimeout(hideSuggestions, 200);
    });
    // Click outside to close
    document.addEventListener("click", function(e) {
      if (!searchInput.contains(e.target) && !suggestionBox.contains(e.target)) {
        hideSuggestions();
      }
    });`;

js = js.replace(searchSetup, newSearchSetup);

// Also add same to home page search
const homeSearchSetup = `const searchInput = document.getElementById("home-search");
  const searchBtn = document.getElementById("home-search-btn");
  const doSearch = () => { const q = searchInput.value.trim(); window.location.href = q ? "list.html?search=" + encodeURIComponent(q) : "list.html"; };
  if (searchBtn) searchBtn.addEventListener("click", doSearch);
  if (searchInput) searchInput.addEventListener("keydown", e => { if (e.key === "Enter") doSearch(); });`;

const newHomeSearch = `const searchInput = document.getElementById("home-search");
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

js = js.replace(homeSearchSetup, newHomeSearch);

fs.writeFileSync("js/main.js", js);

try {
  new Function(js);
  console.log("JS OK");
} catch(e) {
  console.log("ERROR:", e.message);
}
