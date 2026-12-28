/* Cookie choice for Google Analytics. GA is only requested after the visitor accepts.
   Text for the notice page is in cookies.html. Raise VERSION when the wording changes, so everyone is asked again. */
(function () {
  "use strict";
  var GA = "G-V5W7SRESBE", SRC = "https://www.googletagmanager.com/gtm.js?id=GTM-N99PFP2L", PAGE = "{L}/cookies", VERSION = "2026-12-28", KEY = "cookie_consent", ID = "cookie-box";
  var MONTHS_6 = 183 * 864e5, T = {
    "en": {"path": "/thegap-framework", "box": "THE GAP Framework would like to use Google Analytics cookies to count visits and see which pages are read. Google Analytics does not load unless you accept. You can change your choice at any time under “Cookie settings” at the bottom of the page.", "ok": "Accept", "no": "Decline", "set": "Cookie settings", "title": "Website privacy and cookies"},
    "zh": {"path": "/thegap-framework/zh-Hant", "box": "THE GAP Framework 想使用 Google Analytics（網站分析）的 Cookie（瀏覽器識別檔），統計瀏覽次數，了解哪些頁面有人看。你按「同意」之前，Google Analytics 不會載入。之後隨時可以在頁面底部的「Cookie 設定」更改。", "ok": "同意", "no": "拒絕", "set": "Cookie 設定", "title": "網站隱私與 Cookie 說明"}
  };
  var doc = document, lang = doc.documentElement.lang, t = T[lang] || T[lang.split("-")[0]] || T.en;

  function read() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY));
      if (c && c.version === VERSION && Date.now() - Date.parse(c.date) < MONTHS_6 && (c.choice === "granted" || c.choice === "denied")) return c.choice;
    } catch (e) {}
    return "";
  }
  function write(choice) {
    try { localStorage.setItem(KEY, JSON.stringify({ choice: choice, date: new Date().toISOString(), version: VERSION })); } catch (e) {}
  }
  function clearCookies() {
    var parts = location.hostname.split("."), names = doc.cookie.split(/;\s*/).map(function (c) { return c.split("=")[0]; });
    names.forEach(function (n) {
      if (!/^_ga(_|$)/.test(n)) return;
      doc.cookie = n + "=; Max-Age=0; path=/";
      for (var i = 0; i < parts.length - 1; i++) doc.cookie = n + "=; Max-Age=0; path=/; domain=" + parts.slice(i).join(".");
    });
  }
  function load() {
    window["ga-disable-" + GA] = false;
    if (window.gtag) return;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    // Only measurement is asked for, so advertising storage stays off.
    window.gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
    window.gtag("js", new Date());
    var s = doc.createElement("script"); s.async = true; s.src = SRC; doc.head.appendChild(s);
  }
  function show(focus) {
    if (doc.getElementById(ID)) return;
    var b = doc.createElement("div");
    b.id = ID; b.setAttribute("role", "dialog"); b.setAttribute("aria-label", t.set); b.tabIndex = -1;
    if (doc.documentElement.dir === "rtl") b.dir = "rtl";
    var p = doc.createElement("p"), a = doc.createElement("a"), row = doc.createElement("div");
    p.textContent = t.box + " "; a.href = PAGE.replace("{L}", t.path); a.textContent = t.title; p.appendChild(a);
    [["denied", t.no], ["granted", t.ok]].forEach(function (x) {
      var k = doc.createElement("button"); k.type = "button"; k.textContent = x[1];
      k.addEventListener("click", function () { choose(x[0]); }); row.appendChild(k);
    });
    b.appendChild(p); b.appendChild(row); doc.body.appendChild(b);
    if (focus) {
      b.focus();
      b.addEventListener("keydown", function (e) { if (e.key === "Escape") b.remove(); });
    }
  }
  function state() {
    var s = doc.getElementById("cookie-state");
    if (s) s.textContent = s.getAttribute(read() === "granted" ? "data-on" : "data-off");
  }
  function choose(choice) {
    var before = read(), b = doc.getElementById(ID);
    write(choice);
    if (b) b.remove();
    if (choice === "granted") {
      load();
      // Record of consent: date (GA's own timestamp) and the version of the wording that was shown.
      if (before !== "granted") window.gtag("event", "cookie_consent", { consent_choice: "granted", consent_version: VERSION });
    } else {
      window["ga-disable-" + GA] = true;
      clearCookies();
      if (window.gtag) { location.reload(); return; }
    }
    state();
  }
  function start() {
    var style = doc.createElement("style"); style.textContent = "#cookie-box{position:fixed;z-index:1100;bottom:max(16px,env(safe-area-inset-bottom));inset-inline-start:16px;width:min(440px,calc(100vw - 32px));max-height:calc(100vh - 32px);overflow:auto;box-sizing:border-box;padding:18px 20px;background:#ffffff;color:#1d2329;border:1px solid #d9dee3;border-radius:6px;box-shadow:0 8px 32px rgba(0,0,0,.28);font-size:15px;line-height:1.6;text-align:start;outline:0}#cookie-box p{margin:0 0 14px;max-width:none;font-size:15px;line-height:1.6;color:#1d2329;font-weight:400}#cookie-box a{color:#1d2329;border:0;text-decoration:underline;text-underline-offset:3px}#cookie-box div{display:grid;grid-template-columns:1fr 1fr;gap:10px}#cookie-box button,.cookie-btn{min-height:44px;padding:8px 14px;border:0;border-radius:6px;background:#2f4f6f;color:#ffffff;font:inherit;font-size:15px;font-weight:600;line-height:1.3;cursor:pointer}#cookie-box button:focus-visible,.cookie-btn:focus-visible{outline:2px solid #2f4f6f;outline-offset:3px}@media(max-width:520px){#cookie-box{inset-inline:0;bottom:0;width:100%;border-radius:0;border-width:1px 0 0;padding-bottom:max(18px,env(safe-area-inset-bottom))}}@media print{#cookie-box{display:none}}"; doc.head.appendChild(style);
    doc.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("[data-cookie-settings]");
      if (a) { e.preventDefault(); show(true); }
    });
    state();
    if (!read()) show(false);
  }

  if (read() === "granted") load(); else clearCookies();
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", start); else start();
})();
