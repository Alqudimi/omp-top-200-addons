# -*- coding: utf-8 -*-
"""JavaScript templates for the Oh My Pi addons site (vanilla JS, no dependencies)."""

APP_JS = r'''
/* ===== Oh My Pi Addons — catalog logic (vanilla JS) ===== */
(function () {
  "use strict";

  var PACKAGES = window.PACKAGES || [];
  var CATS = window.CAT_ORDER || [];
  var favKey = "omp-addons-favs";
  var favs = loadFavs();

  var state = { q: "", cat: "all", type: "all", tag: "", sort: "downloads", favOnly: false };

  /* ---------- storage ---------- */
  function loadFavs() {
    try { return JSON.parse(localStorage.getItem(favKey) || "[]"); } catch (e) { return []; }
  }
  function saveFavs() {
    try { localStorage.setItem(favKey, JSON.stringify(favs)); } catch (e) {}
  }
  function isFav(id) { return favs.indexOf(id) !== -1; }
  function toggleFav(id) {
    var i = favs.indexOf(id);
    if (i === -1) { favs.push(id); } else { favs.splice(i, 1); }
    saveFavs();
  }

  /* ---------- helpers ---------- */
  function el(sel) { return document.querySelector(sel); }
  function els(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function copyText(t, btn) {
    function done() {
      if (!btn) return;
      var old = btn.innerHTML;
      btn.innerHTML = '<svg viewBox="0 0 16 16" width="13" height="13" fill="currentColor" aria-hidden="true"><path d="M13.78 4.22a.75.75 0 0 1 0 1.06l-7.5 7.5a.75.75 0 0 1-1.06 0L2.22 9.28a.75.75 0 1 1 1.06-1.06L5.75 10.69l6.97-6.97a.75.75 0 0 1 1.06 0Z"/></svg> تم النسخ';
      btn.classList.add("done");
      setTimeout(function () { btn.innerHTML = old; btn.classList.remove("done"); }, 1600);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(t).then(done, function () { legacyCopy(t); done(); });
    } else { legacyCopy(t); done(); }
  }
  function legacyCopy(t) {
    var ta = document.createElement("textarea");
    ta.value = t; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(ta);
  }

  /* ---------- filtering ---------- */
  function matches(p) {
    if (state.favOnly && !isFav(p.id)) return false;
    if (state.cat !== "all" && p.cat !== state.cat) return false;
    if (state.type !== "all" && p.type !== state.type) return false;
    if (state.tag && p.tags.indexOf(state.tag) === -1) return false;
    if (state.q) {
      var q = state.q.toLowerCase();
      var hay = (p.name + " " + p.desc_ar + " " + (p.desc_en || "") + " " + p.tags.join(" ") + " " + (p.publisher || "")).toLowerCase();
      if (hay.indexOf(q) === -1) return false;
    }
    return true;
  }

  function sortList(list) {
    var l = list.slice();
    if (state.sort === "name") {
      l.sort(function (a, b) { return a.name.localeCompare(b.name); });
    } else if (state.sort === "cat") {
      var order = {};
      CATS.forEach(function (c, i) { order[c.id] = i; });
      l.sort(function (a, b) {
        var d = (order[a.cat] || 0) - (order[b.cat] || 0);
        return d !== 0 ? d : b.downloads - a.downloads;
      });
    } else {
      l.sort(function (a, b) { return b.downloads - a.downloads; });
    }
    return l;
  }

  /* ---------- rendering ---------- */
  var svgStar = '<svg viewBox="0 0 16 16" width="15" height="15" fill="currentColor" aria-hidden="true"><path d="M8 12.94l-3.72 2.18.79-4.22-2.86-2.8 4.24-.53L8 .75l1.55 3.82 4.24.53-2.86 2.8.79 4.22L8 12.94z"/></svg>';
  var svgCopy = '<svg viewBox="0 0 16 16" width="13" height="13" fill="currentColor" aria-hidden="true"><path d="M0 6.75C0 5.78.78 5 1.75 5h1.5a.75.75 0 0 1 0 1.5h-1.5a.25.25 0 0 0-.25.25v7.5c0 .14.11.25.25.25h7.5a.25.25 0 0 0 .25-.25v-1.5a.75.75 0 0 1 1.5 0v1.5A1.75 1.75 0 0 1 9.25 16h-7.5A1.75 1.75 0 0 1 0 14.25v-7.5z"/><path d="M5 1.75C5 .78 5.78 0 6.75 0h7.5C15.22 0 16 .78 16 1.75v7.5A1.75 1.75 0 0 1 14.25 11h-7.5A1.75 1.75 0 0 1 5 9.25v-7.5zm1.75-.25a.25.25 0 0 0-.25.25v7.5c0 .14.11.25.25.25h7.5a.25.25 0 0 0 .25-.25v-7.5a.25.25 0 0 0-.25-.25h-7.5z"/></svg>';
  var svgArrow = '<svg viewBox="0 0 16 16" width="13" height="13" fill="currentColor" aria-hidden="true"><path d="M11 8l-4 4H5l2.5-2.5H2v-3h5.5L5 4h2l4 4z" transform="scale(-1,1) translate(-16,0)"/></svg>';

  function cardHTML(p) {
    var tags = p.tags.slice(0, 5).map(function (t) {
      return '<button class="tag" data-tag="' + esc(t) + '" title="تصفية بهذا الوسم">' + esc(t) + "</button>";
    }).join("");
    return (
      '<article class="card" data-id="' + esc(p.id) + '">' +
        '<div class="card-top">' +
          '<a class="pname" href="addon/' + esc(p.slug) + '.html" target="_blank" rel="noopener" dir="ltr">' + esc(p.name) + "</a>" +
          '<button class="fav' + (isFav(p.id) ? " on" : "") + '" data-fav="' + esc(p.id) + '" aria-label="المفضلة">' + svgStar + "</button>" +
        "</div>" +
        '<div class="badges">' +
          '<span class="badge ' + p.badgeClass + '">' + esc(p.typeLabel) + "</span>" +
          '<span class="badge cat">' + esc(p.catLabel) + "</span>" +
          '<span class="badge dl">' + esc(p.dl) + " تحميل/شهر</span>" +
        "</div>" +
        '<p class="desc">' + esc(p.desc_ar) + "</p>" +
        '<div class="tags">' + tags + "</div>" +
        '<div class="card-acts">' +
          '<button class="copy" data-cmd="' + esc(p.install) + '">' + svgCopy + " نسخ أمر التثبيت</button>" +
          '<a class="more" href="addon/' + esc(p.slug) + '.html" target="_blank" rel="noopener">التفاصيل ' + svgArrow + "</a>" +
        "</div>" +
      "</article>"
    );
  }

  function render() {
    var list = sortList(PACKAGES.filter(matches));
    var grid = el("#grid");
    if (!list.length) {
      grid.innerHTML = '<div class="empty">لا توجد نتائج مطابقة — جرّب كلمة أخرى أو أعد ضبط المرشحات.</div>';
    } else {
      var html = [];
      for (var i = 0; i < list.length; i++) html.push(cardHTML(list[i]));
      grid.innerHTML = html.join("");
    }
    el("#shown").textContent = String(list.length);
    el("#total").textContent = String(PACKAGES.length);
    el("#favcount").textContent = String(favs.length);
    els(".fchip[data-cat]").forEach(function (c) {
      var id = c.getAttribute("data-cat");
      c.classList.toggle("on", state.cat === id || (id === "all" && state.cat === "all"));
    });
  }

  /* ---------- events ---------- */
  var debounceT;
  el("#q").addEventListener("input", function () {
    clearTimeout(debounceT);
    var v = this.value;
    debounceT = setTimeout(function () { state.q = v.trim(); render(); }, 120);
  });

  el("#seltype").addEventListener("change", function () { state.type = this.value; render(); });
  el("#selsort").addEventListener("change", function () { state.sort = this.value; render(); });

  el("#chipfav").addEventListener("click", function () {
    state.favOnly = !state.favOnly;
    this.classList.toggle("on", state.favOnly);
    render();
  });

  el("#resett").addEventListener("click", function () {
    state = { q: "", cat: "all", type: "all", tag: "", sort: "downloads", favOnly: false };
    el("#q").value = ""; el("#seltype").value = "all"; el("#selsort").value = "downloads";
    el("#chipfav").classList.remove("on");
    hideTagchip();
    render();
  });

  els(".fchip[data-cat]").forEach(function (c) {
    c.addEventListener("click", function () {
      state.cat = c.getAttribute("data-cat") || "all";
      render();
    });
  });

  function showTagchip(tag) {
    var tc = el("#tagchip");
    tc.classList.add("show");
    tc.querySelector("span").textContent = "الوسم: " + tag;
  }
  function hideTagchip() {
    state.tag = "";
    el("#tagchip").classList.remove("show");
  }
  el("#tagchip button").addEventListener("click", hideTagchip);

  document.addEventListener("click", function (e) {
    var t = e.target.closest ? e.target.closest("button") : null;
    if (!t) return;
    if (t.hasAttribute("data-fav")) {
      var id = t.getAttribute("data-fav");
      toggleFav(id);
      t.classList.toggle("on", isFav(id));
      el("#favcount").textContent = String(favs.length);
      if (state.favOnly) render();
      return;
    }
    if (t.hasAttribute("data-cmd")) { copyText(t.getAttribute("data-cmd"), t); return; }
    if (t.classList.contains("tag")) {
      var tag = t.getAttribute("data-tag");
      state.tag = (state.tag === tag) ? "" : tag;
      if (state.tag) showTagchip(tag); else hideTagchip();
      render();
    }
  });

  render();
})();
'''

DETAIL_JS = r'''
/* ===== detail pages — copy button + favorites sync (vanilla) ===== */
(function () {
  "use strict";
  var favKey = "omp-addons-favs";
  function loadFavs() {
    try { return JSON.parse(localStorage.getItem(favKey) || "[]"); } catch (e) { return []; }
  }
  var favs = loadFavs();
  var id = document.body.getAttribute("data-pkg");
  var favBtn = document.querySelector(".fav[data-fav]");

  function paint() {
    if (!favBtn) return;
    favBtn.classList.toggle("on", favs.indexOf(id) !== -1);
  }
  paint();
  if (favBtn) {
    favBtn.addEventListener("click", function () {
      var i = favs.indexOf(id);
      if (i === -1) favs.push(id); else favs.splice(i, 1);
      try { localStorage.setItem(favKey, JSON.stringify(favs)); } catch (e) {}
      paint();
    });
  }

  var copyBtn = document.querySelector("[data-copy]");
  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var t = copyBtn.getAttribute("data-copy");
      function done() {
        var old = copyBtn.innerHTML;
        copyBtn.innerHTML = "تم النسخ إلى الحافظة";
        setTimeout(function () { copyBtn.innerHTML = old; }, 1600);
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(t).then(done, function () {
          var ta = document.createElement("textarea");
          ta.value = t; document.body.appendChild(ta); ta.select();
          try { document.execCommand("copy"); } catch (e) {}
          document.body.removeChild(ta); done();
        });
      } else {
        var ta = document.createElement("textarea");
        ta.value = t; document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); } catch (e) {}
        document.body.removeChild(ta); done();
      }
    });
  }

  var back = document.querySelector(".backtop");
  if (back) back.addEventListener("click", function () { window.scrollTo({ top: 0, behavior: "smooth" }); });
})();
'''
