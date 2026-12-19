/* Privacy-conscious audience measurement for the production website only.
   First-party code, no third-party script: page views and a few anonymous action
   totals go to GoatCounter's documented /count endpoint as an image request. */
(() => {
  "use strict";
  if (location.hostname !== "mehmet.akcin.net" ||
      navigator.globalPrivacyControl === true ||
      navigator.doNotTrack === "1" || window.doNotTrack === "1" ||
      navigator.webdriver) return;
  const base = "https://mhmtkcn.goatcounter.com";

  const hit = (path, title, event) => {
    const q = new URLSearchParams({p: path, t: title || "", rnd: Math.random().toString(36).slice(2)});
    if (event) q.set("e", "true");
    else if (document.referrer) {
      try {
        const ref = new URL(document.referrer);
        if (ref.host !== location.host) q.set("r", ref.origin + ref.pathname);
      } catch (e) { /* ignore malformed referrers */ }
    }
    const img = new Image();
    img.referrerPolicy = "no-referrer";
    img.src = base + "/count?" + q.toString();
  };

  hit(location.pathname, document.title, false);

  // A few anonymous action totals (no identifiers): which tools get installed and how people get in touch.
  const send = name => hit("event/" + name, name, true);
  document.addEventListener("click", event => {
    const el = event.target.closest("a, button");
    if (!el) return;
    if (el.matches(".copy")) {
      const code = el.parentNode.querySelector("code");
      send("install-copy/" + (code ? code.textContent.trim().split("/").pop() : "unknown"));
    } else if (el.matches(".navcta")) send("book-time");
    else if (el.matches("#contact a.card")) send("contact/" + (el.querySelector("h3") ? el.querySelector("h3").textContent.trim().toLowerCase().replace(/[^a-z0-9]+/g, "-") : "card"));
    else if (el.href && /github\.com\/mhmtkcn\//.test(el.href)) send("github/" + el.href.split("/")[4]);
  }, true);
  document.addEventListener("submit", event => {
    const form = event.target;
    if (form.closest(".try")) send("try/" + new URL(form.action).host);
  }, true);

  const counter = document.getElementById("site-visits");
  const value = document.getElementById("site-visit-count");
  if (!counter || !value) return;
  fetch(base + "/counter/TOTAL.json", {
    credentials: "omit",
    referrerPolicy: "no-referrer"
  }).then(response => {
    if (!response.ok) throw new Error("Counter unavailable");
    return response.json();
  }).then(data => {
    if (typeof data.count !== "string" || !/^[0-9][0-9,.\s]*$/.test(data.count)) return;
    value.textContent = data.count;
    counter.hidden = false;
  }).catch(() => {
    // Disabled public counters, offline requests and blockers leave no fake count.
  });
})();
