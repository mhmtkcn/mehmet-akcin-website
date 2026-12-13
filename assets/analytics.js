/* Privacy-conscious audience measurement for the production website only. */
(() => {
  "use strict";
  if (location.hostname !== "mehmet.akcin.net" ||
      navigator.globalPrivacyControl === true ||
      navigator.doNotTrack === "1" || window.doNotTrack === "1") return;
  const base = "https://mhmtkcn.goatcounter.com";
  const script = document.createElement("script");
  script.async = true;
  script.src = "https://gc.zgo.at/count.js";
  script.dataset.goatcounter = base + "/count";
  script.dataset.goatcounterSettings = JSON.stringify({no_events: true});
  document.head.appendChild(script);

  // A few anonymous action totals (no identifiers): which tools get installed and how people get in touch.
  const send = name => {
    if (window.goatcounter && window.goatcounter.count) {
      window.goatcounter.count({path: "event/" + name, title: name, event: true});
    }
  };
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
