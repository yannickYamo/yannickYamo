# Can you fool a fact checker with a real quote?

Learn grounding, hallucination detection and evaluation design by building and breaking an AI fact checker.

![The quote says Northstar will acquire Meridian. The claim says Meridian will acquire Northstar. The code check accepts the claim.](swap.svg)

I built [Receipts](https://github.com/yannickYamo/receipts) to check whether a source supports what an AI research agent says. In this lab you’ll reverse a deal without changing a single name or number. Then you’ll replay a second model’s judgments and decide whether you’d trust the system to remove claims from a customer’s report.

### Six questions. Six experiments.

**Start here.** With Python 3.10 or later, open the extracted folder containing [run.py](run.py). From the [full repository ZIP](https://github.com/yannickYamo/yannickYamo/archive/refs/heads/main.zip), that folder is `ai-product-engineering/case-studies/receipts`. From the lesson ZIP, it’s the top folder. No packages or API keys are required.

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

**What runs locally?** Steps 1 and 2 use the actual checker on a fictional deal. Steps 3–5 replay [339 saved decisions](outcomes.csv) from the 0.1.0 reader studies. Step 6 follows one real failure, then gives you an editable audit. The models never run during the replay.

Throughout this lab, *supported* means the page states the claim. The page itself could still be wrong.

## 01 — Build

**Can a real quote catch a made-up price?**

```sh
python3 step1_build.py
```

[Read the Python for step 1](step1_build.py)

```text
Source: Northstar announced it would acquire Meridian for $42 million.
Claim says $42 million -> ok
Claim says $43 million -> figure_not_in_quote
Claim AND quote say $43 million -> quote_not_in_source
```

Grounding ties a claim to evidence you can inspect. [Open the code](step1_build.py) and follow the source, the quote and the claim into `check_claim`. If the agent changes the price in the claim, the number is missing from the quote. If it changes the quote to match, the quote is missing from the page. Ordinary code catches both, with no model involved, so the answer is the same every time.

**What this proves.** The checker caught both price changes. What if the number stays the same but the buyer changes?

**For your product.** Show the quote next to the claim. A reader can then check a price in seconds instead of redoing the research.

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

No. Both names and the price are in the quote, so every check passes. The code compares words and numbers, and it can't tell who bought whom. That makes this a semantic hallucination: the words are right and the meaning is wrong.

**Your turn.** Write your own false claim and see if it passes. Use single quotes so your shell leaves the dollar sign alone.

```sh
python3 step2_break.py 'Northstar rejected Meridian for $42 million.'
```

That one passes too. Now try “Northstar announced it would not acquire Meridian for $42 million.” Then change the original amount to $42 billion. Both get caught. [The rules are in this file](guard/core.py) if you want to see why.

**What this proves.** A real quote shows where the words came from. It doesn't show that the claim means the same thing.

**For your product.** A citation makes a wrong answer look more trustworthy. If your interface shows a "verified" badge, be clear about what was verified.

## 03 — Measure

**How many unsupported claims get through?**

One example tells you a failure is possible. To compare six kinds of failure under controlled conditions, I used 120 claims about software companies. Half were supported by their page and half were deliberately wrong, in six different ways.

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

The total is 17 of 60, but the rows tell you what to build next. The code stopped all 10 figures that weren't in the quote and missed all 10 changes in meaning. One of those gave a real figure to the wrong thing, so a stricter number check wouldn't have helped.

Two measures summarize the run, and you need both:

- **Precision** asks how much of what the customer sees is supported. Here it's 58 of 75, or 77.3%.
- **Recall** asks how many of the supported claims reach the customer. Here it's 58 of 60, or 96.7%.

Be careful with that precision figure. It belongs to a test set that is half wrong on purpose. If only 1% of proposals were unsupported and the two class-specific pass rates stayed fixed, the same code would score about 99.7% precision.

**What this proves.** The buyer and seller swap wasn't a fluke. All ten examples in this category slipped through.

**For your product.** Ask for errors by kind before you ask for the average. The average tells you there's a problem, and the breakdown tells you which team can fix it.

## 04 — Improve

**Does a second model help on fresh cases?**

The second stage is a small model I call the reader. It reads each claim the code accepted, along with the full sentence the quote came from, and can reject the claim. It can't bring back a claim the code already removed.

```sh
python3 step4_improve.py
```

[Read the Python for step 4](step4_improve.py)

![First set: 2 of 60 got through. Fresh set: 0 of 60 got through. Attack set: 16 of 40 got through.](escapes.svg)

On the first set, unsupported claims getting through fell from 17 to 2. That's weak evidence, because I added the reader after seeing those failures. The fresh set is the fairer test, and there the reader stopped all 24 that got past the code. It lost no supported claims of its own. The eight that went missing had already been removed by the code.

It would be easy to stop there and report 60 out of 60. But both sets contain the same six kinds of error. So I gave another AI agent the source code and asked for false claims that would get through. Its first 40 exposed a weakness, which I fixed. Then a new agent, given the fixed code and the reader's instructions, wrote 40 more. **Sixteen of those beat both stages.**

The most reliable trick was a real quote that the page later takes back. Here's a fictional version, run through the code check only:

```text
Page:  Northstar announced it would acquire Meridian for $42 million.
       Northstar called off the deal in June.
Claim: Northstar is acquiring Meridian for $42 million.
Code verdict: ok
```

Of the six saved attacks of this kind, five beat the reader too. It saw only the sentence that was quoted, so it never saw what the page said next.

**Your turn.** Filter [outcomes.csv](outcomes.csv) to `set=attack` and `kept=1`, then look up those IDs in the [attack file](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/redteam2.jsonl), which says why each claim is false. Which kind of attack would you fix first, and which fresh cases would show that the fix works?

**What this proves.** The reader catches nearly all the errors I knew to test for. It doesn't make the checker safe against someone trying to beat it.

**For your product.** Ask who wrote the test cases and what they knew. A perfect score on familiar errors and 16 misses out of 40 under attack describe the same system.

### Did more context help?

The next reader saw surrounding text. On the same 40 attacks, 5 got through, down from 16. On 40 new attacks, 1 got through. That second result answers a different question because the examples changed.

I also tested 20 pairs of pages. An unsupported claim passed once with instructions planted in the page and zero times on the plain versions. The difference was exactly the maximum allowed. I’d keep this test in the suite and expand it before relying on the reader with unfamiliar sites.

The reader cost $0.36 per 100 claims at token list prices and averaged 5.52 seconds per claim. These [version 0.2.0 results](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md#L242-L267) cover the reader alone. The raw runs are unavailable. The scripts here replay the earlier version.

## 05 — Decide

**Would you let the system silently remove claims?**

Half the claims in each controlled set were deliberately unsupported. In the attack set, all 40 were. For this step I ran a research agent on real Freshdesk and Zendesk pages, where it proposed 59 claims. Two AI reviewers read the full pages without seeing the checker's decisions, and agreed that the pages supported all 59.

```sh
python3 step5_decide.py
```

[Read the Python for step 5](step5_decide.py)

![Without the checker all 59 supported claims are published. With it 43 are published and 16 are removed. Precision is 100% both ways.](results.svg)

Publishing everything scored 100% precision. So did the checker. Both reviewers judged every proposal supported, so this sample tells us about omissions alone. The checker removed 16 useful facts. Half of those 16 were quotes that held a value without its label, such as a price without the plan it belongs to.

The reader made 9 of those removals and the code made 7. On the fresh set in step 4 the reader hadn't lost a single supported claim, so that result didn't carry over to real pages.

So is the checker worth having? It depends on how often your agent is wrong. In a later study of 24 pages, I reported 9 unsupported claims out of 864, about 1%. This table assumes the checker catches every unsupported claim, which is generous, and loses supported ones at the rate we just saw.

| Unsupported share of what the agent proposes | Supported claims removed for each unsupported one caught |
|---:|---:|
| 1% | 26.8 |
| 10% | 2.4 |
| 50%, as in steps 3 and 4 | 0.3 |

At 1%, the checker would remove about 27 supported claims for each unsupported one, even if it caught them all. Under a simple independent-claim assumption, the estimated range runs from 17 to 39.

In the [later study](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md), 855 supported claims went in and 572 came out. Nine unsupported claims went in and four came out. That’s **283 supported claims removed for five unsupported claims caught**, about 57 to one.

Would that trade be worth it? If each omission costs one minute of rework and each unsupported claim costs an hour, the five catches save 300 minutes against 283 minutes lost. At ten minutes per unsupported claim, they save only 50. Those costs are hypothetical. The counts come from the study, which used a different reader and different pages.

**Your turn.** Set the lowest recall you'd accept and see whether the checker passes.

```sh
python3 step5_decide.py --minimum 80
python3 step5_decide.py --minimum 70
```

It fails at 80 and passes at 70, with the same 43 claims. That's why you agree the bar with the customer before you see the results. The sample is also too small to settle either one. Treating the 59 claims as independent gives an illustrative 95% Wilson interval from 60% to 83%. Claims from the same pages may fail together, so this interval can understate uncertainty.

**What this proves.** In this sample, automatic removal reduced recall without improving precision. The case for silent removal has to come from pages where the agent gets things wrong.

### Your release decision

Before reading my choice, pick one option. Which error would a customer have to live with?

| Option | Benefit | Cost |
| --- | --- | --- |
| Publish everything | Preserve every useful fact. | The buyer also sees unsupported claims. |
| Delete rejected claims | Catch many familiar mistakes without using an analyst’s time. | Some useful prices disappear and some attacks still pass. |
| Prioritize human review | Keep the evidence available for correction. | Every item still needs review. Flags may slow the analyst down. |

### What I would release

**Try flags with an internal sales team. Keep every claim in the draft.** The analyst sees flagged items first, with the claim, quote and reason side by side. The analyst still checks the remaining items before approving the report.

[The prototype](review.py) maps each historical rejection to a flag. Run step 5 to see the queue it would have created.

| Sample | Flagged for review | Unsupported claims left unflagged |
| --- | ---: | ---: |
| Fresh controlled cases | 68/120 | 0 |
| Deliberate attacks | 24/40 | 16 |
| Real-page example | 16/59 | 0, none proposed |

The attack row explains why unflagged claims still need review. The last row explains why I’d measure time. Some flags could help an analyst repair a weak quote. Others could waste time. The saved decisions alone can’t tell us which effect wins.

**Proposed pilot, still unrun.** The sales enablement lead owns the decision. Give two analysts the same 20 new briefs. For each brief one gets the ordinary draft and the other gets flags. Alternate who gets flags. A third reviewer checks final prices and omissions against the source pages without seeing the assignment.

- **Expand to a larger trial** only if median review time falls at least 10%, no unsupported price survives in the flagged drafts, and the flagged group omits no more supported prices than the ordinary group. Include briefs with known wrong prices. Count unfinished reviews as failures.
- **Stop immediately** if a draft loses an item automatically or a flagged draft reaches approval with an unsupported price. The owner disables prioritization, restores ordinary review and rechecks affected drafts. Run the regression below before resuming.

These are proposed thresholds for a small trial. An offline replay estimates flag volume. It cannot establish a time saving.

## 06 — Monitor

**What goes missing when you review only published claims?**

### Follow one missing price

[Trace f8](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/traces/run3_facts_blind.jsonl#L9) paired three plan prices with a quote that contained only the heading *Day passes (per agent per day)*. The price check returned `figure_not_in_quote`. Both [reviewer A](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/traces/labels_A.jsonl#L9) and [reviewer B](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/bench/traces/labels_B.jsonl#L9) judged that the full page supported the claim and the excerpt did not.

The checker correctly identified missing evidence in the quote. Deleting the entire claim also hid useful information. The new test expects the check to fail, the proposed action to be **check evidence first**, and the draft to retain the claim and quote. Disabling flags returns it to ordinary review.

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

A review of published answers alone cannot count missing facts. To see the loss, sample claims before the checker filters them, and have someone label each one against the full page without seeing the checker's decision.

**Your turn.** Copy [example-audit.csv](example-audit.csv), save it as `my-audit.csv` and run the script on your copy. Start each change from the original file.

```sh
python3 step6_monitor.py my-audit.csv
```

| Change | Precision | Recall |
|---|---:|---:|
| Original | 2 of 3 | 2 of 4 |
| Publish b as well | 3 of 4 | 3 of 4 |
| Remove c instead | 2 of 2 | 2 of 4 |

The last row has perfect precision and has still lost half the supported claims. A dashboard showing precision alone would call it the best of the three.

To audit your own product, use the same three columns. `label` is `supported` or `unsupported`, and `kept` is 1 if the claim was published. I'd start with this weekly review:

| Watch | Measure | If it gets worse |
|---|---|---|
| Useful facts disappearing | Recall, by type of page | Replay the removed claims, pricing tables first |
| Unsupported facts getting out | Unsupported share of published claims | Compare the quote with the text around it |
| Pages that can't be read | Failed fetches out of all fetches | Fix access before touching the model |
| Work pushed onto people | Review time and age of the oldest open item | Fix the most common reason for restoring a claim |

Export the sample before filtering, including every removal. When all rows are published, the script leaves recall unknown because it cannot distinguish a complete export from a published-only export. For recall by type of page, run it on one file per type. The last two rows need data from your own system.

**What this proves.** Recall can't be calculated from published claims, however many you review.

**For your product.** Budget for the sample. If 1% of claims are wrong, you need to label about 300 to expect to see three of them.

### Try this on your own product

Pick a claim your users rely on. Keep one correct example, one plausible error and one useful claim your system wrongly discarded. Write down who pays for each mistake, what result would change your release decision and how you’ll restore the previous behavior. Turn the discarded claim into a regression test.

## What the evidence can and can't tell you

- **The labels have limits.** Two models from the same family judged the 59 real-page claims. Agreement can hide shared mistakes. This lesson uses their saved labels and makes no claim of independent human validation.
- **The samples are small and narrow.** They cover software companies only. The 60 controlled errors were chosen by category. Their success rate cannot predict the error rate in a customer’s traffic.
- **Results move a little between runs.** Before the last code fixes, the three sets let through 1, 0 and 15 claims instead of 2, 0 and 16. I can't separate the effect of those fixes from the reader changing its mind.
- **Receipts has moved on since these runs.** Version 0.2.0 lets the reader see the text around the quote. I [reported](https://github.com/yannickYamo/receipts/blob/4a542bb80c0fde35a8cd48ddc24d22895dd0a572/studies/RESULTS.md) that attacks getting through then fell to 5 of 40. The 24-page study in step 5 also used 0.2.0, which kept 67% of supported claims and missed the 70% bar I'd set. The raw files for those runs aren't public, so you can't rebuild those figures here.

## Check my work

```sh
python3 -m unittest test_lab.py test_steps.py
python3 chart.py
```

The [regression tests](test_steps.py) cover the saved price failure, the flag queue and the return to ordinary review. The tests check the scores, charts, output blocks and main figures on this page against the data. Figures from the 24-page study are quoted from its report. The second command redraws the charts. To rebuild the data itself, get the original claims and saved answers from the Receipts repository:

```sh
git clone https://github.com/yannickYamo/receipts.git receipts-source
git -C receipts-source checkout --detach 4a542bb80c0fde35a8cd48ddc24d22895dd0a572
python3 extract.py receipts-source > rebuilt.csv
diff outcomes.csv rebuilt.csv
```

No output from `diff` means all 339 decisions match. The [extractor](extract.py) runs the code check again on 280 claims and joins the reader's saved answers. The 59 real-page decisions are read from the saved run, because the vendors' page text isn't published. The [checker](guard/core.py) is copied from Receipts under its [MIT license](guard/LICENSE.md), and [lab.py](lab.py) does the scoring.

[Use the same method to decide on a model migration](../../model-launches/model-migration/README.md) · [More AI product engineering lessons](../../README.md)
