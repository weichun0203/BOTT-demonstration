// bott Taiwan — 導覽列互動（手機選單開關、產品子選單展開）
(function () {
  var burger = document.querySelector(".burger");
  var nav = document.getElementById("site-nav");
  if (!burger || !nav) return;
  var mq = window.matchMedia("(max-width:1280px)");

  function setOpen(open) {
    nav.classList.toggle("open", open);
    burger.classList.toggle("is-open", open);
    burger.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.classList.toggle("nav-open", open);
  }
  burger.addEventListener("click", function () { setOpen(!nav.classList.contains("open")); });

  // 點選選單內連結後關閉（同頁錨點也適用）
  nav.addEventListener("click", function (ev) {
    if (ev.target.closest("a")) setOpen(false);
  });
  // Esc 關閉、改回桌機寬度時重置
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "Escape" && nav.classList.contains("open")) { setOpen(false); burger.focus(); }
  });
  mq.addEventListener("change", function (e) {
    if (!e.matches) {
      setOpen(false);
      document.querySelectorAll(".dd.open").forEach(function (d) { d.classList.remove("open"); });
    }
  });

  // 產品子選單：手機點 ▾ 展開／收合；桌機點 ▾ 也能開（鍵盤使用者）
  document.querySelectorAll(".dd-toggle").forEach(function (btn) {
    btn.addEventListener("click", function (ev) {
      ev.stopPropagation();
      var dd = btn.closest(".dd");
      var open = !dd.classList.contains("open");
      dd.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });
  // 桌機：點選單外面關閉已展開的子選單
  document.addEventListener("click", function (ev) {
    if (mq.matches) return;
    document.querySelectorAll(".dd.open").forEach(function (d) {
      if (!d.contains(ev.target)) {
        d.classList.remove("open");
        d.querySelector(".dd-toggle").setAttribute("aria-expanded", "false");
      }
    });
  });
})();
