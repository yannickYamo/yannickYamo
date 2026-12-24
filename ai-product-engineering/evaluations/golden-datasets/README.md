# Which numbers may change after a refactor?

A solver can still run after a unit error. Protect one engineering result a customer actually reads, including its unit.

## Try it

Pin the input, solver settings, reference result and rationale for tolerance. Perturb a fixture deliberately and make sure the test fails. Review any intended baseline update separately from the implementation.

## Copy into your review

```text
quantity | input ID | expected | observed | unit | tolerance | independent reference | reviewer
```

An unchanged result can still be wrong. Pair the golden test with an independently solved case or measured reference. Document why any reference changed.

## Build a small reference set that can catch a bad change

For a motor simulation, start with a known steady speed. A shaft turning at 3,000 rpm makes 50 revolutions per second, about 314.16 mechanical radians per second. Check the label and value together. Swapping rpm and radians per second should fail even if the plot shape looks identical.

Add a zero-speed case with an absolute tolerance. A percentage error against zero is undefined. Then add one case near an operating limit and one incident that escaped a previous release. Record which cases developers tune against. Keep independently chosen cases for the release review.

When a solver changes, compare the old output, new output and independent calculation side by side. A reviewer should be able to explain why the new value is closer to the intended quantity before updating the fixture.

[MotionSim numerical checks](https://github.com/yannickYamo/MotionSim/blob/main/tests/test_golden.py) · [All practices](../../README.md)
