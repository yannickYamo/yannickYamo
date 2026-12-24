# What happens when the answer stops halfway?

A valid prefix can look persuasive. A consumer must know whether it received the entire object.

## Try it

Stub the response at the adapter boundary. Try a complete object, a cut-off response, a refusal and an empty response. Check the stop reason before parsing. Assert no partial result reaches storage as a success.

## Copy into your review

```text
complete + valid schema => accept
truncation => incomplete
refusal => declined
empty or invalid => unusable
```

A retry changes user cost and time. Keep both attempts visible. A deliberately tiny token limit tests this only on paths that enforce it.

## Test a response that parses and still fails

Ask for two named items, A and B. Return a valid JSON object containing only A, with a normal stop reason. This should pass JSON parsing and fail the task contract. Next return both items with duplicate ID A. The count passes and the identity check fails.

Separate transport completion, schema validity and task completeness in the trace. When a retry succeeds, keep the first stop reason and its spend. If another attempt exceeds the remaining budget, return a recoverable failure and leave the last complete saved version untouched.

[Compare the provider paths](../provider-compatibility/README.md)

[Negative probe in the conformance suite](https://github.com/yannickYamo/atelier/blob/main/core/inference/provider-conformance.ts) · [All practices](../../README.md)
