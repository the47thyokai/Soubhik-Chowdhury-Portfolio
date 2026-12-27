# Soubhik Chowdhury — Founder & Operator

I build AI-native systems that automate complex business workflows and generate institutional-grade intelligence.

## Featured Work

- **[Eyekonyx Esports Platform](01_Eyekonyx_Esports_Platform/)**: A high-performance static site with an automated news ingestion system and a tournament data engine.
- **[AI Automation Engine](02_AI_Automation_Engine/)**: Modular Python systems designed to automate high-volume document and brand asset generation.
- **[Venture Data & Analytics](03_Venture_Data_Analytics/)**: Python-based analytics and export pipelines for investor intelligence.
- **[Ryokai Game Lab](04_Ryokai_Game_Lab/)**: Two zero-dependency browser artifacts that prototype the Ryokai "cognitive decision-audit" thesis as playable games.

---

### 01_Eyekonyx_Esports_Platform

This project is the core frontend for an esports organization. It is a 9-page high-performance static site that:
- **Automated News Ingestion**: Utilizes a Python script to fetch live RSS feeds (VLR, DotComX) and AI-generated graphics.
- **Data-Driven Tournaments**: All tournament structures (single/double/round-robin) are driven by JSON ledgers.
- **Front-end Admin Panel**: A bridge between a local JSON editor and Git-based deployment (GitHub Actions-ready).

**Key Technical Details:**
- Pure vanilla JS/CSS (zero-dependency for high performance).
- SEO/GEO layer (sitemap, robots, llms.txt).
- Automated 30-minute refresh for live news and streamer status.

### 02_AI_Automation_Engine

A suite of modular scripts (Python) used to automate the creation of enterprise-grade documentation.
- **build_comprehensive_bible.py**: A modular system that assembles a 40,000+ word "Brand Bible" from individual chapters using `python-docx`.
- Designed to scale toward 200-page comprehensive documentation without monolithic script failure.

### 03_Venture_Data_Analytics

A system for managing and analyzing large-scale investor databases (10,000+ rows).
- **analyze_investors.py**: Automated deduplication and region-based classification of global investors.
- **export_verified_analysis.py**: Pipeline to verify, clean, and export high-confidence venture capital data for fundraising strategies.
- **Ryokai One-Pager**: (Markdown) A structured investor-facing summary for a Cognitive AI startup.

### 04_Ryokai_Game_Lab

Two single-file, zero-dependency playable artifacts that prototype the Ryokai cognitive decision-audit thesis:
- **[CLUTCH — Decision Reflex Lab](04_Ryokai_Game_Lab/clutch-reflex.html)**: 8 tactical scenarios drawn at random per run; 3-second decision timer; target execution; ends in a decision-audit report (match rate, avg decision/reaction ms, composite 0–100).
- **[AIM AUDIT — 12s Target Reflex](04_Ryokai_Game_Lab/aim-audit.html)**: 12-second target test with time-stamped reaction and accuracy scoring.

Each opens directly in a browser — no build step.

---
### Current Project: RYOKAI (Cognitive AI)
I am currently building **Ryokai**, an AI-native venture that uses cognitive decision-audit AI for a beachhead in esports and defense tech. I have a filed Indian patent for the underlying technology and a 3-pillar revenue model.
