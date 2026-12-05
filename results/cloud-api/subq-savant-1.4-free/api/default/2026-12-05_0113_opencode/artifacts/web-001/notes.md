# WEB-001 — Product landing page (Kettle & Co)

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (12 points)
- [x] (1) Single HTML file, no external deps/assets (inline CSS/JS, inline SVG, system fonts), runs without JS errors (error collector in the automated test: 0 errors)
- [x] (2) Sticky header with logo, 3 nav links (Features, Pricing, FAQ) and a Buy button
- [x] (3) Hero with headline, subheadline, primary CTA and an inline SVG kettle illustration
- [x] (4) Social proof strip: "4.8/5 from 2,300+ homes" + 3 short reviews with names
- [x] (5) Exactly 3 feature cards, each with an inline SVG icon, title and a 2-sentence description
- [x] (6) Exactly 3 pricing tiers, middle one highlighted as "Most popular", 4 bullets each + CTA
- [x] (7) 3 testimonials (blockquotes with name + context)
- [x] (8) FAQ accordion with 5 questions, exactly one open at a time (verified by clicking q3 then q5)
- [x] (9) Footer with link columns, copyright and a newsletter input that validates the email format and shows a success message
- [x] (10) Responsive at 375 / 768 / 1440 px: no horizontal overflow (checked in all three widths), grids collapse to 1-2 columns, nav wraps on mobile
- [x] (11) Accessibility: header/nav/main/footer landmarks, aria-label on the icon-only theme toggle, labels for the email input, aria-expanded on accordion buttons, aria-live message, visible `:focus-visible` outline, skip link, AA-ish contrast
- [x] (12) Dark mode: defaults to `prefers-color-scheme`, toggle persists to `localStorage` (checked), plus hover states, smooth accordion and IntersectionObserver reveal (disabled with `prefers-reduced-motion`)

## Score: 12/12
## Verdict: PASS

## Notes
- Automated browser test (`webtest.py` builds `test.html`, headless Edge at 3 widths): 26 checks per width, **26 pass / 0 fail at 375, 768 and 1440 px**.
- Copy is specific to the product (temperature presets, hold time, materials) - no lorem ipsum.
- The theme toggle updates `aria-label`; with a stored choice the OS preference is ignored, as required.
- Screenshots: `web-001-1440.png`, `web-001-375.png`.
