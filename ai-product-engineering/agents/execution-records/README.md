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

[Atelier execution records](https://github.com/yannickYamo/atelier/blob/main/core/runtime/record.ts) · [All practices](../../README.md)
