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
