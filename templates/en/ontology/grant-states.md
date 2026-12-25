# Status of a grant

Change the status of a grant only when you have confirmed an event. The current value is written only in `grant.json`, and the reason for the change goes in `sources.md` of that grant. A `round` is one year or one phase of a grant for which a report or a review is prepared.

| Status | When a grant enters it |
|---|---|
| planning | A topic or a role to apply for is being discussed |
| applying | An application for a specific call is being prepared, or an interview is still to come after it was sent |
| submitted | The applicant has nothing left to do. The outcome of the review is written separately |
| active | The award notice or the agreement has been confirmed |
| closed | The agreement period has ended, or a closing notice has arrived |

- Write the outcome of the review (`pending`, `awarded`, `not awarded`) in a different field from the status. If you have not confirmed it, leave it as `null`.
- Do not change the status because someone says the report was sent. Submission, confirmation of receipt and closing are separate events.
- If you could not open the notice, leave the status as it is and say what has to be checked.
