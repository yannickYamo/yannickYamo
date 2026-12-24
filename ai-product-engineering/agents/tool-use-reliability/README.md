# What should an agent do when forced tool use fails?

An unsupported tool setting and a declined request need different handling. Repeating both blindly can multiply spend.

## Try it

Stub one explicit unsupported-option response and one unrelated failure. Allow one compatible retry only for the first. Verify the second stops. Check that the fallback actually returns the required tool and validated arguments.

## Copy into your review

```text
attempt | provider response | fallback reason | next request diff | valid call | cost
```

For tools with side effects, test replay with a disposable stub and an idempotency key. Stop when execution state is unknown. A transport success alone says nothing about task completion.

[Atelier provider tests](https://github.com/yannickYamo/atelier/blob/main/tests/atelier-model-agnostic.test.ts) · [All practices](../../README.md)
