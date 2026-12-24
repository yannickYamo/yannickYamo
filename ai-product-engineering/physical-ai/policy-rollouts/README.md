# Would you trade seven reliable walks for thirteen recoveries?

I tested a controller update on 80 simulated walks. The update finished six more walks overall. Seven previously successful walks failed. I held the update.

**How many did it rescue?** Each lost walk cancels out one gain. The update must have rescued 6 + 7 = 13. The remaining 60 walks had the same outcome in both versions. These figures alone cannot tell you how many of the 60 were successes.

## Borrow the release rule

Write the rule before comparing versions. For a route the operator depends on every morning, I’d hold a candidate that introduces a reproducible failure until the route has a tested fallback. A different use case might tolerate some losses. Ask who pays for each one.

```text
Protected task and owner:
Failure we will not accept:
Matched starts | gained | lost | unchanged:
First loss to replay:
Decision and fallback:
Evidence that would reverse it:
```

Use the [comparison script](../../evaluations/paired-regression-testing/README.md) on your own trials. Read the [Aftermath release decision](https://github.com/yannickYamo/Aftermath/blob/main/docs/decision.md). Of the 60 unchanged walks, 34 succeeded twice and 26 failed twice. The [readiness report](https://github.com/yannickYamo/Aftermath/blob/main/reports/readiness.md) separates replay checks from the release decision. These are simulated walks.

## Where did the extra finishes come from?

The [machine-readable decision](https://github.com/yannickYamo/Aftermath/blob/main/reports/release-decision.json) includes one clean control in the moderate study. Both versions passed it. Remove that row to recover the 80 disturbed starts in the decision memo.

| Disturbance | Current finishes | Candidate finishes | Gained | Lost |
| --- | ---: | ---: | ---: | ---: |
| Side push | 14/20 | 12/20 | 0 | 2 |
| Sensor delay | 7/20 | 5/20 | 2 | 4 |
| Slip | 1/20 | 11/20 | 10 | 0 |
| Combined | 19/20 | 19/20 | 1 | 1 |

Cover the last two columns. Would you have investigated the combined condition? Both controllers finished 19 times, yet they failed on different starts. That is why I keep the starting conditions with every result.

For the next experiment, replay the four lost delay cases and the two recoveries. Capture the first late observation, the next command and time to regain balance. Then vary the delay on fresh starts. Report recovery without intervention separately from eventual completion. A single successful walk tells us little about a full shift.

[Back to the collection](../../README.md)
