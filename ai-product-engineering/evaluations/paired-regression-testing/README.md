# Which cases got worse?

A candidate can improve the total while losing a customer’s most important task. Use [compare.py](compare.py) to name the individual gains and losses. Download it and [example.csv](example.csv) to the same folder. Python 3 needs no extra packages.

```sh
python3 compare.py example.csv
```

The five invented cases yield a net gain of one. The morning route failed, rain and night improved, clear stayed successful and crowded still failed. These are teaching data.

## Use your own results

Use the exact header `id,current,candidate`. One row per matched task and seed. Use 1 for pass and 0 for fail. Compare the same rubric and inputs. Keep unknowns and missing trials in a separate exception log and withhold the verdict until reconciled. The script rejects incomplete rows but cannot see omitted tasks or verify the pairing.

Read the lost IDs first. Replay one and ask who depends on it. [Write your release rule](../../physical-ai/policy-rollouts/README.md). For tests, run `python3 -m unittest test_compare` in this directory.

## Ask what would reverse the decision

Aftermath gained 13 walks and lost seven. Suppose a lost finish costs an operator two interventions and a recovery saves one. In that illustrative scenario the change adds 14 interventions and saves 13. At equal cost it saves six. The break-even ratio is 13/7, about 1.86, assuming equal exposure and no other changes.

Those weights are hypothetical. Ask an operator which routes have a fallback and how often each condition occurs. Keep protected failures visible even if an average cost calculation favors release.

For stochastic models, repeat each input under both versions. Track results per input and repeat. Ten generations of one brief still represent one customer task. Report missing pairs separately before running the strict CSV check.

[Inspect the four disturbance groups](../../physical-ai/policy-rollouts/README.md)

[Back to the collection](../../README.md)
