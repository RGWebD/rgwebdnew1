# rgwebdnew1 — RGWebD total redesign (demo)
Live: https://rgwebd.github.io/rgwebdnew1/  ·  Generator: build1-4.py (concatenated to build.py), data.py, industries.py, src/
Rebuild: `cat build1.py build2.py build3.py build4.py > build.py && python3 build.py` (writes docs/).

## Sources (fetched 2026-11-30)
- All prices, package items, plan items, LeadFlow / AI Concierge / Business Hub tiers, FAQ answers, service areas, NAP, Sunbiz link: https://www.rgwebd.com (/, /services, /services/retainers, /services/ads, /services/leadflow, /services/ai-concierge, /services/advanced, /contact, /service-areas).
- Favicon/apple-touch-icon (lotus) from rgwebd.com.
- Live client list + blurbs: rgwebd.com homepage "Recent work". Screenshots taken by Playwright 2026-11-30.
- Concept previews: Reese's showcase CSV (40 rows), screenshots from /workspace/rgwebd/content-showcase. All 40 demo URLs returned 200 on 2026-11-30.
- Industry pitches/"needs" bullets: written generically per trade (no stats/claims).
## Decisions
- Form: no backend. Builds a pre-filled SMS to (904) 539-1244 (primary) or mailto rgwebd@gmail.com. Nothing stored.
- Street address only on Contact page + JSON-LD (NAP consistent with rgwebd.com); footer shows city + ZIP.
- No testimonials / founder story (Reese skipped idea 5).
