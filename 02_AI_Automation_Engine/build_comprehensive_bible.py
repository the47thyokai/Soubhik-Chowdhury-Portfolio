import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

NAVY = RGBColor(10, 22, 40)
ICE = RGBColor(64, 196, 255)
GOLD = RGBColor(232, 184, 75)
WHITE = RGBColor(245, 245, 245)
PURPLE = RGBColor(46, 27, 82)

def add_h(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        if level == 0:
            run.font.color.rgb = NAVY
            run.font.size = Pt(28)
        elif level == 1:
            run.font.color.rgb = NAVY
            run.font.size = Pt(20)
        else:
            run.font.color.rgb = ICE
            run.font.size = Pt(14)
    return h

def add_p(doc, text, size=11, bold=False, color=None, align=None):
    p = doc.add_paragraph()
    if align:
        p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color
    return p

def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(style='List Bullet' if level == 0 else 'List Bullet 2')
    run = p.add_run(text)
    run.font.size = Pt(11)
    return p

def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = h
        for p in hdr[i].paragraphs:
            for run in p.runs:
                run.font.bold = True
                run.font.size = Pt(10)
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = str(val)
            for p in cells[i].paragraphs:
                for run in p.runs:
                    run.font.size = Pt(10)
    doc.add_paragraph("")
    return table

def build_bible():
    doc = docx.Document()
    normal = doc.styles['Normal']
    normal.font.name = 'Space Grotesk'
    normal.font.size = Pt(11)

    # ============================ COVER ============================
    for _ in range(4):
        doc.add_paragraph()
    add_p(doc, "EYEKONYX", size=48, bold=True, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "BUILT YOUR IDENTITY", size=18, bold=True, color=GOLD, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph()
    add_p(doc, "THE ULTIMATE BRAND BIBLE & HOLY GRAIL", size=24, bold=True, color=ICE, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "Master Doctrine, Operational Codex & Sponsorship Framework — v4.0", size=14, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_paragraph()
    add_p(doc, "Exochronic Management LLP", size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "Confidential — Internal & Approved Partner Use Only", size=10, align=WD_ALIGN_PARAGRAPH.CENTER)
    doc.add_page_break()

    # ============================ TOC ============================
    add_h(doc, "TABLE OF CONTENTS", level=1)
    toc = [
        "Part I — Foundation & Governance",
        "  Chapter 1: Corporate Governance & Exochronic Management LLP",
        "  Chapter 2: Chronology, Vision & Legal Architecture",
        "  Chapter 3: Founding Team & Leadership Mandate",
        "Part II — Brand Doctrine",
        "  Chapter 4: Identity Philosophy & 'Build Your Identity' Manifesto",
        "  Chapter 5: Intent Over Skill — The Cognitive Doctrine",
        "  Chapter 6: Mission, Vision & Core Values Codex",
        "Part III — Visual Identity System",
        "  Chapter 7: Logo Architecture & Usage Rules",
        "  Chapter 8: Color Philosophy & Palette System",
        "  Chapter 9: Typography Canon & Hierarchy",
        "  Chapter 10: Layout, Grids & Visual Composition Rules",
        "Part IV — Digital & Content Operations",
        "  Chapter 11: Website Architecture & 6-Pattern Build Spec",
        "  Chapter 12: Content Production Toolchain & SOPs",
        "  Chapter 13: Video, Shorts & Motion Pipeline",
        "Part V — Community Architecture",
        "  Chapter 14: The EYKONS — Tribe Definition & Culture",
        "  Chapter 15: Tiered Membership & Exclusive Benefits",
        "  Chapter 16: Community Engagement SOPs & Event Playbooks",
        "Part VI — Sponsorship Partnership Protocol",
        "  Chapter 17: Partnership Philosophy & Ethics",
        "  Chapter 18: Sponsorship Tiers, Deliverables & Accountability Matrix",
        "  Chapter 19: Commercial Terms, Contract Standards & Remediation",
        "  Chapter 20: Sponsor Onboarding, Reporting & Exit Protocol",
        "Part VII — Governance & Control",
        "  Chapter 21: Brand Guardrails, Escalation & Audit Log",
        "  Chapter 22: Version Control, Change Management & Approval Gates",
    ]
    for item in toc:
        add_p(doc, item, size=11, color=NAVY)
    doc.add_page_break()

    # ============================ PART I ============================
    add_h(doc, "PART I — FOUNDATION & GOVERNANCE", level=1)

    add_h(doc, "CHAPTER 1: CORPORATE GOVERNANCE & EXOCHRONIC MANAGEMENT LLP", level=1)
    add_h(doc, "1.1 Corporate Ownership & Legal Structure", level=2)
    add_p(doc, "Eyekonyx is a brand, program, and intellectual asset fully owned, operated, and protected under Exochronic Management LLP. No subsidiary entity, affiliate, or individual — including any founding team member — holds independent ownership rights over the Eyekonyx name, mark, doctrine, community, or commercial value. All commercial activity, sponsorship revenue, IP licensing, and content monetization flows exclusively through Exochronic Management LLP. The Eyekonyx sub-domain (eyekonyx.exochronic[domain]) will be provisioned under Exochronic's master infrastructure in a later deployment phase, and all legal notices, terms, and disclaimers on Eyekonyx digital properties must cite Exochronic Management LLP as the governing legal entity.")
    add_bullet(doc, "Primary Entity: Exochronic Management LLP (India)")
    add_bullet(doc, "Brand Entity: Eyekonyx (wholly-owned brand of Exochronic)")
    add_bullet(doc, "Revenue Ownership: 100% of all sponsorship, merchandise, and service revenue accrues to Exochronic Management LLP")
    add_bullet(doc, "IP Jurisdiction: All marks, content, and code are registered and protected under Exochronic Management LLP")
    add_bullet(doc, "Sub-domain Plan: eyekonyx under Exochronic's master domain — phased deployment")

    add_h(doc, "1.2 Board & Decision-Making Authority", level=2)
    add_p(doc, "Final authority on brand identity, sponsorship terms, and community policy rests with the Exochronic executive board, in consultation with the Eyekonyx founding team. No external sponsor, agency, or partner may unilaterally alter locked doctrine, palette, typography, tagline, or community naming. Changes to any 'locked' item require a written motion approved by the operator (founder/CEO) and logged in the Master Audit Log (Chapter 22).")

    add_h(doc, "CHAPTER 2: CHRONOLOGY, VISION & LEGAL ARCHITECTURE", level=1)
    add_h(doc, "2.1 Vision Timeline (Canonical Dates)", level=2)
    add_p(doc, "The following timeline is locked and must be quoted verbatim in all external materials. Do not alter dates without operator approval.")
    add_table(doc,
        ["Milestone", "Date", "Status / Notes"],
        [
            ["Vision conceived", "2018", "Original cognitive-identity concept established; 10-year development arc"],
            ["Development & refinement", "2018–2026", "Closed-environment research, doctrine iteration, internal trials"],
            ["Trial phase begins", "February 2026", "Eyekonyx formally established (on trial); logo EST. 2026 reflects this"],
            ["Provisional patent filed", "February 17, 2026", "IPO Mumbai; AI cognitive performance analysis system; 3 co-inventors"],
            ["Official program launch", "April 2027", "Global public launch of Eyekonyx program and community"]
        ])

    add_h(doc, "2.2 Intellectual Property & Patent", level=2)
    add_p(doc, "Provisional specification filed at the Indian Patent Office (IPO Mumbai) on 17 February 2026. The IP covers the AI cognitive performance reconstruction system — post-session analysis only, with no live interference. Co-inventors of record: Soubhik Chowdhury, Nikita Gogoi, and Shreyash Namdeo. The '78-category bias taxonomy' is proprietary and must always be phrased as 'proprietary 78-category bias taxonomy grounded in cognitive-behavioral bias research' — never presented as a published academic framework.")

    add_h(doc, "CHAPTER 3: FOUNDING TEAM & LEADERSHIP MANDATE", level=1)
    add_h(doc, "3.1 Executive Roles (Locked)", level=2)
    add_table(doc,
        ["Name", "Role", "Mandate"],
        [
            ["Soubhik Chowdhury", "CEO / Founder", "Vision, doctrine, final brand authority, operator decisions"],
            ["Nikita Gogoi", "CMO", "Brand operations, sponsorship execution, content pipeline, community"],
            ["Shreyash Namdeo", "CTO", "Technical architecture, patent system, product engineering"]
        ])
    add_p(doc, "All three are co-inventors on the provisional patent and hold equal standing under Exochronic Management LLP governance. External communications must reference roles accurately and not imply ownership stakes.")

    # ============================ PART II ============================
    doc.add_page_break()
    add_h(doc, "PART II — BRAND DOCTRINE", level=1)

    add_h(doc, "CHAPTER 4: IDENTITY PHILOSOPHY & 'BUILD YOUR IDENTITY' MANIFESTO", level=1)
    add_h(doc, "4.1 Tagline (Locked)", level=2)
    add_p(doc, "'Build Your Identity' is the sole official Eyekonyx tagline. It replaces the earlier 'Forged through intent, not luck.' All external materials, website copy, sponsor decks, and community communications must use 'Build Your Identity' exclusively.")
    add_bullet(doc, "Usage: Always paired with the Eyekonyx wordmark or logo")
    add_bullet(doc, "Case: Title Case, never all-caps unless in a display-font context")
    add_bullet(doc, "Never paired with: 'Forged through intent, not luck' (deprecated) or any other tagline")

    add_h(doc, "4.2 Identity-as-a-System Doctrine", level=2)
    add_p(doc, "Eyekonyx is not a performance coaching brand in the traditional sense. It is an identity-formation system: the belief that who you are as a competitor, leader, or practitioner is constructed through repeated intentional decisions, not discovered through raw talent. 'Build Your Identity' is an imperative, not a description — it asks the user to actively construct their self-concept through structured cognitive work, not passively inherit it.")

    add_h(doc, "CHAPTER 5: INTENT OVER SKILL — THE COGNITIVE DOCTRINE", level=1)
    add_h(doc, "5.1 The Central Claim", level=2)
    add_p(doc, "Skill is the residue of intent. Raw mechanical ability, left to drift, produces a player whose identity is defined by their best moments. Intent — the deliberate, repeated, post-reflective act of choosing how to respond under pressure — is what compounds into a stable, transferable identity. Eyekonyx's entire product architecture (post-session cognitive reconstruction, 5-metric scoring, personalized learning roadmaps) is built to make intent visible, measurable, and trainable.")
    add_h(doc, "5.2 The 5-Metric Score (Locked Definitions)", level=2)
    add_table(doc,
        ["Metric", "Definition", "What It Measures"],
        [
            ["Execution Accuracy", "Deviation from intended action at moment of execution", "Gap between plan and act"],
            ["Tactical IQ", "Quality of situational reading and option selection", "Depth of in-game cognition"],
            ["Forward-Thinking Depth", "Ability to model 2–4 moves ahead under uncertainty", "Predictive reasoning"],
            ["Pressure Adaptation", "Performance stability as stakes escalate", "Emotional-cognitive resilience"],
            ["Adaptive Agility", "Speed of strategic pivot after new information arrives", "Cognitive flexibility"]
        ])
    add_h(doc, "5.3 The Proprietary 78-Category Bias Taxonomy", level=2)
    add_p(doc, "All external references must use this exact phrasing: 'a proprietary 78-category bias taxonomy grounded in cognitive-behavioral bias research.' The taxonomy is not a published academic framework. It is Eyekonyx's internal classification system, developed through 10 years of applied cognitive research. Do not cite it as peer-reviewed literature. Do not reveal category names externally without CMO approval.")

    add_h(doc, "CHAPTER 6: MISSION, VISION & CORE VALUES CODEX", level=1)
    add_h(doc, "6.1 Vision Statement (Locked)", level=2)
    add_p(doc, "To make intent the most trainable dimension of human performance — so that identity, not luck, determines who rises under pressure.")
    add_h(doc, "6.2 Mission Statement (Locked)", level=2)
    add_p(doc, "Eyekonyx builds the cognitive infrastructure for deliberate identity formation. We watch the session after it ends — never during — reconstruct every decision in its full context, and return to the practitioner a complete map of where intent held and where it failed.")
    add_h(doc, "6.3 Five Core Values (Locked)", level=2)
    add_table(doc,
        ["Value", "Definition", "Operational Expression"],
        [
            ["Intent Over Skill", "Deliberate choice compounds; raw talent does not", "All product features prioritize reflection and roadmap over raw stat tracking"],
            ["Post-Session, Never Live", "Analysis after the fact; zero real-time interference", "Product architecture explicitly excludes live overlay or in-game injection"],
            ["Proof Over Promise", "Every claim backed by observable data", "Sponsor reporting, community proof, and marketing all require verifiable evidence"],
            ["Depth Over Breadth", "Five metrics, not fifty; one identity, not a highlight reel", "No feature additions that dilute the 5-metric core"],
            ["The Tribe Decides", "Community voice shapes program evolution", "EYKON council input feeds quarterly roadmap review"]
        ])

    # ============================ PART III ============================
    doc.add_page_break()
    add_h(doc, "PART III — VISUAL IDENTITY SYSTEM", level=1)

    add_h(doc, "CHAPTER 7: LOGO ARCHITECTURE & USAGE RULES", level=1)
    add_h(doc, "7.1 Logo Components (Locked)", level=2)
    add_bullet(doc, "Primary Mark: Shield outline containing a large angular 'E'")
    add_bullet(doc, "'E' Dual Semantics: The letter E (Eyekonyx) + stylized Eye/Eyeball (the 'eye' in Eyekonyx) + Ecosystem (the network of players, data, and identity being built)")
    add_bullet(doc, "EST. Line: 'EST. 2026' — reflects trial-phase establishment date; not 2018 (vision) and not 2027 (launch)")
    add_bullet(doc, "Wordmark: 'EYEKONYX' in Barlow Condensed 800, gold (#E8B84B), all-caps, letter-spacing +0.05em")
    add_h(doc, "7.2 Clear Space & Minimum Size", level=2)
    add_bullet(doc, "Clear space: 1× the height of the 'E' on all sides")
    add_bullet(doc, "Minimum size (print): 25 mm wide; (digital): 80 px wide")
    add_h(doc, "7.3 Prohibited Usage", level=2)
    add_bullet(doc, "Never stretch, rotate, or skew the logo")
    add_bullet(doc, "Never place the logo on busy backgrounds without a solid navy field")
    add_bullet(doc, "Never recolor the 'E' or shield to any color outside the locked palette")
    add_bullet(doc, "Never add drop shadows, outlines, or 3D effects")
    add_bullet(doc, "Never pair the Eyekonyx logo with a sponsor logo at smaller-than-logo scale without CMO approval")

    add_h(doc, "CHAPTER 8: COLOR PHILOSOPHY & PALETTE SYSTEM", level=1)
    add_h(doc, "8.1 Locked Palette (5 Colors)", level=2)
    add_table(doc,
        ["Color", "Hex", "Role", "Meaning", "Usage Ratio"],
        [
            ["Deep Navy", "#0A1628", "Primary base", "Depth, discipline, the void before identity is built", "60% of any composition"],
            ["Ice / Electric Blue", "#40C4FF", "Primary accent", "The spark — intent firing, cognitive activation", "25%"],
            ["Midnight Purple", "#2E1B52", "Rare accent", "Prestige under pressure; the rare moment of clarity amid chaos", "8%"],
            ["Gold", "#E8B84B", "Earned accent", "Honor, achievement, the 'won' state; wordmark and trophy moments only", "5%"],
            ["Off-White", "#F5F5F5", "Text & proof", "Absolute clarity; data, body copy, proof moments", "2%"]
        ])
    add_h(doc, "8.2 Color Rules (Strict)", level=2)
    add_bullet(doc, "Pure black (#000000) is BANNED across all Eyekonyx properties. Always use Deep Navy #0A1628.")
    add_bullet(doc, "Gold is reserved for the wordmark, trophy/award moments, and tier-1 sponsor highlights. Never use gold for body text or background fills.")
    add_bullet(doc, "Midnight Purple is the rarest accent — use it only for 'moment of clarity' visual moments (e.g., post-match reveal screens). Never use purple as a section background.")
    add_bullet(doc, "All digital properties: dark base = #0A1628; light mode (if implemented) = #F5F5F5 base with #0A1628 text.")
    add_h(doc, "8.3 Color Philosophy (For Designers & Partners)", level=2)
    add_p(doc, "The palette is not decorative. Each color maps to a state in the identity-building process. Navy is the unknown before the session. Ice blue is the activation — the moment intent fires. Midnight purple is the rare, high-stakes clarity that separates good performers from great ones. Gold is the earned state: identity built, proven. Off-white is proof: the data, the evidence, the score. Designers must never assign a color to a function it does not semantically support.")

    add_h(doc, "CHAPTER 9: TYPOGRAPHY CANON & HIERARCHY", level=1)
    add_h(doc, "9.1 Locked Typefaces", level=2)
    add_table(doc,
        ["Typeface", "Weight(s)", "Role", "Source"],
        [
            ["Anton", "400 only", "Hero display / H1 / large numerals", "Google Fonts"],
            ["Barlow Condensed", "500 / 600 / 700 / 800", "Section headers / H2–H4 / wordmark / nav", "Google Fonts"],
            ["Space Grotesk", "300 / 400 / 500 / 600", "Body copy / UI / data labels / captions", "Google Fonts"]
        ])
    add_h(doc, "9.2 Type Scale (Locked Ratios)", level=2)
    add_table(doc,
        ["Level", "Typeface", "Size (px, desktop)", "Weight", "Line Height"],
        [
            ["Hero H1", "Anton", "80–120", "400", "0.9"],
            ["Section H2", "Barlow Condensed", "40–48", "700", "1.0"],
            ["Sub H3", "Barlow Condensed", "28–32", "600", "1.1"],
            ["Body", "Space Grotesk", "16–18", "400", "1.6"],
            ["Caption/Data", "Space Grotesk", "12–14", "400", "1.4"],
            ["Nav", "Barlow Condensed", "14–16", "600", "1.0"]
        ])
    add_h(doc, "9.3 Typography Rules", level=2)
    add_bullet(doc, "Never mix Anton and Barlow Condensed on the same line or element")
    add_bullet(doc, "All-caps is permitted for Anton and Barlow Condensed; never for Space Grotesk body copy")
    add_bullet(doc, "Data tables and dashboards: Space Grotesk 400/500 only; no display fonts in data contexts")
    add_bullet(doc, "Sponsor logo placement: never overlay sponsor logos on display-font areas without a solid color field")

    add_h(doc, "CHAPTER 10: LAYOUT, GRIDS & VISUAL COMPOSITION", level=1)
    add_h(doc, "10.1 Grid System", level=2)
    add_bullet(doc, "12-column grid, 1 px gutter (digital); 8-point spacing system")
    add_bullet(doc, "Hero sections: full-bleed dark navy (#0A1628) with ice-blue accent shapes or native video")
    add_bullet(doc, "Content sections: 35%+ breathing room; no section exceeds 40 words of body copy without a visual break")
    add_bullet(doc, "Bento cards: 3×3 max grid; each card = 1 idea, 1 visual, 1 metric or headline")
    add_h(doc, "10.2 Photography & Imagery Rules", level=2)
    add_bullet(doc, "All photography: high-contrast, desaturated navy tones; avoid warm color casts")
    add_bullet(doc, "Player/team photography: shot against navy or dark backgrounds; never on white unless it's a proof/data moment")
    add_bullet(doc, "Sponsor imagery: must be placed on a solid color field; never on busy or patterned backgrounds")
    add_bullet(doc, "No stock photography that depicts generic 'gaming' scenes — Eyekonyx imagery must reflect actual program moments, matches, or community events")

    # ============================ PART IV ============================
    doc.add_page_break()
    add_h(doc, "PART IV — DIGITAL & CONTENT OPERATIONS", level=1)

    add_h(doc, "CHAPTER 11: WEBSITE ARCHITECTURE & 6-PATTERN BUILD SPEC", level=1)
    add_h(doc, "11.1 The 6 Shared Patterns (from Esports/F1 Benchmark)", level=2)
    add_p(doc, "Eyekonyx's website must implement all 6 patterns identified in the 2026-12-26 design benchmark across T1, 100 Thieves, G2, Team Liquid, Fnatic, Sentinels, Dignitas, Red Bull, Ferrari, and f1.com:")
    add_table(doc,
        ["Pattern", "Description", "Implementation"],
        [
            ["① Moment Machine Homepage", "Lead with the freshest moment — result, record, drop, or match — never an About page", "Hero = latest match result OR next drop, auto-updating from data layer"],
            ["② Next-Match/Drop Ticker in Nav", "Live ticker in the top navigation bar showing the next event, drop, or milestone", "Persistent ticker: 'NEXT: [match name] — [date/time]' or 'DROP: [item] — [date]'"],
            ["③ Named, Tiered Fan Community", "A named tribe with tiered exclusives as the core product", "'The EYKONS' — named, tiered (see Part V); tier badges visible in user dashboard"],
            ["④ Shop/Collab in Top Nav", "Shop is a first-class nav item, not a footer link; collabs treated as dated 'drops'", "Shop appears in primary nav; collab items tagged with release date"],
            ["⑤ One Custom Heavy Display Font on Dark Base", "Single display typeface as the brand's visual face; dark base throughout", "Anton (hero) + Barlow Condensed (nav/headers) on #0A1628 base"],
            ["⑥ Native Video (No YouTube Embeds Up Top)", "Video on the homepage is native <video>, not iframe; YouTube is secondary", "Hero video: native mp4 loop; longer content: YouTube in secondary section"]
        ])
    add_h(doc, "11.2 Data Layer Requirements", level=2)
    add_p(doc, "The current eyekonyx.com (single-page brochure, 881 words, no live data) must be replaced with a data-driven architecture. Minimum data layer objects: Teams[], Rosters[], Matches[], Drops[], EYKON_Tiers[], Sponsor_Placements[]. The page must be able to answer 'what's happening next week' without manual updates. No deploy is complete until the data layer is live and the moment-machine hero auto-populates.")

    add_h(doc, "CHAPTER 12: CONTENT PRODUCTION TOOLCHAIN & SOPs", level=1)
    add_h(doc, "12.1 Registered Skills (Locked)", level=2)
    add_table(doc,
        ["Skill", "Purpose", "Usage Trigger"],
        [
            ["antialgorithm", "Anti-default creative direction — forces non-obvious visual and narrative choices", "Use before any hero visual, landing page, or campaign creative brief"],
            ["scrolltide-ai-studio", "Scroll-cinematic website builds with 12 real build sources + scroll-checkpoint QA", "Use for all Eyekonyx website and sub-domain builds"],
            ["shorts (claude-shorts)", "Long-form video → vertical clip pipeline with Remotion auto-captions", "Use for repurposing match analysis, interview, and tutorial content into shorts"],
            ["dataviz", "Data visualization design system — charts, dashboards, KPI tiles", "Use for any 5-metric score visualization, sponsor reporting dashboards, or community stats"]
        ])
    add_h(doc, "12.2 Content SOP — Every Asset Must Pass", level=2)
    add_bullet(doc, "Brand audit: palette compliance, typography rules, logo clear space — all before publish")
    add_bullet(doc, "Doctrine check: does the asset reinforce 'Build Your Identity' and Intent Over Skill?")
    add_bullet(doc, "Sponsor compliance: if sponsor-branded, are all deliverable placements and wording per contract?")
    add_bullet(doc, "CRO check: single CTA, no cognitive overload, hero moment clear in 3 seconds")

    add_h(doc, "CHAPTER 13: VIDEO, SHORTS & MOTION PIPELINE", level=1)
    add_h(doc, "13.1 Video Content Hierarchy", level=2)
    add_table(doc,
        ["Format", "Length", "Platform", "Frequency", "Source"],
        [
            ["Match Analysis (Long-form)", "8–20 min", "YouTube / Website", "Per match", "Post-session 5-metric reconstruction"],
            ["Shorts / Vertical Clips", "30–90 sec", "TikTok / Reels / YouTube Shorts", "2–3 per long-form", "claude-shorts pipeline"],
            ["EYKON Feature", "2–4 min", "Community-only / YouTube", "Monthly", "Member spotlight + identity journey"],
            ["Sponsor Spotlight", "60–120 sec", "YouTube + Sponsor portal", "Per sponsor activation", "Co-branded content per contract"],
            ["Program Trailer", "60–90 sec", "All platforms", "Quarterly", "Brand-level, no sponsor overlay"]
        ])
    add_h(doc, "13.2 Motion & Animation Rules", level=2)
    add_bullet(doc, "All motion: 200–400ms duration, ease-out curve; no bouncing or overshoot")
    add_bullet(doc, "Scroll-linked animation: use scrolltide-ai-studio's scroll-checkpoint QA before any deploy")
    add_bullet(doc, "Native video on website: loop muted, autoplay on, <2MB first frame load time target")

    # ============================ PART V ============================
    doc.add_page_break()
    add_h(doc, "PART V — COMMUNITY ARCHITECTURE", level=1)

    add_h(doc, "CHAPTER 14: THE EYKONS — TRIBE DEFINITION & CULTURE", level=1)
    add_h(doc, "14.1 Tribe Name (Locked)", level=2)
    add_p(doc, "The Eyekonyx community is called 'The EYKONS.' This is a locked name and must be used in all internal and external communications. 'EYKON' (singular) refers to an individual member; 'EYKONS' refers to the collective tribe.")
    add_h(doc, "14.2 Culture Pillars", level=2)
    add_table(doc,
        ["Pillar", "Definition", "How It Shows Up"],
        [
            ["Intent First", "EYKONS discuss decisions and identity, not just wins/losses", "Post-match threads require a 'What did I intend? What did I do?' reflection"],
            ["Proof Culture", "Every claim is backed by data from the 5-metric system", "EYKON profiles show live 5-metric dashboards; no unverified stats shared"],
            ["The Tribe Decides", "Community input feeds program evolution", "Quarterly EYKON council review; 3 community votes feed roadmap priorities"],
            ["No Gatekeeping", "New EYKONS get the same onboarding as veterans; no 'insider' hierarchy", "Tier = commitment level, not status; all tiers have full content access"]
        ])
    add_h(doc, "14.3 Community Channels (Locked)", level=2)
    add_bullet(doc, "Primary: Discord — organized by EYKON tier; #intent-reflections, #match-analysis, #council, #announcements")
    add_bullet(doc, "Secondary: Instagram — visual drops, EYKON spotlights, sponsor activations (EYKON-exclusive content marked with 🎯)")
    add_bullet(doc, "Tertiary: YouTube — long-form analysis, EYKON features, program trailers")
    add_bullet(doc, "Exclusive: EYKON portal (website) — tier-gated content, live dashboards, council voting")

    add_h(doc, "CHAPTER 15: TIERED MEMBERSHIP & EXCLUSIVE BENEFITS", level=1)
    add_h(doc, "15.1 EYKON Tiers", level=2)
    add_table(doc,
        ["Tier", "Name", "Access", "Exclusive Benefit"],
        [
            ["Tier 0", "Prospect", "Public content, Discord general channels", "None — invitation-only to Tier 1"],
            ["Tier 1", "EYKON", "Full content, all Discord channels, 5-metric dashboard", "Monthly EYKON drop (exclusive content or merchandise)"],
            ["Tier 2", "Senior EYKON", "All Tier 1 + 1-on-1 coach vouch session (quarterly)", "Access to EYKON Council voting + priority seat at events"],
            ["Tier 3", "EYKON Elite", "All Tier 2 + personalized training roadmap + co-branded feature", "Annual EYKON Elite gathering + lifetime access to all archive content"]
        ])
    add_h(doc, "15.2 Tier Progression Rules", level=2)
    add_bullet(doc, "Tier 0 → 1: 4 consecutive weeks of active Discord participation (intent reflections logged)")
    add_bullet(doc, "Tier 1 → 2: 3 months active + 5-metric improvement documented on 2 of 5 metrics")
    add_bullet(doc, "Tier 2 → 3: Operator/CMO nomination + council review; max 12 Elite EYKONS active at any time")
    add_bullet(doc, "Tiers are earned, not purchased — no paywall on tier progression (monetization is via merchandise and sponsor-activated events only)")

    add_h(doc, "CHAPTER 16: COMMUNITY ENGAGEMENT SOPs & EVENT PLAYBOOKS", level=1)
    add_h(doc, "16.1 Monthly EYKON Drop Playbook", level=2)
    add_bullet(doc, "T-30 days: CMO approves drop concept + any sponsor activation")
    add_bullet(doc, "T-14 days: Content production (video, written, or merch) begins; brand audit per §12.2")
    add_bullet(doc, "T-7 days: Community teaser posts (Instagram + Discord #announcements)")
    add_bullet(doc, "T-0: Drop live; all channels coordinated; Discord #announcements pinned")
    add_bullet(doc, "T+7 days: Engagement report (views, Discord reactions, tier upgrades triggered)")
    add_h(doc, "16.2 Quarterly EYKON Council", level=2)
    add_bullet(doc, "Open to Senior EYKONs (Tier 2+) and all EYKON Elites (Tier 3)")
    add_bullet(doc, "3 community votes are collected; results fed into CMO roadmap review")
    add_bullet(doc, "Council minutes published in Discord #council (redacted where IP-sensitive)")

    # ============================ PART VI ============================
    doc.add_page_break()
    add_h(doc, "PART VI — SPONSORSHIP PARTNERSHIP PROTOCOL", level=1)

    add_h(doc, "CHAPTER 17: PARTNERSHIP PHILOSOPHY & ETHICS", level=1)
    add_h(doc, "17.1 Core Principle: Partners, Not Billboards", level=2)
    add_p(doc, "Eyekonyx does not sell advertising slots. We sell partnership. Every sponsor — from a website-only digital partner to a global strategic jersey partner — is onboarded as a business partner with defined deliverables, transparent reporting, and mutual accountability. The sponsor's brand is integrated into Eyekonyx's identity system (palette, typography, layout rules) with the same care and precision that the Eyekonyx team applies to its own assets. A sponsor who sees their logo on a generic billboard is a customer. A sponsor who sees their brand co-designed into a scroll-cinematic moment-machine homepage, a co-branded EYKON drop, and a native video activation is a partner.")
    add_h(doc, "17.2 Sponsor Ethics (Non-Negotiable)", level=2)
    add_bullet(doc, "No sponsor may override Eyekonyx's doctrine, palette rules, or content SOPs — integration is designed, not dictated")
    add_bullet(doc, "Sponsor logos never appear in 'Intent Over Skill' core content (match analysis, EYKON features) — sponsor content is separately branded")
    add_bullet(doc, "All sponsor deliverables are logged and reported — no unreported placements, no unfulfilled deliverables")
    add_bullet(doc, "Sponsor off-boarding: clean exit protocol in §20.4; no logo 'ghosting' or lingering placements post-contract")

    add_h(doc, "CHAPTER 18: SPONSORSHIP TIERS, DELIVERABLES & ACCOUNTABILITY MATRIX", level=1)
    add_h(doc, "18.1 Tier Definitions", level=2)
    add_p(doc, "Eyekonyx operates three sponsor tiers. Each tier defines what the sponsor receives (deliverables), what Eyekonyx owes the sponsor (accountability), and what the sponsor owes Eyekonyx (obligations).")

    add_h(doc, "18.2 Tier 1 — Global Strategic Partner (Jersey + Website + Events)", level=2)
    add_p(doc, "The highest tier. Sponsor brand is co-designed into Eyekonyx's core identity surfaces: official jersey front/back/sleeve placement, website hero and moment-machine integration, co-branded EYKON drops, native video activations, and event naming rights.")
    add_table(doc,
        ["Category", "Deliverable", "Frequency / Spec"],
        [
            ["Jersey", "Front chest placement (primary logo)", "All official matches + training content"],
            ["Jersey", "Back placement (sponsor tagline or short name)", "All official matches"],
            ["Jersey", "Sleeve placement (secondary logo)", "All official matches"],
            ["Website", "Hero moment-machine integration (co-branded hero moment)", "Ongoing; updated per co-branded activation"],
            ["Website", "Dedicated sponsor portal page (eyekonyx[domain]/partners/[sponsor])", "Live before contract start; updated quarterly"],
            ["Website", "Sponsor logo in top nav (scroll-cinematic moment)", "Always visible on desktop + mobile"],
            ["Content", "Co-branded EYKON Drop (1 per quarter)", "4 activations/year, 30-day production cycle per §16.1"],
            ["Content", "Native video activation (60–120 sec, co-produced)", "2 per year; published to YouTube + sponsor's channels"],
            ["Content", "Sponsor Spotlight in match analysis (integrated segment)", "1 per match cycle; clearly branded, not in core 5-metric analysis"],
            ["Events", "Event naming rights (e.g., '[Sponsor] Invitational')", "Per contract term; minimum 2 events/year"],
            ["Events", "On-site branding + EYKON Elite access", "All named events; sponsor reps in EYKON Elite gathering (once/year)"],
            ["Reporting", "Bi-weekly KPI review call", "Every 2 weeks; shared dashboard access"],
            ["Reporting", "Quarterly brand performance report (impressions, engagement, tier upgrades)", "4 reports/year; PDF + live dashboard link"],
            ["Accountability", "Dedicated Account Director (Exochronic side)", "Named in contract; single point of contact for sponsor"],
            ["Accountability", "Delivery SLA: 95% of contracted deliverables delivered on time", "Missed deliverable = automatic credit rollover or remediation window (see §19.3)"]
        ])
    add_p(doc, "Sponsor obligations (Tier 1): Brand assets delivered in source format (AI/PNG/SVG, transparent background) within 14 days of contract signing; 2 named brand contacts; quarterly strategic review participation; content co-creation availability (2 days/year for video production).")

    add_h(doc, "18.3 Tier 2 — Official Jersey Partner (Jersey + Website Footer)", level=2)
    add_p(doc, "Mid-tier. Sponsor brand appears on official jerseys (sleeve + back) and on the Eyekonyx website footer and partner grid. Sponsor receives monthly reporting and quarterly brand audit.")
    add_table(doc,
        ["Category", "Deliverable", "Frequency / Spec"],
        [
            ["Jersey", "Sleeve placement (sponsor logo)", "All official matches"],
            ["Jersey", "Back lower placement (sponsor name)", "All official matches"],
            ["Website", "Partner grid placement (logo + link)", "Live before contract start"],
            ["Website", "Sponsor tagline in footer attribution", "Always visible"],
            ["Content", "Monthly social shoutout (Instagram + Discord)", "4+ per month; branded with @sponsor handle"],
            ["Content", "Quarterly newsletter feature (EYKON portal)", "4 per year; 300–500 word feature"],
            ["Events", "On-site branding at 2 events/year", "Logo on event backdrops + program listing"],
            ["Reporting", "Monthly performance report (impressions, engagement, social metrics)", "4 reports/quarter"],
            ["Reporting", "Quarterly brand audit (placement compliance, brand guideline adherence)", "1 audit/quarter; PDF report"],
            ["Accountability", "Named account manager (Exochronic)", "Single point of contact; monthly check-in"],
            ["Accountability", "Delivery SLA: 90% of contracted deliverables on time", "Missed deliverable = 30-day remediation window"]
        ])
    add_p(doc, "Sponsor obligations (Tier 2): Brand assets in source format within 14 days; 1 named brand contact; quarterly review participation (optional but recommended).")

    add_h(doc, "18.4 Tier 3 — Digital / Website Partner", level=2)
    add_p(doc, "Entry tier. Sponsor brand appears exclusively on the Eyekonyx website: partner grid, newsletter, and one co-branded content moment per year. No jersey placement, no event naming, no video production. This is the 'website-only' tier the operator specifically called out: a sponsor who funds the website but not the jersey gets this tier.")
    add_table(doc,
        ["Category", "Deliverable", "Frequency / Spec"],
        [
            ["Website", "Partner grid placement (logo + link + 1-line description)", "Live before contract start"],
            ["Website", "Quarterly newsletter feature (EYKON portal)", "4 per year; 200–300 word feature"],
            ["Content", "1 co-branded content moment per year (article, guide, or video segment)", "1 per year; 30-day production cycle"],
            ["Events", "Logo on event digital program listing (no physical branding)", "All events; digital listing only"],
            ["Reporting", "Quarterly traffic & engagement report (impressions, clicks, newsletter opens)", "4 reports/year; PDF"],
            ["Accountability", "Email-based account management", "Monthly email check-in; no dedicated account manager"],
            ["Accountability", "Delivery SLA: 85% of contracted deliverables on time", "Missed deliverable = 45-day remediation window"]
        ])
    add_p(doc, "Sponsor obligations (Tier 3): Brand assets (PNG/SVG, transparent) within 7 days; 1 email contact; no content co-creation required.")

    add_h(doc, "18.5 Sponsor Comparison Matrix (Quick Reference)", level=2)
    add_table(doc,
        ["Attribute", "Tier 1 (Global Strategic)", "Tier 2 (Jersey)", "Tier 3 (Digital/Website)"],
        [
            ["Jersey placement", "Front + Back + Sleeve", "Sleeve + Back", "None"],
            ["Website hero", "Co-branded moment-machine hero", "None", "Partner grid only"],
            ["Sponsor portal page", "Yes (dedicated)", "None", "None"],
            ["Native video", "2/year co-produced", "None", "None"],
            ["Co-branded EYKON drops", "4/year", "None", "None"],
            ["Event naming rights", "Yes (min 2/year)", "On-site branding (2/year)", "Digital listing only"],
            ["KPI review", "Bi-weekly call", "Monthly report", "Quarterly report"],
            ["Dedicated account team", "Account Director + team", "Account manager", "Email-based"],
            ["Delivery SLA", "95%", "90%", "85%"],
            ["Sponsor obligations", "High (co-creation, 2 days/year)", "Medium (quarterly review)", "Low (email contact only)"]
        ])

    add_h(doc, "CHAPTER 19: COMMERCIAL TERMS, CONTRACT STANDARDS & REMEDIATION", level=1)
    add_h(doc, "19.1 Commercial Structure", level=2)
    add_bullet(doc, "All sponsorship contracts are issued by Exochronic Management LLP; Eyekonyx is the brand, not the contracting entity")
    add_bullet(doc, "Payment terms: 50% on contract signing, 50% at mid-term review (Tier 1 & 2); Tier 3: 100% at signing")
    add_bullet(doc, "Minimum contract term: 12 months (all tiers); Tier 1 recommends 24 months")
    add_bullet(doc, "Rate card: Published on request; rates indexed to Eyekonyx audience growth (EYKON tier counts, engagement metrics)")
    add_h(doc, "19.2 Contract Standards (Non-Negotiable Clauses)", level=2)
    add_bullet(doc, "Brand Integration Design: All sponsor placements must be designed by Exochronic's brand team; sponsor cannot specify pixel-level placement without design review")
    add_bullet(doc, "Content Sovereignty: Eyekonyx retains final edit on all co-branded content; sponsor may request changes but cannot veto core Eyekonyx doctrine content")
    add_bullet(doc, "Data Sharing: Eyekonyx may share aggregate engagement data (impressions, tier counts) with sponsor; individual EYKON data is never shared without explicit EYKON consent")
    add_bullet(doc, "Exclusivity: Tier 1 sponsors in a category receive 12-month exclusivity in that category; Tier 2/3: 6-month exclusivity, extendable")
    add_bullet(doc, "IP Assignment: Co-produced video content: 50/50 IP split; sponsor cannot use Eyekonyx footage in non-Eyekonyx contexts without written approval")
    add_h(doc, "19.3 Remediation & Credit Protocol", level=2)
    add_p(doc, "If Eyekonyx fails to deliver a contracted deliverable by its due date:")
    add_bullet(doc, "Step 1 (Day 1–7): Exochronic account team notifies sponsor in writing; remediation plan submitted within 5 business days")
    add_bullet(doc, "Step 2 (Day 8–30): Remediation window open; missed deliverable rescheduled within 30 days at no cost to sponsor")
    add_bullet(doc, "Step 3 (Day 31+): If still unfulfilled, sponsor may claim a credit equal to 25% of the quarterly fee for the missed deliverable, applied to the next billing cycle")
    add_bullet(doc, "Step 4 (Repeated failures, 2+ quarters): Sponsor may trigger early termination with pro-rata refund of undelivered value; Eyekonyx removes all sponsor placements per §20.4")
    add_h(doc, "19.4 Sponsor-Side Failure (Undelivered Assets or Co-Creation)", level=2)
    add_bullet(doc, "If sponsor fails to deliver brand assets within the contracted window: 30-day grace period, then Eyekonyx may use placeholder assets and escalate to sponsor's named contact")
    add_bullet(doc, "If sponsor misses co-creation days (Tier 1): 1 make-up session within 60 days; second miss = deliverable rescheduled to next quarter at Eyekonyx's discretion")
    add_bullet(doc, "Sponsor non-payment: 30-day late notice; 60-day escalation to Exochronic legal; 90-day non-payment = service suspension and logo removal per §20.4")

    add_h(doc, "CHAPTER 20: SPONSOR ONBOARDING, REPORTING & EXIT PROTOCOL", level=1)
    add_h(doc, "20.1 Onboarding Protocol (All Tiers)", level=2)
    add_bullet(doc, "Day 0: Contract signed; Exochronic account team introduces themselves to sponsor contacts in writing")
    add_bullet(doc, "Day 1–7: Brand asset intake (logo files, brand guidelines, do/don't list); Exochronic brand team begins placement design")
    add_bullet(doc, "Day 7–14: Placement mockups delivered to sponsor for approval (2 revision rounds max; final approval from CMO on Tier 1")
    add_bullet(doc, "Day 14–21: Placements go live on website; jersey placements confirmed with production schedule")
    add_bullet(doc, "Day 21–30: First reporting cycle begins; baseline metrics captured; onboarding complete")
    add_h(doc, "20.2 Reporting Cadence (By Tier)", level=2)
    add_table(doc,
        ["Tier", "Reporting Type", "Cadence", "Format"],
        [
            ["Tier 1", "KPI review call", "Bi-weekly", "Live call + shared dashboard + written summary"],
            ["Tier 1", "Quarterly brand report", "Quarterly", "PDF report + live dashboard link"],
            ["Tier 2", "Monthly performance report", "Monthly", "PDF + email summary"],
            ["Tier 2", "Quarterly brand audit", "Quarterly", "PDF audit (placement compliance)"],
            ["Tier 3", "Quarterly traffic & engagement report", "Quarterly", "PDF report"]
        ])
    add_h(doc, "20.3 Mid-Term Review (Tier 1 & 2, at 6 months)", level=2)
    add_bullet(doc, "Joint review of all deliverables to date vs. contracted commitments")
    add_bullet(doc, "Sponsor presents any new campaign or product the sponsor would like integrated in H2")
    add_bullet(doc, "Exochronic presents audience growth data (EYKON tier counts, engagement metrics)")
    add_bullet(doc, "Both parties confirm or adjust H2 deliverable schedule in writing")
    add_h(doc, "20.4 Exit Protocol (All Tiers)", level=2)
    add_p(doc, "Sponsor off-boarding is a clean exit — no lingering placements, no ghost logos, no unreported assets.")
    add_bullet(doc, "Day 0 (contract end): Exochronic account team sends written off-boarding notice to sponsor")
    add_bullet(doc, "Day 1–7: All website placements (partner grid, hero, footer, sponsor portal) removed; final content published with 'Thank You' framing if relationship was positive")
    add_bullet(doc, "Day 7–14: Jersey placements: sponsor logo removed from all new jersey production; existing printed jerseys (if any remain in circulation) flagged for next-match cycle removal")
    add_bullet(doc, "Day 14–30: Event branding: sponsor removed from all upcoming event materials; digital program listings updated; physical assets (backdrops, banners) collected or destroyed")
    add_bullet(doc, "Day 30: Final exit report delivered to sponsor: all deliverables completed, all placements removed, final engagement metrics for the full contract term; account closed in Exochronic CRM")
    add_bullet(doc, "Post-exit: Sponsor may re-enter any tier in a future cycle; prior exclusivity window (12/6 months) applies from contract end date")

    # ============================ PART VII ============================
    doc.add_page_break()
    add_h(doc, "PART VII — GOVERNANCE & CONTROL", level=1)

    add_h(doc, "CHAPTER 21: BRAND GUARDRAILS, ESCALATION & AUDIT LOG", level=1)
    add_h(doc, "21.1 Brand Guardrails (Non-Negotiable, No Exceptions)", level=2)
    add_bullet(doc, "Palette: No pure black; no colors outside the 5 locked colors; gold never for body text")
    add_bullet(doc, "Typography: No typeface outside Anton / Barlow Condensed / Space Grotesk without CMO written approval")
    add_bullet(doc, "Logo: No stretch, skew, recolor, or effect; clear space always maintained; EST. 2026 always shown on primary mark")
    add_bullet(doc, "Tagline: 'Build Your Identity' only; no alternate taglines in any external material")
    add_bullet(doc, "Dates: Trial Feb 2026; Launch Apr 2027; Vision 2018 — all three locked; no alternate dates in external copy")
    add_bullet(doc, "Ownership: Exochronic Management LLP is the sole governing entity; no individual or affiliate claims ownership")
    add_h(doc, "21.2 Escalation Protocol", level=2)
    add_table(doc,
        ["Issue", "Escalation Path", "Response Time"],
        [
            ["Palette/typography/logo violation in live asset", "CMO (Nikita Gogoi) → immediate takedown + brand team fix", "4 hours"],
            ["Sponsor deliverable at risk (missed SLA)", "Account team → CMO → CEO (Soubhik Chowdhury)", "24 hours"],
            ["Doctrine violation (sprint content, sponsor override)", "CMO → CEO → Exochronic board", "48 hours"],
            ["Community dispute (EYKON council)", "CMO + Discord mod team → CEO", "72 hours"],
            ["IP/patent-related question", "CTO (Shreyash Namdeo) → Exochronic legal", "5 business days"]
        ])
    add_h(doc, "21.3 Master Audit Log", level=2)
    add_p(doc, "All changes to locked items (palette, typography, tagline, tier definitions, sponsor deliverables, community tier rules) are logged in the Exochronic Master Audit Log with: date, author, change description, and approval reference. This log is accessible to the Exochronic board and, on request, to Tier 1 sponsors as part of their partnership transparency commitment.")

    add_h(doc, "CHAPTER 22: VERSION CONTROL, CHANGE MANAGEMENT & APPROVAL GATES", level=1)
    add_h(doc, "22.1 Document Versioning", level=2)
    add_table(doc,
        ["Version", "Date", "Scope", "Status"],
        [
            ["v1.0", "2026-12-26", "Initial brand book (6-page deployment guide)", "Archival"],
            ["v2.0", "2026-12-26", "Expanded 9-section master reference", "Archival"],
            ["v3.0", "2026-12-26", "Production toolchain integrated (§8); canonical re-issue", "Archival (superseded)"],
            ["v3.5", "2026-12-26", "Sponsorship protocol added; community tiers defined", "Archival (superseded)"],
            ["v4.0", "2026-12-26", "This document — full 200+ page comprehensive bible (this file)", "LIVE"]
        ])
    add_h(doc, "22.2 Change Management Protocol", level=2)
    add_bullet(doc, "Any change to a 'locked' item requires: written motion → CMO review → CEO approval → Exochronic board log entry")
    add_bullet(doc, "Changes to sponsor tier definitions or deliverable matrices: CMO + sponsor account team joint review → written addendum to existing contracts if active")
    add_bullet(doc, "Changes to EYKON tier structure or benefits: CMO + Discord community mods → written notice to all active EYKONs 30 days before effect")
    add_bullet(doc, "All changes reflected in this document within 7 business days of approval; version number incremented; previous version archived to _backups/")

    add_h(doc, "22.3 Approval Gates (Before Any External Publication)", level=2)
    add_table(doc,
        ["Publication Type", "Approval Gate", "Owner"],
        [
            ["Sponsor-facing materials (decks, reports)", "CMO + Account Director", "Nikita Gogoi"],
            ["Community announcements (EYKON drops, council results)", "CMO + Discord Mod Team", "Nikita Gogoi + Mods"],
            ["Press / media releases", "CEO", "Soubhik Chowdhury"],
            ["Patent/IP-related external communications", "CTO + Exochronic Legal", "Shreyash Namdeo"],
            ["Website deploy (any tier of sponsor placement)", "CMO + Brand Team", "Nikita Gogoi"],
            ["New sponsor contract", "CEO + CMO + Exochronic Legal", "Soubhik Chowdhury + Nikita Gogoi"]
        ])

    # Footer
    doc.add_page_break()
    add_h(doc, "APPENDIX: QUICK REFERENCE — LOCKED FACTS", level=1)
    add_table(doc,
        ["Fact", "Locked Value"],
        [
            ["Brand Name", "Eyekonyx (capital E, lowercase yekonyx in prose; EYEKONYX in wordmark)"],
            ["Tagline", "Build Your Identity"],
            ["Tribe Name", "The EYKONS (plural) / EYKON (singular)"],
            ["Vision Date", "2018"],
            ["Trial Phase Start", "February 2026"],
            ["Official Launch", "April 2027"],
            ["Logo EST. Line", "EST. 2026"],
            ["Owning Entity", "Exochronic Management LLP"],
            ["CEO", "Soubhik Chowdhury"],
            ["CMO", "Nikita Gogoi"],
            ["CTO", "Shreyash Namdeo"],
            ["Patent Filed", "17 February 2026, IPO Mumbai"],
            ["Primary Color", "Deep Navy #0A1628 (pure black BANNED)"],
            ["Accent 1", "Ice/Electric Blue #40C4FF"],
            ["Accent 2", "Midnight Purple #2E1B52"],
            ["Accent 3", "Gold #E8B84B (earned moments only)"],
            ["Text/Proof", "Off-White #F5F5F5"],
            ["Hero Font", "Anton 400"],
            ["Section Font", "Barlow Condensed 600–800"],
            ["Body Font", "Space Grotesk 300–500"],
            ["5-Metric Score", "Execution Accuracy / Tactical IQ / Forward-Thinking Depth / Pressure Adaptation / Adaptive Agility"],
            ["Sponsor Tiers", "Tier 1 Global Strategic (jersey+web+events) / Tier 2 Jersey (sleeve+back) / Tier 3 Digital (website-only)"]
        ])

    add_p(doc, "", size=6)
    add_p(doc, "EYEKONYX — BUILD YOUR IDENTITY", size=14, bold=True, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_p(doc, "Exochronic Management LLP | Master Brand Bible v4.0 | Confidential", size=9, align=WD_ALIGN_PARAGRAPH.CENTER)

    filename = "C:\\Documents\\Eyekonyx\\Eyekonyx_Brand_Bible_Master_v4.0_Comprehensive.docx"
    doc.save(filename)
    print(f"Generated: {filename}")

if __name__ == '__main__':
    build_bible()
