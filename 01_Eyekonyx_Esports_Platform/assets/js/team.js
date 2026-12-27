// Team placeholder data — operator to supply real bios later
const TEAM = {
  players: [
    { role: "players", name: "Slot A", tag: "Main", bio: "Roster slot — bio arrives with the program launch." },
    { role: "players", name: "Slot B", tag: "Main", bio: "Roster slot — bio arrives with the program launch." },
    { role: "players", name: "Slot C", tag: "Flex", bio: "Roster slot — bio arrives with the program launch." }
  ],
  streamers: [
    { role: "streamers", name: "Slot A", tag: "Stream", bio: "Broadcast slot — streamer bio to be added." },
    { role: "streamers", name: "Slot B", tag: "Stream", bio: "Broadcast slot — streamer bio to be added." }
  ],
  admins: [
    { role: "admins", name: "S. Chowdhury", tag: "Founder", bio: "Founder of Eyekonyx and operator of Exochronic Management LLP. Runs the club and its programs end to end." },
    { role: "admins", name: "Slot B", tag: "Ops", bio: "Operations slot — admin bio to be added." }
  ],
  backline: [
    { role: "backline", name: "Slot A", tag: "Coach", bio: "Coach slot — backline bio to be added." },
    { role: "backline", name: "Slot B", tag: "Analyst", bio: "Analyst slot — backline bio to be added." }
  ]
};

const grid = document.querySelector("[data-role-grid]");
const roles = document.body.dataset.role ? [document.body.dataset.role] : ["players", "streamers", "admins", "backline"];
const labels = { players: "Player", streamers: "Streamer", admins: "Admin", backline: "Backline" };
const active = document.querySelector("[data-team-filter] button.on");
const filter = active ? active.dataset.filter : "all";

function card(p) {
  return `<div class="person ${/Slot/.test(p.name) ? "tbd" : ""}" data-role="${p.role}">
    <span class="tag">${p.tag}</span>
    <div class="avatar">${p.name.split(" ").map(x => x[0]).join("").slice(0, 2)}</div>
    <div class="role">${labels[p.role]}</div>
    <h3>${p.name}</h3>
    <p>${p.bio}</p>
  </div>`;
}
if (grid) {
  grid.innerHTML = roles.flatMap(r => TEAM[r]).filter(p => filter === "all" || p.role === filter).map(card).join("");
}
// apply filter on sub-pages too (only "all" default)
document.querySelectorAll("[data-team-filter] button").forEach(b => b.addEventListener("click", () => {
  document.querySelectorAll("[data-team-filter] button").forEach(x => x.classList.remove("on"));
  b.classList.add("on");
  const f = b.dataset.filter;
  document.querySelectorAll("[data-role-grid] .person").forEach(p => {
    p.style.display = (f === "all" || p.dataset.role === f) ? "" : "none";
  });
}));
