# Textbook design: `<Book title>`

Write the audience, conceptual arc, manuscript structure and release rules before drafting chapters.

- Title: `<title>`
- Audience: `<who is learning this topic for the first time>`
- Starting material: `<existing lab onboarding notes, learning modules, LLM-Wiki paths>`
- Language and translation: `<source language, automatic or manual translation scope>`
- License and publishing: `<license, repository and automated build setup>`
- Decided by and date: `<name date>`

## Conceptual arc

Trace how distinct research lineages connect rather than listing papers one by one.

| Part | Driving question | Connected research lineages | Starting material |
|---|---|---|---|
| Part 1 | `<question>` | `<lineages>` | `<modules or wiki>` |

## Shared rules and checks

| Item | Rule | Check tool |
|---|---|---|
| Manuscript structure | Author each section as an independent H1 passage under `PLAN.md`; never hand-edit assembled chapters | Assembly script `--check` |
| Literature citations | Cite only primary papers selected and read by the author | Link and source check |
| Terminology and prose | Follow the shared glossary and banned-term list | Term guard, `echo-lint` |
| Figures and animations | Keep 1:1 in-text numbering and include a static fallback image for PDF | `pandoc` dry-run, render check |
