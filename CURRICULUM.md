# Curriculum blueprint

> **Generated file.** Built from [`curriculum/competencies.yaml`](curriculum/competencies.yaml),
> [`curriculum/concepts.yaml`](curriculum/concepts.yaml), and
> [`curriculum/projects.yaml`](curriculum/projects.yaml) by `scripts/build_curriculum.py`.
> Edit the YAML, then rerun `python3 scripts/build_curriculum.py`. Do not edit this page by hand.

The project catalog answers *what do I build?* This page answers the two questions above it:
**who is this for, and how good does each concept have to be?** The catalog is layer 3. The
proof gates, bosses, and capstones are layer 4. Layers 1 and 2 live here, so the sequence
below is derived from an aim instead of being a pile of projects with good intentions.

[PROJECTS.md](PROJECTS.md) is the catalog, [CONCEPTS.md](CONCEPTS.md) is the lookup,
[ML-CAMPAIGN.md](ML-CAMPAIGN.md) is the playable ML path, and [PROGRESS.md](PROGRESS.md)
is the mastery tracker.

## The aim

Build people who can **ship an evaluated ML system** and **defend why it works**, not people who
have watched a curriculum. Three exit profiles share one floor; the learner below takes two of
them at once, which is deliberate and expensive.

| Profile | Who it is for | Exit state | Evidence |
| --- | --- | --- | --- |
| **AI Engineer** | Ships evaluated ML and LLM systems into production, and owns them after launch. | One deployed system with a model card, a slice report, a reproduced metric, and an incident note. Can be handed a vague problem and return a scoped, measured, monitored service. | Deployed service, CI, logs, rollback drill, capstone defence. |
| **Analyst** | Turns data into decisions that survive scrutiny, without owning the serving stack. | An experiment or analysis that names its assumptions, quantifies uncertainty, separates correlation from causation where it matters, and ends in a written recommendation a decision-maker can act on. | Decision memo, experiment readout, slice and uncertainty report. |
| **Researcher** | Reproduces published results, finds the load-bearing assumption, and extends it. | A reproduction with error bars, one ablation that changes the conclusion, and a write-up that states what would falsify the claim. Can read a paper and rebuild its central experiment from the description. | Reproduction repo, ablation table, paper-style write-up, review. |

The profiles are not ranks. A senior engineer borrows the analyst's uncertainty discipline and
the researcher's reproduction habit; the profile names the *centre of gravity* of the work, not
the only work allowed.

## The five levels

Difficulty is not mastery. A concept can be hard to learn and only need recognition, or easy to
learn and need to be defensible under challenge. Targets use mastery levels.

| Level | Name | Evidence that counts in this repo |
| --- | --- | --- |
| **L0** | Recognize | Names the idea and spots it in someone else's code or paper. No independent use. |
| **L1** | Apply with guide | Reproduces a worked example with notes open. Cannot yet choose the method. |
| **L2** | Independent | Uses it on a new dataset or codebase without notes, and the project proof gate passes. |
| **L3** | Design and defend | Chooses the approach, justifies the tradeoff, and answers "why not the alternative?" in a boss review. |
| **L4** | Extend and teach | Improves or critiques the method, reproduces a result, and teaches it from a blank page. |

## Your target

**Hassan** · AI Engineer + Researcher

> Top-tier AI Engineer and Researcher.
> Engineering is the base: every idea has to run, be measured, and survive a rerun.
> Research is the differentiator: every strong result has to be reproduced, ablated, and explained.
> Neither track is allowed to substitute for the other.

> **The cost.** Engineer and Researcher disagree about production and about research method. The matrix keeps both, and the divergence table below is the price of the dual track: it is the set of concepts you must carry at two depths at once.

| Measure | Value |
| --- | ---: |
| Concepts in the registry | 88 |
| Core (every profile at L2+) | 35 |
| Path (at least one profile at L2+) | 52 |
| Breadth (no profile above L1) | 1 |
| AI Engineer targets at L3+ | 36 |
| AI Engineer targets at L4 | 1 |
| Researcher targets at L3+ | 24 |
| Researcher targets at L4 | 5 |

## The three rings

Rings are **derived**, not assigned by hand: change a target and the ring moves. That is the
point. A concept cannot be quietly promoted to "core" by editing a heading.

| Ring | Rule | Concepts | What to do with it |
| --- | --- | ---: | --- |
| **Core** | L2 or better in every profile | 35 | Required before any pathway. This is the shared floor. |
| **Path** | L2 or better in at least one profile | 52 | Required by the profile(s) that name it, elective for the rest. |
| **Breadth** | no profile targets above L1 | 1 | Explicitly out of scope for now; listed with a reason. |

## Shared floor

Every profile reaches **L2** on these. If the floor is not solid, no pathway above it is real.

- **Foundations:** Virtual environments and packaging, Shell navigation and pipelines, Random variables and distributions, Expectation, variance, and sampling uncertainty, Bootstrap and resampling, Tabular loading and summarization, Missing data handling, Question-driven EDA and plots
- **Classical ML:** Train, validation, and test splits, Cross-validation, Target and temporal leakage, Overfitting and underfitting, Baselines before models, Linear and logistic models, Trees and ensembles, Metrics that match the decision, Precision, recall, and PR curves, Probability calibration, RMSE, MAE, and error scale, Residual and segment analysis, Error analysis workflow, Class imbalance, Model cards and data notes, Fairness and subgroup slices
- **LLM Applications:** Prompt design and versioning, Fixed evaluation sets
- **Statistics & Decisions:** Estimation and confidence intervals, Multiple comparisons, A/B test design and analysis, Interpretable models and explanations, Decision writing
- **Research:** Minimal reproduction, Seeds, error bars, and reproducibility, Technical writing and limitations
- **Ladder builds:** Time-ordered validation

## Coverage by domain

`L3+` counts concepts the profile must be able to design and defend, not just apply.

| Domain | Concepts | AI Engineer L3+ | Analyst L3+ | Researcher L3+ | Core | Path | Breadth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Foundations | 12 | 5 | 7 | 4 | 8 | 4 | 0 |
| Classical ML | 21 | 14 | 8 | 0 | 16 | 5 | 0 |
| Deep Learning | 12 | 2 | 0 | 6 | 0 | 12 | 0 |
| LLM Applications | 10 | 5 | 0 | 5 | 2 | 8 | 0 |
| Production | 13 | 9 | 0 | 0 | 0 | 13 | 0 |
| Statistics & Decisions | 7 | 0 | 6 | 2 | 5 | 2 | 0 |
| Research | 8 | 1 | 0 | 7 | 3 | 5 | 0 |
| Ladder builds | 5 | 0 | 0 | 0 | 1 | 3 | 1 |
| **Total** | **88** | **36** | **21** | **24** | **35** | **52** | **1** |

## The full matrix

Empty cell (`—`) means L0: recognize only, not a target. Read a row as: *how deep does each
profile need this, and what forces it?*

### Foundations

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Virtual environments and packaging** | L3 | L2 | L2 | **L3** | core | S01, S03 |
| **Git commits, branches, and remotes** | L3 | L2 | L1 | **L3** | path | S01, S03 |
| **Shell navigation and pipelines** | L2 | L2 | L2 | **L2** | core | S02 |
| **Vectors, matrices, and projections** | L2 | L1 | L3 | **L3** | path | S04 |
| **Derivatives and gradients** | L2 | L1 | L3 | **L3** | path | S04, A01 |
| **Random variables and distributions** | L2 | L3 | L3 | **L3** | core | S05 |
| **Expectation, variance, and sampling uncertainty** | L2 | L3 | L3 | **L3** | core | S05, D05 |
| **Bootstrap and resampling** | L2 | L3 | L2 | **L2** | core | S05, D05 |
| **Tabular loading and summarization** | L3 | L3 | L2 | **L3** | core | S02, S06 |
| **Missing data handling** | L3 | L3 | L2 | **L3** | core | S06, M01, M03 +1 |
| **Tidy data and reshaping** | L3 | L3 | L1 | **L3** | path | S06, D01, D02 |
| **Question-driven EDA and plots** | L2 | L3 | L2 | **L2** | core | S02, S06, D01 |

### Classical ML

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Train, validation, and test splits** | L3 | L3 | L2 | **L3** | core | S07, M05 |
| **Cross-validation** | L3 | L2 | L2 | **L3** | core | S07, M02, M08 |
| **Target and temporal leakage** | L3 | L3 | L2 | **L3** | core | S07, S09, M01 +1 |
| **Overfitting and underfitting** | L3 | L2 | L2 | **L3** | core | M08, D11, A02 +1 |
| **Regularization and model capacity** | L2 | L1 | L1 | **L2** | path | M02 |
| **Baselines before models** | L3 | L3 | L2 | **L3** | core | S07, S08, R04 |
| **Linear and logistic models** | L2 | L2 | L2 | **L2** | core | D10 |
| **Trees and ensembles** | L2 | L2 | L2 | **L2** | core | M02 |
| **Metrics that match the decision** | L3 | L3 | L2 | **L3** | core | S07, M06, A04 +1 |
| **Precision, recall, and PR curves** | L2 | L2 | L2 | **L2** | core | M04 |
| **Probability calibration** | L3 | L2 | L2 | **L3** | core | M04 |
| **Cost-sensitive thresholds** | L3 | L2 | L1 | **L3** | path | M04 |
| **RMSE, MAE, and error scale** | L3 | L3 | L2 | **L3** | core | S08 |
| **Residual and segment analysis** | L3 | L2 | L2 | **L3** | core | S08 |
| **Error analysis workflow** | L3 | L3 | L2 | **L3** | core | M06, A05 |
| **Class imbalance** | L2 | L2 | L2 | **L2** | core | M04 |
| **Feature engineering** | L2 | L2 | L1 | **L2** | path | M02 |
| **Preprocessing pipelines** | L3 | L2 | L1 | **L3** | path | S07, M01, C1 |
| **Categorical encoding** | L2 | L2 | L1 | **L2** | path | M01 |
| **Model cards and data notes** | L4 | L3 | L2 | **L4** | core | S09, M03, D12 +5 |
| **Fairness and subgroup slices** | L3 | L3 | L2 | **L3** | core | S09, M03, D12 +3 |

### Deep Learning

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Backpropagation** | L2 | L1 | L3 | **L3** | path | A01 |
| **Training dynamics and diagnostics** | L2 | L1 | L3 | **L3** | path | A02, A03 |
| **Convolution and pooling** | L1 | L1 | L2 | **L2** | path | A04 |
| **Data augmentation** | L1 | L1 | L2 | **L2** | path | A04, A05 |
| **Transfer learning** | L2 | L1 | L2 | **L2** | path | A05 |
| **Embeddings** | L3 | L1 | L2 | **L3** | path | A09, A11 |
| **Tokenization and BPE** | L1 | L1 | L2 | **L2** | path | A07, A09 |
| **Self-attention** | L3 | L1 | L3 | **L3** | path | A08, A09 |
| **Transformer architecture** | L2 | L1 | L3 | **L3** | path | A08 |
| **Language modeling and NLL** | L1 | L1 | L3 | **L3** | path | A07, A08 |
| **Sequence models (RNN to attention)** | L1 | L1 | L2 | **L2** | path | A07 |
| **VAEs and GANs** | L1 | L1 | L3 | **L3** | path | ladder |

### LLM Applications

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Prompt design and versioning** | L3 | L2 | L2 | **L3** | core | A10 |
| **Retrieval-augmented generation** | L3 | L1 | L3 | **L3** | path | A11, C3 |
| **Retrieval evaluation (hit rate at k)** | L3 | L1 | L3 | **L3** | path | A11 |
| **Fixed evaluation sets** | L3 | L2 | L3 | **L3** | core | A10, A12, A15 +4 |
| **Model-as-judge calibration** | L2 | L1 | L2 | **L2** | path | A12 |
| **Tool and function calling** | L2 | — | L1 | **L2** | path | A13, C3 |
| **Workflows versus agents** | L2 | — | L1 | **L2** | path | A13, A14, O12 |
| **Trace and process evaluation** | L3 | — | L1 | **L3** | path | A13, A14, A15 |
| **LoRA and parameter-efficient fine-tuning** | L1 | — | L3 | **L3** | path | A16, A17 |
| **Dataset and adapter cards** | L2 | L1 | L3 | **L3** | path | A16, A18 |

### Production

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Installable packages** | L3 | L1 | L1 | **L3** | path | O01, O02 |
| **Continuous integration** | L3 | L1 | L1 | **L3** | path | O02, O10, C4 |
| **Data and model versioning** | L3 | L1 | L2 | **L3** | path | M07, M09, O03 +1 |
| **API contracts and schema validation** | L3 | L1 | — | **L3** | path | M10, M11, O04 +2 |
| **Containerized inference** | L3 | — | L1 | **L3** | path | O04, O06, C4 |
| **Batch versus online inference** | L3 | L1 | L1 | **L3** | path | M10, M11, O05 |
| **SLOs, latency, and error budgets** | L2 | L1 | — | **L2** | path | O06 |
| **Prediction logging and dashboards** | L3 | L1 | L1 | **L3** | path | M12, O07, O08 |
| **Data and concept drift** | L3 | L1 | L1 | **L3** | path | M12, O08, O09 +1 |
| **Retrain and rollback policy** | L2 | — | — | **L2** | path | M12, O09, C4 |
| **Prompt registry and regression evals** | L2 | — | L1 | **L2** | path | O10 |
| **Cost, latency, and caching** | L3 | L1 | L1 | **L3** | path | A12, A14, O11 |
| **Threat modeling and prompt injection** | L2 | L1 | L1 | **L2** | path | A18, O12, C3 +1 |

### Statistics & Decisions

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Estimation and confidence intervals** | L2 | L3 | L2 | **L2** | core | D04, D05, D06 +2 |
| **Multiple comparisons** | L2 | L3 | L3 | **L3** | core | D06, D07 |
| **A/B test design and analysis** | L2 | L3 | L3 | **L3** | core | D07 |
| **Confounding and causal caution** | L1 | L2 | L2 | **L2** | path | D08 |
| **Segmentation and stability** | L1 | L3 | L1 | **L1** | path | D11 |
| **Interpretable models and explanations** | L2 | L3 | L2 | **L2** | core | D08, D10 |
| **Decision writing** | L2 | L3 | L2 | **L2** | core | D01, D03, D09 +1 |

### Research

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Paper reading** | L1 | L2 | L4 | **L4** | path | R01, R03, R10 |
| **Minimal reproduction** | L2 | L2 | L4 | **L4** | core | R02, R04, R12 +1 |
| **Ablation studies** | L1 | L1 | L4 | **L4** | path | R05, R06, R07 +2 |
| **Seeds, error bars, and reproducibility** | L2 | L2 | L4 | **L4** | core | M07, M09, O03 +4 |
| **Scaling at small scale** | L1 | — | L3 | **L3** | path | R07, R08 |
| **Profiling and throughput** | L2 | — | L2 | **L2** | path | R08 |
| **Pre-registration** | — | L2 | L3 | **L3** | path | D04, R05, R11 +1 |
| **Technical writing and limitations** | L3 | L2 | L4 | **L4** | core | D03, D09, R01 +7 |

### Ladder builds

| Concept | AI Engineer | Analyst | Researcher | Your target | Ring | Forced by |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| **Time-ordered validation** | L2 | L2 | L2 | **L2** | core | M05 |
| **Forecast baselines (persistence and seasonality)** | L2 | L1 | L1 | **L2** | path | ladder |
| **Recommendation baselines and factorization** | — | — | L1 | **L1** | breadth | ladder |
| **Ranking versus rating metrics** | — | — | L2 | **L2** | path | ladder |
| **Reinforcement learning policies** | — | — | L2 | **L2** | path | ladder |

## Assessment map

A target level is meaningless unless something can test it. Each level already has a home in
this repo; the matrix above says which concepts must reach it.

| Level | Assessment | Where it lives |
| --- | --- | --- |
| **L1** | Reproduce a worked example | The quest's starter deliverable |
| **L2** | Project proof gate on held-out data | [CONCEPTS.md project gates](CONCEPTS.md#project-gates) |
| **L3** | Boss review: choose, justify, answer "why not X?" | [ML-CAMPAIGN.md](ML-CAMPAIGN.md) bosses, or a peer review |
| **L4** | Reproduction with error bars, one ablation, a write-up | [PROJECTS.md](PROJECTS.md) capstone, plus a public write-up |

## Gap report

Generated from the same data. A gap is either filled or named; it is never left implicit.

### Concepts with no catalog project

These are targeted above L2 but only a ladder build forces them. Each one carries a
decision: **add-project** is backlog for the catalog, **accept** means the ladder build is
genuinely enough for this profile. Silence would be a warning.

| Concept | Your target | Ladder build | Decision | Note |
| --- | ---: | --- | --- | --- |
| VAEs and GANs | L3 | [LEARNING-LEVELS.md#bench--computer-vision-a-generator](LEARNING-LEVELS.md#bench--computer-vision-a-generator) | add-project | A researcher needs an L3 generative model, and a ladder build is not a project. Backlog: a small diffusion or VAE built from scratch, with a sample-quality and mode-collapse check. |
| Forecast baselines (persistence and seasonality) | L2 | [LEARNING-LEVELS.md#bench--time-series](LEARNING-LEVELS.md#bench--time-series) | accept | Time series is an elective. The ladder bench is enough unless the capstone is a forecasting system. |
| Ranking versus rating metrics | L2 | [LEARNING-LEVELS.md#bench--recommendation](LEARNING-LEVELS.md#bench--recommendation) | accept | Ranking is an elective. The ladder bench covers the metric, not a serving system. |
| Reinforcement learning policies | L2 | [LEARNING-LEVELS.md#bench--reinforcement-learning-a-learned-policy](LEARNING-LEVELS.md#bench--reinforcement-learning-a-learned-policy) | accept | Reinforcement learning is an elective. The ladder bench is enough to read the literature; it is not a claimed competency. |

### Explicitly out of scope

| Concept | Highest target | Reason |
| --- | ---: | --- |
| Recommendation baselines and factorization | L1 | Recommendation systems are a separate product domain with their own metrics and serving pattern. The ladder build is enough unless you take the recsys elective after the capstone. |

### Dual-track divergence

The concepts where the selected profiles disagree by two levels or more. These are the ones
that make a dual track expensive, and the ones most likely to be faked by reading.

| Concept | AI Engineer | Researcher | Gap | Where the depth sits |
| --- | ---: | ---: | ---: | --- |
| Ablation studies | L1 | L4 | 3 | Researcher |
| API contracts and schema validation | L3 | — | 3 | AI Engineer |
| Paper reading | L1 | L4 | 3 | Researcher |
| Pre-registration | — | L3 | 3 | Researcher |
| Batch versus online inference | L3 | L1 | 2 | AI Engineer |
| Continuous integration | L3 | L1 | 2 | AI Engineer |
| Containerized inference | L3 | L1 | 2 | AI Engineer |
| Cost, latency, and caching | L3 | L1 | 2 | AI Engineer |
| Model cards and data notes | L4 | L2 | 2 | AI Engineer |
| Data and concept drift | L3 | L1 | 2 | AI Engineer |
| VAEs and GANs | L1 | L3 | 2 | Researcher |
| Git commits, branches, and remotes | L3 | L1 | 2 | AI Engineer |
| Language modeling and NLL | L1 | L3 | 2 | Researcher |
| LoRA and parameter-efficient fine-tuning | L1 | L3 | 2 | Researcher |
| Installable packages | L3 | L1 | 2 | AI Engineer |
| Preprocessing pipelines | L3 | L1 | 2 | AI Engineer |
| Prediction logging and dashboards | L3 | L1 | 2 | AI Engineer |
| Ranking versus rating metrics | — | L2 | 2 | Researcher |
| Minimal reproduction | L2 | L4 | 2 | Researcher |
| Reinforcement learning policies | — | L2 | 2 | Researcher |
| Retrain and rollback policy | L2 | — | 2 | AI Engineer |
| Scaling at small scale | L1 | L3 | 2 | Researcher |
| Seeds, error bars, and reproducibility | L2 | L4 | 2 | Researcher |
| SLOs, latency, and error budgets | L2 | — | 2 | AI Engineer |
| Cost-sensitive thresholds | L3 | L1 | 2 | AI Engineer |
| Tidy data and reshaping | L3 | L1 | 2 | AI Engineer |
| Trace and process evaluation | L3 | L1 | 2 | AI Engineer |

### L4 targets

L4 is the only level a capstone cannot fake, because it requires improving on a reference, not
reproducing one. Each needs a public artefact with an honest limits section.

- **AI Engineer:** Model cards and data notes
- **Researcher:** Paper reading, Minimal reproduction, Ablation studies, Seeds, error bars, and reproducibility, Technical writing and limitations

## How this drives the catalog

1. **Core first.** The shared floor comes before any pathway; it is the part every profile needs.
2. **Path by profile.** A pathway is the set of concepts where that profile is the ceiling. You are
   not expected to finish another profile's path.
3. **Breadth last, and labelled.** Electives appear after the capstone. An out-of-scope concept is
   a decision, not an omission.
4. **Assess at the target level.** An L3 target needs a boss or review, not another project. If the
   assessment does not exist, lower the target or add the assessment.

## Editing rules

- Change a group default only when the whole domain moves; otherwise use an override.
- Raising a target above L2 is a promise that an assessment exists. The checker cannot verify
  that, so the boss and capstone pages must.
- Removing a concept from every profile means adding it to `out_of_scope` with a reason, or the
  build fails.
- Never edit this page. Edit `competencies.yaml` and rerun the script.

## Links

- [README](README.md) · [PROJECTS.md](PROJECTS.md) · [CONCEPTS.md](CONCEPTS.md)
- [ML-CAMPAIGN.md](ML-CAMPAIGN.md) · [CURATED-PATH.md](CURATED-PATH.md) · [HOW-TO-LEARN.md](HOW-TO-LEARN.md)
- [PROGRESS.md](PROGRESS.md) · [LEARNING-LEVELS.md](LEARNING-LEVELS.md)
