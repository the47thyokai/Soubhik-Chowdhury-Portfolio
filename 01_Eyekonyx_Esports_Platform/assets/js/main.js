// EYKONYX home + shared data interactions
const $ = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const NEWS_BASE = (() => { const b = document.body.dataset.base || "./"; return b === "./" ? "" : "../"; })();

// ---------- branded news image (SVG tile: source tag + headline, club palette) ----------
const TILE_COLORS = { "VLR": "#ED1B2F", "DOTCOMX": "#2E86DE", "LIQUIPEDIA": "#1BCE79", "EYKONYX": "#E8B84B" };
function newsTile(n) {
  const color = TILE_COLORS[n.source] || "#78C0D8";
  const lines = wrapText(n.title, 22, 3);
  const txt = lines.map((l, i) =>
    `<tspan x="24" dy="${i ? 26 : 0}">${esc(l)}</tspan>`).join("");
  return `data:image/svg+xml;utf8,` + encodeURIComponent(
`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360">
  <rect width="640" height="360" fill="#0A1628"/>
  <rect width="640" height="360" fill="url(#g)"/>
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="${color}" stop-opacity=".35"/>
    <stop offset="1" stop-color="#0A1628" stop-opacity=".9"/>
  </linearGradient></defs>
  <rect x="0" y="0" width="640" height="6" fill="${color}"/>
  <text x="24" y="64" font-family="Arial Black, sans-serif" font-size="30" fill="${color}" letter-spacing="2">${esc(n.tag || n.source)}</text>
  <text x="590" y="64" text-anchor="end" font-family="Arial, sans-serif" font-size="18" fill="#F5F5F5" opacity=".7">via ${esc(n.source)}</text>
  <text x="24" y="130" font-family="Arial Black, sans-serif" font-size="24" fill="#F5F5F5">${txt}</text>
  <rect x="24" y="300" width="46" height="4" fill="${color}"/>
  <text x="80" y="306" font-family="Arial, sans-serif" font-size="15" fill="#F5F5F5" opacity=".6">EYKONYX · CURATED</text>
</svg>`);
}
function wrapText(t, n, maxLines) {
  const words = (t || "").split(" "); const out = []; let line = "";
  words.forEach(w => {
    if ((line + " " + w).trim().length > n) { if (out.length < maxLines - 1) { out.push(line.trim()); line = w; } }
    else line = line ? line + " " + w : w;
  });
  out.push(line.trim());
  const lines = out.slice(0, maxLines);
  if (out.length > maxLines) lines[maxLines - 1] = lines[maxLines - 1] + "…";
  return lines;
}
const esc = s => (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");

// ---------- news panel ----------
function newsCard(n, feature) {
  const imgSrc = n.image_url ? NEWS_BASE + n.image_url : newsTile(n);
  const fallback = newsTile(n);
  return `<article class="${feature ? "news-feature" : "news-card"}">
    <img class="news-img" src="${esc(imgSrc)}" onerror="this.onerror=null;this.src='${fallback}'" alt="${esc(n.title)} — ${esc(n.source)}" loading="lazy">
    <div class="news-tag"><span>${esc(n.tag || n.source)}</span><span class="src">${esc(n.source)} · ${relTime(n.published)}</span></div>
    <h3><a href="${n.url}" target="_blank" rel="noopener" referrerpolicy="no-referrer">${esc(n.title)}</a></h3>
    <p>${esc(n.snippet || "")}</p>
    <a href="${n.url}" target="_blank" rel="noopener" referrerpolicy="no-referrer">READ AT SOURCE &rarr;</a>
  </article>`;
}
function relTime(pub) {
  if (!pub) return "today";
  const d = new Date(pub); if (isNaN(d)) return "today";
  const h = Math.floor((Date.now() - d.getTime()) / 3.6e6);
  if (h < 1) return "just in"; if (h < 24) return h + "h ago";
  return Math.floor(h / 24) + "d ago";
}
let FEATURE_ROT = 0, FEAT_TIMER = null;
function renderNews(items) {
  const grid = $("[data-news]"); if (!grid) return;
  const list = grid.querySelector(".list");
  const tick = $("[data-tick]");
  if (!items || !items.length) {
    const featBox = grid.querySelector(".news-feature");
    if (featBox) featBox.outerHTML = `<div class="news-feature"><p style="color:var(--text-dim)">Fresh headlines land here — the world is quiet for now.</p></div>`;
    if (list) list.innerHTML = "";
    if (tick) tick.innerHTML = `<span><b>EYKONYX</b> The world is quiet — next refresh in 30 minutes.</span>`.repeat(2);
    return;
  }
  let featEl = grid.querySelector(".news-feature");
  const featureAt = i => {
    const wrap = document.createElement("div");
    wrap.innerHTML = newsCard(items[i % items.length], true);
    const art = wrap.firstElementChild;
    art.classList.add("feat-anim");
    if (featEl && featEl.parentNode) featEl.replaceWith(art);
    featEl = art; featEl.title = "Click to cycle headlines";
  };
  featureAt(0);
  featEl.addEventListener("click", e => {
    if (e.target.closest("a")) return; // let links work
    FEATURE_ROT = (FEATURE_ROT + 1) % items.length; featureAt(FEATURE_ROT); restartFeatTimer(items);
  });
  restartFeatTimer(items);
  if (list) list.innerHTML = items.slice(1, 6).map(n => newsCard(n)).join("");
  if (tick) tick.innerHTML = items.map(n => `<span><b>${esc(n.source)}</b> ${esc(n.title)}</span>`).join("").repeat(2);
}
function restartFeatTimer(items) {
  clearInterval(FEAT_TIMER);
  if (items && items.length > 1) FEAT_TIMER = setInterval(() => { FEATURE_ROT = (FEATURE_ROT + 1) % items.length; featureAt(FEATURE_ROT); }, 9000);
}

// ---------- "Happening Now" strip (socials + live, from live.status.json) ----------
function renderHappening(d) {
  const box = $("[data-happening]"); if (!box || !d) return;
  const rows = [];
  (d.live_streams || []).forEach(s => rows.push(
    `<a class="hap-row live" href="${s.url}" target="_blank" rel="noopener">
       <i class="pulse"></i><b>LIVE</b> ${esc(s.handle)} is streaming ${esc(s.title || "")}
       ${s.viewers ? `<span class="hap-meta">${s.viewers} watching</span>` : ""}</a>`));
  (d.socials || []).forEach(s => rows.push(
    `<a class="hap-row" href="${s.url}" target="_blank" rel="noopener">
       <span class="hap-ico">${esc(s.platform.toUpperCase()).slice(0, 2)}</span>
       <b>@${esc(s.handle)}</b> ${s.placeholder ? '<span class="hap-meta">link soon</span>' : ''}</a>`));
  if (!rows.length) rows.push('<div class="hap-row muted">Socials & live status land here — admin adds the official handles in site.config.json.</div>');
  box.innerHTML = rows.join("");
}

// ---------- load news + live status (auto-refresh every 30 min) ----------
function loadHomeData() {
  fetch(NEWS_BASE + "data/news.json").then(r => r.json())
    .then(d => d && d.items && d.items.length ? renderNews(d.items) : renderNews([]))
    .catch(() => {});
  fetch(NEWS_BASE + "data/live.status.json").then(r => r.json()).then(renderHappening).catch(() => {});
}
if ($("[data-news]") || $("[data-happening]")) {
  loadHomeData();
  setInterval(loadHomeData, 30 * 60 * 1000); // 30-min auto refresh
}

// ---------- tournaments + scrims (data-driven, admin-controlled JSON) ----------
function loadTournamentData() {
  const t = $("[data-tournaments-view]"), s = $("[data-scrims-view]");
  if (t) fetch(NEWS_BASE + "data/tournaments/index.json").then(r => r.json()).then(renderTournaments).catch(() => {});
  if (s) fetch(NEWS_BASE + "data/scrims/index.json").then(r => r.json()).then(renderScrims).catch(() => {});
}
function rrTable(rows) {
  return `<div class="tbl-wrap"><table class="t"><thead>
    <tr><th class="pos">#</th><th>Team</th><th>P</th><th>W</th><th>L</th><th>GD</th><th>PTS</th><th>Status</th></tr></thead>
    <tbody>${rows.map((r, i) => `<tr class="${i < 2 ? "qual" : i >= rows.length - 1 && rows.length > 3 ? "elim" : ""}"><td class="pos">${i + 1}</td><td>${esc(r.team)}</td><td>${r.played ?? r.games ?? "-"}</td><td>${r.won}</td><td>${r.lost}</td><td>${r.diff > 0 ? "+" + r.diff : r.diff}</td><td>${r.points ?? r.won * 3}</td><td>${i < 2 ? "Qualifier" : i >= rows.length - 1 && rows.length > 3 ? "Eliminated" : "—"}</td></tr>`).join("")}</tbody></table></div>`;
}
function match(m, final) {
  return `<div class="match ${final ? "final" : ""}">
    <div class="team-row ${m.winner === "top" ? "win" : ""}"><span><span class="seed">${m.seed ?? "—"}</span>${esc(m.top || "TBD")}</span><span class="score">${m.top_score ?? "–"}</span></div>
    <div class="team-row ${m.winner === "bottom" ? "win" : ""}"><span>${esc(m.bottom || "TBD")}</span><span class="score">${m.bottom_score ?? "–"}</span></div></div>`;
}
function singleBracket(b) {
  const col = (label, key) => `<div><div class="round-label">${label}</div>${(b[key] || []).map(m => match(m, key === "f")).join("")}</div>`;
  return `<div class="bracket">${col("Quarterfinals", "qf")}${col("Semifinals", "sf")}${col("Final", "f")}</div>`;
}
function doubleBracket(b) {
  const up = (b.upper || []).map(m => match(m)).join("");
  const lo = (b.lower || []).map(m => match(m)).join("");
  const c = b.champ || {};
  return `<div class="dd-bracket"><div class="upper">
      <div class="round-label">Upper Bracket · Win Side</div>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px">${up}</div>
      <div class="round-label" style="margin-top:34px">Lower Bracket · Do-or-Die</div>
      ${lo || '<div class="match"><div class="team-row"><span>TBD</span><span class="score">–</span></div><div class="team-row"><span>TBD</span><span class="score">–</span></div></div>'}
    </div>
    <div class="champ-card"><div class="k">Championship</div><div class="name">Grand Final</div>
    <div class="match" style="max-width:340px"><div class="team-row"><span>${esc(c.top || "UB Winner")}</span></div><div class="team-row"><span>${esc(c.bottom || "LB Winner")}</span></div></div>
    </div></div>`;
}
function renderTournaments(d) {
  const box = $("[data-tournaments-view]"); if (!box || !d) return;
  const list = d.tournaments || [];
  if (!list.length) { box.innerHTML = `<p style="color:var(--text-dim)">No tournaments yet — admin publishes them here.</p>`; return; }
  const view = i => {
    const t = list[i];
    const body = t.standings ? rrTable(t.standings)
      : t.format === "double" ? doubleBracket(t.bracket || {})
      : singleBracket(t.bracket || {});
    box.innerHTML = `<div class="bracket-tabs">${list.map((x, j) =>
        `<button class="${j === i ? "on" : ""}" data-tn="${j}">${esc(x.name)}</button>`).join("")}</div>
      <div class="t-meta"><span class="pill ${t.status}">${esc(t.status)}</span> <span class="pill">${esc(t.game || "")}</span> <span class="pill">${(esc(t.format || "").toUpperCase()).replace("RR", "ROUND ROBIN")}</span>
        ${t.start ? `<span class="pill">${new Date(t.start).toLocaleDateString("en-GB", { day: "2-digit", month: "short", year: "numeric" })}</span>` : ""}</div>
      <div class="fmt-explain">${esc((d.formats_explainer || {})[t.format] || "")}</div>
      <div class="standings-view">${body}</div>`;
    box.querySelectorAll(".bracket-tabs button").forEach(b => b.onclick = () => view(+b.dataset.tn));
  };
  view(0);
}
function renderScrims(d) {
  const box = $("[data-scrims-view]"); if (!box || !d) return;
  const days = (d.days || []).map(day => `<div class="scrim-day"><div class="d-label"><b>${esc(day.day)}</b> <span>${esc(day.date || "")}</span></div>
    ${day.games.map(g => `<div class="scrim-game"><span class="g-time">${esc(g.time)}</span><span>${esc(g.vs)}</span>
      ${g.score ? `<span class="g-score">${esc(g.score)}</span>` : ""}
      <span class="pill ${g.status}">${g.status}</span></div>`).join("")}</div>`).join("");
  box.innerHTML = `<div class="scrim-week">${days}</div><h3 class="sub-h">7-Day Scrims Points</h3>${rrTable(d.rolling_week || [])}`;
}
loadTournamentData();

// ---------- contact / join forms (front-end only) ----------
$$("form[data-stub]").forEach(f => f.addEventListener("submit", e => {
  e.preventDefault();
  const n = f.querySelector("input[name='name'], input[name='handle']");
  const msg = f.querySelector("[data-msg]");
  if (msg) msg.innerHTML = `<span class="pill done">Received</span> &nbsp;Front-end only — submissions go live when the backend connects. ${n && n.value ? esc(n.value) + ", you're first in line." : ""}`;
}));
