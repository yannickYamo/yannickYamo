# When is extra reasoning worth paying for?

A short rewrite and a long synthesis may need different defaults. A combined average can send both to the expensive setting.

## Try it

Within each task class, pair supported settings on identical inputs. Alternate order. Record requested and accepted settings separately. Keep the budget and judge fixed. Include fallbacks as their own condition. Measure from submit to usable answer.

## Copy into your review

```text
task | requested effort | effective effort or unknown | accepted | total cost | wall time | retries
```

If one setting costs $6 for 10 accepted tasks and another costs $8 for 16, the latter costs $0.50 per acceptance versus $0.60. This invented example illustrates the denominator. Also check rejection rate and latency before choosing a default.

## Make sure the load generator kept up

Imagine scheduling 100 requests in ten seconds. The client sends 60, the service completes 54 by the deadline and 48 meet the quality bar. The offered load was 10 requests per second, the delivered load was 6 and useful throughput was 4.8. Inspect the 40 unsent requests before attributing the gap to inference.

Record scheduled time, actual send, first token and final validation. Compare queue delay and time to useful output separately. Hold input lengths, output limits, caching conditions and concurrency fixed across effort settings. Include timed-out work in the cost ledger.

For the newsletter pilot, the local CLI also starts a process. Use direct endpoint measurements before setting an API latency target.

[Request handling in Atelier](https://github.com/yannickYamo/atelier/blob/main/providers/anthropic.ts) · [All practices](../../README.md)
