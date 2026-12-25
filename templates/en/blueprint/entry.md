# Instructions for agents in a paper repository

This repository holds the code, the plans and the research blueprint of one paper. The rules of the lab are in `<rules repository>/rules/index.md`.

| What you are about to do | Files to read | Files to change |
|---|---|---|
| Check the research question or the data it needs | `design/question.md` | None |
| Run or change an analysis | `design/plan-analysis.md`, the script of your task | Your script |
| Plan or record an experiment | `design/plan-experiment.md` | Lab notes and the table of measurements |
| Write a section | `blueprint/index.md`, your section, the figures and result files it links to | Your section |
| Draw or change a figure | `blueprint/index.md`, your figure, the result files its values come from | The page and the script of your figure |
| A result file has changed | The result codes table in `blueprint/index.md` | The row of that code, and the paragraphs and panels that link to it |

- One session takes one section or one figure.
- Ask the PI before you change the one-line claim, or the number or order of the sections.
- In the manuscript, use only numbers that you checked by opening the result file. If there is no result yet, write `[waiting: result code]`.
- After you change the blueprint, run `checks/check_blueprint.py`.
