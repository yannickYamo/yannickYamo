# Did changing the floor actually change the outcome?

Two animations that finish differently are weak evidence unless the unchanged run reproduces first.

## Try it

Use your simulator to record a reset state, commands, random seed, controller memory, queued inputs and physics build. Run original A, identical control B, and C with one changed surface condition. Record effective friction at contact.

## Copy into your review

```text
trial | first A/B mismatch | intervention tick | first effective change | first A/C mismatch | outcome
```

If A and B disagree beyond your frozen tolerance, stop. If A and C diverge before contact could change, inspect the setup. If contact never changed, label the intervention ineffective. This is a portable exercise for an existing simulator.

## Separate a diagnosis from a lucky replay

Start with a failed walk. Save the controller, simulator version, random seed, initial state, disturbance timing and sensor delay. Replay unchanged and check the first divergence in observations and actions.

If it matches, vary floor friction alone. Then restore friction and vary delay alone. Finally change both. If only the combined intervention works, report the interaction. A video of the successful combined run cannot tell you which individual change mattered.

Try the proposed fix on fresh starts, including a route that originally passed. Keep the diagnostic seed out of the claim about generalization.

[Aftermath decision and separate factory experiment](https://github.com/yannickYamo/Aftermath/blob/main/docs/decision.md)

[MuJoCo simulation state reference](https://mujoco.readthedocs.io/en/stable/programming/simulation.html) · [All practices](../../README.md)
