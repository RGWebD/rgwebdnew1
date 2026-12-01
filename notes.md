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

## 2026-12-01 changes
- Swapped demos (OVR in build1.py): dental McAlpin Dental Group, auto repair Gary's Car Craft, auto body Mario's Collision Center (Augusta, GA), restaurant Marker 32. Names/cities from each demo's JSON-LD.
- Removed Phoenix Delta / home repair (DROP). No runner-up in CSV.
- Removed all live client sites and all "Concept preview"/"Live client site" labels (client assets deleted from docs).
- Added free audit: homepage section, /free-audit/, 7 /audit/* pages (audit_data.py, build5.py). Sample report is anonymized.
- Build: cat build1.py build1b.py build2.py build3.py build4.py build5.py > build.py, then move the __main__ block to the end (see history), python3 build.py.
- Restore point: tag/branch v1-static -> e307b8f.

## 2026-12-01 (later): rgwebd.com went live on Lovable project e3f9264e
- BASE changed to https://rgwebd.com/ so canonicals/og/schema/sitemap/robots/llms on this GitHub demo point at the live domain (cross-domain canonical; avoids duplicate content).
- 404.html: canonical replaced with robots noindex.
