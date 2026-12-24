# Did changing the floor actually change the outcome?

Two animations that finish differently are weak evidence unless the unchanged run reproduces first.

## Try it

Use your simulator to record a reset state, commands, random seed, controller memory, queued inputs and physics build. Run original A, identical control B, and C with one changed surface condition. Record effective friction at contact.

## Copy into your review

```text
trial | first A/B mismatch | intervention tick | first effective change | first A/C mismatch | outcome
```

If A and B disagree beyond your frozen tolerance, stop. If A and C diverge before contact could change, inspect the setup. If contact never changed, label the intervention ineffective. This is a portable exercise for an existing simulator.

[MuJoCo simulation state reference](https://mujoco.readthedocs.io/en/stable/programming/simulation.html) · [All practices](../../README.md)
