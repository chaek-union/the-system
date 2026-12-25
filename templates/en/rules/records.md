# Where files go

This file decides where files are kept and where to look for them. [approval.md](approval.md) decides when deleting or moving a file needs approval.

| Kind of file | Location | Git |
|---|---|---|
| Code and plans | `<one Git repository per study>` | Yes |
| Raw data | `<raw data location>` | No |
| Analysis inputs and results | `<shared project folder>` | No |
| Manuscripts, slides and finished figures | `<shared paper folder>` | No |
| Files that can be made again | `<temporary folder>` | No |

- Never change raw data. If something needs correcting, make a copy among the analysis inputs, because results can be reproduced only while the original state still exists.
- Create every script in a Git repository from the start, even one you will use once, because files in the temporary folder are deleted without notice.
- When you save a result, give its location, the script that made it and the input files in your answer.
- If the table does not list a kind of file, ask where it goes instead of guessing. Once that is decided, add a row.
