/* HirePilot 相关文章模块：从 data/articles.json 读取同分类文章，渲染内链卡片。
   提升停留时长与翻页率 → 间接提升 RPM。纯前端、无依赖。 */
(function () {
  var BOX_ID = "related-articles";

  function getBox() { return document.getElementById(BOX_ID); }
  function slug() {
    var p = location.pathname.split("/").pop();
    return p.replace(/\.html$/, "");
  }
  function cap(s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; }
  function esc(s) {
    return (s || "").replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  var CAT_LABEL = {
    "resume": "Resume Builders", "cover-letter": "Cover Letters",
    "interview": "Interview Prep", "ats": "ATS Optimizers",
    "linkedin": "LinkedIn Tools", "jobsearch": "Job Search AI"
  };

  function render(map) {
    var box = getBox();
    if (!box) return;
    var id = slug();
    var self = map[id] || null;
    var cat = self ? self.category : "";
    if (!cat) return;

    var all = [];
    for (var k in map) if (map.hasOwnProperty(k)) all.push(map[k]);

    var list = all
      .filter(function (a) { return a.category === cat && a.file !== id + ".html"; })
      .sort(function (a, b) { return (b.date || "").localeCompare(a.date || ""); })
      .slice(0, 4);

    if (!list.length) return;

    var label = "More " + (CAT_LABEL[cat] || cap(cat));
    var html =
      '<div style="margin-top:36px;padding:24px;background:#eef4ff;border:1px solid #dbe7fb;border-radius:12px;">' +
      '<h3 style="margin:0 0 14px;color:#2563EB;font-size:1.2em;">' + esc(label) + "</h3>" +
      '<ul style="list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:10px;">';
    list.forEach(function (a) {
      html +=
        '<li style="margin:0;"><a href="' + esc(a.file) + '" style="display:block;padding:12px 14px;background:#fff;border:1px solid #e3e9f2;border-radius:8px;color:#1a2233;text-decoration:none;font-size:0.92em;line-height:1.45;">' +
        esc(a.title) + "</a></li>";
    });
    html += "</ul></div>";
    box.innerHTML = html;
  }

  var box = getBox();
  if (!box) return;
  fetch("data/articles.json")
    .then(function (r) { return r.json(); })
    .then(function (d) {
      var map = {};
      (d.articles || []).forEach(function (a) {
        if (a.id) map[a.id] = a;
        if (a.file) map[a.file] = a;
      });
      render(map);
    })
    .catch(function () {});
})();
