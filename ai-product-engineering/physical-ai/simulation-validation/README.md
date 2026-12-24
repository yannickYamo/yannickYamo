# What did a matching simulation actually prove?

Repeating a number, agreeing with another implementation and matching hardware are three different claims.

## Try it

Run the same test input twice. Then compare a short trace with a second implementation. Finally reserve a separate column for a bench measurement with uncertainty. Track the first disagreement before averaging.

## Copy into your review

```text
quantity | repeat error | independent solver error | measured error | operating range | unknowns
```

Choose one reference case with an analytical answer. If no hardware data exists, say so. Avoid promoting software consistency into a physical accuracy claim.

## Write the narrowest claim the evidence permits

| Evidence | What I would publish | What remains open |
| --- | --- | --- |
| Repeated run matches | The pinned configuration reproduces this trajectory. | Shared modeling error |
| Independent solver agrees | Two implementations agree in the tested range. | Whether their shared assumptions hold |
| Bench measurement agrees | The measured quantity matches within stated uncertainty at this operating point. | Untested loads, temperatures and devices |

Before a future hardware trial, pick one observable such as joint angle over time. Define the clock alignment, sampling rate and error tolerance before looking at measurements. Preserve raw and aligned traces so a time shift cannot quietly hide sensor delay. The Aftermath walk study remains simulation-only.

[MotionSim validation boundaries](https://github.com/yannickYamo/MotionSim/blob/main/README.md#how-far-to-trust-it) · [All practices](../../README.md)
