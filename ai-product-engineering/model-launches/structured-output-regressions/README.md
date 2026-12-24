# What happens when the answer stops halfway?

A valid prefix can look persuasive. A consumer must know whether it received the entire object.

## Try it

Stub the response at the adapter boundary. Try a complete object, a cut-off response, a refusal and an empty response. Check the stop reason before parsing. Assert no partial result reaches storage as a success.

## Copy into your review

```text
complete + valid schema => accept\ntruncation => incomplete\nrefusal => declined\nempty or invalid => unusable
```

A retry changes user cost and time. Keep both attempts visible. A deliberately tiny token limit tests this only on paths that enforce it.

[Negative probe in the conformance suite](https://github.com/yannickYamo/atelier/blob/main/core/inference/provider-conformance.ts) · [All practices](../../README.md)
