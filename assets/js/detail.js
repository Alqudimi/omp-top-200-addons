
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
