# 04 — Ryokai Game Lab

Two zero-dependency browser artifacts that prototype the **Ryokai thesis**: turning subconscious, reflexive decisions into measurable, auditable data. Each game is a playable "cognitive audit" — the same product idea Ryokai ships for teams, compressed into a single HTML file you can run locally or open directly from GitHub.

## Artifacts

| # | Artifact | What it measures | Play |
|---|----------|------------------|------|
| 01 | [CLUTCH — Decision Reflex Lab](clutch-reflex.html) | Call-matching under 3s decision pressure + execution reaction, ends in a decision-audit report (match rate, avg decision ms, avg reaction ms, composite 0–100) | Open `clutch-reflex.html` in any browser |
| 02 | [AIM AUDIT — 12s Target Reflex](aim-audit.html) | Hit rate, accuracy, per-target reaction time over 12 seconds | Open `aim-audit.html` in any browser |

**Live (GitHub Pages):** [Game Lab index](https://the47thyokai.github.io/Soubhik-Chowdhury-Portfolio/04_Ryokai_Game_Lab/) — the [CLUTCH](https://the47thyokai.github.io/Soubhik-Chowdhury-Portfolio/04_Ryokai_Game_Lab/clutch-reflex.html) and [AIM AUDIT](https://the47thyokai.github.io/Soubhik-Chowdhury-Portfolio/04_Ryokai_Game_Lab/aim-audit.html) URLs.

## Why these exist

- **CLUTCH** mirrors Ryokai's core loop: situation → decision under time pressure → execution → audit. 10 tactical scenarios, 8 drawn at random per run, so no two audits are identical.
- **AIM AUDIT** is the raw reflex layer — every click is time-stamped and scored the way a real cognitive audit scores an individual.
- Both are single-file, no build step, no dependencies. They run from `file://` or any static host (GitHub Pages included).

## Run locally

```
# just open the file in a browser, or serve the folder:
python -m http.server 8000
# then visit http://localhost:8000/clutch-reflex.html
```

---
Built by **Soubhik Chowdhury** — founder of Ryokai (cognitive decision-audit AI, patent filed 17 Feb 2026, IPO Mumbai) & Eyekonyx Esports.
