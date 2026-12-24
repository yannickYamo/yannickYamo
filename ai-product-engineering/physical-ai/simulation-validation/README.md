# What did a matching simulation actually prove?

Repeating a number, agreeing with another implementation and matching hardware are three different claims.

## Try it

Run the same test input twice. Then compare a short trace with a second implementation. Finally reserve a separate column for a bench measurement with uncertainty. Track the first disagreement before averaging.

## Copy into your review

```text
quantity | repeat error | independent solver error | measured error | operating range | unknowns
```

Choose one reference case with an analytical answer. If no hardware data exists, say so. Avoid promoting software consistency into a physical accuracy claim.

[MotionSim validation boundaries](https://github.com/yannickYamo/MotionSim/blob/main/README.md#how-far-to-trust-it) · [All practices](../../README.md)
