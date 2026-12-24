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

## The value can match while the edit is stale

Start with a simulated setting of 10 at revision 1. The agent writes 12 at revision 2. A person writes 14 and later chooses 12 again at revision 4. Comparing values alone would authorize an undo that destroys a deliberate human choice.

Try this as a proposed acceptance test. Send the expected field revision with Undo and check it atomically when writing. On conflict, show the current value, the proposed restoration and who made the intervening edit. Offer a fresh, explicit change. Verify the audit record shows the conflict and no hidden write.

Measure how often people keep, revise or reject proposed changes. Inspect the reasons before expanding automatic actions. Silence can mean the reviewer never saw the change.

[Back to the collection](../../README.md)
