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

[Trace design](../execution-records/README.md) · [All practices](../../README.md)
