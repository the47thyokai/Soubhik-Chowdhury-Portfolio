// EYKONYX admin control room — front-end only.
// Loads the JSON ledgers, lets admin rename/remove teams, then EXPORTS the updated JSON.
// Static hosting can't write files, so "Export" downloads the new file; commit it to the repo
// and GitHub auto-deploys it. (Real auth + direct writes come with the later backend.)
const A = {
  tours: null, scrims: null,
  load() {
    fetch("data/tournaments/index.json").then(r => r.json()).then(d => { this.tours = d; this.renderTours(); }).catch(() => this.msg("Could not load tournaments JSON."));
    fetch("data/scrims/index.json").then(r => r.json()).then(d => { this.scrims = d; this.renderScrims(); }).catch(() => {});
  },
  msg(t) { const el = document.querySelector("[data-admin-msg]"); if (el) el.innerHTML = `<p style="color:#FF6B7A">${t}</p>`; },
  // ---------- tournaments ----------
  renderTours() {
    const box = document.querySelector("[data-admin-tours]"); if (!box || !this.tours) return;
    box.innerHTML = this.tours.tournaments.map((t, i) => {
      const rows = (t.standings || []).map((s, j) => `
        <div class="ad-row"><input data-t="${i}" data-f="team" data-j="${j}" value="${s.team}">
        <span class="ad-score">W ${s.won} L ${s.lost} · ${s.points} pts</span>
        <button data-del="t:${i}:${j}" title="Remove team">✕</button></div>`).join("");
      return `<div class="ad-card"><div class="ad-card-h"><b>${t.name}</b><span class="pill ${t.status}">${t.status}</span></div>
        ${rows || '<p class="ad-note">No standings yet — bracket slots live in the raw JSON (seeded matches).</p>'}
        ${rows ? `<button class="btn btn-ghost" data-export="tournaments" style="margin-top:14px">Export tournaments JSON</button>` : ""}</div>`;
    }).join("");
    box.querySelectorAll("[data-del]").forEach(b => b.onclick = () => {
      const [, ti, j] = b.dataset.del.split(":");
      const t = this.tours.tournaments[+ti];
      t.standings.splice(+j, 1);
      this.tours.updated = new Date().toISOString();
      this.renderTours();
    });
    box.querySelectorAll("[data-export]").forEach(b => b.onclick = () => this.export(b.dataset.export));
  },
  // ---------- scrims ----------
  renderScrims() {
    const box = document.querySelector("[data-admin-scrims]"); if (!box || !this.scrims) return;
    const games = this.scrims.days.map((day, di) => day.games.map((g, gi) => `
      <div class="ad-row"><input data-s="${di}" data-g="${gi}" value="${g.vs}">
      <span class="ad-score">${g.status}${g.score ? " · " + g.score : ""}</span>
      <button data-dels="${di}:${gi}" title="Remove game">✕</button></div>`).join("")).join("");
    const week = (this.scrims.rolling_week || []).map((s, j) => `
      <div class="ad-row"><input data-w="${j}" value="${s.team}">
      <span class="ad-score">#${s.rank} · W ${s.won} L ${s.lost}</span>
      <button data-delw="${j}" title="Remove team">✕</button></div>`).join("");
    box.innerHTML = `<div class="ad-card"><div class="ad-card-h"><b>Scrim Schedule (IST)</b></div>${games}
        <button class="btn btn-ghost" data-export="scrims">Export scrims JSON</button></div>
      <div class="ad-card"><div class="ad-card-h"><b>Rolling 7-Day Table</b></div>${week}
        <button class="btn btn-ghost" data-export="scrims">Export scrims JSON</button></div>`;
    box.querySelectorAll("[data-dels]").forEach(b => b.onclick = () => {
      const [di, gi] = b.dataset.dels.split(":");
      this.scrims.days[+di].games.splice(+gi, 1);
      this.scrims.updated = new Date().toISOString();
      this.renderScrims();
    });
    box.querySelectorAll("[data-delw]").forEach(b => b.onclick = () => {
      this.scrims.rolling_week.splice(+b.dataset.delw, 1);
      this.scrims.updated = new Date().toISOString();
      this.renderScrims();
    });
    box.querySelectorAll("[data-export]").forEach(b => b.onclick = () => this.export(b.dataset.export));
  },
  collectTours() {
    document.querySelectorAll("[data-t]").forEach(i => { this.tours.tournaments[+i.dataset.t].standings[+i.dataset.j].team = i.value; });
    return JSON.stringify(this.tours, null, 2);
  },
  collectScrims() {
    document.querySelectorAll("[data-s]").forEach(i => { this.scrims.days[+i.dataset.s].games[+i.dataset.g].vs = i.value; });
    document.querySelectorAll("[data-w]").forEach(i => { this.scrims.rolling_week[+i.dataset.w].team = i.value; });
    return JSON.stringify(this.scrims, null, 2);
  },
  export(which) {
    const blob = new Blob([which === "tournaments" ? this.collectTours() : this.collectScrims()], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = which + "_index.json";
    a.click();
    this.msg("Exported — replace data/" + (which === "tournaments" ? "tournaments" : "scrims") + "/index.json and commit; GitHub auto-deploys it.");
  },
};
document.addEventListener("DOMContentLoaded", () => A.load());
