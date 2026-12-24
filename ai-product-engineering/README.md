# AI Product Engineering

**Test a model upgrade, investigate an agent failure or decide whether a product is ready to ship.** I’m [Yannick Maurice](https://github.com/yannickYamo). I share the checks I use in my projects and templates you can adapt to yours.

## Run a regression check

A new version passes more tests overall. Which customers lost something that used to work?

From this collection’s root, run the [Python comparison](evaluations/paired-regression-testing/compare.py) on [five sample cases](evaluations/paired-regression-testing/example.csv). You only need Python 3.

```sh
python3 evaluations/paired-regression-testing/compare.py evaluations/paired-regression-testing/example.csv
```

Look for `morning-route` under `lost`. The update gained two cases and lost one. [Try your own CSV](evaluations/paired-regression-testing/README.md).

## Copy a file into your project

| What you need to decide | Reusable file | Worked example or exercise |
| --- | --- | --- |
| Which workflows can move to a new model? | [Migration checklist](templates/model-migration.md) | [Compare three configurations](model-launches/model-migration/README.md) |
| What happened after the agent retried a request? | [Incident worksheet](templates/agent-incident.md) | [Reconcile room reservations](agents/retry-reconciliation/README.md) |
| Is a controller update ready for a wider trial? | [Release memo](templates/release-decision.md) | [Review 80 simulated walks](physical-ai/policy-rollouts/README.md) |
| Who loses service when demand grows? | [Capacity worksheet](templates/capacity.csv) | [Replay a satellite network](physical-ai/shared-capacity/README.md) |
| Can a customer finish the task unaided? | [Usability test](templates/usability-test.md) | [Evaluate a booking flow](product-design/automated-checks-vs-usability/README.md) |
| Which customers should see the first demo? | [Buyer interview](templates/buyer-interview.md) | [Choose a first market](product-growth/first-market/README.md) |

## Explore 21 guides by topic

## Model launches

- [Did the model change or did the request fail?](model-launches/provider-compatibility/README.md)
- [Should everyone move to the new model?](model-launches/model-migration/README.md)
- [When is extra model reasoning worth paying for?](model-launches/thinking-and-effort/README.md)
- [What happens when the answer stops halfway?](model-launches/structured-output-regressions/README.md)

## Evaluations and regression tests

- [A real quote can support a false conclusion](evaluations/semantic-grounding/README.md)
- [Does the winner change when you swap the order?](evaluations/blind-comparisons/README.md)
- [Which numbers may change after a refactor?](evaluations/golden-datasets/README.md)
- [Which previously successful tasks failed after the update?](evaluations/paired-regression-testing/README.md)

## Agents and observability

- [Did a retry create two room reservations for one customer request?](agents/retry-reconciliation/README.md)
- [What should Undo do after a human edits the same field?](agents/mcp-human-oversight/README.md)
- [What should an agent do when forced tool use fails?](agents/tool-use-reliability/README.md)
- [What should you record when an agent fails?](agents/execution-records/README.md)

## Physical AI and operations

- [Can a satellite network serve every area it covers?](physical-ai/shared-capacity/README.md)
- [Should we release a robot controller that loses seven previously successful walks?](physical-ai/policy-rollouts/README.md)
- [Should a robotaxi depot change dispatch rules before buying more power?](physical-ai/depot-capacity/README.md)
- [Did changing the floor actually change the outcome?](physical-ai/robotics-counterfactuals/README.md)
- [What did a matching simulation actually prove?](physical-ai/simulation-validation/README.md)

## Product design and UX

- [The page passed every check and made booking harder](product-design/automated-checks-vs-usability/README.md)
- [Which design helps a customer reserve equipment faster?](product-design/evaluating-design-agents/README.md)

## Product marketing and growth

- [Who should see the first demo?](product-growth/first-market/README.md)
- [Did the demo earn a second visit?](product-growth/activation/README.md)

## Share an exception

If you try a check and it misses a failure, share the smallest example you can disclose, the result you expected and what happened. Remove customer data, credentials and private logs.
