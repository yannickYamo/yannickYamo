# Would a better forecast get more riders home?

If I send a robotaxi back to charge now, will someone need it in ten minutes?

I built [Depot Twin](https://github.com/yannickYamo/depot-twin) to see how that decision plays out across a fleet. I figured that if I could predict demand more accurately, I could pick better times to charge. So I gave the planner a ridiculous advantage. I gave it the actual demand for each hour in its planning window.

You’ll run a 100-car depot, throw a Friday night concert and decide when to bring the cars in. At the end, you can use five questions from the experiment to review your own product.

First, try beating last week’s forecast.

![Ride requests for six hours in weeks two and three. Each hour grows by about a tenth.](rush.svg)

**[Download the interactive lab](https://github.com/yannickYamo/yannickYamo/raw/refs/heads/main/ai-product-engineering/case-studies/depot-twin/lab.html)** and open the HTML file in your browser. Guess the results, run a small depot and find the point where the safety switch starts to help. Everything runs on your device.

## Six experiments. One review for your own product.

Prefer Python? Open the folder containing [step1_build.py](step1_build.py). You’ll need Python 3.10 or later and no extra packages. Take the steps one at a time, since each prints its own answer.

```sh
python3 step1_build.py
```

When you’re done, [run.py](run.py) replays the whole lesson.

| Step | Question | What you can reuse |
| --- | --- | --- |
| [01 · Build](step1_build.py) | Can a model beat last week? | A baseline and a test the model never saw |
| [02 · Break](step2_break.py) | Can a winning model lose at rush hour? | Scores for the moments when you decide |
| [03 · Measure](step3_measure.py) | Does the advantage last 26 weeks? | Repeated tests on matched weeks |
| [04 · Improve](step4_improve.py) | What if the planner knew the future? | A ceiling test you can run before tuning |
| [05 · Decide](step5_decide.py) | Which schedule would you pilot? | A service floor, then a cost comparison |
| [06 · Monitor](step6_monitor.py) | Did the fallback help riders? | A test of the rescue as well as the alarm |
| [07 · Review yours](review.py) | Will your change matter in production? | Five checks on your own results |

I made up the ride requests for the first two exercises and built a [100-car depot](depot.py) small enough to read, so you can see why a result happens. The other results come from four recorded Depot Twin studies. Chicago gives us a forecast test. San Francisco ride data gives us scenarios to replay in a simulated depot. None of it is commercial fleet data. I label each result so you know which kind you’re looking at.

A few words you’ll need. The **forecast** guesses how many rides are coming. The **planner** uses it to choose which cars charge and when. The **upper bound** is a cautious version of the forecast that demand should rarely exceed. The **fallback** is a simple rule that takes over when the forecast looks wrong.

## 01 · Can you beat last week?

For each hour, predict exactly as many rides as you saw a week ago. That’s the score to beat.

In [step 1](step1_build.py), I fit a single growth rate that best explains how each week led to the next. I kept week four aside for the test. I made the demand grow by the same tenth every week, so the rounded forecast gets every hour right. Real demand won’t be that kind.

Change the last number in `TEST` from 67 to 90, or drag the slider in the browser. Watch the error go up. The fitted rate should stay put. If it moves, you’ve let the answers into training.

**For your product.** Write down what customers get today without the model. If you’re adding an AI support assistant, that might be the help page they already use.

## 02 · What if rush hour goes quiet?

```sh
python3 step2_break.py --drop 0
python3 step2_break.py --drop 30
```

Cut demand by 30% in just the two busiest hours. My model still wins the six-hour test by a hair, 17.2% error to 17.4%. During the hours when I’d be deciding how many cars to keep out, it loses badly, 42.9% to 29.8%.

I added up the absolute misses and divided by the rides requested in those hours. That’s weighted absolute percentage error (WAPE). A lower score tells me the forecast got closer. I still don’t know whether a single extra rider got a car.

**For your product.** Find the cases where someone acts on the output and score those on their own. A good average can hide the refund requests your assistant gets wrong.

## 03 · Does the lead hold up over 26 weeks?

Run `python3 step3_measure.py`. I started with last week’s rides. Then I tried a harder test. What if I just averaged the same hour over eight weeks and adjusted for demand in the past 24 hours?

![One-hour Chicago forecast errors over 26 weeks for four methods.](forecast.svg)

| Chicago · mean weekly error | One hour ahead | One day ahead |
| --- | ---: | ---: |
| Last week | 8.62% | 8.62% |
| Adjusted eight-week average | 6.18% | 6.78% |
| Local XGBoost | 5.85% | 6.75% |
| Chronos-2 | 5.40% | 6.15% |

An hour ahead, XGBoost beat the adjusted average in just **15 of 26 weeks**. A day ahead, they were nearly level. I’d keep that simple forecast in the next trial.

Chronos-2 against XGBoost at one hour gave me **23 wins, 2 losses, 1 tie**. XGBoost won March 9 and 23. Both scored 5.31% the week of August 10 at the published precision. I haven’t run Chronos-2 in the depot.

<details>
<summary>What did the models get to learn?</summary>

I [sampled Chicago rides](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/docs/ML.md) down to about 500 an hour. Each week I refit XGBoost with settings from San Francisco. The latest eight weeks went to early stopping and calibration. Earlier data trained the trees to minimize squared error on the ratio to last week.

I scored absolute misses. Chronos-2 supplied a median, which fits that scoring rule. I used it without local training and can’t rule out exposure to earlier Chicago records. That’s why I’d limit the result to these recipes on these weeks.

</details>

**For your product.** Compare both versions on the same cases, several times over. Then ask whether the test could be in the model’s training data.

## 04 · What if the planner knew the future?

Make your guess before you scroll. The depot has 1,000 cars and I hand the planner the exact ride requests before they happen. How many more riders get a car?

In [this San Francisco replay](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/EVALS.md#L1078), I kept the planner fixed and changed the forecast and its upper bound. I repeated it three times with different random draws, over a fortnight I’d already used in earlier studies.

![When charging power ran out, all four forecasts served 87.72% of requests. With too few vehicles, the results differed by at most 0.04 percentage points.](limits.svg)

**No measurable gain with this planner.** Another planner might use the same information differently. With 1,000 cars, even a perfect forecast left about one request in eight unserved. Before the run I’d written down that perfect foresight would be worth at least one point when there were too few cars at the peak. It came out 0.02 points behind last week’s numbers.

The local model did shrink the planner’s spare margin from roughly 127 cars’ worth of rides to 100. That’s how much room it leaves for a wrong forecast. I couldn’t take 27 cars off the lot on the strength of that number.

### Take a depot apart

In this invented 100-car depot, you control the charging power. The best input tells the planner exactly how many requests will arrive **this hour**. It can’t see the concert coming or charge ahead of it.

```sh
python3 depot.py --power 100
python3 depot.py --power 250
python3 depot.py --power 250 --concert
```

| Small depot | Last week’s forecast | Exact demand this hour | Charging calls the planner made |
| --- | ---: | ---: | ---: |
| Short of power | 81.60% | 81.70% | 0% |
| Plenty of power | 100.00% | 100.00% | 100% |
| Plenty of power, surprise concert on Friday | 97.92% | 98.99% | 100% |

In the first row, about 50 of the 100 cars are parked at any moment with no power left to charge them. Every hour the depot uses all the power it has. Cars come in because they’re nearly empty, so the planner never gets to choose who charges. The recorded 1,000-car depot had the same symptom. In [a companion run](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/EVALS.md#L753), low batteries made every one of the charging calls.

Try the concert with plenty of power. Knowing this hour’s demand keeps cars available when the crowd leaves. At three rides per car per hour, the fleet can handle at most 300 an hour. Even serving every request up to that limit only gets you to 98.99% for the week.

**For your product.** Replace the model with the right answers and measure what the customer gets. Suppose a support assistant classifies every refund perfectly and each one still waits five days for approval. A better classifier won’t get anyone paid sooner.

## 05 · Which schedule would you try first?

Say you manage 500 cars and promise to serve 99% of requests in every run. Which row would you pick if you paid the electricity bill? Would you pick the same one if you kept the fares?

| Policy at 500 vehicles | Rides served | Energy per vehicle-day | Fares less energy per vehicle-day |
| --- | ---: | ---: | ---: |
| Plain rule, call cars in at low charge | 99.82% | $18.84 | $494.26 |
| Clock rule, wait for a free charger | 99.03% | $14.64 | $494.41 |
| Price-aware plan | 100.00% | $16.26 | $497.76 |
| Clock-steered plan | 100.00% | $16.22 | $497.79 |

The cheapest row looked good to me. Then I checked the [five runs](runs.json) behind that 99.03% average.

| Clock rule | 401 | 402 | 403 | 404 | 405 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Requests served | 99.110% | 99.378% | 98.895% | 98.996% | 98.781% |
| Clears 99% | Yes | Yes | No | No | No |

**Three runs missed the promise.** Run 404 looks like a pass if you round to two decimals. I now check each run at full precision and exclude a schedule if any run misses the target or strands a car. Only then do I compare costs.

```sh
python3 step5_decide.py --minimum 98.7 --goal energy
python3 step5_decide.py --minimum 99 --goal energy
python3 step5_decide.py --minimum 99 --goal margin
```

At 98.7% the clock rule wins on electricity. At 99% I’d advance the **clock-steered plan** to a trial on fresh weeks. It served every request in all five runs. The price-aware plan did too, but it used hourly prices for almost the same result.

<details>
<summary>How much did the clock save?</summary>

The plain rule calls cars in when charge runs low. The clock rule also considers peak prices and waits for a free charger. Both plans use forecasts and steer returns by time. Only the price-aware optimizer sees the tariff.

The clock rule saves $1.59 in electricity per car per day over the clock-steered plan. Count the lost fares and it’s **$3.39 behind** using unrounded figures. Other operating costs are excluded.

The clock-steered plan beats the plain rule by $3.53 per car per day on fares less energy. Without clock steering the same plan earned $494.89, so about $2.90 of the gain came from timing. The advantage over the plain rule ranged from $2.94 to $4.08 across [five random draws of the same week](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/EVALS.md#L753). That tells me little about a different week.

</details>

**For your product.** Agree on the service you won’t give up before anyone sees the cost savings. Keep a simple rule in the table so you can see what the model adds.

## 06 · Did the fallback help riders?

On day eight I [cut the forecast to 33%](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/EVALS.md#L642) of its original value. When demand exceeded the forecast’s upper bound in eight of the last twelve hours, the controller switched to a fixed charging rule. At each fleet size the guard caught all three faults within eight hours and stayed quiet on all three healthy runs.

Would you turn on automatic switching? Decide before you look at the chart.

![Missed rides per 10,000 requests with 1,000 cars. Healthy forecast 1,131, broken forecast 1,131, broken forecast with fallback 1,252, simple rule all week 1,107.](fallback.svg)

**The alarm worked. Would you trust the switch?** At 1,000 cars, the healthy and broken forecasts both served 88.69% of requests at the reported precision. Switching cut service to 87.48%. That’s **121 more missed rides per 10,000 requests over seven days**. Running the fixed rule all week served 88.93%. At 500 cars, service stayed at 100%.

I also checked the batteries. Across the three 1,000-car runs, the fleet ended at **27.94% average charge without switching and 37.78% with it**, including cars still plugged in. Some of the cost may be a one-time refill. I’d run longer before projecting that loss into another week.

This was one severe underforecast. With a clean history, eight hours is the earliest this rule can fire. It watches for demand above the upper bound, so a forecast that runs too high can slip by.

### When would the switch help?

At 250 rides of charge per hour, switching leaves you 28 rides behind after three days and 80 ahead after four. At 200, the switch takes seven days to pull ahead. How long do your outages last?

Break the forecast in the small depot and run `python3 step6_monitor.py`.

<details>
<summary>Where did the missing rides go?</summary>

| Small depot, broken forecast | First day | Average of the next six | Whole week |
| --- | ---: | ---: | ---: |
| Short of power (100), keep the planner | 72% | 81% | 80.01% |
| Short of power (100), switch to the rule | 65% | 81% | 78.66% |
| Just enough (130), keep the planner | 100% | 100% | 99.93% |
| Just enough (130), switch to the rule | 87% | 94% | 92.89% |
| Plenty (250), keep the planner | 97% | 97% | 96.55% |
| Plenty (250), switch to the rule | 90% | 100% | 98.18% |

Switching cost about seven points or more on the first day at all three depots. At power 100, switching cost 279 rides. The cars also finished with exactly 279 more rides’ worth of charge. Both runs started with 357 and added 16,800. One ended with 680, the other with 959. The riders who missed out still had to get home.

</details>

**I’d pilot the alert and leave the switch off.** The fleet operator can review the warning while we replay the alternative schedule in parallel. Before enabling automatic switching, I’d require detection within 12 hours, zero switches on healthy runs and no loss of service during faults at either fleet size. The recorded drop comes from three runs, so I’d repeat it with more.

**For your product.** Trigger the failure on purpose, then measure the customer’s result with the rescue on and off. Include the first day and run it for as long as your real failures last.

## 07 · Would yours work in production?

Here’s the review I’d run before asking for a bigger model or another sprint of tuning.

| Ask | How to test it | What the depot showed | What I’d do |
| --- | --- | --- | --- |
| Could a perfect model matter? | Replay with the right answers supplied | No change with 1,000 cars | Look at charging power first |
| Does the new model improve the outcome? | Measure the customer’s result | The local model served no more riders than last week’s numbers | Hold the model upgrade |
| Does it beat a simple rule? | Run the simplest rule you’d accept | $3.53 per car per day at 500 cars, about $2.90 of it from the clock | Pilot the clock-steered plan and skip the prices |
| What does a failure cost? | Break the input on purpose | Nothing at either recorded size | Alert on it |
| Does the fallback help? | Break it with the rescue on and off | 121 more missed rides per 10,000 over seven days | Leave the switch off |

Put your own results into [the example file](example-review.csv). It holds invented numbers for a support assistant, where the outcome is the share of customers who don’t need to write in again. Use any percentage where higher is better and leave a value blank if you haven’t measured it.

You probably don’t have a simulator. Here’s how I’d get each number for that assistant.

| Name in the file | How to get it |
| --- | --- |
| `today` | Measure the current help flow on a random sample of customers |
| `candidate` | Send a different random sample to the new assistant |
| `perfect` | Have your best support people answer a random sample, with the rest of the process unchanged |
| `healthy` | Have staff score whether the assistant would resolve each archived case with the feed working |
| `broken` | Break the feed and score those same cases again |
| `fallback` | Keep the fault, enable the fallback and score the same cases a third time |
| `simple` | Send another random sample the most relevant help page |

```sh
python3 review.py example-review.csv --worth 1 --cases 500
```

<details>
<summary>How many customers would convince me?</summary>

I’d want at least one extra resolution per 100 customers to justify the change. That’s my `--worth 1`. The assistant gained two. Is that enough?

Try 500, 10,000 and 50,000 customers per group with the same illustrative rates (some are rounded). At 500, even a loss is plausible. At 10,000, the approximate 95% interval runs from **0.76 to 3.24 points**. I’d expect a gain, but it could still fall short of the one point I need. At 50,000 the range clears that bar. The assistant still needs to justify its cost against the help page.

Use `--cases` only for equally sized, independent random groups with one yes or no outcome per customer. The first three comparisons use separate approximate 95% intervals for differences in proportions (Newcombe’s method with Wilson limits). Choose your primary comparison up front. Changing the sample size here is a teaching exercise. Only new observations strengthen real evidence.

For unequal groups or repeated customers, omit `--cases` and read the observed gaps only. The two fault checks always use matched replays. Keep each case ID and count how often the change rescued a case or lost one. Percentages alone can’t tell you how often the same case changed sides. Staff judgments also need validation against real customer outcomes.

</details>

### How I’d test this with a fleet

These checks only cover the conditions you replayed. Before a real depot runs on this plan, I’d want it to pass three more.

| Stage | What runs | Move on when | Go back when |
| --- | --- | --- | --- |
| Shadow | The plan makes suggestions and today’s system drives | Two weeks of suggestions match what the simulator predicted, including one unusually busy day | Real charging or battery use falls outside what I simulated |
| Assisted | An operator approves each change at one depot | Service stays above the floor every day | Any day below the floor or any stranded car |
| Automatic | The plan runs at one depot after a rollback drill | Daily service and vehicle limits hold through peak demand | The same limits, with the operator able to stop it |

I’d put two numbers next to forecast error on the dashboard. **How many cars are parked without power, and who made the charging calls?** They’re early warnings that something other than the forecast is running the depot. If more cars are waiting, or low batteries start making the calls, rerun the perfect forecast and see whether it still earns anything.

These stages are my proposal. I haven’t run any of them with a fleet.

## Check the evidence

[The data](evidence.json) contains selected aggregate records from E24, E16, E12 and E10. The experiments use different dates and answer different questions. They do not measure a commercial fleet. The invented rides and the 100-car depot never feed the recorded results. The small depot shows one way these results can happen. Use it to form a question, then test it on your own system.

```sh
python3 -m unittest -v
python3 chart.py
```

[Individual reruns](runs.json) supplement the published averages. To reproduce those 20 cost and six guard runs, use [replay.py](replay.py) from the Depot Twin repository root with its simulation environment and data installed. Run `python /path/to/lesson/replay.py > rerun.json`. The guard measurement averages each car’s final charge fraction, including unfinished charging sessions.

To rebuild the extract from an existing checkout at [the recorded revision](https://github.com/yannickYamo/depot-twin/tree/41733ef4e147de7212be0e7d0497c0357da87569), run these commands from the lesson directory.

```sh
python3 extract.py /path/to/depot-twin > rebuilt.json
diff evidence.json rebuilt.json
```

[Original experiments](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/EVALS.md) · [Data sources](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/docs/DATA.md) · [Depot Twin source and data terms](https://github.com/yannickYamo/depot-twin/blob/41733ef4e147de7212be0e7d0497c0357da87569/LICENSE)
