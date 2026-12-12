/* =========================================================
   Vinay Sanjay Soni — portfolio behaviour
   Everything degrades: with JS off the page is still complete,
   it just stops refreshing GitHub numbers and replaying the GIF.
   ========================================================= */
(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Sticky topbar shadow ---------- */
  var topbar = document.getElementById("topbar");
  if (topbar) {
    var onScroll = function () {
      topbar.classList.toggle("is-stuck", window.scrollY > 8);
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- Replay the waving mascot ---------- */
  var mascot = document.getElementById("mascot");
  var mascotGif = document.getElementById("mascot-gif");
  if (mascot && mascotGif) {
    mascot.addEventListener("click", function () {
      // Re-requesting the same file restarts a GIF from frame 0.
      var base = mascotGif.src.split("?")[0];
      mascotGif.src = base + "?wave=" + Date.now();
    });
  }

  /* ---------- Scroll reveal ---------- */
  var revealables = document.querySelectorAll(".app-card, .repo, .stack-card, .side-card, .principle-list li, .gh-panel");
  if (!reduceMotion && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-in");
          entry.target.classList.remove("reveal");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    revealables.forEach(function (el) { el.classList.add("reveal"); io.observe(el); });
  }

  /* ---------- Repo filters ---------- */
  var filters = document.querySelectorAll(".filter");
  var repos = document.querySelectorAll(".repo");
  filters.forEach(function (btn) {
    btn.addEventListener("click", function () {
      filters.forEach(function (b) {
        b.classList.remove("is-active");
        b.setAttribute("aria-pressed", "false");
      });
      btn.classList.add("is-active");
      btn.setAttribute("aria-pressed", "true");
      var want = btn.getAttribute("data-filter");
      repos.forEach(function (repo) {
        var tags = (repo.getAttribute("data-tags") || "").split(/\s+/);
        var show = want === "all" || tags.indexOf(want) !== -1;
        repo.classList.toggle("is-hidden", !show);
      });
    });
  });

  /* ---------- Year ---------- */
  var year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  /* ---------- Click-to-copy (long-press free) ---------- */
  document.querySelectorAll("[data-copy]").forEach(function (el) {
    el.addEventListener("click", function () {
      if (navigator.clipboard) navigator.clipboard.writeText(el.getAttribute("data-copy"));
    });
  });

  /* =========================================================
     GitHub: render baked data, then refresh from the API
     ========================================================= */
  var OWNER = "VinaySoni-IN";
  var API = "https://api.github.com";
  var LANG_COLORS = {
    TypeScript: "#3178c6", JavaScript: "#f1e05a", HTML: "#e34c26", CSS: "#563d7c",
    Python: "#3572A5", Java: "#b07219", Kotlin: "#A97BFF", PLpgSQL: "#336791",
    Dart: "#00B4AB", Vue: "#41b883", Shell: "#89e051", Go: "#00ADD8", C: "#555555",
    "C++": "#f34b7d", Rust: "#dea584", "C#": "#178600", Ruby: "#701516"
  };
  var TAG_RULES = [
    { tag: "android", match: /capacitor|android|apk|twa|kotlin|bubblewrap/i },
    { tag: "pwa", match: /pwa|manifest|service worker|offline|installable/i },
    { tag: "web", match: /html|web|site|landing|typescript|javascript/i }
  ];

  var note = document.getElementById("gh-note");

  function setNote(text) {
    if (note) note.textContent = text;
  }

  function fmtDate(iso) {
    var d = new Date(iso);
    if (isNaN(d)) return "";
    return d.toLocaleDateString("en-GB", { day: "2-digit", month: "short", year: "numeric" });
  }

  function escapeHtml(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function renderMetrics(user, totals) {
    var set = function (id, value) {
      var el = document.getElementById(id);
      if (el && value != null) el.textContent = String(value);
    };
    set("gh-repos", user && user.public_repos);
    set("gh-events", totals && totals.events);
    set("gh-langs", totals && totals.languages);
  }

  function renderActivity(activity) {
    var heat = document.getElementById("heat");
    if (!heat || !activity || !activity.length) return;
    var max = activity.reduce(function (m, d) { return Math.max(m, d.count); }, 1);
    heat.innerHTML = activity.map(function (d) {
      var level = d.count === 0 ? 0 : Math.min(4, Math.max(1, Math.ceil((d.count / max) * 4)));
      var label = fmtDate(d.date) + " · " + (d.count ? d.count + " public event" + (d.count === 1 ? "" : "s") : "no public activity");
      return '<li class="l' + level + '" title="' + escapeHtml(label) + '"></li>';
    }).join("");
  }

  function aggregateLanguages(repos) {
    var totals = {};
    (repos || []).forEach(function (r) {
      (r.languages || []).forEach(function (l) { totals[l.name] = (totals[l.name] || 0) + l.pct; });
    });
    return Object.keys(totals).map(function (k) { return { name: k, pct: totals[k] }; })
      .sort(function (a, b) { return b.pct - a.pct; })
      .slice(0, 6);
  }

  function renderLanguages(repos) {
    var langs = aggregateLanguages(repos);
    var total = langs.reduce(function (s, l) { return s + l.pct; }, 0) || 1;
    var host = document.getElementById("lang-bars");
    if (!host || !langs.length) return;
    var bar = langs.map(function (l) {
      var w = (l.pct / total) * 100;
      return '<span style="width:' + w.toFixed(2) + '%;background:' + (LANG_COLORS[l.name] || "#6c8095") + '"></span>';
    }).join("");
    var legend = langs.map(function (l) {
      var w = Math.round((l.pct / total) * 100);
      return '<li><i style="background:' + (LANG_COLORS[l.name] || "#6c8095") + '"></i>' +
        escapeHtml(l.name) + " <b>" + w + "%</b></li>";
    }).join("");
    host.innerHTML = '<div class="lang-bar">' + bar + "</div>" +
      '<ul class="lang-legend">' + legend + "</ul>";
  }

  function repoTags(repo) {
    var haystack = [repo.name, repo.description, repo.role, repo.tagline,
      (repo.topics || []).join(" "), (repo.stack || []).join(" ")].join(" ");
    var tags = [];
    TAG_RULES.forEach(function (rule) { if (rule.match.test(haystack)) tags.push(rule.tag); });
    return tags.length ? tags : ["web"];
  }

  function renderRepos(repos) {
    var grid = document.getElementById("repo-grid");
    if (!grid || !repos || !repos.length) return;
    grid.innerHTML = repos.map(function (r) {
      var tags = repoTags(r);
      var badges = tags.map(function (t) {
        var cls = t === "android" ? " badge-android" : "";
        var text = t === "android" ? "Android" : t === "pwa" ? "PWA" : "Web";
        return '<span class="badge' + cls + '">' + text + "</span>";
      }).join("");
      var primary = (r.languages && r.languages[0] && r.languages[0].name) || r.language || "Code";
      var color = LANG_COLORS[primary] || "#6c8095";
      var desc = r.tagline || r.description || "No description yet.";
      var home = r.homepage ? ' · <a href="' + escapeHtml(r.homepage) + '" target="_blank" rel="noopener">live</a>' : "";
      return '<li class="repo is-in" data-tags="' + tags.join(" ") + '" data-name="' + escapeHtml(r.name) + '">' +
        '<div class="repo-top"><h3><a href="' + escapeHtml(r.url) + '" target="_blank" rel="noopener">' +
        escapeHtml(r.name) + "</a></h3><span class=\"repo-badges\">" + badges + "</span></div>" +
        '<p class="repo-desc">' + escapeHtml(desc) + "</p>" +
        '<p class="repo-meta"><span class="lang-dot" style="--c:' + color + '"></span>' +
        escapeHtml(primary) + '<span class="sep">·</span>updated ' +
        escapeHtml(fmtDate(r.updated)) + home + "</p></li>";
    }).join("");

    // Keep the active filter applied to the freshly rendered cards.
    var active = document.querySelector(".filter.is-active");
    if (active) active.click();
  }

  function syncLabel(generated) {
    var el = document.getElementById("gh-sync");
    if (!el) return;
    var time = el.querySelector("time");
    if (generated && time) {
      time.setAttribute("datetime", generated);
      time.textContent = fmtDate(generated);
    }
  }

  function applyPayload(data) {
    if (!data) return;
    renderMetrics(data.user, data.totals);
    renderActivity(data.activity);
    renderLanguages(data.repos);
    renderRepos(data.repos);
    syncLabel(data.generated);
  }

  // 1) Baked snapshot, always available.
  fetch("data/github.json", { cache: "no-store" })
    .then(function (r) { return r.ok ? r.json() : null; })
    .then(function (data) {
      applyPayload(data);
      setNote("");
    })
    .catch(function () { /* markup already has a usable fallback */ });

  // 2) Live refresh from the public API (rate-limited, so it is best-effort).
  function liveRefresh(manual) {
    if (manual) setNote("Asking GitHub…");
    var userReq = fetch(API + "/users/" + OWNER, { headers: { Accept: "application/vnd.github+json" } });
    var repoReq = fetch(API + "/users/" + OWNER + "/repos?per_page=100&sort=pushed", { headers: { Accept: "application/vnd.github+json" } });
    var eventReq = fetch(API + "/users/" + OWNER + "/events/public?per_page=100", { headers: { Accept: "application/vnd.github+json" } });

    return Promise.all([userReq, repoReq, eventReq])
      .then(function (responses) {
        if (!responses.every(function (r) { return r.ok; })) throw new Error("rate limited");
        return Promise.all(responses.map(function (r) { return r.json(); }));
      })
      .then(function (out) {
        var user = out[0], repoList = out[1], events = out[2];

        var counts = {};
        events.forEach(function (e) { var d = e.created_at.slice(0, 10); counts[d] = (counts[d] || 0) + 1; });
        var activity = [];
        for (var i = 27; i >= 0; i--) {
          var day = new Date();
          day.setDate(day.getDate() - i);
          var iso = day.toISOString().slice(0, 10);
          activity.push({ date: iso, count: counts[iso] || 0 });
        }

        var repos = repoList.filter(function (r) { return r.name !== OWNER; }).map(function (r) {
          return {
            name: r.name,
            description: r.description,
            url: r.html_url,
            homepage: r.homepage,
            language: r.language,
            stars: r.stargazers_count,
            topics: r.topics || [],
            updated: r.pushed_at,
            languages: r.language ? [{ name: r.language, pct: 100 }] : []
          };
        });

        renderMetrics(user, { events: events.length, languages: aggregateLanguages(repos).length });
        renderActivity(activity);
        renderLanguages(repos);
        renderRepos(repos);
        syncLabel(new Date().toISOString());
        setNote(manual ? "Synced with GitHub just now." : "");
      })
      .catch(function () {
        setNote(manual
          ? "GitHub rate-limited this browser. The snapshot above is still accurate."
          : "");
      });
  }

  var refreshBtn = document.getElementById("gh-refresh");
  if (refreshBtn) {
    refreshBtn.addEventListener("click", function () { liveRefresh(true); });
  }

  // Only hit the API automatically when the tab is actually visible.
  if (!document.hidden) {
    window.setTimeout(function () { liveRefresh(false); }, 1200);
  }

  /* =========================================================
     PWA: install prompt + service worker
     ========================================================= */
  var deferredPrompt = null;
  var installBtn = document.querySelector(".install-btn");
  var sheet = document.getElementById("install-sheet");
  var accept = document.getElementById("install-accept");
  var dismiss = document.getElementById("install-dismiss");

  window.addEventListener("beforeinstallprompt", function (event) {
    event.preventDefault();
    deferredPrompt = event;
    if (installBtn) installBtn.hidden = false;
    if (sheet && !localStorage.getItem("vs-install-dismissed")) sheet.hidden = false;
  });

  function askToInstall() {
    if (!deferredPrompt) return;
    deferredPrompt.prompt();
    deferredPrompt.userChoice.finally(function () {
      deferredPrompt = null;
      if (installBtn) installBtn.hidden = true;
      if (sheet) sheet.hidden = true;
    });
  }

  if (installBtn) installBtn.addEventListener("click", askToInstall);
  if (accept) accept.addEventListener("click", askToInstall);
  if (dismiss) dismiss.addEventListener("click", function () {
    sheet.hidden = true;
    try { localStorage.setItem("vs-install-dismissed", "1"); } catch (e) {}
  });

  window.addEventListener("appinstalled", function () {
    if (installBtn) installBtn.hidden = true;
    if (sheet) sheet.hidden = true;
  });

  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("sw.js").catch(function () { /* offline extras are optional */ });
    });
  }
})();
