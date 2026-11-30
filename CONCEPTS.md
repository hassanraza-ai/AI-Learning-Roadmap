# Concept to project index

> **Generated file.** Built from [`curriculum/concepts.yaml`](curriculum/concepts.yaml) and
> [`curriculum/projects.yaml`](curriculum/projects.yaml) by `scripts/build_index.py`.
> Edit the YAML, then rerun `python3 scripts/build_index.py`. Do not edit this page by hand.

This page answers one question: **a topic is required of me, which project forces me to use it?**

Every row names the concept, the project that cannot be finished without it, and the
shortcut ban that stops a library call from standing in for understanding. The proof gate is
pass/fail, so you can tell the difference between "I read about it" and "I used it".

Back to the [README](README.md). The game is [ML-CAMPAIGN.md](ML-CAMPAIGN.md);
the calendar is [CURATED-PATH.md](CURATED-PATH.md); the method is
[HOW-TO-LEARN.md](HOW-TO-LEARN.md); the full catalog is [PROJECTS.md](PROJECTS.md).

## How to use it

1. Find the concept you were asked for, or the one your last project exposed.
2. Open the linked project section and read its starter and core deliverables.
3. Obey the shortcut ban. That constraint is the lesson; the project is the vehicle.
4. Produce the proof gate before you tick the concept in [PROGRESS.md](PROGRESS.md).
5. Come back to the concept on a different dataset at day 3, day 10, and day 30.

## Coverage

| Group | Concepts | Catalog projects |
| --- | ---: | ---: |
| Foundations | 12 | 12 |
| Classical ML | 21 | 25 |
| Deep Learning | 12 | 9 |
| LLM Applications | 10 | 13 |
| Production | 13 | 24 |
| Statistics & Decisions | 7 | 11 |
| Research | 8 | 20 |
| Ladder builds | 5 | 1 |
| **Total** | **88** | **80** |

## Foundations

| Concept | Level | Forced by |
| --- | --- | --- |
| **Virtual environments and packaging** — Create an isolated environment, pin dependencies, and reinstall from a lock or a requirements file. | beginner | [S01](README.md#f0--setup-and-tooling), [S03](README.md#f0--setup-and-tooling) |
| **Git commits, branches, and remotes** — Put work in history, branch safely, and clone a repo somewhere else and run it. | beginner | [S01](README.md#f0--setup-and-tooling), [S03](README.md#f0--setup-and-tooling) |
| **Shell navigation and pipelines** — List, search, redirect, and chain commands without opening a GUI. | beginner | [S02](README.md#f0--setup-and-tooling) |
| **Vectors, matrices, and projections** — Compute a matrix-vector product, a projection, and a norm by hand and in NumPy. | beginner | [S04](README.md#f1--math-and-data-foundations) |
| **Derivatives and gradients** — Say what a gradient points at and why a negative gradient step lowers a loss. | beginner | [S04](README.md#f1--math-and-data-foundations), [A01](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch) |
| **Random variables and distributions** — Simulate an outcome, plot the empirical distribution, and explain the spread. | beginner | [S05](README.md#f1--math-and-data-foundations) |
| **Expectation, variance, and sampling uncertainty** — Attach an interval to an estimate and say what the interval does not cover. | beginner | [S05](README.md#f1--math-and-data-foundations), [D05](pathways/02-data-science-and-analytics.md#p22--statistical-inference) |
| **Bootstrap and resampling** — Build an interval by resampling and show when the shortcut breaks. | intermediate | [S05](README.md#f1--math-and-data-foundations), [D05](pathways/02-data-science-and-analytics.md#p22--statistical-inference) |
| **Tabular loading and summarization** — Load a CSV, check dtypes and missingness, and print meaningful descriptives. | beginner | [S02](README.md#f0--setup-and-tooling), [S06](README.md#f1--math-and-data-foundations) |
| **Missing data handling** — Handle nulls from training rows only, and say what dropping or imputing changes. | beginner | [S06](README.md#f1--math-and-data-foundations), [M01](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [M03](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [D02](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling) |
| **Tidy data and reshaping** — Reshape wide to long, name keys and units, and spot a broken join. | beginner | [S06](README.md#f1--math-and-data-foundations), [D01](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling), [D02](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling) |
| **Question-driven EDA and plots** — Pick two plots that answer a stated question instead of decorating a notebook. | beginner | [S02](README.md#f0--setup-and-tooling), [S06](README.md#f1--math-and-data-foundations), [D01](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling) |

## Classical ML

| Concept | Level | Forced by |
| --- | --- | --- |
| **Train, validation, and test splits** — Freeze a test set, tune on validation, and report the test number once. | beginner | [S07](README.md#f2--classical-ml-and-ethics), [M05](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes) |
| **Cross-validation** — Compare models with folds, and explain why the pipeline must live inside the fold. | intermediate | [S07](README.md#f2--classical-ml-and-ethics), [M02](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [M08](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene) |
| **Target and temporal leakage** — Point to the exact step that saw the future or the label, and show the score gap it caused. | beginner | [S07](README.md#f2--classical-ml-and-ethics), [S09](README.md#f2--classical-ml-and-ethics), [M01](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [C1](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service) |
| **Overfitting and underfitting** — Read a train/validation curve and name which side of the gap you are on. | beginner | [M08](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene), [D11](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy), [A02](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch), [A03](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch) |
| **Regularization and model capacity** — Trade training fit for held-out performance with a penalty or a simpler model. | intermediate | [M02](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines) |
| **Baselines before models** — Beat the majority class or the mean predictor before claiming a model works. | beginner | [S07](README.md#f2--classical-ml-and-ethics), [S08](README.md#f2--classical-ml-and-ethics), [R04](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code) |
| **Linear and logistic models** — Fit, read, and defend a linear model's coefficients on a real table. | beginner | [D10](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy) |
| **Trees and ensembles** — Compare a tree or forest to a linear baseline under the same preprocessing. | intermediate | [M02](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines) |
| **Metrics that match the decision** — Choose a metric from the cost of being wrong, not from habit. | beginner | [S07](README.md#f2--classical-ml-and-ethics), [M06](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes), [A04](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns), [O07](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning) |
| **Precision, recall, and PR curves** — Explain the precision/recall tradeoff on an imbalanced class and read a PR curve. | intermediate | [M04](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes) |
| **Probability calibration** — Show a reliability curve and say whether a predicted 0.8 means 80 percent. | advanced | [M04](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes) |
| **Cost-sensitive thresholds** — Pick a threshold from an explicit cost matrix fitted on validation data only. | advanced | [M04](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes) |
| **RMSE, MAE, and error scale** — Report a regression error in the units of the target and compare it to the mean baseline. | beginner | [S08](README.md#f2--classical-ml-and-ethics) |
| **Residual and segment analysis** — Find where a regressor is wrong from residuals, not from the headline score. | intermediate | [S08](README.md#f2--classical-ml-and-ethics) |
| **Error analysis workflow** — Read 30 real failures, tag them, ship one mitigation, and re-measure. | intermediate | [M06](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes), [A05](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns) |
| **Class imbalance** — Recognize when accuracy is flattering and report the minority-class numbers. | intermediate | [M04](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes) |
| **Feature engineering** — Invent a feature, justify it, and prove it earns its place under CV. | intermediate | [M02](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines) |
| **Preprocessing pipelines** — Put every fitted transform inside one object that travels with the model. | beginner | [S07](README.md#f2--classical-ml-and-ethics), [M01](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [C1](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service) |
| **Categorical encoding** — Encode categories without leaking the target and handle unseen categories. | intermediate | [M01](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines) |
| **Model cards and data notes** — Write intended use, limits, slice metrics, and a refusal in one page. | beginner | [S09](README.md#f2--classical-ml-and-ethics), [M03](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [D12](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy), [A06](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns), [A18](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training), [R12](pathways/05-ai-research.md#p54--open-research-practice), [C1](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service), [C3](pathways/03-deep-learning-ai-engineering.md#capstone-c3--an-evaluated-llm-or-deep-learning-application) |
| **Fairness and subgroup slices** — Report performance by group, name who is missing, and propose a mitigation or refusal. | intermediate | [S09](README.md#f2--classical-ml-and-ethics), [M03](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [D12](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy), [A06](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns), [C1](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service), [C2](pathways/02-data-science-and-analytics.md#capstone-c2--a-decision-quality-analysis) |

## Deep Learning

| Concept | Level | Forced by |
| --- | --- | --- |
| **Backpropagation** — Derive and implement the backward pass, then match it to autograd on one batch. | intermediate | [A01](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch) |
| **Training dynamics and diagnostics** — Diagnose a bad loss curve from evidence instead of changing knobs at random. | intermediate | [A02](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch), [A03](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch) |
| **Convolution and pooling** — Build a CNN and compare it with a flattened-pixel baseline on the same split. | intermediate | [A04](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns) |
| **Data augmentation** — Ablate one augmentation and report whether it helped. | intermediate | [A04](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns), [A05](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns) |
| **Transfer learning** — Fine-tune a pretrained model and show the gap over training from scratch. | intermediate | [A05](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns) |
| **Embeddings** — Turn tokens into vectors and explain one retrieval or similarity result. | intermediate | [A09](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers), [A11](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals) |
| **Tokenization and BPE** — Show one tokenizer failure mode and why it changes model behaviour. | advanced | [A07](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers), [A09](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers) |
| **Self-attention** — Trace one attention head on a short input and say what it is mixing. | advanced | [A08](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers), [A09](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers) |
| **Transformer architecture** — Train a small transformer and score it against your bag-of-words baseline. | advanced | [A08](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers) |
| **Language modeling and NLL** — Train a character or token LM and read its loss and samples honestly. | advanced | [A07](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers), [A08](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers) |
| **Sequence models (RNN to attention)** — Explain what recurrence did, what it failed at, and what replaced it. | advanced | [A07](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers) |
| **VAEs and GANs** — Train a generator, save a sample grid, and name what the samples get wrong. | advanced | [ladder build](LEARNING-LEVELS.md#bench--computer-vision-a-generator) |

## LLM Applications

| Concept | Level | Forced by |
| --- | --- | --- |
| **Prompt design and versioning** — Version a prompt and show a fixed test set improving or refusing to improve. | intermediate | [A10](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals) |
| **Retrieval-augmented generation** — Retrieve, generate with source IDs, and answer "I do not know" when retrieval misses. | advanced | [A11](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals), [C3](pathways/03-deep-learning-ai-engineering.md#capstone-c3--an-evaluated-llm-or-deep-learning-application) |
| **Retrieval evaluation (hit rate at k)** — Measure retrieval separately from generation on labeled queries. | advanced | [A11](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals) |
| **Fixed evaluation sets** — Run the same labeled cases after every change and catch a regression before shipping. | intermediate | [A10](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals), [A12](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals), [A15](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [A17](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training), [O10](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security), [O11](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security), [C3](pathways/03-deep-learning-ai-engineering.md#capstone-c3--an-evaluated-llm-or-deep-learning-application) |
| **Model-as-judge calibration** — Calibrate a judge against your own labels before trusting its score. | advanced | [A12](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals) |
| **Tool and function calling** — Call one tool with a schema, a step limit, and an allowed-tool list. | advanced | [A13](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [C3](pathways/03-deep-learning-ai-engineering.md#capstone-c3--an-evaluated-llm-or-deep-learning-application) |
| **Workflows versus agents** — Argue from evidence when a fixed workflow beats an agent, and the reverse. | advanced | [A13](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [A14](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [O12](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security) |
| **Trace and process evaluation** — Grade the transcript for illegal tools, loops, and leaked secrets, not only the answer. | advanced | [A13](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [A14](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [A15](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents) |
| **LoRA and parameter-efficient fine-tuning** — Fine-tune a small open model and beat the prompted baseline on the same eval. | advanced | [A16](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training), [A17](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training) |
| **Dataset and adapter cards** — Record source, license, filtering, and misuse risk for the data you trained on. | advanced | [A16](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training), [A18](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training) |

## Production

| Concept | Level | Forced by |
| --- | --- | --- |
| **Installable packages** — Install the project into a clean environment with one documented command. | intermediate | [O01](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci), [O02](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci) |
| **Continuous integration** — Make a pull request fail when tests, lint, or an eval regress. | intermediate | [O02](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci), [O10](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security), [C4](pathways/04-mlops-and-deployment.md#capstone-c4--a-monitored-tested-deployment) |
| **Data and model versioning** — Say which data and which bytes produced a reported number. | intermediate | [M07](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene), [M09](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene), [O03](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci), [R09](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute) |
| **API contracts and schema validation** — Return a clear error for a malformed request and test that it stays that way. | intermediate | [M10](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [M11](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [O04](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces), [O05](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces), [C1](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service) |
| **Containerized inference** — Build and run the app from a Dockerfile on a clean machine. | intermediate | [O04](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces), [O06](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces), [C4](pathways/04-mlops-and-deployment.md#capstone-c4--a-monitored-tested-deployment) |
| **Batch versus online inference** — Show output parity between the batch job and the API on the same rows. | intermediate | [M10](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [M11](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [O05](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces) |
| **SLOs, latency, and error budgets** — Write a latency and error target and load-test locally against it. | intermediate | [O06](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces) |
| **Prediction logging and dashboards** — Log inputs and outputs, then summarize volume, latency, and score drift. | intermediate | [M12](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [O07](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning), [O08](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning) |
| **Data and concept drift** — Detect injected drift on a feature or score and state the false-alarm risk. | advanced | [M12](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [O08](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning), [O09](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning), [C4](pathways/04-mlops-and-deployment.md#capstone-c4--a-monitored-tested-deployment) |
| **Retrain and rollback policy** — Pin a previous artifact and restore it in a practiced motion. | advanced | [M12](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service), [O09](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning), [C4](pathways/04-mlops-and-deployment.md#capstone-c4--a-monitored-tested-deployment) |
| **Prompt registry and regression evals** — Keep prompts in versioned files and fail CI when an eval gets worse. | advanced | [O10](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security) |
| **Cost, latency, and caching** — Measure tokens, time, and cache effects, then recommend a default. | advanced | [A12](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals), [A14](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents), [O11](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security) |
| **Threat modeling and prompt injection** — Map OWASP risks to your app and test one injection path. | advanced | [A18](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training), [O12](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security), [C3](pathways/03-deep-learning-ai-engineering.md#capstone-c3--an-evaluated-llm-or-deep-learning-application), [C4](pathways/04-mlops-and-deployment.md#capstone-c4--a-monitored-tested-deployment) |

## Statistics & Decisions

| Concept | Level | Forced by |
| --- | --- | --- |
| **Estimation and confidence intervals** — Separate an estimate from its uncertainty and say what would change your mind. | intermediate | [D04](pathways/02-data-science-and-analytics.md#p22--statistical-inference), [D05](pathways/02-data-science-and-analytics.md#p22--statistical-inference), [D06](pathways/02-data-science-and-analytics.md#p22--statistical-inference), [D07](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking), [C2](pathways/02-data-science-and-analytics.md#capstone-c2--a-decision-quality-analysis) |
| **Multiple comparisons** — Show how "significant" findings appear under a null and correct or confirm them. | intermediate | [D06](pathways/02-data-science-and-analytics.md#p22--statistical-inference), [D07](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking) |
| **A/B test design and analysis** — Pick a unit, a primary metric, and a guardrail, then read the result honestly. | intermediate | [D07](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking) |
| **Confounding and causal caution** — Separate a causal claim from a causal hope and show how a confounder changes the story. | advanced | [D08](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking) |
| **Segmentation and stability** — Name segments in human language and check they still exist later in time. | intermediate | [D11](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy) |
| **Interpretable models and explanations** — Read a coefficient or split, and say where the interpretation lies. | intermediate | [D08](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking), [D10](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy) |
| **Decision writing** — Recommend ship, iterate, or kill with evidence, risks, and a falsifier. | intermediate | [D01](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling), [D03](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling), [D09](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking), [C2](pathways/02-data-science-and-analytics.md#capstone-c2--a-decision-quality-analysis) |

## Research

| Concept | Level | Forced by |
| --- | --- | --- |
| **Paper reading** — Reconstruct a paper's claim, method, and evidence in your own words. | advanced | [R01](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction), [R03](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction), [R10](pathways/05-ai-research.md#p54--open-research-practice) |
| **Minimal reproduction** — Rerun one figure or algorithm at your scale and state the scope line. | advanced | [R02](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction), [R04](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R12](pathways/05-ai-research.md#p54--open-research-practice), [C5](pathways/05-ai-research.md#capstone-c5--a-small-honest-research-contribution) |
| **Ablation studies** — Change one factor at a time and report the effect with variation. | advanced | [R05](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R06](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R07](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute), [R11](pathways/05-ai-research.md#p54--open-research-practice), [C5](pathways/05-ai-research.md#capstone-c5--a-small-honest-research-contribution) |
| **Seeds, error bars, and reproducibility** — Report a mean over seeds with a spread, not a single lucky run. | advanced | [M07](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene), [M09](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene), [O03](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci), [R02](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction), [R04](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R05](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R09](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute) |
| **Scaling at small scale** — Plot loss against compute or tokens and label it a toy trend. | advanced | [R07](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute), [R08](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute) |
| **Profiling and throughput** — Find the bottleneck, measure one speedup, and report before and after. | advanced | [R08](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute) |
| **Pre-registration** — Write the question and stop rule before looking at the full grid. | advanced | [D04](pathways/02-data-science-and-analytics.md#p22--statistical-inference), [R05](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R11](pathways/05-ai-research.md#p54--open-research-practice), [C5](pathways/05-ai-research.md#capstone-c5--a-small-honest-research-contribution) |
| **Technical writing and limitations** — Write related work, method, results, limits, and ethics so a stranger can check you. | intermediate | [D03](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling), [D09](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking), [R01](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction), [R03](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction), [R06](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code), [R09](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute), [R10](pathways/05-ai-research.md#p54--open-research-practice), [R12](pathways/05-ai-research.md#p54--open-research-practice), [C2](pathways/02-data-science-and-analytics.md#capstone-c2--a-decision-quality-analysis), [C5](pathways/05-ai-research.md#capstone-c5--a-small-honest-research-contribution) |

## Ladder builds

| Concept | Level | Forced by |
| --- | --- | --- |
| **Time-ordered validation** — Cut the test period in time and never shuffle across it. | intermediate | [M05](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes) |
| **Forecast baselines (persistence and seasonality)** — Beat last hour and same hour yesterday before fitting a learned model. | intermediate | [ladder build](LEARNING-LEVELS.md#bench--time-series) |
| **Recommendation baselines and factorization** — Beat a global or popularity mean, then beat it with a model you wrote. | advanced | [ladder build](LEARNING-LEVELS.md#bench--recommendation) |
| **Ranking versus rating metrics** — Say what RMSE does not tell you about a ranked list, and measure one ranking check. | advanced | [ladder build](LEARNING-LEVELS.md#bench--recommendation) |
| **Reinforcement learning policies** — Beat a random agent on mean return over seeds, and only then call it solved. | advanced | [ladder build](LEARNING-LEVELS.md#bench--reinforcement-learning-a-learned-policy) |

## Project gates

Each gate is the minimum evidence that the project was done, not browsed. If you cannot
produce it, the project is not finished.

### Shared fundamentals

**S01 — Dev environment and first repo** · [definition](README.md#f0--setup-and-tooling)

- **Concepts:** Virtual environments and packaging, Git commits, branches, and remotes
- **Shortcut ban:** No copy-pasted global installs; the README must work from a fresh virtual environment.
- **Proof gate:** Clone into a new directory, run the README steps, and the hello script prints the Python version from a pinned requirements file.

**S02 — Shell and notebook lab** · [definition](README.md#f0--setup-and-tooling)

- **Concepts:** Shell navigation and pipelines, Tabular loading and summarization, Question-driven EDA and plots
- **Shortcut ban:** No GUI-only steps; every listed operation has a command you can paste.
- **Proof gate:** A shell transcript and the notebook reproduce the same row count and one saved figure.

**S03 — Reproducible analysis template** · [definition](README.md#f0--setup-and-tooling)

- **Concepts:** Virtual environments and packaging, Git commits, branches, and remotes
- **Shortcut ban:** No global installs and no absolute paths in committed files.
- **Proof gate:** One command installs dependencies and runs the demo or tests in a clean checkout.

**S04 — Linear algebra in NumPy** · [definition](README.md#f1--math-and-data-foundations)

- **Concepts:** Vectors, matrices, and projections, Derivatives and gradients
- **Shortcut ban:** NumPy only for the core; no `np.linalg.solve` and no autograd on the first pass.
- **Proof gate:** Hand-computed values match the code for one matrix-vector product and one projection.

**S05 — Probability simulation lab** · [definition](README.md#f1--math-and-data-foundations)

- **Concepts:** Random variables and distributions, Expectation, variance, and sampling uncertainty, Bootstrap and resampling
- **Shortcut ban:** No stats library for the core interval; resample the data yourself.
- **Proof gate:** A coverage simulation where the 95 percent interval contains the true mean in roughly 95 percent of repeats.

**S06 — Tabular wrangling and EDA** · [definition](README.md#f1--math-and-data-foundations)

- **Concepts:** Tabular loading and summarization, Missing data handling, Tidy data and reshaping, Question-driven EDA and plots
- **Shortcut ban:** No dropping rows before you have counted them.
- **Proof gate:** The cleaning function reruns on a fixture, and two plots answer the stated question.

**S07 — Classification pipeline** · [definition](README.md#f2--classical-ml-and-ethics)

- **Concepts:** Preprocessing pipelines, Train, validation, and test splits, Cross-validation, Target and temporal leakage, Baselines before models, Metrics that match the decision
- **Shortcut ban:** No preprocessing fitted outside the pipeline, and no tuning against the test split.
- **Proof gate:** Dummy baseline and model score on a held-out split, plus the leaky-versus-clean CV gap.

**S08 — Regression with error analysis** · [definition](README.md#f2--classical-ml-and-ethics)

- **Concepts:** RMSE, MAE, and error scale, Residual and segment analysis, Baselines before models
- **Shortcut ban:** No RMSE reported alone; the mean-predictor baseline goes first.
- **Proof gate:** Residual plots and segment errors, with the baseline MAE next to the model MAE.

**S09 — Ethics and documentation audit** · [definition](README.md#f2--classical-ml-and-ethics)

- **Concepts:** Model cards and data notes, Fairness and subgroup slices, Target and temporal leakage
- **Shortcut ban:** No claim without a slice table or a named limitation.
- **Proof gate:** One-page model card with intended use, a slice table, and at least one refusal.

### Machine Learning Engineering

**M01 — Leak-proof tabular pipeline** · [definition](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines)

- **Concepts:** Preprocessing pipelines, Target and temporal leakage, Categorical encoding, Missing data handling
- **Shortcut ban:** ColumnTransformer and imputer live inside the pipeline only.
- **Proof gate:** Leaky and clean CV scores shown side by side, with the gap explained.

**M02 — Custom features and model bake-off** · [definition](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines)

- **Concepts:** Feature engineering, Cross-validation, Trees and ensembles, Regularization and model capacity
- **Shortcut ban:** Both model families get the same preprocessing, and neither sees the test split.
- **Proof gate:** Bake-off table under identical folds, plus one feature's marginal contribution.

**M03 — Data quality and slice report** · [definition](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines)

- **Concepts:** Missing data handling, Fairness and subgroup slices, Model cards and data notes
- **Shortcut ban:** No silent row drops; every exclusion is counted.
- **Proof gate:** Slice table where the worst slice is named, with one sentence you would send a product manager.

**M04 — Cost-sensitive classifier** · [definition](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes)

- **Concepts:** Cost-sensitive thresholds, Probability calibration, Precision, recall, and PR curves, Class imbalance
- **Shortcut ban:** Threshold chosen on validation only; no accuracy headline.
- **Proof gate:** Cost matrix, chosen threshold, reliability curve, and minority-class PR numbers.

**M05 — Time-aware validation** · [definition](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes)

- **Concepts:** Time-ordered validation, Train, validation, and test splits
- **Shortcut ban:** No shuffling across the time cut.
- **Proof gate:** Random-split and walk-forward scores in one table, with which number you would ship.

**M06 — Error-analysis playbook** · [definition](pathways/01-machine-learning-engineering.md#p12--evaluation-uncertainty-and-costly-mistakes)

- **Concepts:** Error analysis workflow, Metrics that match the decision
- **Shortcut ban:** No mitigation before 30 failures have been read and tagged.
- **Proof gate:** Tagged error taxonomy, one mitigation, and the re-measured delta.

**M07 — Experiment log from scratch** · [definition](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene)

- **Concepts:** Data and model versioning, Seeds, error bars, and reproducibility
- **Shortcut ban:** No notebook-only runs; if it is not in the config, it did not happen.
- **Proof gate:** The same seed run twice gives the same metric, and the log row includes the git hash.

**M08 — Budgeted hyperparameter search** · [definition](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene)

- **Concepts:** Cross-validation, Overfitting and underfitting
- **Shortcut ban:** The budget is enforced in the script, not in your head.
- **Proof gate:** Search space, budget, winner, and a written warning about overfitting validation.

**M09 — Checkpoints and resume** · [definition](pathways/01-machine-learning-engineering.md#p13--training-systems-and-experiment-hygiene)

- **Concepts:** Data and model versioning, Seeds, error bars, and reproducibility
- **Shortcut ban:** No retraining from scratch when the task says resume.
- **Proof gate:** Kill and resume produces the same final metric as an uninterrupted run.

**M10 — Model API** · [definition](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service)

- **Concepts:** API contracts and schema validation, Batch versus online inference
- **Shortcut ban:** No hard-coded prediction in the core; load the saved model.
- **Proof gate:** Valid payload returns 200, malformed payload returns 422, and both are asserted in tests.

**M11 — Batch vs. online** · [definition](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service)

- **Concepts:** Batch versus online inference, API contracts and schema validation
- **Shortcut ban:** The same model artifact serves both paths.
- **Proof gate:** Row-by-row parity between the batch CSV output and the API responses.

**M12 — Prediction logging and drift stubs** · [definition](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service)

- **Concepts:** Prediction logging and dashboards, Data and concept drift, Retrain and rollback policy
- **Shortcut ban:** No dashboard before JSONL logs exist.
- **Proof gate:** JSONL log, a summary notebook, a written drift response, and a pinned rollback step.

### Data Science and Analytics

**D01 — Question-driven deep dive** · [definition](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling)

- **Concepts:** Question-driven EDA and plots, Tidy data and reshaping, Decision writing
- **Shortcut ban:** No plot without the question it answers.
- **Proof gate:** One question, provenance, cleaning steps, two plots, and stated caveats.

**D02 — Tidy data and a style guide** · [definition](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling)

- **Concepts:** Tidy data and reshaping, Missing data handling
- **Shortcut ban:** No manual find-and-replace in the final table.
- **Proof gate:** The reshape script reruns, and a broken-join test fails on a bad key.

**D03 — Stakeholder one-pager** · [definition](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling)

- **Concepts:** Decision writing, Technical writing and limitations
- **Shortcut ban:** No finding without its confidence.
- **Proof gate:** One page a stakeholder can act on without you narrating it.

**D04 — Pre-registered comparison** · [definition](pathways/02-data-science-and-analytics.md#p22--statistical-inference)

- **Concepts:** Estimation and confidence intervals, Pre-registration
- **Shortcut ban:** The hypothesis and metric are committed before the outcome is opened.
- **Proof gate:** The plan commit timestamp precedes the results commit; interval and test are interpreted in plain language.

**D05 — Bootstrap and simulation** · [definition](pathways/02-data-science-and-analytics.md#p22--statistical-inference)

- **Concepts:** Bootstrap and resampling, Expectation, variance, and sampling uncertainty, Estimation and confidence intervals
- **Shortcut ban:** No library confidence interval for the core; resample.
- **Proof gate:** A coverage table showing where the procedure is well calibrated and where it breaks.

**D06 — Multiple-testing caution** · [definition](pathways/02-data-science-and-analytics.md#p22--statistical-inference)

- **Concepts:** Multiple comparisons, Estimation and confidence intervals
- **Shortcut ban:** No uncorrected p-value parade.
- **Proof gate:** A null simulation showing false positives, plus a correction or holdout confirmation.

**D07 — A/B design and analysis** · [definition](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking)

- **Concepts:** A/B test design and analysis, Estimation and confidence intervals, Multiple comparisons
- **Shortcut ban:** Primary metric, guardrail, and unit are fixed before analysis.
- **Proof gate:** Effect size with uncertainty and a ship, iterate, or kill call.

**D08 — Confounding case study** · [definition](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking)

- **Concepts:** Confounding and causal caution, Interpretable models and explanations
- **Shortcut ban:** No causal verb without an assumption list.
- **Proof gate:** The confounder shown, a stratified estimate, and a DAG-style sketch.

**D09 — Decision memo** · [definition](pathways/02-data-science-and-analytics.md#p23--experimentation-and-causal-thinking)

- **Concepts:** Decision writing, Technical writing and limitations
- **Shortcut ban:** No ethics risks in a footnote.
- **Proof gate:** Memo with options, evidence, ethics risks, and a pre-mortem.

**D10 — Interpretable model for a decision** · [definition](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy)

- **Concepts:** Interpretable models and explanations, Linear and logistic models
- **Shortcut ban:** No black box unless it earns the complexity against a readable baseline.
- **Proof gate:** Coefficients or splits explained, including where the interpretation can lie.

**D11 — Segmentation with caveats** · [definition](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy)

- **Concepts:** Segmentation and stability, Overfitting and underfitting
- **Shortcut ban:** No segment names before a stability check.
- **Proof gate:** Segment table, holdout stability, and the risks of acting on the labels.

**D12 — Fairness and representation audit** · [definition](pathways/02-data-science-and-analytics.md#p24--applied-ml-for-insight-not-just-accuracy)

- **Concepts:** Fairness and subgroup slices, Model cards and data notes
- **Shortcut ban:** No "not applicable" without saying who is missing from the data.
- **Proof gate:** Slice findings, a proxy check, a mitigation or refusal, and a datasheet.

### Deep Learning / AI Engineering

**A01 — Tiny autograd** · [definition](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch)

- **Concepts:** Backpropagation, Derivatives and gradients
- **Shortcut ban:** No autograd library for the core.
- **Proof gate:** Gradients match PyTorch on the same expression within a stated tolerance.

**A02 — MLP in PyTorch** · [definition](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch)

- **Concepts:** Training dynamics and diagnostics, Overfitting and underfitting
- **Shortcut ban:** No high-level Trainer for the first training loop.
- **Proof gate:** Learning curves against a logistic baseline, with an under- or overfitting verdict.

**A03 — Training-dynamics debugger** · [definition](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch)

- **Concepts:** Training dynamics and diagnostics, Overfitting and underfitting
- **Shortcut ban:** Break it on purpose before you fix it.
- **Proof gate:** Bad init or huge learning rate, the diagnostic that catches it, and the recovery.

**A04 — Small CNN from scratch** · [definition](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns)

- **Concepts:** Convolution and pooling, Data augmentation, Metrics that match the decision
- **Shortcut ban:** No pretrained weights.
- **Proof gate:** The CNN beats a flattened-pixel baseline on the same test split, with wall clock reported.

**A05 — Transfer-learning classifier** · [definition](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns)

- **Concepts:** Transfer learning, Error analysis workflow, Data augmentation
- **Shortcut ban:** Freeze the backbone first, then unfreeze deliberately.
- **Proof gate:** Fine-tune versus from-scratch table on the same split, plus a failure gallery.

**A06 — Vision model card** · [definition](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns)

- **Concepts:** Model cards and data notes, Fairness and subgroup slices
- **Shortcut ban:** No card without a license and a consent note.
- **Proof gate:** Model card with intended use, a failure gallery, a bias or consent note, and one refusal.

**A07 — Character-level LM** · [definition](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers)

- **Concepts:** Language modeling and NLL, Sequence models (RNN to attention), Tokenization and BPE
- **Shortcut ban:** No pretrained LM for the core.
- **Proof gate:** A reproducible test loss and samples from your own training loop.

**A08 — A small GPT** · [definition](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers)

- **Concepts:** Transformer architecture, Self-attention, Language modeling and NLL
- **Shortcut ban:** No `nn.Transformer` for the core; write the blocks.
- **Proof gate:** Trains in minutes to hours, samples, and reports one context or head ablation.

**A09 — Attention and tokenizer lab** · [definition](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers)

- **Concepts:** Self-attention, Tokenization and BPE, Embeddings
- **Shortcut ban:** No tokenizer call without printing the tokens.
- **Proof gate:** An attention visualization plus one tokenizer failure written up with its consequence.

**A10 — Prompted app with a test set** · [definition](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals)

- **Concepts:** Prompt design and versioning, Fixed evaluation sets
- **Shortcut ban:** A prompt change only counts against the fixed set.
- **Proof gate:** Versioned prompt and at least 20 labeled cases rerun after the change.

**A11 — RAG over a doc set** · [definition](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals)

- **Concepts:** Retrieval-augmented generation, Retrieval evaluation (hit rate at k), Embeddings
- **Shortcut ban:** No generation score without a separate retrieval score.
- **Proof gate:** hit-rate@k on labeled queries, and answers carry source IDs or say they do not know.

**A12 — Eval harness** · [definition](pathways/03-deep-learning-ai-engineering.md#p34--llm-applications-prompting-rag-and-evals)

- **Concepts:** Fixed evaluation sets, Model-as-judge calibration, Cost, latency, and caching
- **Shortcut ban:** No judge score without agreement against your own labels.
- **Proof gate:** Rule checks, a human review sample, judge agreement, and per-request cost and time.

**A13 — Tool-using loop** · [definition](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents)

- **Concepts:** Tool and function calling, Workflows versus agents, Trace and process evaluation
- **Shortcut ban:** Hard step limit and allowed-tool list in code, not in the prompt alone.
- **Proof gate:** Logged tool calls, a step cap that fires, and one illegal-tool case.

**A14 — Workflow vs. agent** · [definition](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents)

- **Concepts:** Workflows versus agents, Cost, latency, and caching, Trace and process evaluation
- **Shortcut ban:** Same task set for the workflow and the agent.
- **Proof gate:** Success, steps, cost, and failure modes compared, plus a written when-not-to-use.

**A15 — Trace eval** · [definition](pathways/03-deep-learning-ai-engineering.md#p35--tool-use-and-agents)

- **Concepts:** Trace and process evaluation, Fixed evaluation sets
- **Shortcut ban:** No answer-only grading.
- **Proof gate:** Process checks for an illegal tool, a loop, and a secret leak, run before shipping.

**A16 — LoRA on a small model** · [definition](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training)

- **Concepts:** LoRA and parameter-efficient fine-tuning, Dataset and adapter cards
- **Shortcut ban:** No full fine-tune; LoRA or QLoRA only.
- **Proof gate:** Dataset card with source, license, and filtering, plus a seeded training script.

**A17 — Before/after eval** · [definition](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training)

- **Concepts:** Fixed evaluation sets, LoRA and parameter-efficient fine-tuning
- **Shortcut ban:** Base, prompted base, and LoRA measured on the same set.
- **Proof gate:** Table with wins and regressions on the same frozen cases.

**A18 — Adapter card** · [definition](pathways/03-deep-learning-ai-engineering.md#p36--fine-tuning-and-efficient-training)

- **Concepts:** Dataset and adapter cards, Model cards and data notes, Threat modeling and prompt injection
- **Shortcut ban:** No release without a misuse boundary.
- **Proof gate:** Adapter card with provenance, eval, known failures, and what you refuse to release.

### MLOps and Deployment

**O01 — Installable package** · [definition](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci)

- **Concepts:** Installable packages
- **Shortcut ban:** No `sys.path` hacks.
- **Proof gate:** Run `pip install .` in a clean virtual environment, then import the helper and pass the tests.

**O02 — CI on a free tier** · [definition](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci)

- **Concepts:** Continuous integration, Installable packages
- **Shortcut ban:** No CI that only runs on your machine.
- **Proof gate:** A pull request with a failing test turns red, and a fork can run the same workflow.

**O03 — Data and model versioning** · [definition](pathways/04-mlops-and-deployment.md#p41--packaging-testing-and-ci)

- **Concepts:** Data and model versioning, Seeds, error bars, and reproducibility
- **Shortcut ban:** No untracked model bytes.
- **Proof gate:** A SHA-256 trail from training file to artifact, and a test that fails when the hash changes.

**O04 — Containerized inference app** · [definition](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces)

- **Concepts:** Containerized inference, API contracts and schema validation
- **Shortcut ban:** No secrets in image layers.
- **Proof gate:** Run `docker build` and `docker run`, then the same schema tests pass against the container.

**O05 — Batch prediction job** · [definition](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces)

- **Concepts:** Batch versus online inference, API contracts and schema validation
- **Shortcut ban:** A schema failure exits non-zero instead of skipping rows.
- **Proof gate:** A bad CSV exits non-zero, and a good CSV matches the API path row by row.

**O06 — Smoke test and SLO draft** · [definition](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces)

- **Concepts:** SLOs, latency, and error budgets, Containerized inference
- **Shortcut ban:** No load test against a system you do not own.
- **Proof gate:** Health and predict smoke tests, plus a written latency and error budget.

**O07 — Offline/online metric dashboard** · [definition](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning)

- **Concepts:** Prediction logging and dashboards, Metrics that match the decision
- **Shortcut ban:** No dashboard without stored logs behind it.
- **Proof gate:** JSONL or SQLite logs and a summary of volume, latency, errors, and the task metric.

**O08 — Drift detection** · [definition](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning)

- **Concepts:** Data and concept drift, Prediction logging and dashboards
- **Shortcut ban:** No drift alert without a training baseline distribution.
- **Proof gate:** Injected drift fires the detector, and the false-alarm risk is discussed.

**O09 — Retrain and rollback policy** · [definition](pathways/04-mlops-and-deployment.md#p43--monitoring-drift-and-continual-learning)

- **Concepts:** Retrain and rollback policy, Data and concept drift
- **Shortcut ban:** Rollback must be executed once, not only described.
- **Proof gate:** A pinned artifact is restored, and a dry-run retrain runs on a newer slice.

**O10 — Prompt registry and regression evals** · [definition](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security)

- **Concepts:** Prompt registry and regression evals, Fixed evaluation sets, Continuous integration
- **Shortcut ban:** Prompts live in versioned files, not chat history.
- **Proof gate:** A worse prompt fails CI, and the previous version passes.

**O11 — Cost and latency study** · [definition](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security)

- **Concepts:** Cost, latency, and caching, Fixed evaluation sets
- **Shortcut ban:** No guessed cost; log tokens and wall time.
- **Proof gate:** A cache, context-length, and model-size table, plus a recommended default.

**O12 — Threat model** · [definition](pathways/04-mlops-and-deployment.md#p44--llmops-cost-and-security)

- **Concepts:** Threat modeling and prompt injection, Workflows versus agents
- **Shortcut ban:** No "we trust the model" row in the threat model.
- **Proof gate:** Five OWASP risks mapped to your app with mitigations, plus one prompt-injection test.

### AI Research

**R01 — Annotated paper walkthrough** · [definition](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction)

- **Concepts:** Paper reading, Technical writing and limitations
- **Shortcut ban:** No summary from a blog; open the paper.
- **Proof gate:** Problem, method, equations in your words, claims, and what would falsify them.

**R02 — Minimal reproduction** · [definition](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction)

- **Concepts:** Minimal reproduction, Seeds, error bars, and reproducibility
- **Shortcut ban:** No "reproduced" claim without a command that reruns it.
- **Proof gate:** Reruns on free compute and states whether you reproduced the algorithm or the original scale.

**R03 — Related-work map** · [definition](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction)

- **Concepts:** Paper reading, Technical writing and limitations
- **Shortcut ban:** No citation you did not open.
- **Proof gate:** 8 to 12 items mapped, with settled-versus-hype notes and ethics or dual-use notes.

**R04 — Clean baseline** · [definition](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code)

- **Concepts:** Baselines before models, Minimal reproduction, Seeds, error bars, and reproducibility
- **Shortcut ban:** No baseline copied without understanding every line.
- **Proof gate:** Your repo matches or documents the gap to a small-scale published number.

**R05 — Ablation study** · [definition](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code)

- **Concepts:** Ablation studies, Seeds, error bars, and reproducibility, Pre-registration
- **Shortcut ban:** The analysis plan is committed before the full grid.
- **Proof gate:** Three seeds, a table with variation, and a what-I-would-not-conclude line.

**R06 — Negative-result write-up** · [definition](pathways/05-ai-research.md#p52--from-tutorial-code-to-research-code)

- **Concepts:** Technical writing and limitations, Ablation studies
- **Shortcut ban:** Failed runs stay in the report.
- **Proof gate:** The report includes the failed runs and what they changed.

**R07 — Tiny scaling law** · [definition](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute)

- **Concepts:** Scaling at small scale, Ablation studies
- **Shortcut ban:** No frontier-scale claim from a toy run.
- **Proof gate:** A loss-versus-compute or loss-versus-tokens plot labelled as a toy trend.

**R08 — Faster training loop** · [definition](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute)

- **Concepts:** Profiling and throughput, Scaling at small scale
- **Shortcut ban:** Measure before optimizing.
- **Proof gate:** Before and after throughput with the bottleneck named.

**R09 — Public training log** · [definition](pathways/05-ai-research.md#p53--training-at-the-edge-of-your-compute)

- **Concepts:** Seeds, error bars, and reproducibility, Technical writing and limitations, Data and model versioning
- **Shortcut ban:** No hand-edited plots.
- **Proof gate:** A public log with config, hash, hardware, and time, plus a scripted plot gallery.

**R10 — Subfield review** · [definition](pathways/05-ai-research.md#p54--open-research-practice)

- **Concepts:** Paper reading, Technical writing and limitations
- **Shortcut ban:** Narrow topic, official papers first.
- **Proof gate:** A 4 to 8 page review with a touchable open-questions section.

**R11 — Pre-registered mini-experiment** · [definition](pathways/05-ai-research.md#p54--open-research-practice)

- **Concepts:** Pre-registration, Ablation studies
- **Shortcut ban:** The stop rule is dated before the final runs.
- **Proof gate:** The plan timestamp precedes results, and exploratory extras are labelled post hoc.

**R12 — Public report and code** · [definition](pathways/05-ai-research.md#p54--open-research-practice)

- **Concepts:** Technical writing and limitations, Minimal reproduction, Model cards and data notes
- **Shortcut ban:** No release without limitations and ethics.
- **Proof gate:** A repo and report a supervisor would not immediately reject.

### Capstones

**C1 — Capstone C1: An evaluated ML service** · [definition](pathways/01-machine-learning-engineering.md#capstone-c1--an-evaluated-ml-service)

- **Concepts:** Preprocessing pipelines, Target and temporal leakage, Fairness and subgroup slices, API contracts and schema validation, Model cards and data notes
- **Shortcut ban:** The core path runs on a CPU or free tier.
- **Proof gate:** Training and inference rerun from the README, the model card has slices, and the API tests pass.

**C2 — Capstone C2: A decision-quality analysis** · [definition](pathways/02-data-science-and-analytics.md#capstone-c2--a-decision-quality-analysis)

- **Concepts:** Estimation and confidence intervals, Decision writing, Fairness and subgroup slices, Technical writing and limitations
- **Shortcut ban:** No causal language without assumptions.
- **Proof gate:** A brief a stakeholder can use unaided, reruns from the README, and has an ethics section.

**C3 — Capstone C3: An evaluated LLM or deep-learning application** · [definition](pathways/03-deep-learning-ai-engineering.md#capstone-c3--an-evaluated-llm-or-deep-learning-application)

- **Concepts:** Fixed evaluation sets, Retrieval-augmented generation, Tool and function calling, Threat modeling and prompt injection, Model cards and data notes
- **Shortcut ban:** A free local or free-tier model on the core path.
- **Proof gate:** Baseline versus system table on a fixed set, a trace or error gallery, and an ethics and security note.

**C4 — Capstone C4: A monitored, tested deployment** · [definition](pathways/04-mlops-and-deployment.md#capstone-c4--a-monitored-tested-deployment)

- **Concepts:** Continuous integration, Containerized inference, Data and concept drift, Retrain and rollback policy, Threat modeling and prompt injection
- **Shortcut ban:** Runs locally or on a free tier.
- **Proof gate:** CI green, the container runs, a drift dashboard exists, rollback was executed, and the threat model is written.

**C5 — Capstone C5: A small, honest research contribution** · [definition](pathways/05-ai-research.md#capstone-c5--a-small-honest-research-contribution)

- **Concepts:** Minimal reproduction, Ablation studies, Technical writing and limitations, Pre-registration
- **Shortcut ban:** No novelty claim beyond the scale actually run.
- **Proof gate:** The main table reruns, or the hardware gap is documented with a smaller surrogate.
