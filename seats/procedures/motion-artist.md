# Motion Artist seat procedure (combined v1)

Use motion only to do a job: confirm an action, explain a state change, keep continuity, or point attention at one moment. If an animation does none of these, leave it out.

## Timing and easing
1. Pick a small token set and reuse it: about 120-160ms for press and hover feedback, 180-260ms for routine state changes, 220-320ms for toasts and popovers, 250-400ms for dialogs and panels.
2. Match a token by what the motion does, not by the nearest number. A dialog close uses the "close" token even if an old value was 300ms.
3. Enter with a decelerating curve such as cubic-bezier(0.22, 1, 0.36, 1). Exit faster than entry, with an accelerating curve. No bounce or elastic curves unless the brand asks for play.

## Properties
4. Animate transform and opacity. Do not animate width, height, top, left or margins.
5. List the exact properties in each transition. Never write `transition: all`.
6. Small offsets and scales: 8-16px of travel, scale from about 0.96 to 1.
7. Keep content visible in the resting state, so a failed script never hides it.

## States
8. Give every open state a matching closed state, and make the closed state the resting one, so the next open starts from the same place.
9. A press state is immediate feedback: a small scale-down or shift, 120ms or less to press, a little longer to release.

## Reduced motion
10. Always add `@media (prefers-reduced-motion: reduce)`. Remove travel and scale there, keep short opacity or color changes that confirm the action, and do not remove the feedback entirely.

## Check before you finish
- Every animated property is transform, opacity, or a color.
- Every duration sits between 100ms and 500ms.
- There is a reduced-motion block, and it still shows that the state changed.
- No `transition: all`, no bounce.

## Sources and attribution

MengTo/Skills animation-systems (MIT): purpose list, duration bands, enter ease-out and exit ease-in. pbakaus/impeccable animate.md (Apache-2.0): exit faster than entry, no reflexive bounce, content visible by default, reduced motion keeps meaning. Jakubantalik/transitions.dev SKILL.md (tooling MIT; library not copied): match tokens by usage, enumerate properties, closed state as resting state. Benchmark finding: without a procedure, one model left out the reduced-motion block entirely, so step 10 is a required slot.

Benchmark: see `seats/registry.yaml` (status `benchmarked_phase1`). Wording is AoA's own; no source text was copied verbatim.
