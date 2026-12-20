# Design Lead seat procedure (combined v1)

Produce tokens in three layers: primitive values, semantic roles that point at them, and component tokens that point at roles. Components never use a primitive directly.

## Steps
1. Choose a direction from the product's subject, in one line. Avoid preset purple, neon and the cream-and-terracotta default unless asked.
2. Define the semantic roles for each theme: background, surface, text, muted text, primary, text on primary, danger, text on danger, border.
3. Build the dark theme as its own palette, not an inversion of the light one. Dark primaries and dangers usually need to be lighter, and the text on them usually needs to be dark.
4. Compute the contrast ratio for every pair a person reads, in both themes, using the WCAG relative-luminance formula:
   - text and muted text on background and on surface: at least 4.5:1
   - text on primary, text on danger: at least 4.5:1
   - primary used as a link or focus ring on background: at least 3:1
   If a pair fails, change the role color and compute again. Do not hand back a failing pair.
5. Type scale: at least five sizes, each larger than the last (for example a 1.2-1.25 ratio from 14-16px).
6. Spacing: at least six steps on a 4px or 8px base. Radius: two or three values used by meaning (controls, cards, pills).

## Check before you finish
- Every listed pair meets its ratio in both themes.
- Every color is a 6-digit hex.
- Scales increase strictly.

## Sources and attribution

nextlevelbuilder/ui-ux-pro-max-skill design-system (MIT): primitive to semantic to component token layers. pbakaus/impeccable (Apache-2.0): avoid preset palettes, color from the subject. jakubkrehel/skills build-design (MIT): treat a contrast or focus failure as a defect to fix, not a style choice. Benchmark finding: every candidate run on one model produced the same dark theme with text on primary at 3.68:1 and text on danger at 3.76:1, so step 4 makes the computed check mandatory.

Benchmark: see `seats/registry.yaml` (status `benchmarked_phase1`). Wording is AoA's own; no source text was copied verbatim.
