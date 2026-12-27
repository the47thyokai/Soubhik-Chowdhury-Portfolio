// EYKONYX shared layout — injects banner + footer on every page
(function () {
  const base = document.body.dataset.base || "./";
  const page = document.body.dataset.page || "";
  const up = base === "./" ? "" : "../"; // root pages vs one-level-deep (eykons/, team/)
  const P = up; // path prefix to site root

  const nav = `
    <nav class="nav" id="site-nav">
      <a href="${base}index.html" data-key="home">Home</a>
      <a href="${P}about.html" data-key="about">About Us</a>
      <div class="dd">
        <a href="${P}eykons/what.html" data-key="eykons">EYKŌNS</a>
        <div class="menu">
          <a href="${P}eykons/what.html" data-key="eykons-what">What Are EYKŌNS</a>
          <a href="${P}eykons/join.html" data-key="eykons-join">Join Us</a>
        </div>
      </div>
      <div class="dd">
        <a href="${P}team/index.html" data-key="team">Team</a>
        <div class="menu">
          <a href="${P}team/index.html" data-key="team-index">Everyone</a>
          <a href="${P}team/players.html" data-key="team-players">Players</a>
          <a href="${P}team/streamers.html" data-key="team-streamers">Streamers</a>
          <a href="${P}team/admins.html" data-key="team-admins">Admins</a>
          <a href="${P}team/backline.html" data-key="team-backline">Backline</a>
        </div>
      </div>
      <a href="${P}tournaments.html" data-key="tournaments">Tournaments</a>
      <a href="${P}scrims.html" data-key="scrims">Scrims</a>
      <a href="${P}contact.html" data-key="contact">Contact</a>
    </nav>`;

  const banner = document.createElement("header");
  banner.className = "banner";
  banner.innerHTML = `
    <div class="banner-inner">
      <a class="brand" href="${base}index.html">
        <span class="mark">EYK<b>ONYX</b></span>
        <span class="est">Est.<br>2026</span>
      </a>
      ${nav}
      <div class="banner-right">
        <span class="live-dot"><i></i>LIVE</span>
        <a class="socials-link" style="display:contents">
        <span class="socials">
          <a href="#" title="Twitch">TW</a>
          <a href="#" title="YouTube">YT</a>
          <a href="#" title="X">X</a>
          <a href="#" title="Instagram">IG</a>
        </span>
        </a>
        <a class="btn-join" href="${P}eykons/join.html">Join EYKŌNS</a>
        <button class="burger" aria-label="Menu">&#9776;</button>
      </div>
    </div>`;
  document.body.insertBefore(banner, document.body.firstChild);

  // active nav highlighting
  banner.querySelectorAll(".nav [data-key]").forEach(a => {
    if (a.dataset.key === page) a.classList.add("active");
  });
  if (document.body.dataset.live === "true") {
    const l = banner.querySelector(".live-dot"); if (l) l.classList.add("on");
  }

  const burger = banner.querySelector(".burger");
  if (burger) burger.onclick = () => banner.classList.toggle("mobile-open");

  const footer = document.createElement("footer");
  footer.innerHTML = `
    <div class="wrap">
      <div class="foot-grid">
        <div class="foot-brand">
          <div class="mark">EYK<b>ONYX</b></div>
          <p class="tag">Build Your Identity. Esports club of the EYKŌNS — a division of Exochronic Management LLP. Est. 2018. Program launch April 2027.</p>
        </div>
        <div>
          <h5>Segments</h5>
          <a href="${base}index.html">Home</a>
          <a href="${P}about.html">About Us</a>
          <a href="${P}tournaments.html">Tournaments</a>
          <a href="${P}scrims.html">Scrims</a>
          <a href="${P}contact.html">Contact</a>
        </div>
        <div>
          <h5>The Tribe</h5>
          <a href="${P}eykons/what.html">What Are EYKŌNS</a>
          <a href="${P}eykons/join.html">Join Us</a>
          <a href="${P}team/index.html">Team &amp; Roster</a>
        </div>
        <div>
          <h5>Resources</h5>
          <a href="#">Terms of Service</a>
          <a href="#">Privacy Policy</a>
          <a href="${P}admin.html">Admin Login</a>
        </div>
      </div>
      <div class="partners">
        <div class="k">Partners &amp; Sponsors</div>
        <div class="row">
          <span class="logo-slot">Exochronic</span>
          <span class="logo-slot">Partner</span>
          <span class="logo-slot">Partner</span>
          <span class="logo-slot">Partner</span>
          <span class="logo-slot">Partner</span>
        </div>
      </div>
      <div class="foot-bottom">
        <span>&copy; 2026 Exochronic Management LLP. Eyekonyx is an EYKŌNS club. All rights reserved.</span>
        <span>
          <a href="#">Terms</a> &nbsp;&middot;&nbsp; <a href="#">Privacy</a> &nbsp;&middot;&nbsp; <a href="${P}admin.html">Admin</a>
        </span>
      </div>
    </div>`;
  document.body.appendChild(footer);

  // ---- shared shell behavior (runs on every page, incl. team sub-pages) ----
  const $ = s => document.querySelector(s);
  const $$ = s => Array.from(document.querySelectorAll(s));

  addEventListener("scroll", () => banner.classList.toggle("scrolled", scrollY > 40), { passive: true });
  $$(".nav a").forEach(a => a.addEventListener("click", () => banner.classList.remove("mobile-open")));

  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
  }), { threshold: 0.12 });
  $$(".reveal").forEach(el => io.observe(el));
})();
