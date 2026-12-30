# The demo works. Would you ship it?

[Lab 01 · Test a fact checker](case-studies/receipts/README.md) · [Lab 02 · Run a robotaxi depot](case-studies/depot-twin/README.md)

I ran the prompts from an open-source sales agent to help me sell Freshdesk against Zendesk. It wrote a comparison a rep could take into a call. Then I tried to check the prices.

My audit flagged **175 details across 109 lines**. None of those lines included a link. The agent had written VERIFY on its own work 23 times. If a customer challenged a price, I’d have to find the source myself.

I built [Receipts](https://github.com/yannickYamo/receipts) to check the evidence behind each claim. It caught every unsupported claim on one test and missed 16 on the next. You can run both.

## [Lab 01 · Can you fool a fact checker with a real quote?](case-studies/receipts/README.md)

Six Python experiments on grounding, hallucination detection and evaluation design. Run them offline with Python 3.10 or later. No API key required.

```sh
# From the profile repository root
python3 ai-product-engineering/case-studies/receipts/run.py
```

[Build](case-studies/receipts/step1_build.py) · [Break](case-studies/receipts/step2_break.py) · [Measure](case-studies/receipts/step3_measure.py) · [Improve](case-studies/receipts/step4_improve.py) · [Decide](case-studies/receipts/step5_decide.py) · [Monitor](case-studies/receipts/step6_monitor.py)

### Release review

| Before shipping | What we learned | Evidence |
| --- | --- | --- |
| What does the baseline miss? | Code alone missed all 10 changes in meaning. | [Replay](case-studies/receipts/step3_measure.py) |
| Did the change help? | On fresh cases from familiar categories, the reader blocked the remaining 24 errors. None of 60 escaped. | [Replay](case-studies/receipts/step4_improve.py) |
| What still breaks? | An agent that saw the code got 16 of 40 deliberately false claims through. | [Saved decisions](case-studies/receipts/outcomes.csv) |
| Did the next fix hold? | A later reader missed 5 of those same 40 and 1 of 40 new attacks. | [Reported only](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md#L257-L262) |
| What does the user lose? | The checker removed 16 of 59 page-supported claims in one comparison. | [Replay](case-studies/receipts/step5_decide.py) |
| What does it cost? | The later reader averaged 5.52 seconds per claim at $0.36 per 100 claims at list price. | [Reported only](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md#L267) |
| What remains unverified? | Independent human validation of the claim labels and ongoing production performance. | [Evidence limits](case-studies/receipts/README.md#what-the-evidence-can-and-cant-tell-you) |
| What would I ship? | An internal trial that moves uncertain claims to the front of the review queue. Every claim stays in the draft. | [Pilot rules](case-studies/receipts/README.md#what-i-would-release) |

The replay uses saved judgments from the original reader. The later study used a different version and its raw runs are unavailable. The proposed pilot has yet to run.

### Where the example came from

I replayed the prompts from the [Awesome LLM Apps sales agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/4b2ac4a47c063bd30402b1a49181a0b4d6bd978b/advanced_ai_agents/multi_agent_apps/agent_teams/ai_sales_intelligence_agent_team) with Claude Sonnet and Claude Code search, skipping the image stage. This was one adapted run. A missing link tells us how hard a detail is to verify. It says nothing about whether the detail is correct.

The [audit](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/baseline/AUDIT.json) counted pattern matches including quotes, attributions, prices and dates. A manual review of 40 sampled matches found 32 checkable facts, 28 distinct. The [replay method](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/baseline/run.py) is public. The original comparison is unpublished.

## [Lab 02 · Would a better forecast get more riders home?](case-studies/depot-twin/README.md)

If I send a robotaxi back to charge now, will someone need it in ten minutes? I built [Depot Twin](https://github.com/yannickYamo/depot-twin) to see how those decisions play out across a fleet.

[Download the interactive lab](https://github.com/yannickYamo/yannickYamo/raw/refs/heads/main/ai-product-engineering/case-studies/depot-twin/lab.html) and open the HTML file in your browser. Run a 100-car depot, add a Friday night concert and see how many people get a ride. Then break the forecast and decide whether to let a backup rule take over.

[![Compare last week, an adjusted eight-week average, XGBoost and Chronos-2 over 26 weeks in Chicago.](case-studies/depot-twin/forecast.svg)](case-studies/depot-twin/README.md)

Prefer Python? From the repository root, run all six experiments offline with Python 3.10 or later.

```sh
python3 ai-product-engineering/case-studies/depot-twin/run.py
```

[Build](case-studies/depot-twin/step1_build.py) · [Break](case-studies/depot-twin/step2_break.py) · [Measure](case-studies/depot-twin/step3_measure.py) · [Improve](case-studies/depot-twin/step4_improve.py) · [Decide](case-studies/depot-twin/step5_decide.py) · [Monitor](case-studies/depot-twin/step6_monitor.py) · [Review your own results](case-studies/depot-twin/review.py)

### Release review

| What I wanted to know | What I found | Try it |
| --- | --- | --- |
| Which forecast won? | One hour ahead in Chicago, Chronos-2 had 23 wins, two losses and one tie against XGBoost. I haven’t tested it in the depot. | [Compare weeks](case-studies/depot-twin/step3_measure.py) |
| Could a perfect forecast help? | In a separate power-limited simulation, all four forecasts served 87.72% of requests. | [Change the charging power](case-studies/depot-twin/depot.py) |
| Did the cheapest rule meet the 99% target? | It averaged 99.03% but missed the target in three of five runs of the same week. | [Check each run](case-studies/depot-twin/step5_decide.py) |
| Did the fallback help? | At 1,000 cars, switching cost 121 rides per 10,000 over seven days. The fleet ended with more charge. | [Replay the fault](case-studies/depot-twin/step6_monitor.py) |
| What would I pilot? | Alert the operator and test the backup in parallel. Automatic switching stays off. | [Read the lesson](case-studies/depot-twin/README.md) |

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
