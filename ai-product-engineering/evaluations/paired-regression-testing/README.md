# Which cases got worse?

A candidate can improve the total while losing a customer’s most important task. Use [compare.py](compare.py) to name the individual gains and losses. Download it and [example.csv](example.csv) to the same folder. Python 3 needs no extra packages.

```sh
python3 compare.py example.csv
```

The five invented cases yield a net gain of one. The morning route failed, rain and night improved, clear stayed successful and crowded still failed. These are teaching data.

## Use your own results

Use the exact header `id,current,candidate`. One row per matched task and seed. Use 1 for pass and 0 for fail. Compare the same rubric and inputs. Keep unknowns and missing trials in a separate exception log and withhold the verdict until reconciled. The script rejects incomplete rows but cannot see omitted tasks or verify the pairing.

Read the lost IDs first. Replay one and ask who depends on it. [Write your release rule](../../physical-ai/policy-rollouts/README.md). For tests, run `python3 -m unittest test_compare` in this directory.

[Back to the collection](../../README.md)
