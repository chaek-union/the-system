# Changing the lab rules together

Anyone may propose a change to the rules, the loops or the ontology. These steps are written so that a person who has cloned only this repository can follow them to the end.

1. Make a branch and change one thing.
2. If you changed a rule file, run `tools/check_links.py`.
3. Fill in the fields below and send a pull request. For a new word, write `ontology/proposal.md` first.
4. `<rules maintainer>` reads it and accepts it, or returns it with a reason, within `<number>` days.

| Field | What to write |
|---|---|
| What happened | One or two sentences on when and what went wrong |
| What changed | File and sentence. One of add, change, delete or path |
| Test | What you asked a new session, and its answer |
| Left out | You checked that there are no names, contact details, unpublished results or paths on your own computer |

- If an agent wrote the pull request, the sender still reads it to the end and sends it under their own name.
- The PI decides pull requests that change the rules on approval or data.
