# A real quote can support a false conclusion

Consider an invented source saying a company expects to reach $100m by 2028. Copy the source perfectly, then claim it has already reached $100m. The quote is genuine. The tense changed the claim.

## Inspect the evidence

Read the round-three table. Across 24 pages, the share of delivered claims whose quotes did not state them fell from 34% to 12%. The guard retained 572 of 855 true claims. That missed the 70% retention target.

[Primary source](https://github.com/yannickYamo/receipts/blob/main/EVALS.md) · [Further reading](https://github.com/yannickYamo/receipts/blob/main/src/receipts/mcp_server.py)

## The product decision

Track true statements removed alongside unsupported ones delivered. The study was on 0.2.0 and the repository lacks the full round-three run files. This is a reported result with a specified denominator, not a head-to-head benchmark.

## Copy into your review

```text
claim | source | exact quote | qualifiers | supported, contradicted or missing | action
```

## Find where the claim changed

Give a research agent one source. Ask it to save a note, retrieve that note in a fresh session and write a recommendation. Inspect each version in order.

| Stage | Example text | Verdict |
| --- | --- | --- |
| Source | Management expects revenue to reach $100m by 2028. | Forecast |
| Saved note | Revenue target of $100m by 2028, according to management. | Attribution preserved |
| Retrieved summary | Revenue reached $100m. | Forecast became a result |
| Recommendation | Expand because revenue already reached $100m. | Depends on the unsupported result |

The first repair belongs in the summarizer. Store the source span, date, speaker and whether the claim is observed or forecast. Test a second source where the milestone actually happened. A filter that rejects every mention of $100m will fail that control.

For Receipts, 855 − 572 = 283 true claims were removed. Retaining at least 70% would have required 599. Inspect a sample of those 283 before tightening the filter again.

[Back to the collection](../../README.md)
