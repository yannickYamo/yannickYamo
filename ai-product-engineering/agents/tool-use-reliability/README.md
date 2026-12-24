# What should an agent do when forced tool use fails?

An unsupported tool setting and a declined request need different handling. Repeating both blindly can multiply spend.

## Try it

Stub one explicit unsupported-option response and one unrelated failure. Allow one compatible retry only for the first. Verify the second stops. Check that the fallback actually returns the required tool and validated arguments.

## Copy into your review

```text
attempt | provider response | fallback reason | next request diff | valid call | cost
```

For tools with side effects, test replay with a disposable stub and an idempotency key. Stop when execution state is unknown. A transport success alone says nothing about task completion.

## Choose a fallback from the evidence

| Observation | Next step | Assertion for a test double |
| --- | --- | --- |
| Provider rejects a required tool setting before generation | Surface the unsupported configuration or use a preapproved compatible endpoint. | No tool ran. |
| Model returns prose where a typed result is required | Mark the result unusable and preserve the response type. | No downstream write occurs. |
| Tool times out after dispatch | Look up the logical operation before another write. | One user intent can have many attempts. |
| User declines the action | Stop and explain what remains unchanged. | No alternate route performs it. |

Add a success control for each transport. A fallback that always refuses can pass every negative test and leave users unable to finish.

[Reconcile a timed-out write](../retry-reconciliation/README.md)

[Atelier provider tests](https://github.com/yannickYamo/atelier/blob/main/tests/atelier-model-agnostic.test.ts) · [All practices](../../README.md)
