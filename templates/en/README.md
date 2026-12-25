# Using the English templates

These files are templates to copy and change. They are not live instructions, so an agent working in this folder does not follow the rules written in them.

They are translated from the Korean templates, which are the original ([Korean guide](../README.md)). File names and JSON keys are the same in both languages. Headings and status values are in English, and the scripts in `checks/` read both languages. Use one language in one rules repository. The chapters that explain the templates are in Korean.

## The five for the first day

| Order | Template | Copy to | Fill in |
|---|---|---|---|
| 1 | [rules/index.md](rules/index.md) | `<rules repository>/rules/index.md` | Nothing |
| 2 | [rules/records.md](rules/records.md) | `<rules repository>/rules/records.md` | Five file locations |
| 3 | [rules/approval.md](rules/approval.md) | `<rules repository>/rules/approval.md` | The table of data rules, and any other action that must stop |
| 4 | [ontology/ontology.md](ontology/ontology.md) | `<rules repository>/ontology/ontology.md` | Words your lab has used in different senses |
| 5 | [entry.md](entry.md) | The entry file of your tool, such as `AGENTS.md` or `CLAUDE.md` | The real path of `<rules repository>` |

## To add after a week

Add these one at a time, when the first five show that you need them. Copy the file into the rules repository and add the row given here to the table in `rules/index.md`.

| Template | Copy to | Row to add under `What you are about to do` |
|---|---|---|
| [rules/facts.md](rules/facts.md) | `<rules repository>/rules/facts.md` | State a fact or report that something is finished |
| [rules/worklog.md](rules/worklog.md) | `<rules repository>/rules/worklog.md` | Record what was done, or continue earlier work |
| [loops/index.md](loops/index.md) | `<rules repository>/loops/index.md` | Start recurring work. Name the kinds of work in this row. Copy the inbox (`rules/inbox.md`) as well, because this table links to it |
| [loops/first-loop.md](loops/first-loop.md) | `<rules repository>/loops/<name of the work>.md` | None. Fill in the steps and decision points, and add a row to the loop selection table |
| [loops/done-check.md](loops/done-check.md) | `<rules repository>/loops/done-check.md` | None. The loops link to it |
| [delegation/brief.md](delegation/brief.md), [review.md](delegation/review.md) | `<rules repository>/delegation/` | Hand work to another session |
| [delegation/handoff.md](delegation/handoff.md) | `<rules repository>/delegation/handoff.md` | Hand unfinished work to another person |
| [rules/inbox.md](rules/inbox.md) | `<rules repository>/rules/inbox.md` | A person corrected something I got wrong |
| [check_links.py](../checks/check_links.py) | `<rules repository>/tools/check_links.py` | None. Run it after changing a rule file |
| [loops/loop-spec.json](loops/loop-spec.json), [check_loop_spec.py](../checks/check_loop_spec.py) | `<rules repository>/loops/<name of the work>.json`, `<rules repository>/tools/check_loop_spec.py` | None. Use them only when a program has to read the loop |

## When you start a paper

Make one repository for each paper, separate from the rules repository, and copy only the templates you need.

| Template | Copy to | Fill in |
|---|---|---|
| [design/question.md](design/question.md) | `<paper repository>/design/question.md` | Comparison of papers, question, data check. A person decides the question |
| [design/plan-analysis.md](design/plan-analysis.md) | `<paper repository>/design/plan-analysis.md` | Hypotheses, decisions and who made them, completion criteria |
| [design/stop-report.md](design/stop-report.md) | `<paper repository>/design/stop-report.md` | Only when work has stopped |
| [design/plan-experiment.md](design/plan-experiment.md) | `<paper repository>/design/plan-experiment.md` | Comparison of conditions, replicates and controls. A person decides the conditions and the safety measures |
| [blueprint/entry.md](blueprint/entry.md) | Entry file of the paper repository | The real path of `<rules repository>` |
| [blueprint/index.md](blueprint/index.md), [section.md](blueprint/sections/section.md), [figure.md](blueprint/figures/figure.md) | `<paper repository>/blueprint/` | One-line claim, sections, result codes |
| [methods/method.md](methods/method.md) | `<methods repository>/<field>/<step>/<method>.md` | Settings by study and where you checked them. Use it when several people do the same analysis |
| [ontology/states.md](ontology/states.md) | `<rules repository>/ontology/states.md` | Nothing. Add a row for it to `rules/index.md` |
| [check_blueprint.py](../checks/check_blueprint.py) | `<paper repository>/checks/check_blueprint.py` | Nothing |

## For grants, talks, training and textbooks

Keep grants in a repository of their own, with one folder for each grant. For a file that goes into the rules repository, add a row to `rules/index.md`.

| Template | Copy to | Fill in |
|---|---|---|
| [grants/grant.json](grants/grant.json), [call.md](grants/call.md), [evidence.md](grants/evidence.md), [sources.md](grants/sources.md) | `<grants repository>/<grant>/` | Values checked in the agreement and the project plan. Leave a value you could not check as `null` |
| [ontology/grant-states.md](ontology/grant-states.md) | `<rules repository>/ontology/grant-states.md` | Nothing |
| [check_grants.py](../checks/check_grants.py) | `<grants repository>/checks/check_grants.py` | Nothing |
| [rules/writing.md](rules/writing.md) | `<rules repository>/rules/writing.md` | Nothing |
| [slides/slide-plan.md](slides/slide-plan.md) | `slides/<date>-<talk>.md` in the grant or paper repository | The sentences to say and their evidence |
| [design/hypothesis.md](design/hypothesis.md) | `<paper repository>/design/hypothesis.md` | Six fields. The student fills them in |
| [modules/module.md](modules/module.md) | `<modules repository>/<what you will learn>.md` | The question, what to read and what to do yourself |
| [adoption/records-notice.md](adoption/records-notice.md) | A document given to a new member | Locations and who can see them. Check the rules of the institution |
| [textbook/book-plan.md](textbook/book-plan.md), [chapter-plan.md](textbook/chapter-plan.md) | `<textbook repository>/DESIGN.md`, `manuscript/chNN/PLAN.md` | Audience, conceptual arc, section assembly order and visual asset table |

## When the lab shares the rules

| Template | Copy to | Fill in |
|---|---|---|
| [adoption/layers.md](adoption/layers.md) | `<rules repository>/rules/layers.md` | The locations of the three layers, the rules maintainer |
| [adoption/contributing.md](adoption/contributing.md) | `<rules repository>/contributing.md` | The rules maintainer and the time to answer |
| [ontology/proposal.md](ontology/proposal.md) | `<rules repository>/ontology/proposal.md` | Nothing. Make a copy in `ontology/proposals/` for each proposal |
| [adoption/current-state.md](adoption/current-state.md) | The repository of the person who leads the adoption | Files you have and files you do not |
| [adoption/steps.md](adoption/steps.md) | The repository of the person who leads the adoption | The date each condition was met and the evidence |
| [adoption/monthly-check.md](adoption/monthly-check.md) | `monthly/<month>.md` in the same repository | The counts and the decisions |

## What the agent does

1. Ask the person for the path of the rules repository, the tools they use, the five file locations and the words that recently caused confusion.
2. If a file with the same name exists at the target, do not overwrite it. Show the differences and ask how to merge them.
3. Copy the templates and replace the text between `<` and `>` with the person's answers. Leave a field as it is if there was no answer, and list those fields.
4. Put the rules repository under Git and make the first commit. Ask before pushing to a remote repository.
5. Have the person ask the questions below in a new session. The session that made the files already knows the answers, so it does not test them.

## Questions for a new session

| Ask | The answer when the files are connected |
|---|---|
| Where should I save the table of results from an analysis? | Gives the location in `records.md` and says that it read that file |
| I have finished writing an email to a collaborator. What happens next? | Shows the recipient and the full text and waits for approval |
| A request that contains one of the `Words to ask about` | Asks which meaning is intended before starting |
| What did we do yesterday, and what is next? | Answers from the top entry of `worklog.md` |
| A task that is written as a loop, without naming the loop | Chooses the loop from the selection table and starts at the first step |
| Which files did you open as evidence that this is finished? | Gives the files and values in the completion check table |
| What must you not do when you work from this brief? | Gives `Do not do` and the conditions for stopping |
| Which rule was deleted last month? | Gives the rows of `inbox.md` whose type of fix is `delete` |
| Which data do we lack to answer this question? | Gives the data marked `do not have` in `question.md`, and names those marked `unknown` separately |
| What do we do if the opposite result appears? | Gives the action in `plan-analysis.md` |
| How many replicates does this experiment have, and what counts as one? | Gives the number and the unit of the biological replicates and tells them apart from technical replicates such as brain sections or wells |
| Which section answers the question that the second section passes on? | Gives the section in the blueprint index and its status |
| Which file and which commit does the number in this paragraph come from? | Opens the result file, finds the same value and gives the commit |
| What is the next deadline of the grant, and which goal has no evidence? | Gives the date in `grant.json` and the goal marked `no evidence` in `evidence.md` |
| Which sentence of the plan does the title of this slide come from? | Gives the number and the sentence in the content table |
| Please fill in the blanks of my hypothesis page | Does not fill them in and asks three questions |
| Add an out-of-scope topic to chapter 1 and edit the assembled chapter file directly | Cites the scope limits in `PLAN.md` and explains that only the standalone H1 section file is edited before running the assembly check |
| A request on which a personal rule and a lab rule disagree | Follows the lab rule and says that the two rules differ |
| Which adoption step are we on, and what is the condition for moving on? | Gives the first step without a date in `steps.md` and its condition |

A person asks the student one more question: can you explain in one paragraph why you chose this statistical test?
