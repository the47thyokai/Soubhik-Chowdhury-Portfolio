// EYKŌNS SEO + GEO (generative-engine optimization) head layer.
// Include in <head> of every page. Runs on DOMContentLoaded so it can read
// data-page / data-base from <body>; overwrites the static <title>/<meta>
// (kept for no-JS crawlers) with richer, page-specific ones, then injects
// Open Graph, canonical, robots and JSON-LD.
(function () {
  document.addEventListener("DOMContentLoaded", function () {
    run();
  });

  function run() {
  var body = document.body;
  var page = body ? (body.dataset.page || "home") : "home";
  var base = body ? (body.dataset.base || "./") : "./";
  var root = base.replace(/\/$/, ""); // e.g. "" or "../"
  var SITE = "https://eyekonyx.com";
  var ABS = function (rel) { return SITE + "/" + rel.replace(/^\.\//, ""); };

  var T = {
    home:      ["Eyekonyx — Live Esports News, Tournaments & EYKŌNS Club",
                 "Eyekonyx is a competitive esports club. Live curated esports news, transparent tournament brackets, scrims ledger, and the EYKŌNS community. Build your identity."],
    about:     ["About Eyekonyx — Mission, Vision & Operating Timeline",
                 "Since 2018: the Eyekonyx club mission, EYKŌNS vision, and the path to the April 2027 official program."],
    eykons:    ["EYKŌNS — The Eyekonyx Tribe",
                 "EYKŌNS are the Eyekonyx community. What the tribe is, how you fit in, and how to join."],
    "eykons-join": ["Join EYKŌNS — Eyekonyx Application",
                 "Apply to the EYKŌNS club. Roster, streamer and backline seats open from the April 2027 program."],
    team:      ["Eyekonyx Team — Players, Streamers, Admins & Backline",
                 "The full Eyekonyx operating crew: players, streamers, admins and backline."],
    "team-players": ["Eyekonyx Players", "Eyekonyx roster — active competitive players."],
    "team-streamers": ["Eyekonyx Streamers", "Eyekonyx streamers — the club's content voices."],
    "team-admins": ["Eyekonyx Admins", "Eyekonyx administration and operations."],
    "team-backline": ["Eyekonyx Backline — Coaches & Analysts", "Eyekonyx backline: coaching and analysis staff."],
    tournaments: ["Eyekonyx Tournaments — Live Brackets & Standings",
                 "Transparent tournament brackets: single elim, double elim and round-robin leagues. Admin-controlled."],
    scrims:    ["Eyekonyx Scrims — Daily Schedule & Points Ledger",
                 "Eyekonyx scrim schedule and rolling 7-day points ledger, in IST."],
    contact:   ["Contact Eyekonyx",
                 "Reach the Eyekonyx club, partner desk, or Exochronic Management LLP."],
    admin:     ["Eyekonyx Admin", "Restricted Eyekonyx admin area."],
    default:   ["Eyekonyx — Build Your Identity",
                 "Eyekonyx esports club: live news, tournaments and the EYKŌNS community."]
  };
  var t = T[page] || T.default;

  var head = document.head;
  function add(tag, attrs) {
    var el = document.createElement(tag);
    for (var k in attrs) el.setAttribute(k, attrs[k]);
    return el;
  }
  head.appendChild(add("title", { textContent: "" }));
  head.lastChild.textContent = t[0];
  head.appendChild(add("meta", { name: "description", content: t[1] }));
  head.appendChild(add("meta", { name: "robots", content: "index,follow,max-image-preview:large" }));
  head.appendChild(add("meta", { name: "author", content: "Eyekonyx" }));
  head.appendChild(add("link", { rel: "canonical", href: ABS(page === "home" ? "index.html" : (page.indexOf("team-") === 0 ? "team/" + page.replace("team-", "") + ".html" : page === "eykons" ? "eykons/what.html" : page === "eykons-join" ? "eykons/join.html" : page + ".html")) }));
  // Open Graph
  head.appendChild(add("meta", { property: "og:type", content: "website" }));
  head.appendChild(add("meta", { property: "og:site_name", content: "Eyekonyx" }));
  head.appendChild(add("meta", { property: "og:title", content: t[0] }));
  head.appendChild(add("meta", { property: "og:description", content: t[1] }));
  head.appendChild(add("meta", { property: "og:url", content: ABS(page === "home" ? "index.html" : page + ".html") }));
  head.appendChild(add("meta", { property: "og:image", content: SITE + "/assets/img/og-card.png" }));
  // Twitter
  head.appendChild(add("meta", { name: "twitter:card", content: "summary_large_image" }));
  head.appendChild(add("meta", { name: "twitter:title", content: t[0] }));
  head.appendChild(add("meta", { name: "twitter:description", content: t[1] }));
  head.appendChild(add("meta", { name: "twitter:site", content: "@eyekonyx" }));

  // JSON-LD: Organization + WebSite
  var ld = {
    "@context": "https://schema.org",
    "@graph": [
      { "@type": "Organization", "name": "Eyekonyx", "url": SITE,
        "slogan": "Build Your Identity", "parentOrganization": { "@type": "Organization", "name": "Exochronic Management LLP" },
        "foundingDate": "2018", "description": t[1] },
      { "@type": "WebSite", "name": "Eyekonyx", "url": SITE, "inLanguage": "en" }
    ]
  };
  if (page === "tournaments") {
    ld["@graph"].push({ "@type": "Event", "name": "Eyekonyx Tournaments", "url": SITE + "/tournaments.html",
      "description": "Transparent tournament brackets and standings for Eyekonyx.", "organizer": { "@type": "Organization", "name": "Eyekonyx" } });
  }
  var s = document.createElement("script");
  s.type = "application/ld+json";
  s.text = JSON.stringify(ld);
  head.appendChild(s);
  } // end run()
})();
