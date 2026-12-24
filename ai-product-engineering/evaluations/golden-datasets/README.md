# Which numbers may change after a refactor?

A solver can still run after a unit error. Protect one engineering result a customer actually reads, including its unit.

## Try it

Pin the input, solver settings, reference result and rationale for tolerance. Perturb a fixture deliberately and make sure the test fails. Review any intended baseline update separately from the implementation.

## Copy into your review

```text
quantity | input ID | expected | observed | unit | tolerance | independent reference | reviewer
```

An unchanged result can still be wrong. Pair the golden test with an independently solved case or measured reference. Document why any reference changed.

[MotionSim numerical checks](https://github.com/yannickYamo/MotionSim/blob/main/tests/test_golden.py) · [All practices](../../README.md)
