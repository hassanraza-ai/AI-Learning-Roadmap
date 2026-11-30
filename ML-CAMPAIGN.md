# The Gradient Descent

**A 22-quest campaign through Machine Learning Engineering**

> **Generated file.** Built from [`game/quests.yaml`](game/quests.yaml) and
> [`curriculum/projects.yaml`](curriculum/projects.yaml) by `scripts/build_campaign.py`.
> Edit the YAML, then rerun `python3 scripts/build_campaign.py`. Do not edit this page by hand.

You join Baseline Labs as an intern. The portfolio is the product. Every quest ships one artifact into the Vault, and every act ends with a review you cannot talk your way through. Your rival, The Overfit, ships leaky notebooks and pretty slides. Beat him with numbers that survive a rerun.

This is the **Machine Learning Engineering** path only: 22 projects, 8 acts, 8 boss fights. It assumes no ML course and no GPU. Every quest runs on a laptop CPU or a free notebook tier.

**Total XP available:** 1770 (1450 from quests, 320 from bosses).
**Ranks:** Intern to Principal. **Badges:** 14.

The concept lookup is [CONCEPTS.md](CONCEPTS.md). The week-by-week plan is
[CURATED-PATH.md](CURATED-PATH.md). The method is [HOW-TO-LEARN.md](HOW-TO-LEARN.md).
Progress is tracked in the save file by the CLI, and mirrored in [PROGRESS.md](PROGRESS.md).

## How to play

```bash
python3 scripts/game.py status          # rank, XP, streak, next quest
python3 scripts/game.py next            # the only quest you should start now
python3 scripts/game.py quest M01       # full quest card and proof gate
python3 scripts/game.py complete M01 --proof "repo URL + the number it produced"
python3 scripts/game.py boss B0 --proof "clone-and-run transcript"
python3 scripts/game.py log --hours 1.5 --note "finished the parser test"
python3 scripts/game.py badges
```

The CLI writes [`game/save.yaml`](game/save.yaml). It refuses a quest before its prerequisites, and it refuses a proof shorter than a real sentence. That is the point: the game cannot be won by clicking.

## Rules of the run

1. **One quest at a time.** The next quest is the one the campaign unlocks. Side projects are allowed, but they do not award campaign XP.
2. **The curse is the lesson.** Each quest names a shortcut ban. If the ban says "no scikit-learn", an import wins the artifact and loses the concept.
3. **No proof, no XP.** The proof gate is a transcript, a table, or a test that cannot exist if the work was skipped. "Done" is not a proof.
4. **A boss is a review, not a quiz.** You pass by showing the artifact and answering one changed-number question, not by reciting definitions.
5. **Streaks reward consistency, not suffering.** One logged session of 45 minutes or more keeps the streak. Missing a day resets it; nothing else is penalised.
6. **Re-test on a new dataset.** A quest is only mastered when you can repeat the mechanism on a different table (see [PROGRESS.md](PROGRESS.md)).

## Ranks

| XP | Rank | What changes |
| ---: | --- | --- |
| 0 | **Intern** | You can run a repo and read a traceback. |
| 120 | **Apprentice** | You can clean a table and beat a mean baseline. |
| 300 | **Junior Engineer** | You can defend a split, a metric, and a model card. |
| 520 | **ML Engineer** | You can build a leak-proof pipeline and report by slice. |
| 780 | **Senior ML Engineer** | You can choose a threshold from costs and reproduce a run. |
| 1050 | **Lead ML Engineer** | You can serve, log, and respond to drift. |
| 1300 | **Staff ML Engineer** | You have shipped one evaluated system end to end. |
| 1600 | **Principal** | You cleared every act and every boss. |

## The map

```mermaid
flowchart LR
  A0["0. Boot Camp<br/>3 quests + boss"]
  A1["1. Number Sense<br/>3 quests + boss"]
  A2["2. The First Model<br/>3 quests + boss"]
  A3["3. The Pipeline<br/>3 quests + boss"]
  A4["4. The Verdict<br/>3 quests + boss"]
  A5["5. The Machine Room<br/>3 quests + boss"]
  A6["6. The Port<br/>3 quests + boss"]
  A7["7. The Panel<br/>1 quest + boss"]
  A0 --> A1
  A1 --> A2
  A2 --> A3
  A3 --> A4
  A4 --> A5
  A5 --> A6
  A6 --> A7
```

## Act 0 — Boot Camp

*A repo someone else can run*

Nobody trusts a notebook that only opens on your laptop. This act is about the boring machinery that makes every later number believable.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **S01** | Build the lab. Create the repo, the virtual environment, and a README that survives a clean clone. | 40 | 3-5 h |
| **S02** | Prove you can move a file through the shell and through a notebook without a GUI, and that both paths agree. | 40 | 3-4 h |
| **S03** | Turn the lab into a template. One command installs and runs, with no absolute paths and no global packages. | 40 | 3-5 h |

<details>
<summary><strong>S01 — Dev environment and first repo</strong> (40 XP, 3-5 h)</summary>

**Mission.** Build the lab. Create the repo, the virtual environment, and a README that survives a clean clone.

**Definition.** [Dev environment and first repo](README.md#f0--setup-and-tooling)

**Concepts forced.** Virtual environments and packaging, Git commits, branches, and remotes

**Curse (shortcut ban).** No copy-pasted global installs; the README must work from a fresh virtual environment.

**Proof gate.** Clone into a new directory, run the README steps, and the hello script prints the Python version from a pinned requirements file.

**Loot.** The Vault gets its first commit, and every later quest has a home.

</details>

<details>
<summary><strong>S02 — Shell and notebook lab</strong> (40 XP, 3-4 h)</summary>

**Mission.** Prove you can move a file through the shell and through a notebook without a GUI, and that both paths agree.

**Definition.** [Shell and notebook lab](README.md#f0--setup-and-tooling)

**Concepts forced.** Shell navigation and pipelines, Tabular loading and summarization, Question-driven EDA and plots

**Curse (shortcut ban).** No GUI-only steps; every listed operation has a command you can paste.

**Proof gate.** A shell transcript and the notebook reproduce the same row count and one saved figure.

**Loot.** Shell fluency and a notebook you can rerun from the top.

</details>

<details>
<summary><strong>S03 — Reproducible analysis template</strong> (40 XP, 3-5 h)</summary>

**Mission.** Turn the lab into a template. One command installs and runs, with no absolute paths and no global packages.

**Definition.** [Reproducible analysis template](README.md#f0--setup-and-tooling)

**Concepts forced.** Virtual environments and packaging, Git commits, branches, and remotes

**Curse (shortcut ban).** No global installs and no absolute paths in committed files.

**Proof gate.** One command installs dependencies and runs the demo or tests in a clean checkout.

**Loot.** A reusable project skeleton for all 19 remaining builds.

</details>

### Boss B0 — The Clean Room (40 XP)

> A reviewer clones your repo into an empty directory, deletes nothing, and runs only what the README says. No hints, no narration.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** Paste the clone-and-run transcript, including the Python version and the output of the demo or test command.

**Badge.** clean-room

## Act 1 — Number Sense

*Vectors, uncertainty, and a real table*

You will compute by hand, then in NumPy, then on a messy public file. The goal is not a course in mathematics. The goal is a bug you can explain.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **S04** | Implement vectors, a matrix-vector product, and a projection in NumPy, and check them against arithmetic you did by hand. | 40 | 4-6 h |
| **S05** | Simulate an outcome, then estimate a mean with an interval you built by resampling. Show what the interval does not mean. | 40 | 4-6 h |
| **S06** | Load a public table, count what is missing, clean it without dropping rows silently, and answer one question with two plots. | 40 | 5-7 h |

<details>
<summary><strong>S04 — Linear algebra in NumPy</strong> (40 XP, 4-6 h)</summary>

**Mission.** Implement vectors, a matrix-vector product, and a projection in NumPy, and check them against arithmetic you did by hand.

**Definition.** [Linear algebra in NumPy](README.md#f1--math-and-data-foundations)

**Concepts forced.** Vectors, matrices, and projections, Derivatives and gradients

**Curse (shortcut ban).** NumPy only for the core; no `np.linalg.solve` and no autograd on the first pass.

**Proof gate.** Hand-computed values match the code for one matrix-vector product and one projection.

**Loot.** Linear algebra stops being notation and becomes array shapes.

</details>

<details>
<summary><strong>S05 — Probability simulation lab</strong> (40 XP, 4-6 h)</summary>

**Mission.** Simulate an outcome, then estimate a mean with an interval you built by resampling. Show what the interval does not mean.

**Definition.** [Probability simulation lab](README.md#f1--math-and-data-foundations)

**Concepts forced.** Random variables and distributions, Expectation, variance, and sampling uncertainty, Bootstrap and resampling

**Curse (shortcut ban).** No stats library for the core interval; resample the data yourself.

**Proof gate.** A coverage simulation where the 95 percent interval contains the true mean in roughly 95 percent of repeats.

**Loot.** The first honest error bar in the Vault.

</details>

<details>
<summary><strong>S06 — Tabular wrangling and EDA</strong> (40 XP, 5-7 h)</summary>

**Mission.** Load a public table, count what is missing, clean it without dropping rows silently, and answer one question with two plots.

**Definition.** [Tabular wrangling and EDA](README.md#f1--math-and-data-foundations)

**Concepts forced.** Tabular loading and summarization, Missing data handling, Tidy data and reshaping, Question-driven EDA and plots

**Curse (shortcut ban).** No dropping rows before you have counted them.

**Proof gate.** The cleaning function reruns on a fixture, and two plots answer the stated question.

**Loot.** A cleaning function with a fixture test.

</details>

### Boss B1 — The Auditor (40 XP)

> The Auditor asks you to explain one matrix product and one confidence interval without notes, then changes one number and asks what happens.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** Write the two explanations from memory, then re-run your code with the changed number and record whether your prediction held.

**Badge.** number-sense

## Act 2 — The First Model

*Beat a baseline honestly*

A model that cannot beat the mean is decoration. You learn the split, the pipeline, the residual, and the refusal that belongs in every write-up.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **S07** | Fit a pipeline against a dummy baseline on a frozen split. Then show the score gap a leak would have produced. | 50 | 6-8 h |
| **S08** | Predict a price, beat the mean predictor, and find the segment where your model is worst. | 50 | 5-7 h |
| **S09** | Audit your own model. Write the card, find one slice or misuse problem, and state what you refuse to use it for. | 50 | 5-7 h |

<details>
<summary><strong>S07 — Classification pipeline</strong> (50 XP, 6-8 h)</summary>

**Mission.** Fit a pipeline against a dummy baseline on a frozen split. Then show the score gap a leak would have produced.

**Definition.** [Classification pipeline](README.md#f2--classical-ml-and-ethics)

**Concepts forced.** Preprocessing pipelines, Train, validation, and test splits, Cross-validation, Target and temporal leakage, Baselines before models, Metrics that match the decision

**Curse (shortcut ban).** No preprocessing fitted outside the pipeline, and no tuning against the test split.

**Proof gate.** Dummy baseline and model score on a held-out split, plus the leaky-versus-clean CV gap.

**Loot.** The first defensible classification number.

</details>

<details>
<summary><strong>S08 — Regression with error analysis</strong> (50 XP, 5-7 h)</summary>

**Mission.** Predict a price, beat the mean predictor, and find the segment where your model is worst.

**Definition.** [Regression with error analysis](README.md#f2--classical-ml-and-ethics)

**Concepts forced.** RMSE, MAE, and error scale, Residual and segment analysis, Baselines before models

**Curse (shortcut ban).** No RMSE reported alone; the mean-predictor baseline goes first.

**Proof gate.** Residual plots and segment errors, with the baseline MAE next to the model MAE.

**Loot.** Residual plots that name a real failure.

</details>

<details>
<summary><strong>S09 — Ethics and documentation audit</strong> (50 XP, 5-7 h)</summary>

**Mission.** Audit your own model. Write the card, find one slice or misuse problem, and state what you refuse to use it for.

**Definition.** [Ethics and documentation audit](README.md#f2--classical-ml-and-ethics)

**Concepts forced.** Model cards and data notes, Fairness and subgroup slices, Target and temporal leakage

**Curse (shortcut ban).** No claim without a slice table or a named limitation.

**Proof gate.** One-page model card with intended use, a slice table, and at least one refusal.

**Loot.** A model card and the ethics habit that survives the rest of the path.

</details>

### Boss B2 — The Skeptic (40 XP)

> The overfit is on the board. Defend your metric, your baseline, your split, and the harm if the model is wrong. One unsupported claim and you lose.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** A one-page defence with the baseline number, the metric choice, the split diagram, and one subgroup or misuse finding.

**Badge.** skeptic

## Act 3 — The Pipeline

*Preprocessing that cannot see the future*

Most impressive-looking numbers are leaks. You build the pipeline that makes leakage structurally hard, then report quality by slice.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **M01** | Build the leak-proof pipeline: encoding, imputation, and scaling all fitted inside the folds. Publish the leaky-versus-clean gap. | 70 | 8-10 h |
| **M02** | Invent one feature and run a bake-off between two model families under the same preprocessing. Keep the search budget tiny. | 70 | 7-9 h |
| **M03** | Report quality by slice, name the worst segment, and write the sentence you would send a product manager. | 70 | 6-8 h |

<details>
<summary><strong>M01 — Leak-proof tabular pipeline</strong> (70 XP, 8-10 h)</summary>

**Mission.** Build the leak-proof pipeline: encoding, imputation, and scaling all fitted inside the folds. Publish the leaky-versus-clean gap.

**Definition.** [Leak-proof tabular pipeline](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines)

**Concepts forced.** Preprocessing pipelines, Target and temporal leakage, Categorical encoding, Missing data handling

**Curse (shortcut ban).** ColumnTransformer and imputer live inside the pipeline only.

**Proof gate.** Leaky and clean CV scores shown side by side, with the gap explained.

**Loot.** A pipeline you can reuse without re-deriving the leak rules.

</details>

<details>
<summary><strong>M02 — Custom features and model bake-off</strong> (70 XP, 7-9 h)</summary>

**Mission.** Invent one feature and run a bake-off between two model families under the same preprocessing. Keep the search budget tiny.

**Definition.** [Custom features and model bake-off](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines)

**Concepts forced.** Feature engineering, Cross-validation, Trees and ensembles, Regularization and model capacity

**Curse (shortcut ban).** Both model families get the same preprocessing, and neither sees the test split.

**Proof gate.** Bake-off table under identical folds, plus one feature's marginal contribution.

**Loot.** A feature with evidence, and a bake-off table you can defend.

</details>

<details>
<summary><strong>M03 — Data quality and slice report</strong> (70 XP, 6-8 h)</summary>

**Mission.** Report quality by slice, name the worst segment, and write the sentence you would send a product manager.

**Definition.** [Data quality and slice report](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines)

**Concepts forced.** Missing data handling, Fairness and subgroup slices, Model cards and data notes

**Curse (shortcut ban).** No silent row drops; every exclusion is counted.

**Proof gate.** Slice table where the worst slice is named, with one sentence you would send a product manager.

**Loot.** A slice report that turns a score into a decision input.

</details>

### Boss B3 — The Leak (40 XP)

> The Overfit hands you a notebook with a suspiciously high score. Find the leak, prove it with a controlled rerun, and fix it without changing the model.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** A before-and-after table showing the clean score, plus one sentence naming the exact line or step that leaked.

**Badge.** leak-hunter

## Act 4 — The Verdict

*Metrics, costs, and honest uncertainty*

Accuracy is a comfort blanket. You pick a threshold from a cost matrix, show calibration, validate across time, and let error analysis change a decision.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **M04** | Define an explicit cost, pick a threshold on validation only, and show the reliability curve. No accuracy headline. | 70 | 8-10 h |
| **M05** | Compare a random split with a walk-forward split on time-ordered data, and say which number you would ship. | 70 | 6-8 h |
| **M06** | Read 30 failures, tag them, ship one mitigation, and re-measure. Error analysis has to change a decision. | 70 | 7-9 h |

<details>
<summary><strong>M04 — Cost-sensitive classifier</strong> (70 XP, 8-10 h)</summary>

**Mission.** Define an explicit cost, pick a threshold on validation only, and show the reliability curve. No accuracy headline.

**Definition.** [Cost-sensitive classifier](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes)

**Concepts forced.** Cost-sensitive thresholds, Probability calibration, Precision, recall, and PR curves, Class imbalance

**Curse (shortcut ban).** Threshold chosen on validation only; no accuracy headline.

**Proof gate.** Cost matrix, chosen threshold, reliability curve, and minority-class PR numbers.

**Loot.** A cost-aware classifier and the calibration plot to defend it.

</details>

<details>
<summary><strong>M05 — Time-aware validation</strong> (70 XP, 6-8 h)</summary>

**Mission.** Compare a random split with a walk-forward split on time-ordered data, and say which number you would ship.

**Definition.** [Time-aware validation](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes)

**Concepts forced.** Time-ordered validation, Train, validation, and test splits

**Curse (shortcut ban).** No shuffling across the time cut.

**Proof gate.** Random-split and walk-forward scores in one table, with which number you would ship.

**Loot.** A time-aware evaluation habit.

</details>

<details>
<summary><strong>M06 — Error-analysis playbook</strong> (70 XP, 7-9 h)</summary>

**Mission.** Read 30 failures, tag them, ship one mitigation, and re-measure. Error analysis has to change a decision.

**Definition.** [Error-analysis playbook](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes)

**Concepts forced.** Error analysis workflow, Metrics that match the decision

**Curse (shortcut ban).** No mitigation before 30 failures have been read and tagged.

**Proof gate.** Tagged error taxonomy, one mitigation, and the re-measured delta.

**Loot.** An error taxonomy and a measured improvement.

</details>

### Boss B4 — The Cost Center (40 XP)

> Finance asks why your threshold is where it is. Show the cost matrix, the calibration evidence, and the sensitivity of the decision to a wrong cost.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** A cost table, the threshold chosen on validation, and one rerun with a different false-negative cost that changes or does not change the decision.

**Badge.** cost-aware

## Act 5 — The Machine Room

*Experiments that reproduce*

A result you cannot rerun is a rumour. Configs, seeds, budgets, checkpoints, and a log with a git hash. This is where adults do machine learning.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **M07** | Put training behind a config and a seed. Run it twice, store metrics, duration, and the git hash. | 70 | 5-7 h |
| **M08** | Run a hyperparameter search with a hard budget that finishes on a CPU, and report the budget next to the winner. | 70 | 6-8 h |
| **M09** | Kill a training run and resume it without silently changing the result. Document the procedure and checksum the data. | 70 | 6-8 h |

<details>
<summary><strong>M07 — Experiment log from scratch</strong> (70 XP, 5-7 h)</summary>

**Mission.** Put training behind a config and a seed. Run it twice, store metrics, duration, and the git hash.

**Definition.** [Experiment log from scratch](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene)

**Concepts forced.** Data and model versioning, Seeds, error bars, and reproducibility

**Curse (shortcut ban).** No notebook-only runs; if it is not in the config, it did not happen.

**Proof gate.** The same seed run twice gives the same metric, and the log row includes the git hash.

**Loot.** A rerunnable training job instead of a lucky notebook.

</details>

<details>
<summary><strong>M08 — Budgeted hyperparameter search</strong> (70 XP, 6-8 h)</summary>

**Mission.** Run a hyperparameter search with a hard budget that finishes on a CPU, and report the budget next to the winner.

**Definition.** [Budgeted hyperparameter search](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene)

**Concepts forced.** Cross-validation, Overfitting and underfitting

**Curse (shortcut ban).** The budget is enforced in the script, not in your head.

**Proof gate.** Search space, budget, winner, and a written warning about overfitting validation.

**Loot.** A search you can defend against the overfitting objection.

</details>

<details>
<summary><strong>M09 — Checkpoints and resume</strong> (70 XP, 6-8 h)</summary>

**Mission.** Kill a training run and resume it without silently changing the result. Document the procedure and checksum the data.

**Definition.** [Checkpoints and resume](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene)

**Concepts forced.** Data and model versioning, Seeds, error bars, and reproducibility

**Curse (shortcut ban).** No retraining from scratch when the task says resume.

**Proof gate.** Kill and resume produces the same final metric as an uninterrupted run.

**Loot.** Checkpoint discipline and a resume you have actually tested.

</details>

### Boss B5 — The Reproducer (40 XP)

> You are given a commit hash and a config from last month. Reproduce the number. If you cannot, explain exactly what is missing and add it.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** The reproduced metric, the hash and config used, and either a match or a written missing-artifact list.

**Badge.** immutable

## Act 6 — The Port

*Serve it, log it, notice when it breaks*

The model leaves the notebook. You expose a contract, separate batch from online, log predictions, and write the drift response before drift arrives.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **M10** | Serve the saved model behind FastAPI. One valid payload, one malformed payload, both asserted in tests. | 70 | 6-8 h |
| **M11** | Score the same rows in batch and online, then prove the outputs match row by row. | 70 | 5-7 h |
| **M12** | Log inputs and predictions, summarize drift on one feature, and write the response plan plus a pinned rollback step. | 70 | 6-8 h |

<details>
<summary><strong>M10 — Model API</strong> (70 XP, 6-8 h)</summary>

**Mission.** Serve the saved model behind FastAPI. One valid payload, one malformed payload, both asserted in tests.

**Definition.** [Model API](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service)

**Concepts forced.** API contracts and schema validation, Batch versus online inference

**Curse (shortcut ban).** No hard-coded prediction in the core; load the saved model.

**Proof gate.** Valid payload returns 200, malformed payload returns 422, and both are asserted in tests.

**Loot.** The model leaves the notebook and answers over HTTP.

</details>

<details>
<summary><strong>M11 — Batch vs. online</strong> (70 XP, 5-7 h)</summary>

**Mission.** Score the same rows in batch and online, then prove the outputs match row by row.

**Definition.** [Batch vs. online](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service)

**Concepts forced.** Batch versus online inference, API contracts and schema validation

**Curse (shortcut ban).** The same model artifact serves both paths.

**Proof gate.** Row-by-row parity between the batch CSV output and the API responses.

**Loot.** A parity test and a batch path you trust.

</details>

<details>
<summary><strong>M12 — Prediction logging and drift stubs</strong> (70 XP, 6-8 h)</summary>

**Mission.** Log inputs and predictions, summarize drift on one feature, and write the response plan plus a pinned rollback step.

**Definition.** [Prediction logging and drift stubs](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service)

**Concepts forced.** Prediction logging and dashboards, Data and concept drift, Retrain and rollback policy

**Curse (shortcut ban).** No dashboard before JSONL logs exist.

**Proof gate.** JSONL log, a summary notebook, a written drift response, and a pinned rollback step.

**Loot.** The first operational dashboard and an incident answer.

</details>

### Boss B6 — The Incident (40 XP)

> A schema change hits the endpoint and predictions drift. Restore service, say who was affected, and write the follow-up action.

**Gate.** All 3 quests in this act are proven.

**Pass proof.** A failing request, the 422 or fallback response, the rollback or fix, the restored smoke test, and a three-line incident note naming affected users.

**Badge.** on-call

## Act 7 — The Panel

*One system, defended*

The capstone is not a bigger notebook. It is a system a stranger can run, a model card they can audit, and a two-page argument you can defend.

| Quest | Mission | XP | Est. |
| --- | --- | ---: | --- |
| **C1** | Ship one evaluated ML service end to end: dataset, pipeline, baseline, chosen model, model card, API or batch job, tests, and prediction logs. | 220 | 20-30 h |

<details>
<summary><strong>C1 — Capstone C1: An evaluated ML service</strong> (220 XP, 20-30 h)</summary>

**Mission.** Ship one evaluated ML service end to end: dataset, pipeline, baseline, chosen model, model card, API or batch job, tests, and prediction logs.

**Definition.** [Capstone C1: An evaluated ML service](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service)

**Concepts forced.** Preprocessing pipelines, Target and temporal leakage, Fairness and subgroup slices, API contracts and schema validation, Model cards and data notes

**Curse (shortcut ban).** The core path runs on a CPU or free tier.

**Proof gate.** Training and inference rerun from the README, the model card has slices, and the API tests pass.

**Loot.** The Vault closes with a system a hiring manager can read in ten minutes.

</details>

### Boss B7 — The Panel (40 XP)

> Three reviewers, ten minutes, no slides. Metric, split, baseline, failure modes, ethics, and what you would do with one more month.

**Gate.** All 1 quests in this act are proven.

**Pass proof.** The two-page capstone write-up, the live demo command, and three questions you could not answer, written down honestly.

**Badge.** panel

## Badges

| Badge | Unlock |
| --- | --- |
| **First Commit** | Prove 1 quest(s) |
| **Clean Room** | Clear boss B0 |
| **Number Sense** | Clear boss B1 |
| **The Skeptic Survived** | Clear boss B2 |
| **Leak Hunter** | Clear boss B3 |
| **Cost Aware** | Clear boss B4 |
| **Immutable** | Clear boss B5 |
| **On Call** | Clear boss B6 |
| **Panel Cleared** | Clear boss B7 |
| **Baseline Slayer** | Prove S08, M02, M05, M06 |
| **Seven-Day Streak** | Log a 7-day streak |
| **Thirty-Day Streak** | Log a 30-day streak |
| **Forty Hours Deep** | Log 40 hours |
| **The Whole Descent** | Prove 22 quest(s) |

## The Vault

Each act should leave one artifact a stranger can open:

| Act | Artifact |
| --- | --- |
| 0 | A repo that installs and runs in one command. |
| 1 | A notebook and a script that agree on a cleaned table. |
| 2 | A model card and two numbers: baseline and held-out. |
| 3 | A leak-proof pipeline and a slice table. |
| 4 | A cost table, a calibration plot, and a time-aware split. |
| 5 | A config, a hash, and a reproduced metric. |
| 6 | A tested API, a JSONL log, and a drift response. |
| 7 | The capstone: a system, a card, and a two-page defence. |

## After this path

The MLOps path is the natural sequel; the Data Science path is the natural sibling. Do not start either until the capstone is shareable. Then pick up
[pathways/04-mlops-and-deployment.md](pathways/04-mlops-and-deployment.md) or
[pathways/02-data-science-and-analytics.md](pathways/02-data-science-and-analytics.md)
with the same proof-gate habit.
