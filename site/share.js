/* Rhodes Travellers: share buttons on guides, places, 360° tours, the car-rental page and the 360° tiles on the home page.
   No third-party scripts. On phones it opens the phone's own share sheet (WhatsApp, Facebook, Instagram, Messenger...);
   on computers a small menu with WhatsApp, Facebook, Telegram, X, email and "copy link".
   Shared links carry utm_source=share so Google Analytics shows the visits they bring; every share is also a "share" event. */
(function () {
  "use strict";
  var T = {
    en: ["Share", "Copy link", "Link copied", "Email"],
    he: ["שיתוף", "העתקת קישור", "הקישור הועתק", "אימייל"],
    de: ["Teilen", "Link kopieren", "Link kopiert", "E-Mail"],
    fr: ["Partager", "Copier le lien", "Lien copié", "E-mail"],
    it: ["Condividi", "Copia link", "Link copiato", "Email"],
    es: ["Compartir", "Copiar enlace", "Enlace copiado", "Correo"],
    nl: ["Delen", "Link kopiëren", "Link gekopieerd", "E-mail"],
    sv: ["Dela", "Kopiera länk", "Länken kopierad", "E-post"],
    no: ["Del", "Kopier lenke", "Lenken er kopiert", "E-post"],
    da: ["Del", "Kopiér link", "Linket er kopieret", "E-mail"],
    fi: ["Jaa", "Kopioi linkki", "Linkki kopioitu", "Sähköposti"],
    pl: ["Udostępnij", "Kopiuj link", "Skopiowano link", "E-mail"],
    cs: ["Sdílet", "Kopírovat odkaz", "Odkaz zkopírován", "E-mail"],
    hu: ["Megosztás", "Link másolása", "Link másolva", "E-mail"],
    el: ["Κοινοποίηση", "Αντιγραφή συνδέσμου", "Ο σύνδεσμος αντιγράφηκε", "Email"]
  };
  var HOME = { en: "Home", he: "דף הבית", de: "Startseite", fr: "Accueil", it: "Home", es: "Inicio", nl: "Home", sv: "Startsida", no: "Forside",
    da: "Forside", fi: "Etusivu", pl: "Strona główna", cs: "Domů", hu: "Főoldal", el: "Αρχική" };
  var lang = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
  if (lang === "nb" || lang === "nn") lang = "no";
  if (lang === "iw") lang = "he";
  var t = T[lang] || T.en;

  var ICON = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4"/><path d="m15.4 6.5-6.8 4"/></svg>';
  var NET = [
    ["whatsapp", "WhatsApp", "#25D366", '<path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.8 14.2c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1a17 17 0 0 1-1.8-.7 13.6 13.6 0 0 1-5.2-4.6c-.4-.6-1-1.6-1-3s.8-2.2 1-2.5c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.3.5-.4.5c-.1.2-.3.3-.1.6.2.3.7 1.1 1.4 1.8 1 .9 1.8 1.2 2.1 1.3.3.1.4.1.6-.1l.8-1c.2-.3.4-.2.6-.1l2 .9c.3.2.5.2.6.3.1.2.1.8-.1 1.5z"/>',
      function (u, s) { return "https://wa.me/?text=" + encodeURIComponent(s + " " + u); }],
    ["facebook", "Facebook", "#1877F2", '<path fill="currentColor" d="M24 12.07C24 5.41 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.5h-2.8V24C19.62 23.1 24 18.1 24 12.07"/>',
      function (u) { return "https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(u); }],
    ["telegram", "Telegram", "#229ED9", '<path fill="currentColor" d="M21.9 4.3 18.7 19.4c-.2 1-.9 1.3-1.7.8l-4.8-3.5-2.3 2.2c-.3.3-.5.5-1 .5l.3-4.9 8.9-8c.4-.4-.1-.5-.6-.2L6.5 13.2l-4.7-1.5c-1-.3-1-1 .2-1.5L20.5 3c.9-.3 1.6.2 1.4 1.3z"/>',
      function (u, s) { return "https://t.me/share/url?url=" + encodeURIComponent(u) + "&text=" + encodeURIComponent(s); }],
    ["x", "X", "#111", '<path fill="currentColor" d="M17.8 3h3.1l-6.8 7.8 8 10.2h-6.3l-4.9-6.4L5.3 21H2.2l7.3-8.3L1.8 3h6.4l4.4 5.9zm-1.1 16.2h1.7L7.4 4.7H5.6z"/>',
      function (u, s) { return "https://twitter.com/intent/tweet?url=" + encodeURIComponent(u) + "&text=" + encodeURIComponent(s); }],
    ["email", t[3], "#0b3a5b", '<path fill="none" stroke="currentColor" stroke-width="2" d="M3 5h18v14H3z"/><path fill="none" stroke="currentColor" stroke-width="2" d="m3 6 9 7 9-7"/>',
      function (u, s) { return "mailto:?subject=" + encodeURIComponent(s) + "&body=" + encodeURIComponent(u); }]
  ];

  var css = document.createElement("style");
  css.textContent =
    ".rt-share{display:inline-flex;align-items:center;gap:6px;min-height:32px;padding:5px 12px;border-radius:999px;border:1px solid rgba(11,58,91,.2);" +
    "background:rgba(255,255,255,.92);color:#0b3a5b;font:600 13px/1.2 inherit;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background .15s,box-shadow .15s}" +
    ".rt-share svg{width:15px!important;height:15px!important}" +
    ".rt-share-mini{display:inline-grid;place-items:center;width:36px;height:36px;padding:0;border-radius:50%;border:1px solid currentColor;background:transparent;" +
    "color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent;flex:none;margin-inline-start:8px;vertical-align:middle}" +
    ".rt-share-mini svg{width:16px!important;height:16px!important}" +
    ".rt-share-pair{display:inline-flex;align-items:center}" +
    ".rt-share:hover{background:#eef5fd;box-shadow:0 4px 14px -8px rgba(11,58,91,.5)}" +
    ".rt-share-row{margin:12px 0 4px;display:flex}" +
    ".rt-share-ico{position:absolute;top:10px;inset-inline-end:10px;z-index:3;width:36px;height:36px;border-radius:50%;display:grid;place-items:center;" +
    "background:rgba(255,255,255,.92);color:#0b3a5b;box-shadow:0 4px 12px -4px rgba(0,0,0,.45);cursor:pointer}" +
    ".rt-share-ico:hover{background:#fff}" +
    ".rt-share-ico svg,.rt-share svg{position:static!important;inset:auto!important;width:18px!important;height:18px!important;margin:0!important;transform:none!important;filter:none!important;opacity:1!important}" +
    ".rt-share-menu{position:fixed;z-index:2147483000;min-width:210px;background:#fff;border-radius:14px;padding:6px;" +
    "box-shadow:0 18px 44px -12px rgba(6,27,57,.45),0 0 0 1px rgba(11,58,91,.08);font:500 15px/1.2 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#0b2a55}" +
    ".rt-share-menu a,.rt-share-menu button{display:flex;align-items:center;gap:12px;width:100%;padding:10px 12px;border:0;border-radius:10px;background:none;" +
    "color:inherit;font:inherit;text-decoration:none;cursor:pointer;text-align:start}" +
    ".rt-share-menu a:hover,.rt-share-menu button:hover,.rt-share-menu a:focus-visible,.rt-share-menu button:focus-visible{background:#eef5fd;outline:none}" +
    ".rt-share-menu svg{flex:none}" +
    ".rt-share-toast{position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:2147483001;background:#0b2a55;color:#fff;padding:10px 18px;" +
    "border-radius:999px;font:600 14px/1.2 system-ui,sans-serif;box-shadow:0 10px 30px -10px rgba(0,0,0,.5)}";
  document.head.appendChild(css);

  function canonical() {
    var c = document.querySelector('link[rel="canonical"]');
    return c && c.href ? c.href : location.origin + location.pathname;
  }
  function tag(u, medium) {
    try {
      var x = new URL(u, location.href);
      x.searchParams.set("utm_source", "share");
      x.searchParams.set("utm_medium", medium);
      return x.toString();
    } catch (e) { return u; }
  }
  function track(method, url, kind) {
    if (typeof gtag === "function") {
      try { gtag("event", "share", { method: method, content_type: kind, item_id: new URL(url, location.href).pathname }); } catch (e) {}
    }
  }
  function toast(msg) {
    var d = document.createElement("div");
    d.className = "rt-share-toast"; d.setAttribute("role", "status"); d.textContent = msg;
    document.body.appendChild(d);
    setTimeout(function () { d.remove(); }, 2200);
  }
  var menu = null;
  function closeMenu() { if (menu) { menu.remove(); menu = null; } }
  function copy(u) {
    function done() { toast(t[2]); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(u).then(done, done);
    else { var i = document.createElement("input"); i.value = u; document.body.appendChild(i); i.select(); try { document.execCommand("copy"); } catch (e) {} i.remove(); done(); }
  }
  function openMenu(btn, url, title, kind) {
    closeMenu();
    menu = document.createElement("div");
    menu.className = "rt-share-menu"; menu.setAttribute("role", "menu");
    menu.dir = document.documentElement.dir || "ltr";
    NET.forEach(function (n) {
      var a = document.createElement("a");
      var u = tag(url, n[0]);
      a.href = n[4](u, title); a.target = n[0] === "email" ? "_self" : "_blank"; a.rel = "noopener"; a.setAttribute("role", "menuitem");
      a.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" style="color:' + n[2] + '">' + n[3] + "</svg><span>" + n[1] + "</span>";
      a.addEventListener("click", function () { track(n[0], url, kind); setTimeout(closeMenu, 50); });
      menu.appendChild(a);
    });
    var c = document.createElement("button");
    c.type = "button"; c.setAttribute("role", "menuitem");
    c.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="#0b3a5b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/></svg><span>' + t[1] + "</span>";
    c.addEventListener("click", function () { copy(tag(url, "copy")); track("copy", url, kind); closeMenu(); });
    menu.appendChild(c);
    document.body.appendChild(menu);
    var r = btn.getBoundingClientRect(), mw = menu.offsetWidth, mh = menu.offsetHeight;
    var left = menu.dir === "rtl" ? r.right - mw : r.left;
    left = Math.max(8, Math.min(left, innerWidth - mw - 8));
    var top = r.bottom + 8;
    if (top + mh > innerHeight - 8) top = Math.max(8, r.top - mh - 8);
    menu.style.left = left + "px"; menu.style.top = top + "px";
    var first = menu.querySelector("a,button"); if (first) first.focus({ preventScroll: true });
  }
  document.addEventListener("click", function (e) { if (menu && !menu.contains(e.target) && !e.target.closest(".rt-share,.rt-share-ico,.rt-share-glass")) closeMenu(); }, true);
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });
  addEventListener("scroll", closeMenu, { passive: true });

  function share(btn, url, title, kind) {
    var touch = window.matchMedia && matchMedia("(pointer: coarse)").matches;
    if (touch && navigator.share) {
      var u = tag(url, "native");
      navigator.share({ title: title, url: u }).then(function () { track("native", url, kind); }, function () {});
      return;
    }
    openMenu(btn, url, title, kind);
  }
  function pageTitle() {
    var h = document.querySelector("h1");
    var s = (h && h.textContent || document.title || "").replace(/\s+/g, " ").trim();
    return s + " | Rhodes Travellers";
  }
  function pill(kind) {
    var b = document.createElement("button");
    b.type = "button"; b.className = "rt-share"; b.innerHTML = ICON + "<span>" + t[0] + "</span>";
    b.addEventListener("click", function (e) { e.preventDefault(); share(b, canonical(), pageTitle(), kind); });
    return b;
  }

  var path = location.pathname.replace(/^\/(he|de|fr|it|es|nl|sv|no|da|fi|pl|cs|hu|el)(?=\/)/, "");
  var h1 = document.querySelector("h1");

  // 360° tours: one more round button in the tour's own button column
  if (/^\/guides\/[^/]*360/.test(path) && document.querySelector("button.glass")) {
    var col = document.querySelector("button.glass").parentNode;
    var g = document.createElement("button");
    g.type = "button"; g.className = "glass rt-share-glass"; g.setAttribute("aria-label", t[0]); g.title = t[0];
    g.innerHTML = ICON;
    g.addEventListener("click", function (e) { e.preventDefault(); share(g, canonical(), pageTitle(), "tour_360"); });
    col.appendChild(g);
    // a "home" button at the top of the same column, to the site's home page in the tour's language
    var pre = (location.pathname.match(/^\/(he|de|fr|it|es|nl|sv|no|da|fi|pl|cs|hu|el)\//) || [])[1] || (lang !== "en" && T[lang] ? lang : "");
    var home = "/" + (pre ? pre + "/" : "");
    var hb = document.createElement("button");
    hb.type = "button"; hb.className = "glass rt-home-glass"; hb.setAttribute("aria-label", HOME[lang] || HOME.en); hb.title = HOME[lang] || HOME.en;
    hb.innerHTML = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h5v-6h4v6h5V9.5"/></svg>';
    hb.addEventListener("click", function () { location.href = home; });
    col.insertBefore(hb, col.firstChild);
    var logo = document.querySelector("header.top a.home");
    if (logo && logo.getAttribute("href") === "/") logo.setAttribute("href", home);
    return;
  }
  // places: a small round button next to "Back" at the top of the page
  var back = /^\/places\/[^/]+\//.test(path) && document.querySelector(".gf-back,.rk-back,.pl-back");
  if (back) {
    var cs = getComputedStyle(back);
    var mb = document.createElement("button");
    mb.type = "button"; mb.className = "rt-share-mini"; mb.setAttribute("aria-label", t[0]); mb.title = t[0];
    mb.style.color = cs.color; mb.style.borderColor = cs.borderTopColor !== "rgba(0, 0, 0, 0)" && cs.borderTopWidth !== "0px" ? cs.borderTopColor : cs.color;
    if (cs.backgroundColor && cs.backgroundColor !== "rgba(0, 0, 0, 0)") mb.style.background = cs.backgroundColor;
    mb.innerHTML = ICON;
    mb.addEventListener("click", function (e) { e.preventDefault(); share(mb, canonical(), pageTitle(), "place"); });
    var pair = document.createElement("span");
    pair.className = "rt-share-pair";
    back.parentNode.insertBefore(pair, back);
    pair.appendChild(back); pair.appendChild(mb);
  }
  // guides and the car-rental page: a small "Share" button under the main title
  var kind = /^\/guides\//.test(path) ? "guide" : /^\/car-rental\//.test(path) ? "car_rental" : "";
  if (kind && h1) {
    var row = document.createElement("div");
    row.className = "rt-share-row";
    row.appendChild(pill(kind));
    var after = h1;
    var nx = h1.nextElementSibling;
    if (nx && /^(P|DIV)$/.test(nx.tagName) && nx.textContent.length < 260 && !nx.querySelector("a.btn,button,img")) after = nx;
    after.insertAdjacentElement("afterend", row);
    if (getComputedStyle(row.parentNode).textAlign === "center") row.style.justifyContent = "center";
  }
  // home page: a share button on every 360° tile, and one next to the "Rhodes in 360°" title
  var tiles = document.querySelectorAll("#tours-360 .t360 a.ph");
  if (tiles.length) {
    [].forEach.call(tiles, function (a) {
      if (getComputedStyle(a).position === "static") a.style.position = "relative";
      var s = document.createElement("span");
      s.className = "rt-share-ico"; s.setAttribute("role", "button"); s.setAttribute("tabindex", "0");
      var name = (a.querySelector("b") || a).textContent.replace(/\s+/g, " ").trim();
      s.setAttribute("aria-label", t[0] + ": " + name); s.title = t[0];
      s.innerHTML = ICON;
      function go(e) { e.preventDefault(); e.stopPropagation(); share(s, a.href.replace(/[?&]lang=en$/, ""), name + " | Rhodes Travellers", "tour_360"); }
      s.addEventListener("click", go);
      s.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") go(e); });
      a.appendChild(s);
    });
    var head = document.querySelector("#tours-360 .section-head");
    if (head) {
      var nb = document.createElement("button");
      nb.type = "button"; nb.className = "rt-share"; nb.style.marginTop = "10px";
      nb.innerHTML = ICON + "<span>" + t[0] + "</span>";
      nb.addEventListener("click", function (e) {
        e.preventDefault();
        share(nb, location.origin + location.pathname.replace(/[^/]*$/, "") + "#tours-360", (head.querySelector("h2") || head).textContent.replace(/\s+/g, " ").trim() + " | Rhodes Travellers", "home_360");
      });
      head.appendChild(nb);
    }
  }
})();
