# The page passed every check and made booking harder

The plain agent put the next available slot and Book button first, with five failing checks. An early Pomeranian build passed across twelve states and hid the answer behind a form. I changed how it chooses what leads the page.

## Inspect the evidence

Read the first experiment and count interactions to find the slot independently of failed checks. A later run surfaced the answer immediately and allowed booking in one press. The follow-up used a more explicit request and lacked an independent craft reviewer.

[Primary source](https://github.com/yannickYamo/pomeranian/blob/main/EVALS.md) · [Further reading](https://github.com/yannickYamo/pomeranian/blob/main/skills/pomeranian/scripts/result-check.mjs)

## The product decision

Ask a person what they would do next before showing the test results. The follow-up illustrates a design change. It does not isolate the effect of the skill.

## Copy into your review

```text
user task | first visible answer | steps to complete | failures | human observation
```

## Find the first unnecessary decision

Start the participant on the equipment page with a real constraint, such as needing the next available camera before Friday. Before they type anything, ask which slot they expect to get. Record what they can actually see.

Now try an empty calendar and a slot that another person takes during checkout. The interface should explain what changed and preserve the person’s choices. Verify the final reservation against the booking record. One press is valuable only if it books the intended item at the intended time.

Keep keyboard access and other automated checks in the release criteria. Report task completion and accessibility failures separately so improving one cannot erase the other.

[Back to the collection](../../README.md)
