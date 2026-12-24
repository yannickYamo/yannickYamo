# Did a retry create two room reservations for one customer request?

A customer asks for one room reservation. The first request times out. The retry returns a confirmation. Would you tell the customer everything went well?

| What the agent saw | What the provider might have saved |
| --- | --- |
| Timeout, then success | One booking if the first request failed before commit |
| Timeout, then success | Two bookings if the first response disappeared after commit |

## Try it on a local database

In a [Faultdeck](https://github.com/yannickYamo/faultdeck) checkout with Node 22.13 or later, run the recorded benchmark check.

```sh
node experiment/benchmark.mjs --check
```

In the [152-run study](https://github.com/yannickYamo/faultdeck/blob/main/EVALS.md), 107 runs stored one booking, 27 stored two and 18 stored none. The agent reported success in every duplicate case. The trace flagged 72 risky retries. Checking the ledger separated the 27 duplicates from 45 harmless retries. These are deliberately injected faults in SQLite.

## Apply it to your tool

Pick one reversible test operation. Log the intended operation ID separately from each attempt ID. Simulate a failure before commit, then one after commit but before acknowledgment. Count distinct effects in a complete provider record. Do not count repeated reads of the same receipt twice.

```text
operation | expected effects | attempts | observed receipts | confirmed effects | unresolved? | release owner
```

For a single requested booking, hold on zero or multiple confirmed effects. If the ledger is unavailable or incomplete, label the result unresolved. A blanket ban on retries could hide dropped work.

## How much work would a reviewer inherit?

If every flagged retry opened a ticket, 45 of 72 tickets would describe a harmless retry. That gives 27/72, or 37.5% precision for detecting duplicates in this deliberately fault-heavy sample. The ledger check found all 27 duplicates with zero false alarms here. The 18 missing bookings need their own check. A duplicate detector can pass while a customer has no room.

Try this exercise with one request ID and two attempt IDs. The first call times out. The second returns receipt R2.

| Provider evidence for that request | What to tell the customer | Next action |
| --- | --- | --- |
| Complete record contains R2 twice with the same booking ID | One room is reserved. | Deduplicate the receipt. |
| Complete record contains two distinct active bookings | We found two bookings and are checking them. | Stop retries and route for resolution. |
| The provider export ends before the retry | We’re still checking your reservation. | Reconcile again after the export catches up. |

Keep the logical request ID stable across retries. Where the provider supports idempotency, verify its key scope and expiry in a sandbox. Test two genuinely separate reservations for the same dates as a negative control.

[Trace design](../execution-records/README.md) · [All practices](../../README.md)
