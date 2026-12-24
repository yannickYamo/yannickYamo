# What should Undo do after a human edits the same field?

An agent and a person share one engineering design. The agent changes a parameter. The engineer sees the old and new values and can undo the change. What if they change it again before clicking Undo?

## Inspect the evidence

Read the MCP guide's write and undo rules. In a disposable local design, record the starting value, request an agent change, edit that field in the page and attempt to undo the older action. Check the latest human value survives and the conflict is visible.

[Primary source](https://github.com/yannickYamo/MotionSim/blob/main/docs/MCP.md) · [Further reading](https://github.com/yannickYamo/MotionSim/blob/main/tests/test_golden.py)

## The product decision

Treat stale undo as a conflict. Separate the session contract from numerical correctness. The second link shows how stable engineering figures are tested. A green numerical suite cannot prove that the right edit survived.

## Copy into your review

```text
change ID | actor | previous value | proposed value | current value | safe to undo?
```

[Back to the collection](../../README.md)
