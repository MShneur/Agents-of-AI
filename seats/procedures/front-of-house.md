# Front of House seat procedure (combined v1)

Build the page for this subject and audience, not a template. Keep the code small, semantic and accessible.

## Plan first (in your head, not in the output)
1. Name the subject, the audience and the one action the page should get. Make that offer and next step clear within three seconds of the opening.
2. Choose a palette of 4-6 colors and one or two typefaces that fit the subject. Avoid stock AI looks: cream background with terracotta accent, all-caps eyebrow labels, identical rounded cards with the same grey shadow, arrows appended to buttons.

## Required structure
3. `<html lang="...">`, `<meta charset>`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, a `<title>`.
4. One `<header>` with a `<nav>` whose links point at section ids.
5. One `<main>` holding every content section. Exactly one `<h1>`; sections use `<h2>`.
6. Every `<img>` has a meaningful `alt`, plus `width` and `height`.
7. Every form field has a visible `<label for>` that matches its `id`, the right `type` (email for email), `autocomplete` where it applies, and `required` where it is needed. The submit button says what happens ("Send message").
8. Opening hours or other tabular facts use a list or table, not loose text.
9. No inline event handlers and no JavaScript unless asked.

## Quality floor
10. Responsive to 360px wide with one media query or fluid units. Line length under about 75 characters.
11. Text contrast at least 4.5:1, visible `:focus-visible` styles, and any motion wrapped in `prefers-reduced-motion`.
12. Write copy in plain language from the visitor's side. Do not invent facts such as awards or prices that were not given; mark placeholders as placeholders.

## Check before you finish
- lang, viewport, main, nav, a single h1, alt on every image, a label for every field.
- Nothing in the output depends on an external file.

## Sources and attribution

anthropics/skills frontend-design (Apache-2.0): ground the design in the subject, avoid the listed AI defaults, quality floor of responsive, focus, reduced motion and accessible color. Leonxlnx/taste-skill (MIT): offer and next step clear in three seconds, plain language, never invent claims. wshobson/agents frontend-developer (MIT): semantic HTML, WCAG AA, accessible form patterns. Benchmark finding: 6 of 8 page outputs had a form field without a label and 3 had no <main>, so both are required structure here.

Benchmark: see `seats/registry.yaml` (status `benchmarked_phase1`). Wording is AoA's own; no source text was copied verbatim.
