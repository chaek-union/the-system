# Words and status values of the research blueprint

This file defines the objects, links and status values used in a blueprint. The current status of a paragraph is written only in the blueprint.

## Objects

| Object | Notation | Where it is written |
|---|---|---|
| Section | `R1` | Section order table in the blueprint index |
| Paragraph | `R1.P1` | Heading in the section page |
| Panel | `1a` | Panel table in the figure page |
| Result | `A1` | Result codes table in the blueprint index |
| Reference | `L1` | References table in the blueprint index |

## Links

| Link | From and to | Meaning | Where it is written |
|---|---|---|---|
| Analysis evidence | Paragraph or sentence to result | This number came from this result file | `Analysis evidence` of the paragraph, code at the end of the sentence |
| Literature evidence | Paragraph or sentence to reference | This fact was checked in this original paper | `Literature evidence` of the paragraph, code at the end of the sentence |
| Panels | Paragraph to panel | This paragraph describes this panel | `Panels` of the paragraph |
| Values from | Panel to result | The values in this panel came from this result file | Panel table in the figure page |
| Order | Section to section | The later section answers the question the earlier one passed on | `Answered in` in the section order table |

## Status of a paragraph

| Value | When to use it | What to write with it |
|---|---|---|
| planned | It is decided what the paragraph will say | Nothing |
| waiting | It cannot be written until a result arrives | Result code, person in charge, date the waiting began |
| drafted | The manuscript text and its evidence are written | Nothing |
| confirmed | The person in charge opened the evidence files and compared them with the text | Who compared them, date |

- An agent may change a status up to `drafted`. A person decides `confirmed`.
- If the text or a result of a `confirmed` paragraph changes, set it back to `drafted`.
- A blank cell means that nothing has been done yet. If you looked and found nothing, write `none` and where you looked.
