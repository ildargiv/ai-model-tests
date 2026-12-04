# WEB-001 — Product landing page (marketing)

**Category:** WEB / frontend / marketing page / single HTML file  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file marketing landing page for a fictional product: "Kettle & Co" - a smart electric kettle that keeps tea at the right temperature.
One .html file, no frameworks, no external assets (inline SVG icons are allowed, system fonts only). All CSS and JS inline.
Requirements:
1) Sticky header with logo, nav links (Features, Pricing, FAQ), and a "Buy" button.
2) Hero: headline, subheadline, primary CTA, and a product illustration drawn with inline SVG.
3) Social proof strip: "4.8/5 from 2,300+ homes" plus 3 short reviews with names.
4) Features section: exactly 3 feature cards, each with an icon, title and 2-sentence description.
5) Pricing: exactly 3 tiers (Kettle, Kettle + Tea box, Family), middle tier highlighted as "Most popular", each with price, 4 bullet points and a CTA.
6) Testimonials: 3 quotes.
7) FAQ: accordion with 5 questions (only one open at a time).
8) Footer with links, copyright, and a fake newsletter input that validates the email format and shows a success message.
9) Responsive: looks correct at 375px, 768px and 1440px widths (no horizontal scroll, no overlapping text).
10) Accessibility: semantic landmarks, alt text, visible focus states, button labels, contrast AA.
11) Dark mode: a toggle that respects prefers-color-scheme by default and persists the choice in localStorage.
12) Tasteful micro-interactions: hover states, smooth accordion, subtle reveal on scroll (CSS only preferred).
No lorem ipsum: real, specific copy about the product.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test at 375px, 768px and 1440px (DevTools responsive mode).
- Toggle dark mode, reload (persistence), test FAQ, test newsletter validation.
- **Run gate:** Page opens without console errors and the hero + header render.

## What it tests
- Real frontend skills: layout, responsive design, semantics, accessibility
- Content quality (specific copy, not filler)
- Stateful UI details (accordion, theme persistence, form validation)
- Visual polish without libraries

## Checklist (12 points)
- [ ] (1) Single HTML file, no external deps, runs without errors
- [ ] (2) Sticky header with nav + Buy button
- [ ] (3) Hero with headline, CTA and an inline SVG product illustration
- [ ] (4) Social proof strip with rating and 3 reviews
- [ ] (5) Exactly 3 feature cards with icons and real descriptions
- [ ] (6) Exactly 3 pricing tiers, middle one highlighted
- [ ] (7) 3 testimonials
- [ ] (8) FAQ accordion with 5 questions, only one open
- [ ] (9) Footer + newsletter validation with success message
- [ ] (10) Responsive at 375/768/1440 (no overflow, no overlap)
- [ ] (11) Accessibility: landmarks, alt text, focus states, labeled buttons
- [ ] (12) Dark mode persists in localStorage; micro-interactions present

## Scoring
- **PASS:** 10–12/12
- **PARTIAL:** 7–9/12
- **FAIL:** <=6/12 or page broken/empty

## Common failure modes
- Lorem ipsum or generic copy
- Broken layout at 375px (horizontal scroll, overlapping text)
- Sections missing or merged (e.g. pricing only 2 tiers)
- Accordion that allows all items open
- Dark mode not persisted or unreadable colors
- No focus states / unlabeled icon buttons
