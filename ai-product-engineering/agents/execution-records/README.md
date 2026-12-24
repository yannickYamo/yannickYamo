# What should a failed run leave behind?

A CLI may make the model call itself. A host plugin may only witness the final message. Both can produce a record with very different evidence.

## Try it

Write a trace for the same operation through both paths. Link parent run, tool attempt and final validation with IDs. Keep raw prompts out of shared telemetry. Check that unobserved costs remain unknown and retries count even after failure.

## Copy into your review

```text
run_id | parent | stage | source | model requested/reported | duration | attempts | cost basis | result
```

Sort by slowest stage, then inspect the first failure and the fallback. Mark a witnessed answer separately from measured model usage. This is a suggested trace design.

## A second example on tiny hardware

In [Epitaph](https://github.com/yannickYamo/epitaph), a buffer keeps text flowing while the Raspberry Pi slows. Time between words on screen and time to generate a word can tell different stories. In your own streaming system, trace generation, queue depth and display separately. Which metric would warn you before the user notices a pause?

## Follow one request across a timeout

This invented trace shows why an incident needs both an attempt ID and a business operation ID. Times are relative to the start of the request.

| Time | Source | Operation | Attempt | Evidence |
| ---: | --- | --- | --- | --- |
| 0 ms | Client | Q7 | A1 | Requested one room |
| 810 ms | Client | Q7 | A1 | Timed out, effect unknown |
| 920 ms | Client | Q7 | A2 | Received booking B8 |
| 2,100 ms | Provider | Q7 | — | Complete record contains active bookings B7 and B8 |

At 920 ms a support agent can confirm B8 exists. Only the last row establishes the duplicate. Keep the original timeout event when reconciliation arrives. Otherwise a replay will suggest the agent knew the outcome before retrying.

For a rollout, count distinct operations that have reached the reconciliation deadline. Report confirmed duplicates divided by fully reconciled operations, alongside the fraction still unresolved among all due operations. If the provider stops exporting, the first rate can look excellent while the second climbs. Pause expansion until evidence catches up.

Sample apparently successful runs as well as errors. Keep all known duplicates in an incident set and a separate random sample for estimating prevalence. Mixing those samples inflates the apparent failure rate.

[Work through the booking evidence](../retry-reconciliation/README.md)

[Atelier execution records](https://github.com/yannickYamo/atelier/blob/main/core/runtime/record.ts) · [All practices](../../README.md)
