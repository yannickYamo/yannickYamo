# What happened after the timeout?

Record one intended operation. Use synthetic or redacted identifiers. Record the expected number of effects and who can verify them.

| Attempt | Operation ID | Request ID | Time | Agent observation | Provider effect ID | Evidence source |
| --- | --- | --- | --- | --- | --- | --- |
| Original | | | | | | |
| Retry | | | | | | |

- Does the external record cover the entire reconciliation window?
- How many distinct effects occurred for this one operation?
- Is the result confirmed, missing, duplicated or unresolved?
- Which layer should change? Who will own the fix?

Test failures before and after the write in an isolated fixture. Preserve both tests. Never repeat a real customer transaction to reconstruct an incident.
