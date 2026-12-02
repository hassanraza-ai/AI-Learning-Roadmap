# How to learn this (without fooling yourself)

The projects are the vehicle. Retrieval and feedback are the engine. A project with no
baseline, no frozen test set, and no written reflection is just typing.

This page is the method the [campaign](ML-CAMPAIGN.md) and the [22-week
calendar](CURATED-PATH.md) assume.

## The loop

One quest at a time. Seven steps, in this order.

1. **Write the question.** One sentence: what decision does this artifact support?
   "Predict next hour's bike demand so the operator schedules vans" beats "learn
   XGBoost."
2. **Build the dumb baseline.** Majority class, mean price, previous hour. Run it,
   record the number. No model until this exists.
3. **Implement the mechanism once, small.** If the quest is about a pipeline, write
   the transform yourself before importing it. If it is about gradient descent, write
   the loop before `model.fit`. One small version, not the whole library.
4. **Freeze the test set.** Split once, write the split date and seed in the README,
   and do not touch it again until the report.
5. **Read 30 failures.** Not 3. Tag them in a table. This is where the real model
   lives; the headline metric is a summary of this table.
6. **Change one thing and re-measure.** One feature, one threshold, one augmentation.
   If the number does not move, write that down too.
7. **Write the falsifier.** One paragraph: what result would have made you abandon
   this approach? Commit it before the final run.

Only then do you claim the proof gate and bank the XP.

## Why this order

- Retrieval practice — reconstructing an idea without the source open — beats
  re-reading for retention (Karpicke and Roediger, 2008).
- Deliberate practice needs a task just past your current ability and immediate
  feedback (Ericsson, Krampe, and Tesch-Römer, 1993). A baseline and a held-out score
  are that feedback; a lecture is not.
- The generation effect is why step 3 comes before the library call: producing the
  mechanism yourself makes it stick in a way that reading the docs does not.
- Interleaving feels worse and tests better. Mixing old and new forces you to choose
  the method, which is the actual job.

Full citations are in the [README references](README.md#references).

## Spaced re-test

A concept is not mastered when the notebook runs. It is mastered when you can rebuild
the mechanism from memory on a different table.

| When | What you do | Time |
| --- | --- | --- |
| Same day | Close the tab. Write the three things that broke and the one idea you used. | 10 min |
| Day 3 | Re-derive the core step on paper or in a scratch file. Check against the repo. | 20 min |
| Day 10 | Re-run the quest's proof gate from a clean environment. | 30 min |
| Day 30 | Apply the same concept to a dataset you have not used. | 1–2 h |

[PROGRESS.md](PROGRESS.md) has a checkbox per concept for each re-test. A tick with no
day-30 pass is a hope, not a skill.

## Interleaving rule

Every fourth session, do not push forward. Instead:

- take a technique you already used, and
- apply it to a different dataset, and
- write one paragraph on what transferred and what did not.

Example: after M04 (cost-sensitive thresholds on Titanic), fit the S07 classifier on
the SMS file you counted in S02 and pick the threshold from a cost matrix. Same idea,
new surface.

## Keep an error log

One table, in the repo, appended after every session. It is the most valuable file you
will write.

| Date | Quest | What I expected | What happened | Why (one line) | Next try |
| --- | --- | --- | --- | --- | --- |
| 2026-12-02 | S07 | 0.82 accuracy | 0.61 | Fit the scaler on the full frame | Move it inside the pipeline |
| 2026-12-04 | M04 | threshold 0.5 | cost minimum at 0.31 | False negatives cost 5x | Report both thresholds |

Rules for the log:

- One row per surprise, not per commit.
- "Why" must be mechanistic, not "it didn't work."
- "Next try" must be testable this week.

## Using an AI without cheating yourself

Three legitimate modes, one banned mode.

| Mode | Prompt shape | Why it helps |
| --- | --- | --- |
| Explain | "Explain why fitting a scaler before the split leaks. Give one example, no code." | Fills a gap after you hit the bug |
| Review | "Here is my pipeline and my CV setup. What would a reviewer challenge?" | Simulates the boss fight |
| Debug | "Here is the traceback and the 20 lines around it. What are three hypotheses?" | Teaches diagnosis, not answers |
| **Banned** | "Write my project for me" | You bank XP for someone else's understanding |

Two hard rules:

1. Never let the model write the core mechanism you are supposed to implement.
2. Require a source. If it cannot name the doc, the paper, or the page, verify it
   yourself before you believe it.

The campaign's proof gates are designed to make the banned mode useless: a generated
notebook cannot produce the transcript, the changed-number answer, or the failure
gallery.

## When you are stuck

Use a 45-minute budget, then change the question.

1. **20 minutes:** reproduce the smallest failing case. Print shapes, dtypes, and one
   row. Ninety percent of bugs die here.
2. **10 minutes:** read the official docs for the exact function, not a blog.
3. **10 minutes:** explain the bug out loud as if to a peer. Say what you expected and
   what the code did.
4. **5 minutes:** write the question you would ask a human, with the minimal repro.
   Often you answer it while writing.

If it is still stuck, park it, log it, and do the next smallest piece. Do not open a
new tutorial.

## Definition of done

A quest is done when all five are true:

- [ ] The proof gate exists as a file, table, or transcript in the repo.
- [ ] The baseline number is in the README next to the model number.
- [ ] The test split and seed are written down.
- [ ] One failure or limitation is named, not hidden.
- [ ] A stranger can rerun the artifact from the README on a free environment.

The XP is a side effect. The five lines are the actual product.

## Anti-patterns

| Smell | What it usually means | Fix |
| --- | --- | --- |
| 12 notebooks, no README | You are collecting tutorials | Pick one quest, finish the proof gate |
| Tuning hyperparameters in week 1 | No error analysis yet | Read 30 failures first |
| 0.99 test accuracy | A leak or a duplicate row | Find the leak before you celebrate |
| "It works on my machine" | No environment pin | Rebuild in a clean venv |
| A dashboard with no logs | You skipped the boring part | Log to JSONL first |
| Three courses in parallel | Avoidance | One quest, one resource |

## A sample week (10 hours)

| Day | Session |
| --- | --- |
| Mon | 2 h: quest core, baseline running |
| Tue | 2 h: mechanism from scratch, smallest version |
| Wed | 1 h: read 30 failures, tag them; 1 h: one mitigation |
| Thu | 2 h: re-measure, write the README section |
| Fri | 1 h: spaced re-test of last week's concept |
| Sat | 1 h: boss prep or the next quest's starter |
| Sun | Off. Journal three lines. |

Protect the off day. Deliberate practice is tiring when it is working.

## How the game enforces the method

- The CLI refuses a quest before its prerequisites, so you cannot skip the baseline act.
- The proof gate is required text, so "done" is rejected.
- The boss needs a changed-number answer, so memorised definitions are not enough.
- The streak counts one 45-minute session, so consistency beats cramming.
- [PROGRESS.md](PROGRESS.md) tracks day 3/10/30 re-tests, so a green checklist is not
  the same as mastery.

Start with `python3 scripts/game.py status`. Then read
[the first seven days](CURATED-PATH.md#the-first-seven-days).
