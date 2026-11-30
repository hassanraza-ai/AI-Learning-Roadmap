# The 22-week ML Engineering path

A calendar for [the campaign](ML-CAMPAIGN.md). 22 quests, 8 bosses, 1 capstone, at
8–12 hours a week. Every quest runs on a laptop CPU or a free notebook tier.

If you only read one section, read [the first seven days](#the-first-seven-days).

## Three rules that make this work

1. **One quest at a time.** The next quest is the one the CLI unlocks. Side projects
   are fine, but they do not award XP and they do not delay the act boss.
2. **A baseline before a model.** Majority class, mean price, previous hour. Write
   the baseline number in the README before you fit anything.
3. **Freeze the test set on day one.** Touch it once, at the end. Every number you
   show a reviewer comes from a split you did not tune on.

## The dataset spine

Five public files carry the whole path. Reusing them is deliberate: the second time
you see a table, the tooling is familiar and the concept is the only new thing.

| Dataset | Quests that reuse it | Why it is here |
| --- | --- | --- |
| California housing ([train](https://download.mlcc.google.com/mledu-datasets/california_housing_train.csv), [test](https://download.mlcc.google.com/mledu-datasets/california_housing_test.csv)) | S04, S06, S08, M01, M02, M07, M08, M09, C1 | Regression, missingness, residuals, drift, serving |
| Titanic ([titanic3.csv](https://hbiostat.org/data/repo/titanic3.csv)) | S07, S09, M03, M04 | Binary classification, slices, cost, ethics |
| SMS Spam ([zip](https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip)) | S02, M06, M10, M11, M12 | Text features, error analysis, API, logging |
| Adult census ([adult.data](https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data), [names](https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.names)) | M03, M04 (alternate) | Messy mixed types, missing values, fairness |
| Bike sharing ([zip](https://archive.ics.uci.edu/ml/machine-learning-databases/00275/Bike-Sharing-Dataset.zip)) | M05 | Time-ordered validation |

Two synthetic sets are generated in code, not downloaded: the S05 simulation and the
S04 hand-checked arrays. Read the license of each public file before you publish a
derived dataset.

The exact file layouts, header quirks, and mirrors are in
[LEARNING-LEVELS.md](LEARNING-LEVELS.md) under the matching bench.

## The first seven days

| Day | Do this | Time |
| --- | --- | --- |
| 1 | `python3 scripts/game.py status`, then read [S01](ML-CAMPAIGN.md#act-0--boot-camp). Create the repo, venv, `.gitignore`, `requirements.txt`. | 2 h |
| 2 | Finish S01. Clone into `/tmp/clean` and run your own README. Fix whatever breaks. Prove S01. | 2 h |
| 3 | Start S02 on the SMS file. Shell: `wc -l`, `cut`, `sort \| uniq -c`. Notebook: load, shape, class balance. | 2 h |
| 4 | Prove S02. Start S03: copy the folder layout into `templates/`. One command installs and runs. | 2 h |
| 5 | Prove S03. Read the [B0 boss card](ML-CAMPAIGN.md#boss-b0--the-clean-room-40-xp). | 1 h |
| 6 | Run the clean-room test. Fix the README. Clear B0. | 2 h |
| 7 | Off. Write three lines in your journal: what shipped, what broke, what is next. | 15 min |

After day 7 you should have a repo a stranger can run, 160 XP, and the Apprentice
rank. If you do not, the act is not finished; do not start S04.

## The 22 weeks

| Week | Quests | Boss | Artifact at the end of the week |
| ---: | --- | --- | --- |
| 1 | S01 | — | A repo that installs from a pinned requirements file |
| 2 | S02, S03 | B0 | Shell and notebook agree; one-command template |
| 3 | S04 | — | Hand-checked linear algebra notebook |
| 4 | S05 | — | A bootstrap interval with a coverage check |
| 5 | S06 | B1 | A cleaning function, a fixture test, two plots |
| 6 | S07 | — | Baseline and model scores on a frozen split |
| 7 | S08 | — | Residual plots and the worst segment |
| 8 | S09 | B2 | A model card and one refusal |
| 9 | M01 | — | A leak-proof pipeline and the leaky-vs-clean gap |
| 10 | M02 | — | A bake-off table under identical folds |
| 11 | M03 | B3 | A slice report with a named worst slice |
| 12 | M04 | — | A cost table, threshold, and reliability curve |
| 13 | M05 | — | Random vs. walk-forward split, with a ship call |
| 14 | M06 | B4 | A tagged error taxonomy and one mitigation |
| 15 | M07 | — | A config, seed, git hash, and two identical runs |
| 16 | M08 | — | A budgeted search with the budget reported |
| 17 | M09 | B5 | A tested kill-and-resume procedure |
| 18 | M10 | — | A tested API with a 422 path |
| 19 | M11, M12 | — | Batch/online parity, JSONL logs, drift note |
| 20 | — | B6 | An incident drill and a restored smoke test |
| 21 | C1 | — | Capstone core shipped |
| 22 | C1 | B7 | Two-page defence, demo command, three open questions |

### If your week is shorter

At 6 hours a week, stretch the same order to about 30 weeks. Do not skip quests; move
the boss to the next week.

### If you already ship software

At 15–18 hours a week, compress to about 12 weeks by merging S01–S03 into one week,
S04–S06 into two, and the M-act pairs into single weeks. Keep every boss and every
proof gate. The compression is in the calendar, not in the evidence.

## What each week should look like

| Block | Share | What it is |
| --- | --- | --- |
| Build | 55% | The quest's starter, then core. Stop when the proof gate is reachable. |
| Study | 20% | Only the resource that unblocks the current bug. |
| Retrieve | 15% | Re-derive one idea from memory, or re-run last week's self-test. |
| Write | 10% | README, model card, or journal. This is part of the quest, not extra. |

Full method: [HOW-TO-LEARN.md](HOW-TO-LEARN.md).

## Checkpoints every four weeks

If any row is false, repeat the act instead of advancing.

| Week | You should be able to, without notes |
| --- | --- |
| 4 | Create and tear down an environment; explain a matrix-vector product and a projection. |
| 8 | Beat a mean baseline on held-out rows; point at the line that would leak. |
| 12 | Defend a metric and a threshold; name the worst slice in your own data. |
| 16 | Reproduce your own number from a config and a hash. |
| 20 | Start the API from the README and reject a malformed payload. |
| 22 | Hand a stranger the repo and the two-page write-up, and answer "what would falsify this?" |

## When a boss refuses you

A boss is a review, not a gate to argue with. The remedy is small and specific:

1. Write the exact question you could not answer.
2. Re-read only the project's proof gate and one linked resource.
3. Rebuild the missing artifact on a smaller dataset.
4. Ask for a re-review with the new artifact, not with an explanation.

Three failed reviews in the same act means the act is too big for the current week.
Split it in half rather than pushing through.

## After week 22

The Vault should contain one system, one model card, one slice table, one reproduced
metric, and one incident note. That is a portfolio, not a folder of notebooks.

Next options, in order of value:

1. **A second pass at half speed.** Rebuild C1 on a dataset you have never touched,
   with no tutorial. This is the real test of transfer.
2. **The MLOps pathway**, if you want to run the system rather than build it:
   [pathways/04-mlops-and-deployment.md](pathways/04-mlops-and-deployment.md).
3. **The Data Science pathway**, if you want decisions rather than models:
   [pathways/02-data-science-and-analytics.md](pathways/02-data-science-and-analytics.md).

Do not start a second path before the capstone is shareable. Depth is the point.
