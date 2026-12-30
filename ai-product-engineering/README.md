# AI Product Engineering

**How do you know an AI system got better for the people who use it?**

## [Start the course · Can you fool a fact checker with a real quote?](case-studies/receipts/README.md)

Run six Python experiments on grounding, hallucination detection and evaluation design. The course includes 339 saved decisions and runs offline without an API key.

```sh
# From the repository root with Python 3.10 or later
python3 ai-product-engineering/case-studies/receipts/run.py
```

## More experiments

I’m [Yannick Maurice](https://github.com/yannickYamo). I build the systems behind these experiments. Here are three decisions you can check against the evidence, including one where my first recommendation was wrong.

| What looked good | What changed the decision | Try it |
| --- | --- | --- |
| Every newsletter draft passed review. | The new model needed seven revisions across six briefs. The current model needed two. I’d hold the migration. | [Recalculate both trials](model-launches/model-migration/README.md) |
| The agent confirmed the room reservation. | In 27 fault tests it created a second reservation. Only the booking records could settle which retries were harmless. | [Investigate a timeout](agents/retry-reconciliation/README.md) |
| A robot controller finished six more walks. | Ten gains came from slippery floors. Performance dropped under side pushes and sensor lag. I kept the existing controller. | [Inspect the 80 paired walks](physical-ai/policy-rollouts/README.md) |

## Reproduce the model review

From the profile repository root, run these commands with Python 3.8 or later. No API calls, credentials or packages are required.

```sh
cd ai-product-engineering
python3 model-launches/model-migration/review.py
```

Look at the first and third rows. Both passed four briefs on the first try, yet the adapted prompt lost `p04`. Check the second run before deciding whether to adopt the prompt. The [36 observations](model-launches/model-migration/pilot.csv) contain scores and costs. The script recomputes the comparison without generating new drafts.

## Bring your own results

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

I’ve grouped the guides by the decisions I make when building and testing these products. Each one includes a project result or an exercise you can adapt.

### Model launches

- [Did the model change or did the request fail?](model-launches/provider-compatibility/README.md)
- [Every draft passed. Why hold the migration?](model-launches/model-migration/README.md)
- [When is extra model reasoning worth paying for?](model-launches/thinking-and-effort/README.md)
- [What happens when the answer stops halfway?](model-launches/structured-output-regressions/README.md)

### Evaluations and regression tests

- [A real quote can support a false conclusion](evaluations/semantic-grounding/README.md)
- [Does the winner change when you swap the order?](evaluations/blind-comparisons/README.md)
- [Which numbers may change after a refactor?](evaluations/golden-datasets/README.md)
- [Which previously successful tasks failed after the update?](evaluations/paired-regression-testing/README.md)

### Agents and observability

- [Did a retry create two room reservations for one customer request?](agents/retry-reconciliation/README.md)
- [What should Undo do after a human edits the same field?](agents/mcp-human-oversight/README.md)
- [What should an agent do when forced tool use fails?](agents/tool-use-reliability/README.md)
- [What should you record when an agent fails?](agents/execution-records/README.md)

### Physical AI and operations

- [Can a satellite network serve every area it covers?](physical-ai/shared-capacity/README.md)
- [Should we release a robot controller that loses seven previously successful walks?](physical-ai/policy-rollouts/README.md)
- [Should a robotaxi depot change dispatch rules before buying more power?](physical-ai/depot-capacity/README.md)
- [Did changing the floor actually change the outcome?](physical-ai/robotics-counterfactuals/README.md)
- [What did a matching simulation actually prove?](physical-ai/simulation-validation/README.md)

### Product design and UX

- [The page passed every check and made booking harder](product-design/automated-checks-vs-usability/README.md)
- [Which design helps a customer reserve equipment faster?](product-design/evaluating-design-agents/README.md)

### Product marketing and growth

- [Who should see the first demo?](product-growth/first-market/README.md)
- [Did the demo earn a second visit?](product-growth/activation/README.md)

## Turn a failure into a release test

1. Save one redacted failing case and a similar case that worked. Write down the customer’s intended outcome before reading the agent’s explanation.
2. Find the first point where the evidence disagrees with that outcome. A missing receipt, an inaccurate summary and an unavailable provider need different fixes.
3. Change one thing. Replay both cases, then check fresh examples the team never used to tune the fix. Keep failed and inconclusive runs in the report.
4. Name who can stop the rollout, what they will watch and what version they can restore. Use the [release memo](templates/release-decision.md) to record the tradeoff.

## Share an exception

If you try a check and it misses a failure, share the smallest example you can disclose, the result you expected and what happened. Remove customer data, credentials and private logs.
