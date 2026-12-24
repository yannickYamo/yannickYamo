# Every draft passed. Why hold the migration?

My first Launch Lab report recommended migrating a newsletter workflow. Every version passed all six briefs within two rounds of editing. The report gave a draft that needed two rewrites exactly the same credit as one an editor could publish immediately.

I reran the same six briefs with the same three request configurations. This time I kept the editor’s notes for every round.

## Recalculate the result

Run `python3 review.py` in this directory. [The script](review.py) groups the [pilot rows](pilot.csv) by run, pairs brief IDs and includes revision costs. A uses the current model, B substitutes the candidate, C uses the candidate with adapted instructions.

| Run | Configuration | First pass | Final pass | Revisions | Estimated cost per accepted draft | Lost first-pass briefs vs A |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| 1 | A | 4/6 | 6/6 | 2 | $0.041 | — |
| 1 | B | 1/6 | 6/6 | 7 | $0.168 | p02, p04, p06 |
| 1 | C | 4/6 | 6/6 | 2 | $0.062 | p04 |
| 2 | A | 5/6 | 6/6 | 1 | $0.038 | — |
| 2 | B | 3/6 | 6/6 | 5 | $0.117 | p03, p05, p06 |
| 2 | C | 3/6 | 6/6 | 3 | $0.060 | p03, p05 |

**The apparent prompt fix didn’t hold.** In run one, C matched A on first-pass count. In run two, C saved two revisions over B but still returned three drafts for editing. A returned one.

## Inspect one failure before changing models

In run two the judge returned B’s first drafts for p03, p05 and p06 because they exceeded the 250-word limit. Splitting the saved drafts on whitespace gives 252, 257 and 258 words. The other three counted 235, 242 and 243. Run one lacks the intermediate texts, so those counts are blank.

I’d add a word counter before editorial review. Agree with the editor on how to count hyphens and headings. Test 249, 250 and 251 words. Keep a separate judgment for whether a shorter draft preserves the facts. Count a repair as work even if the editor never sees it.

## What I’d approve

Keep the current default. Test the counter on all three configurations using unseen briefs, including one where trimming a qualifier reverses the recommendation. Set a revision budget and a maximum cost per accepted draft with the editor before generating anything. Revert if a protected fact disappears.

This is a small December 2026 pilot using Claude Code and one automated editor. A requested Opus 5.5, B and C requested Fable 5.2, and Sonnet 5.5 judged. Costs use token list prices. CLI startup affects timing. The six repeated briefs give six distinct tasks. They cannot establish a general ranking or predict API latency. The CSV omits raw drafts, so readers can audit the arithmetic but cannot independently rejudge the writing.

[Migration checklist](../../templates/model-migration.md) · [Atelier’s separate evaluation protocol](https://github.com/yannickYamo/atelier/blob/main/EVALS.md) · [All practices](../../README.md)
