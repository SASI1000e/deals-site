/* Rhodes Travellers accessibility menu: no third-party service, settings saved only in this browser. */
(function () {
  "use strict";
  var T = {
    en: ["Accessibility", "Accessibility options", "Bigger text", "Biggest text", "High contrast", "Underline links", "Readable font", "Stop animations", "Reset", "Accessibility statement", "Close"],
    he: ["נגישות", "אפשרויות נגישות", "הגדלת טקסט", "הגדלה מרבית", "ניגודיות גבוהה", "הדגשת קישורים", "גופן קריא", "עצירת אנימציות", "איפוס", "הצהרת נגישות", "סגירה"],
    de: ["Barrierefreiheit", "Optionen zur Barrierefreiheit", "Größere Schrift", "Sehr große Schrift", "Hoher Kontrast", "Links unterstreichen", "Lesbare Schrift", "Animationen stoppen", "Zurücksetzen", "Erklärung zur Barrierefreiheit", "Schließen"],
    fr: ["Accessibilité", "Options d'accessibilité", "Texte plus grand", "Texte très grand", "Contraste élevé", "Souligner les liens", "Police lisible", "Arrêter les animations", "Réinitialiser", "Déclaration d'accessibilité", "Fermer"],
    it: ["Accessibilità", "Opzioni di accessibilità", "Testo più grande", "Testo molto grande", "Contrasto elevato", "Sottolinea i link", "Carattere leggibile", "Ferma le animazioni", "Ripristina", "Dichiarazione di accessibilità", "Chiudi"],
    es: ["Accesibilidad", "Opciones de accesibilidad", "Texto más grande", "Texto muy grande", "Alto contraste", "Subrayar enlaces", "Fuente legible", "Detener animaciones", "Restablecer", "Declaración de accesibilidad", "Cerrar"],
    nl: ["Toegankelijkheid", "Toegankelijkheidsopties", "Grotere tekst", "Zeer grote tekst", "Hoog contrast", "Links onderstrepen", "Leesbaar lettertype", "Animaties stoppen", "Herstellen", "Toegankelijkheidsverklaring", "Sluiten"],
    sv: ["Tillgänglighet", "Tillgänglighetsalternativ", "Större text", "Störst text", "Hög kontrast", "Understryk länkar", "Lättläst typsnitt", "Stoppa animationer", "Återställ", "Tillgänglighetsredogörelse", "Stäng"],
    no: ["Tilgjengelighet", "Tilgjengelighetsvalg", "Større tekst", "Størst tekst", "Høy kontrast", "Understrek lenker", "Lettlest skrift", "Stopp animasjoner", "Tilbakestill", "Tilgjengelighetserklæring", "Lukk"],
    da: ["Tilgængelighed", "Tilgængelighedsindstillinger", "Større tekst", "Største tekst", "Høj kontrast", "Understreg links", "Letlæselig skrift", "Stop animationer", "Nulstil", "Tilgængelighedserklæring", "Luk"],
    fi: ["Saavutettavuus", "Saavutettavuusasetukset", "Suurempi teksti", "Suurin teksti", "Suuri kontrasti", "Alleviivaa linkit", "Selkeä fontti", "Pysäytä animaatiot", "Palauta", "Saavutettavuusseloste", "Sulje"],
    pl: ["Dostępność", "Opcje dostępności", "Większy tekst", "Największy tekst", "Wysoki kontrast", "Podkreśl linki", "Czytelna czcionka", "Zatrzymaj animacje", "Resetuj", "Deklaracja dostępności", "Zamknij"],
    cs: ["Přístupnost", "Možnosti přístupnosti", "Větší text", "Největší text", "Vysoký kontrast", "Podtrhnout odkazy", "Čitelné písmo", "Zastavit animace", "Obnovit", "Prohlášení o přístupnosti", "Zavřít"],
    hu: ["Akadálymentesség", "Akadálymentességi beállítások", "Nagyobb szöveg", "Legnagyobb szöveg", "Nagy kontraszt", "Linkek aláhúzása", "Olvasható betűtípus", "Animációk leállítása", "Visszaállítás", "Akadálymentességi nyilatkozat", "Bezárás"],
    el: ["Προσβασιμότητα", "Επιλογές προσβασιμότητας", "Μεγαλύτερο κείμενο", "Πολύ μεγάλο κείμενο", "Υψηλή αντίθεση", "Υπογράμμιση συνδέσμων", "Ευανάγνωστη γραμματοσειρά", "Διακοπή κινήσεων", "Επαναφορά", "Δήλωση προσβασιμότητας", "Κλείσιμο"]
  };
  var lang = (document.documentElement.lang || "en").slice(0, 2);
  var L = T[lang] || T.en;
  var root = document.documentElement;
  var KEY = "rt-a11y";
  var OPTS = ["text1", "text2", "contrast", "links", "font", "still"];
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { state = {}; }
  function apply() {
    OPTS.forEach(function (o) { root.classList.toggle("a11y-" + o, !!state[o]); });
    try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {}
    if (panel) [].forEach.call(panel.querySelectorAll("[data-o]"), function (b) { b.setAttribute("aria-pressed", String(!!state[b.dataset.o])); });
  }

  var css = document.createElement("style");
  css.textContent =
    "html.a11y-text1{zoom:1.15}html.a11y-text2{zoom:1.3}" +
    "html.a11y-contrast body>*:not(.rt-a11y-btn):not(.rt-a11y-panel):not(script):not(style){filter:contrast(1.35)}" +
    "html.a11y-contrast img,html.a11y-contrast video,html.a11y-contrast iframe,html.a11y-contrast .pl-vid,html.a11y-contrast .pl-slides i,html.a11y-contrast [data-bg-photo]{filter:contrast(.7407)}" +
    "html.a11y-links a{text-decoration:underline !important;text-underline-offset:3px}html.a11y-links a:not(.btn):not(.card):not(.tour):not(.area):not(.service):not(.guide-card){outline:1px dashed currentColor;outline-offset:2px}" +
    "html.a11y-font body, html.a11y-font body *{font-family:Arial,Helvetica,sans-serif !important;letter-spacing:.01em;word-spacing:.06em}" +
    "html.a11y-still *,html.a11y-still *::before,html.a11y-still *::after{animation:none !important;transition:none !important;scroll-behavior:auto !important}" +
    ".rt-a11y-btn{position:fixed;z-index:60;left:16px;bottom:24px;width:56px;height:56px;border-radius:50%;border:3px solid #fff;background:#1565D8;color:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 2px #1565D8,0 8px 24px rgba(0,0,0,.45)}.rt-a11y-btn:hover{background:#0F4FB0}" +
    ".rt-a11y-btn:focus-visible{outline:3px solid #E0558E;outline-offset:2px}" +
    ".rt-a11y-panel{position:fixed;z-index:61;left:16px;bottom:88px;width:min(320px,calc(100vw - 32px));background:#fff;color:#13202F;border-radius:18px;box-shadow:0 18px 50px rgba(8,28,50,.3);padding:16px;font:15px/1.4 system-ui,Arial,sans-serif;direction:inherit}" +
    ".rt-a11y-panel[hidden]{display:none}" +
    ".rt-a11y-panel h2{font:700 17px/1.2 system-ui,Arial,sans-serif;margin:0 0 12px;color:#13202F}" +
    ".rt-a11y-grid{display:grid;grid-template-columns:1fr 1fr;gap:8px}" +
    ".rt-a11y-grid button{font:600 14px/1.25 system-ui,Arial,sans-serif;color:#13202F;background:#F1F4F7;border:2px solid #DCE3E8;border-radius:12px;padding:12px 8px;cursor:pointer;text-align:center}" +
    ".rt-a11y-grid button[aria-pressed=true]{background:#0B2A4A;border-color:#0B2A4A;color:#fff}" +
    ".rt-a11y-grid button:focus-visible,.rt-a11y-foot a:focus-visible,.rt-a11y-foot button:focus-visible{outline:3px solid #B8326A;outline-offset:2px}" +
    ".rt-a11y-foot{display:flex;justify-content:space-between;align-items:center;margin-top:12px;gap:8px}" +
    ".rt-a11y-foot a{color:#0B5C8E;font-weight:600}" +
    ".rt-a11y-foot button{font:600 14px system-ui,Arial,sans-serif;background:none;border:0;color:#13202F;text-decoration:underline;cursor:pointer;padding:6px}" +
    "@media (max-width:640px){.rt-a11y-btn{left:8px;bottom:calc(76px + env(safe-area-inset-bottom));width:42px;height:42px;border-width:2px;opacity:.85}.rt-a11y-btn svg{width:26px;height:26px}.rt-a11y-panel{bottom:128px}}";
  document.head.appendChild(css);

  var panel = null;
  function build() {
    var btn = document.createElement("button");
    btn.type = "button"; btn.className = "rt-a11y-btn"; btn.setAttribute("aria-label", L[0]); btn.title = L[0];
    btn.setAttribute("aria-expanded", "false"); btn.setAttribute("aria-controls", "rt-a11y-panel");
    btn.innerHTML = '<svg viewBox="0 0 24 24" width="32" height="32" aria-hidden="true"><circle cx="12" cy="4" r="2" fill="currentColor"/><path fill="currentColor" d="M20 8.5c0 .6-.4 1-1 1.1l-4.6.6V13l1.9 7.4a1 1 0 0 1-1.9.6L12.6 15h-1.2l-1.8 6a1 1 0 0 1-1.9-.6L9.6 13v-2.8L5 9.6a1 1 0 1 1 .2-2l6.8.8 6.8-.8c.6-.1 1.2.4 1.2.9z"/></svg>';
    panel = document.createElement("div");
    panel.id = "rt-a11y-panel"; panel.className = "rt-a11y-panel"; panel.hidden = true;
    panel.setAttribute("role", "dialog"); panel.setAttribute("aria-label", L[1]);
    var stmt = (document.documentElement.dataset.root || (location.pathname.split("/").filter(Boolean).length ? "../".repeat(location.pathname.split("/").filter(Boolean).length) : "")) + (lang === "he" ? "he/accessibility/" : "accessibility/");
    panel.innerHTML = '<h2></h2><div class="rt-a11y-grid"></div><div class="rt-a11y-foot"><a></a><button type="button"></button></div>';
    panel.querySelector("h2").textContent = L[1];
    var grid = panel.querySelector(".rt-a11y-grid");
    [["text1", 2], ["text2", 3], ["contrast", 4], ["links", 5], ["font", 6], ["still", 7]].forEach(function (o) {
      var b = document.createElement("button"); b.type = "button"; b.dataset.o = o[0]; b.textContent = L[o[1]];
      b.addEventListener("click", function () {
        state[o[0]] = !state[o[0]];
        if (o[0] === "text1" && state.text1) state.text2 = false;
        if (o[0] === "text2" && state.text2) state.text1 = false;
        apply();
      });
      grid.appendChild(b);
    });
    var a = panel.querySelector(".rt-a11y-foot a"); a.href = stmt; a.textContent = L[9];
    var reset = panel.querySelector(".rt-a11y-foot button"); reset.textContent = L[8];
    reset.addEventListener("click", function () { state = {}; apply(); });
    function open(v) {
      panel.hidden = !v; btn.setAttribute("aria-expanded", String(v));
      if (v) panel.querySelector("button").focus();
    }
    btn.addEventListener("click", function () { open(panel.hidden); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !panel.hidden) { open(false); btn.focus(); } });
    document.addEventListener("click", function (e) { if (!panel.hidden && !panel.contains(e.target) && !btn.contains(e.target)) open(false); });
    document.body.appendChild(btn); document.body.appendChild(panel);
    apply();
  }
  apply();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();

(function(){if(document.getElementById("nk-js"))return;var s=document.currentScript||document.querySelector("script[src*=\"a11y.js\"]");var n=document.createElement("script");n.id="nk-js";n.src=s&&s.src?new URL("nikos.js?v=4",s.src).href:"/nikos.js?v=4";n.async=false;n.onerror=function(){document.documentElement.setAttribute("data-nikos-error",n.src)};(document.head||document.documentElement).appendChild(n);})();
