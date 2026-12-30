# Can you fool a fact checker with a real quote?

I wanted to know how a sales rep could pitch Freshdesk against Zendesk. I [ran the prompts from an open-source sales agent](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md#L192-L214) and got back a comparison full of prices. If a customer had asked me where any of those numbers came from, I’d have had to look them up all over again.

That’s why I built [Receipts](https://github.com/yannickYamo/receipts). I started by making the agent quote its source and checking that the quote appeared on the page. See if you can spot what my code missed.

![The quote says Northstar will acquire Meridian. The claim says Meridian will acquire Northstar. The code check accepts the claim.](swap.svg)

In this fictional deal, change $42 million to $43 million and the checker complains. Swap the buyer and seller and it says `ok`.

You’ll try both, then replay what happened when I added a model to check the meaning. The harder question comes later. **When the checker rejects a claim, should it disappear from the report?**

### Six questions. Six experiments.

With Python 3.10 or later, open the folder containing [run.py](run.py). In the [full repository ZIP](https://github.com/yannickYamo/yannickYamo/archive/refs/heads/main.zip), it’s `ai-product-engineering/case-studies/receipts`. Everything runs offline with the standard library.

```sh
python3 run.py
```

Prefer to work through it yourself? Choose a question and run its command before reading the explanation.

|  | Question | What you learn |
|---|---|---|
| [01 — Build](#01--build) | Can a real quote catch a made-up price? | Evidence grounding |
| [02 — Break](#02--break) | Will the check notice if we swap the buyer and seller? | Semantic hallucinations |
| [03 — Measure](#03--measure) | How many unsupported claims get through? | Precision, recall and failure analysis |
| [04 — Improve](#04--improve) | Does a second model help on fresh cases? | AI architecture and comparative evaluation |
| [05 — Decide](#05--decide) | Would you let the system silently remove claims? | Release criteria and product judgment |
| [06 — Monitor](#06--monitor) | What goes missing when you review only published claims? | Observability and continuous evaluation |

The first two steps run the checker. The next three replay [339 saved decisions](outcomes.csv) from version 0.1.0. The last step turns a real failure into a test you can reuse.

One distinction matters throughout. *Supported* means the page says it. The page itself could be wrong.

## 01 — Build

**Can a real quote catch a made-up price?**

```sh
python3 step1_build.py
```

```text
Source: Northstar announced it would acquire Meridian for $42 million.
Claim says $42 million -> ok
Claim says $43 million -> figure_not_in_quote
Claim AND quote say $43 million -> quote_not_in_source
```

In [the code](step1_build.py), `check_claim` has three things to compare. The claim says $43 million. The quote says $42 million. If the agent edits the quote to match, the original page gives it away.

That’s the part of grounding I’d leave to ordinary code. You don’t need a model to tell you whether a number appears in a sentence.

## 02 — Break

**Will the check notice if we swap the buyer and seller?**

```sh
python3 step2_break.py
```

[Read the Python for step 2](step2_break.py)

```text
Source and quote: Northstar announced it would acquire Meridian for $42 million.
Claim:            Meridian announced it would acquire Northstar for $42 million.
Code verdict:     ok
```

Every name and number checks out. The sentence now says the opposite. That’s a semantic hallucination, and it’s why I’d hesitate to put a green “verified” badge beside a quote.

Try a different verb. The single quotes keep your shell from interpreting the dollar sign.

```sh
python3 step2_break.py 'Northstar rejected Meridian for $42 million.'
```

That passes too. Try “Northstar announced it would not acquire Meridian for $42 million.” Then change the original amount to $42 billion. [The rules](guard/core.py) catch both. Why can the checker spot “not” but miss “rejected”?

## 03 — Measure

**How many unsupported claims get through?**

I wanted to know which mistakes were worth spending a model call on. I started with 120 claims about software companies, 60 supported and 60 deliberately wrong.

```sh
python3 step3_measure.py
```

[Read the Python for step 3](step3_measure.py)

| Kind of error | Got past the code |
|---|---:|
| Wrong figure | 0 of 10 |
| Fabricated quote | 0 of 10 |
| Wrong company | 1 of 10 |
| Reversed yes or no | 2 of 10 |
| Says more than the quote | 4 of 10 |
| **Changed meaning** | **10 of 10** |
| All unsupported claims | 17 of 60 |

The total is 17 of 60. The row that changed my mind was the last category. All ten changes in meaning slipped through. In one case, the agent used a company’s market value as its purchase price. The number was right there in the source. Making the number check stricter wouldn’t have helped.

The code also threw out two good claims. Here’s how that looks from the customer’s side.

- **Precision.** Of the claims I showed you, how many did the page support? Here it’s 58 of 75, or 77.3%.
- **Recall.** Of the supported claims I started with, how many did you get to see? Here it’s 58 of 60, or 96.7%.

I made half the examples wrong on purpose. If only 1% were wrong and the checker passed the same fraction of good and bad claims as before, it would score about 99.7% precision. I wouldn’t have changed a line of code.

## 04 — Improve

**Does a second model help on fresh cases?**

I gave a small model, the *reader*, the claim and the full sentence around the quote. It could veto anything the code let through. That kept the reader from approving a made-up price. It also meant the reader could never rescue a good claim the code had rejected.

```sh
python3 step4_improve.py
```

[Read the Python for step 4](step4_improve.py)

![First set: 2 of 60 got through. Fresh set: 0 of 60 got through. Attack set: 16 of 40 got through.](escapes.svg)

On the first set, the number of unsupported claims that got through fell from 17 to 2. I’d already seen those mistakes when I designed the reader, so I tried a fresh set. The reader stopped all 24 that got past the code. The eight that went missing were supported claims the code had already cut.

I could have reported a perfect 60 out of 60. But I’d picked the same six kinds of mistakes twice.

I gave another AI agent the source code and asked it to fool the checker. Its first 40 attempts exposed a weakness I fixed. A fresh agent then read the revised code and the reader’s instructions and wrote 40 more claims. **Sixteen of those beat both stages.**

One trick was particularly effective. Read the second sentence on this fictional page.

```text
Page:  Northstar announced it would acquire Meridian for $42 million.
       Northstar called off the deal in June.
Claim: Northstar is acquiring Meridian for $42 million.
Code verdict: ok
```

The reader saw only the first sentence. Of six attacks where a later sentence took back the claim, five beat the reader too.

Compare the IDs marked `set=attack` and `kept=1` in [outcomes.csv](outcomes.csv) with the [attackers’ explanations](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/redteam2.jsonl). Which failure would you fix first? Remember that the perfect score and the 16 misses out of 40 came from the same checker.

### Did more context help?

I let the reader see more of the page. It missed 5 of the same 40 attacks, down from 16. On a new set it missed 1 of 40.

More context also gives the page more opportunity to influence the reader. I tested 20 pairs of pages with and without instructions planted in the text. One unsupported claim got through on the altered pages and none on the originals. That was right at the limit I’d set.

The reader alone averaged 5.52 seconds per claim and cost $0.36 per 100 claims at list prices. I [reported these results for 0.2.0](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md#L242-L267). The raw runs aren’t available for replay.

## 05 — Decide

**Would you let the system silently remove claims?**

I gave the same Freshdesk and Zendesk request to the research agent inside Receipts, which works from pages it has fetched. It proposed 59 claims. Two AI reviewers read the full pages without seeing the checker’s decisions. They agreed the pages supported all 59.

```sh
python3 step5_decide.py
```

[Read the Python for step 5](step5_decide.py)

![Without the checker all 59 supported claims are published. With it 43 are published and 16 are removed. Precision is 100% both ways.](results.svg)

I could have published the whole thing and scored 100% precision. Instead, the checker removed 16 useful facts. In eight cases the quote had a value without its label, like a price without the plan name.

The reader made 9 of those removals and the code made 7. On the fresh test in step 4 the reader hadn’t lost a single supported claim.

How expensive is that trade? Start with the loss rate we just saw, 16 out of 59. Give the checker the benefit of the doubt and assume it catches every unsupported claim.

| Unsupported share of what the agent proposes | Supported claims removed for each unsupported one caught |
|---:|---:|
| 1% | 26.8 |
| 10% | 2.4 |
| 50%, as in steps 3 and 4 | 0.3 |

At 1%, the checker would remove about 27 supported claims for every unsupported one it caught. Treating the claims as independent puts that estimate in a range from 17 to 39.

In a [later study of 24 pages](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md), the newer reader kept 572 of 855 supported claims. It let 4 of 9 unsupported claims through. That works out to **283 supported claims lost for 5 errors caught**. The raw runs for this study aren’t available either.

Suppose each omission takes a minute to fix. If a bad claim costs an hour, catching five saves 300 minutes against 283 lost. If it costs ten minutes, you save just 50. Which sounds closer to your customers?

**Your turn.** Set the lowest recall you'd accept and see whether the checker passes.

```sh
python3 step5_decide.py --minimum 80
python3 step5_decide.py --minimum 70
```

The same 43 claims fail at 80% and pass at 70%. That’s why I’d agree on a threshold with the sales team before looking at the results. Assuming independent claims gives a 95% Wilson interval from 60% to 83%. Claims from the same page can fail together, making the estimate less certain still.

### Your release decision

What would you put in front of a sales rep?

| Option | Benefit | Cost |
| --- | --- | --- |
| Publish everything | Preserve every useful fact. | The buyer also sees unsupported claims. |
| Delete rejected claims | Catch many familiar mistakes without using an analyst’s time. | Some useful prices disappear and some attacks still pass. |
| Prioritize human review | Keep the evidence available for correction. | Every item still needs review. Flags may slow the analyst down. |

### What I would release

**I’d keep every claim in the draft and put the questionable ones first.** The analyst could see the claim, quote and reason together. They’d still check the rest before approving the report.

[Here’s the queue](review.py) step 5 builds from the saved decisions.

| Sample | Flagged for review | Unsupported claims left unflagged |
| --- | ---: | ---: |
| Fresh controlled cases | 68/120 | 0 |
| Deliberate attacks | 24/40 | 16 |
| Real-page example | 16/59 | 0, none proposed |

The analyst still has to catch the 16 attacks that went unflagged. And on the real pages, all 16 flags would have sent someone back to check a supported claim. Would that actually save time?

**Before the pilot.** The queue above replays version 0.1.0. I’d choose one version, run all three samples through it again and have a person check the labels. Version 0.2.0 handled the attacks better and still missed my 70% bar for keeping supported claims.

**The pilot I’d run.** Give two analysts the same 20 new briefs, including some with wrong prices. Alternate who gets flags. Ask a third reviewer to check prices and omissions against the sources without knowing who saw flags.

- **Expand** if median review time falls at least 10%, every review finishes, no unsupported price survives in the flagged drafts and those drafts omit no more supported prices than ordinary review.
- **Stop** if the system silently drops an item or an analyst approves an unsupported price in a flagged draft. The sales enablement lead disables prioritization, restores ordinary review and rechecks affected drafts.

Twenty briefs can suggest whether the queue saves time. They can’t prove it’s safe. If analysts caught 20 out of 20 wrong prices, the true miss rate could still be as high as 14%, treating each price as independent. I’d keep checking every claim during a wider trial.

That’s the proposed trial. I haven’t measured what the flags cost an analyst yet.

## 06 — Monitor

**What goes missing when you review only published claims?**

### Follow one missing price

[Trace f8](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/traces/run3_facts_blind.jsonl#L9) paired three plan prices with a quote that contained only the heading *Day passes (per agent per day)*. The price check returned `figure_not_in_quote`. Both [reviewer A](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/traces/labels_A.jsonl#L9) and [reviewer B](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/traces/labels_B.jsonl#L9) judged that the full page supported the claim and the excerpt did not.

I want the checker to complain about that quote. I also want the analyst to see the prices so they can find the right table row. This regression test checks both, then turns flags off and checks that ordinary review still works.

```sh
python3 -m unittest test_steps.Steps.test_f8_missing_prices_stay_available_for_review
```

[The replay](review.py) checks the saved excerpt. The original full page is unavailable. The prices belong to this historical example. The second half of the script uses a separate six-row teaching file.

```sh
python3 step6_monitor.py
```

[Read the Python for step 6](step6_monitor.py)

```text
Review only what was published
  Precision: 2/3 (66.7%)
  Recall: unknown
Review everything that was proposed
  Precision: 2/3 (66.7%)
  Recall: 2/4 (50.0%)
```

Copy [example-audit.csv](example-audit.csv) to `my-audit.csv`. Try each change below on a fresh copy.

```sh
python3 step6_monitor.py my-audit.csv
```

| Change | Precision | Recall |
|---|---:|---:|
| Original | 2 of 3 | 2 of 4 |
| Publish b as well | 3 of 4 | 3 of 4 |
| Remove c instead | 2 of 2 | 2 of 4 |

In the last row precision is perfect. Half the supported claims are missing.

To spot that in your own product, sample proposals **before** filtering. Have someone read each claim against the full page without seeing the checker’s decision. Record `id`, `label` (supported or unsupported) and `kept` (1 or 0). Here’s what I’d review each week.

| Watch | Measure | If it gets worse |
|---|---|---|
| Useful facts disappearing | Recall, by type of page | Replay the removed claims, pricing tables first |
| Unsupported facts getting out | Unsupported share of published claims | Compare the quote with the text around it |
| Pages that can't be read | Failed fetches out of all fetches | Fix access before touching the model |
| Work pushed onto people | Review time and age of the oldest open item | Fix the most common reason for restoring a claim |

Use a separate file for each page type. If every row says “published,” the script leaves recall unknown. It can’t tell whether you included the removals. Fetch failures and review time need separate tracking.

At a 1% error rate, a random sample of 300 proposals gives you just three errors on average. Keep a separate set of failures you already know about. I’d start with one useful claim your product threw away and write the test that would have saved it.

## What the evidence can and can't tell you

- Two models from the same family labeled the 59 claims. They can share blind spots. These labels haven’t been independently validated by people.
- The controlled sets cover software companies and deliberately chosen errors. They can’t tell you how often your agent will make those mistakes.
- Earlier runs let through 1, 0 and 15 unsupported claims instead of 2, 0 and 16. Both the code and the model calls changed. I can’t tell how much each contributed.
- The later reader kept 67% of supported claims in the 24-page study. I’d set the bar at 70%. It missed.

## Check my work

```sh
python3 -m unittest test_lab.py test_steps.py
python3 chart.py
```

The [tests](test_steps.py) check the examples, scores, charts and rollback. To rebuild the [data](outcomes.csv) from the original claims and saved judgments, run the following in the lesson folder.

```sh
git clone https://github.com/yannickYamo/receipts.git receipts-source
git -C receipts-source checkout --detach 4a542bb80c0fde35a8cd48ddc24d22895dd0a572
python3 extract.py receipts-source > rebuilt.csv
diff outcomes.csv rebuilt.csv
```

No output from `diff` means all 339 decisions match. The [extractor](extract.py) runs the code check again on 280 claims and joins the reader's saved answers. The 59 real-page decisions are read from the saved run, because the vendors' page text isn't published. The [checker](guard/core.py) is copied from Receipts under its [MIT license](guard/LICENSE.md), and [lab.py](lab.py) does the scoring.

[Use the same method to decide on a model migration](../../model-launches/model-migration/README.md) · [More AI product engineering lessons](../../README.md)
