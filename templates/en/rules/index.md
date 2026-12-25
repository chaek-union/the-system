# Rule index

Find the row that matches what you are about to do and read that file from beginning to end. If several rows match, read all of them. If no row matches, say that there is no rule for this and do only things that can be undone.

| What you are about to do | File to read |
|---|---|
| Create, save, move or look for a file | [records.md](records.md) |
| Send, submit or delete something, spend money, or put a new kind of data into an AI tool | [approval.md](approval.md) |
| Check what a word in the request means | [ontology.md](../ontology/ontology.md) |

## Adding or changing a rule

- First look for the same content. If it exists, change it where it is. The text of a rule lives in one file only.
- Write the condition, the action and the reason, in that order. Write an exception inside the same rule, and only if a person decided it.
- When you add a file, add a row to the table above. A file that is not in the table is never read.
- Keep incidents, dates and names out of the rules. Put them in the commit message.
