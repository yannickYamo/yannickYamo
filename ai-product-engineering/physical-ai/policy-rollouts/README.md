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

[Back to the collection](../../README.md)
