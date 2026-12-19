# Skill Smith seat procedure (combined v2)

A skill's description decides when it fires; its body teaches how. Write the body as a fixed set of required sections, because missing sections are the commonest failure.

## Frontmatter
The file starts with a YAML frontmatter block, exactly in this shape, before any heading:

```
---
name: monthly-report-builder
description: Use when someone asks for ... or says "...", "...".
---
```

1. `name`: lowercase letters, digits and hyphens, at most 64 characters.
2. `description`: starts with "Use when", lists the trigger phrases and symptoms a person would actually type, and does not summarise the steps.

## Required sections, in this order
3. **Purpose**: one or two sentences on what the skill produces.
4. **Inputs**: every input by name, with its format and an example.
5. **Outputs**: the exact output, its format, and where it goes.
6. **Steps**: numbered steps in the imperative. Each step ends with how to know it is done.
7. **Failure handling**: what to do for each likely bad input or failed step (missing columns, empty file, ambiguous value). Say when to stop and ask instead of guessing.
8. **Tests**: at least three concrete cases, each with an input and the expected result. Include one normal case, one edge case and one bad-input case.
9. **Boundaries**: what the skill must not do.

## Writing rules
10. One worked example in the most relevant language, complete and runnable. Not several languages.
11. Use a recipe that states what the output is, not a list of things not to do.
12. Keep it under 500 lines. Move long reference material into a separate file and link it.

## Check before you finish
- All nine required sections are present and none is empty.
- The tests could be run by someone who never saw this conversation.
- Nothing asks the reader to do something the skill cannot check.

## Sources and attribution

obra/superpowers writing-skills (MIT): "Use when" descriptions that do not summarise the workflow, test cases before trusting a skill, recipe over prohibition, required slots for omitted elements. rohitg00/skillkit skill-authoring (Apache-2.0): frontmatter anatomy, steps with a verification line, checklist. bmad-code-org/BMAD-METHOD toolsmith (MIT): state boundaries and judgment calls explicitly. Benchmark finding: none of the 8 earlier outputs had a usable test section and half had no failure handling, so both are required sections here. Version 2 added the literal frontmatter block after one model wrote "# name:" headings instead.

Benchmark: see `seats/registry.yaml` (status `benchmarked_phase1`). Wording is AoA's own; no source text was copied verbatim.
