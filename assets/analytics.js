/* GA4 for latinlinkmedical.com, consent-gated (14 Dec 2026).
   Default: denied. Nothing from Google loads and no GA cookies are set until the visitor clicks Accept.
   Choice is stored in localStorage key "ll-consent" ("granted" | "denied"), not in a cookie.
   Events must not include names, emails or message text. GoatCounter (cookieless) is separate and unchanged. */
window.LL_GA_ID = "G-4D92P6MFMB";
(function () {
  var KEY = "ll-consent", id = window.LL_GA_ID, d = document, banner = null, loaded = false;
  function get() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function set(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  function loadGA() {
    if (loaded || !/^G-[A-Z0-9]+$/.test(id)) return;
    loaded = true;
    window["ga-disable-" + id] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("consent", "default", { analytics_storage: "granted", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied" });
    window.gtag("js", new Date());
    window.gtag("config", id, { anonymize_ip: true, allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = d.createElement("script"); s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(id);
    d.head.appendChild(s);
  }
  function clearGA() {
    window["ga-disable-" + id] = true;
    if (window.gtag) { try { window.gtag("consent", "update", { analytics_storage: "denied" }); } catch (e) {} }
    var host = location.hostname, parts = host.split("."), domains = ["", host, "." + host];
    if (parts.length > 2) domains.push("." + parts.slice(-2).join("."));
    d.cookie.split(";").forEach(function (c) {
      var n = c.split("=")[0].trim();
      if (!/^_ga/.test(n) && n !== "_gid" && n !== "_gat") return;
      domains.forEach(function (dm) { d.cookie = n + "=; Max-Age=0; path=/" + (dm ? "; domain=" + dm : ""); });
    });
  }
  function root() { var l = d.querySelector('link[rel="canonical"]'); return "/"; }
  function close() { if (banner) banner.hidden = true; }
  function choose(v) {
    set(v); close();
    if (v === "granted") loadGA(); else { var was = loaded; clearGA(); if (was) { /* stop GA for the rest of this page view */ } }
  }
  function build() {
    banner = d.createElement("section");
    banner.className = "ll-consent"; banner.setAttribute("role", "region");
    banner.setAttribute("aria-label", "Cookie consent"); banner.setAttribute("aria-describedby", "ll-consent-t");
    banner.innerHTML = '<p id="ll-consent-t">We use Google Analytics cookies only if you accept, to see how the site is used. <a href="/privacy/#cookies">Privacy notice</a></p>' +
      '<div class="ll-consent-b"><button type="button" data-v="granted">Accept</button><button type="button" data-v="denied">Reject</button></div>';
    banner.addEventListener("click", function (e) { var b = e.target.closest && e.target.closest("button[data-v]"); if (b) choose(b.getAttribute("data-v")); });
    banner.addEventListener("keydown", function (e) { if (e.key === "Escape" && get()) close(); });
    d.body.appendChild(banner);
  }
  function open(focus) { if (!banner) build(); banner.hidden = false; if (focus) { var b = banner.querySelector("button"); if (b) b.focus(); } }
  window.llConsentOpen = function () { open(true); };
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-cookie-settings]");
    if (a) { e.preventDefault(); open(true); }
  });
  var c = get();
  if (c === "granted") loadGA();
  function init() { if (c !== "granted" && c !== "denied") open(false); }
  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", init); else init();
})();
