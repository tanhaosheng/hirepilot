/* HirePilot 文章点赞按钮 + 全局计数（countapi.xyz），带降级处理。纯前端。 */
(function () {
  var API_BASE = "https://api.countapi.xyz";
  var NS = "hirepilot-likes";

  var box = document.getElementById("like-box");
  if (!box) return;

  var st = document.createElement("style");
  st.textContent =
    "#like-box{margin:28px 0 4px}" +
    "#like-btn{display:inline-flex;align-items:center;gap:8px;background:#2563EB;color:#fff;border:none;border-radius:50px;padding:10px 22px;font-size:0.95em;font-weight:600;cursor:pointer;transition:transform .15s,background .15s}" +
    "#like-btn:hover{transform:translateY(-2px);background:#1E40AF}" +
    "#like-btn.liked{background:#10B981;cursor:default}" +
    "#like-btn:active{transform:scale(.97)}";
  document.head.appendChild(st);

  function key() {
    var p = location.pathname.split("/").pop();
    return p.replace(/\.html$/, "") || "home";
  }
  var k = key();
  var likedKey = "liked_" + k;

  box.innerHTML = '<button id="like-btn" type="button">👍 Helpful <span id="like-count">…</span></button>';
  var btn = document.getElementById("like-btn");
  var cnt = document.getElementById("like-count");

  if (localStorage.getItem(likedKey) === "1") btn.classList.add("liked");

  fetch(API_BASE + "/get/" + NS + "/" + encodeURIComponent(k))
    .then(function (r) { return r.json(); })
    .then(function (d) { cnt.textContent = (d && typeof d.value === "number") ? d.value : "0"; })
    .catch(function () { cnt.textContent = "0"; });

  btn.addEventListener("click", function () {
    if (localStorage.getItem(likedKey) === "1") return;
    localStorage.setItem(likedKey, "1");
    btn.classList.add("liked");
    var cur = parseInt((cnt.textContent || "0").replace(/\D/g, ""), 10) || 0;
    cnt.textContent = cur + 1;
    fetch(API_BASE + "/hit/" + NS + "/" + encodeURIComponent(k))
      .then(function (r) { return r.json(); })
      .then(function (d) { if (d && typeof d.value === "number") cnt.textContent = d.value; })
      .catch(function () {});
  });
})();
