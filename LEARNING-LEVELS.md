# Learning levels

> **Attribution and a caveat.** This page was researched and written by an AI agent (Grok Bot) for Hassan (GitHub username: hassanraza-ai). Links, file formats, and billing notes were checked against the live pages in November 2026. Courses, docs, dataset mirrors, and Hub rules change. Verify a link and read the dataset’s own license before you rely on it.

> **Free-first policy.** Every season leads with free documentation, free books, free dataset files, and a model you can train on a CPU. Paid certificates, a paid Hub plan, and print editions show up only as **💲 Optional (paid)**. None of them is the way through a checkpoint.

A three-season apprenticeship at seven benches. A season is a level: **Beginner**, then **Intermediate**, then **Advanced**. A bench is a domain. You leave with one working build on every bench: tabular data, computer vision, natural language, time series, recommendation, reinforcement learning, and deployment.

[The pathway files](README.md#pathways) are where you later go deep on one job. This page is the broad base. The order is deliberate. You download a real file and ship a small predictor before a math course. You put that predictor on a local port before you derive backpropagation. Generators, a transformer, a recommender, and a balancing pole come after you have already lost to a naive baseline in each setting.

Back to the [README](README.md). The full project catalog lives in [PROJECTS.md](PROJECTS.md).

## Contents

- [The seven benches](#the-seven-benches)
- [How to move](#how-to-move)
- [Beginner](#beginner--three-crates)
- [Intermediate](#intermediate--the-served-net)
- [Advanced](#advanced--hand-it-to-someone)
- [Side benches](#side-benches)
- [If one bench grabbed you](#if-one-bench-grabbed-you)

## The seven benches

Read the table by row to see when a domain enters, and by column to see what a season actually makes you build. A dash means that bench waits. By the end of Advanced every row has at least one build. A short paper-reproduction note rides along with the advanced vision or language build. It is a habit, and it is part of the advanced checkpoint.

| Bench | Beginner | Intermediate | Advanced |
| --- | --- | --- | --- |
| Tabular data | Iris, Titanic, or house prices: a NumPy model that beats a baseline | The same model, requested over HTTP | Optional messy census table (Adult) |
| Computer vision | MNIST or Fashion-MNIST, parsed from the raw IDX bytes | A handwritten MLP, then a small CNN | A VAE or a GAN on those same bytes |
| NLP | SMS Spam, with counts you compute | AG News or IMDB reviews | A tiny transformer, scored against your bag-of-words |
| Time series | — | Bike sharing, air quality, or the Jena weather series | — |
| Recommendation | — | — | MovieLens *small*: a popularity baseline, then a ranker you write |
| Reinforcement learning | — | Gymnasium FrozenLake, tabular Q-learning | Gymnasium CartPole, a learned policy |
| Deployment | — | A local [FastAPI](https://fastapi.tiangolo.com/tutorial/) service | A local Docker image, or a Hub Space if your account can create one |

```mermaid
flowchart TD
  start[Download a real file] --> crates[Beginner: a table, pixels, and SMS]
  crates --> api[Put one of those models on a local port]
  api --> mech[Then backprop, a CNN, harder text, a forecast, FrozenLake]
  mech --> adv[Generate, attend, rank movies, balance CartPole, ship the service, write the paper note]
```

## How to move

One dataset clears a bench. The other files on that bench are optional depth, and collecting them is not progress.

The **milestone** is every required bench in the season. The **checkpoint** is a clean rerun plus the “you’re ready” line at the end of the season. Stay on the season until that line is true.

A few rules hold on every bench:

- Download the file, or install the environment, yourself. A library dataset loader is a checksum against your parser, after your parser already prints the raw shape.
- Fit every statistic on the training split only. The test file is for the number you report.
- The README names the URL, the command, the metric, the baseline, one failure you found by looking at examples, and one use you refuse.
- Default to a CPU. A free hosted notebook is optional when a small CNN or a tiny transformer is miserable on CPU. Keep a CPU-sized run in the README so someone else can repeat the method.
- Titanic, housing, and the Adult census extract are practice on historical tables. They are the wrong tool for judging a person.
- The MovieLens file has a research license. Read it before you train.

At about 8–12 hours a week, a beginner crate is often about a week of sittings, and a later bench is often one to three weeks. The point of a bench is one honest number, not a tour of every file.

## Beginner — Three crates

**Prerequisites.** A computer, and Python 3 you can install. No linear-algebra course and no machine-learning course. You will want a virtual environment and Git; take those from the Python tutorial and Pro Git when the tools get in the way, then come back to the file.

**Why this season.** The skill is the loop: a real file, a parse you can explain, a dumb baseline, a NumPy model that beats it, a split you did not tune on. Lectures stick better after you have a number you do not yet trust.

**What to learn, in this order.**

1. A virtual environment and NumPy. Print `numpy.__version__` from a script, not only from a notebook.
2. One tabular file, parsed with the `csv` module or `split`. Print the shape, a few raw rows, and the balance of the class or the spread of the price.
3. A baseline fit on the training rows only: the majority class, or the mean price.
4. A from-scratch NumPy model that beats that baseline on held-out rows. Nearest centroid, k-nearest neighbors, or logistic or linear regression you wrote (a loss, a gradient or a small solve, a loop).
5. The math that showed up in the bugs: a vector, a dot product, what the loss is doing, what the split is protecting. Open a book here, aimed at the bug.
6. The same loop on raw image bytes.
7. The same loop on SMS text. Report precision and recall for the spam class. Accuracy flatters you, because most messages are ham.

### Bench — Tabular data

Pick one crate.

**Iris.** Fisher’s iris plants, 150 rows, three classes of 50. The file `iris.data` has no header: four comma-separated measurements and a class name such as `Iris-setosa`. Column meanings are in `iris.names`.

- Dataset page: [UCI Iris](https://archive.ics.uci.edu/dataset/53/iris)
- File: [iris.data](https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data)
- Notes: [iris.names](https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.names)

**Titanic.** Survival is the label.

- Fuller table, 1,309 passengers, from Frank Harrell’s data page: [titanic.html](https://hbiostat.org/data/repo/titanic.html) and [titanic3.csv](https://hbiostat.org/data/repo/titanic3.csv). Header includes `survived`, `pclass`, `sex`, `age`, `fare`. Empty fields are real; handle them from the training rows only (drop, or a median you fit on the train split).
- Alternate 891-row teaching CSV, header row, `Survived` column: [titanic.csv](https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv) in the datasciencedojo/datasets repo.

**House prices.** Regression. Baseline is the mean training price. Metric is MAE or RMSE on held-out rows.

- California housing as packaged for Google’s Machine Learning Crash Course, with a header. Train: [california_housing_train.csv](https://download.mlcc.google.com/mledu-datasets/california_housing_train.csv). Test: [california_housing_test.csv](https://download.mlcc.google.com/mledu-datasets/california_housing_test.csv). Columns run from `longitude` through `median_income`, and the target is `median_house_value`. Train on the train file. Carve validation from the train file. Touch the test file once. The [scikit-learn California housing notes](https://scikit-learn.org/stable/datasets/real_world.html) describe the Pace and Barry / StatLib origin. When these links were checked, the older StatLib host timed out and the figshare URL named in the scikit-learn loader returned an empty response, so use the Crash Course CSVs above.
- Ames, Iowa, residential sales, 2006–2010. OpenIntro’s CSV and column list (2,930 rows, target `price`): [data page](https://www.openintro.org/data/index.php?data=ames), [ames.csv](https://www.openintro.org/data/csv/ames.csv). A tab-separated plain-text release with `SalePrice` in the header is still served at [AmesHousing.txt](https://jse.amstat.org/v19n3/decock/AmesHousing.txt). The old article HTML page returned 404, so use these files and the OpenIntro column list.

**Done when.** From a clean directory, one command downloads the file and one command prints the baseline and your model’s held-out metric.

### Bench — Computer vision

Pick one. Both are gzip-compressed IDX. Parse them. A dataset class that hides the file teaches you nothing yet.

**MNIST digits, raw bytes.** For the original 28×28 digit benchmark and split sizes, see the [MNIST dataset catalog](https://www.tensorflow.org/datasets/catalog/mnist). For the IDX parsing exercise, use the mirror files below rather than the old author-hosted download links.

Mirror A, `https://ossci-datasets.s3.amazonaws.com/mnist/`:

- [train-images-idx3-ubyte.gz](https://ossci-datasets.s3.amazonaws.com/mnist/train-images-idx3-ubyte.gz)
- [train-labels-idx1-ubyte.gz](https://ossci-datasets.s3.amazonaws.com/mnist/train-labels-idx1-ubyte.gz)
- [t10k-images-idx3-ubyte.gz](https://ossci-datasets.s3.amazonaws.com/mnist/t10k-images-idx3-ubyte.gz)
- [t10k-labels-idx1-ubyte.gz](https://ossci-datasets.s3.amazonaws.com/mnist/t10k-labels-idx1-ubyte.gz)

Mirror B, same filenames under `https://storage.googleapis.com/cvdf-datasets/mnist/`.

Layout, checked on the files: big-endian int32 headers. The train image file is magic **2051**, then 60,000, then 28, then 28, then uint8 pixels in row-major order. The train label file is magic **2049**, then 60,000, then one uint8 label per image. The test label file is 10,000 labels. Use the same image layout for the test images.

**Fashion-MNIST.** Zalando’s 28×28 clothing images, same IDX layout as MNIST, which the project README states and which matched the label file checked here (magic 2049, 60,000 labels). Labels: 0 T-shirt/top, 1 Trouser, 2 Pullover, 3 Dress, 4 Coat, 5 Sandal, 6 Shirt, 7 Sneaker, 8 Bag, 9 Ankle boot. Repo: [zalandoresearch/fashion-mnist](https://github.com/zalandoresearch/fashion-mnist). The original project keeps these IDX files in its repository:

- [train-images-idx3-ubyte.gz](https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/train-images-idx3-ubyte.gz)
- [train-labels-idx1-ubyte.gz](https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/train-labels-idx1-ubyte.gz)
- [t10k-images-idx3-ubyte.gz](https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/t10k-images-idx3-ubyte.gz)
- [t10k-labels-idx1-ubyte.gz](https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/t10k-labels-idx1-ubyte.gz)

**Build.** Draw a small grid of images from arrays you parsed. Then a from-scratch NumPy classifier on raw pixels: k-nearest neighbors, or logistic regression. A documented subset of the training set is fine if a full pairwise k-NN is too slow; write the subset size in the README. Baseline: always predict the most common training label. Evaluate on a fixed slice of the official test file.

**Done when.** The grid is recognizably digits or garments, and the held-out accuracy beats the majority label.

### Bench — NLP

**SMS Spam Collection.** One zip, two entries: `SMSSpamCollection` and `readme`. Each line of the collection is a label, a tab, and the message. Labels are `ham` and `spam`. The first line begins `ham`, then a tab, then a normal text. Read the `readme` in the zip for the corpus description.

- Page: [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- Zip: [smsspamcollection.zip](https://archive.ics.uci.edu/ml/machine-learning-databases/00228/smsspamcollection.zip)

**Build.** Split the lines yourself. Tokenize by a rule you can say out loud (lowercase, split on non-letters). Baseline: always predict the majority training label. Model: bag-of-counts logistic regression in NumPy, vocabulary fit on the training texts only. Report precision and recall for `spam`, plus a handful of false positives and false negatives copied from the test split.

**Done when.** The README shows those two metrics against the majority baseline, and the vocabulary was not built from the test messages.

### Milestone

Three crates: one table, one IDX vision file, one SMS model. Each has a README command that downloads and reruns.

### Checkpoint

You’re ready for the next level when a clean machine can re-download all three files, rerun your scripts, and beat each baseline on a split you did not use to choose the model. You can explain, without notes, what each model saw during fitting and what it saw only at the end.

### Free resources

Use these while you are stuck, after a crate is started.

- [The Python Tutorial](https://docs.python.org/3/tutorial/index.html), including virtual environments.
- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html).
- [Pro Git](https://git-scm.com/book/en/v2) and [The Missing Semester](https://missing.csail.mit.edu/) when the tooling is the blocker.
- [Essence of linear algebra, preview](https://www.3blue1brown.com/lessons/eola-preview/) and, after the first model runs, [the neural network lesson](https://www.3blue1brown.com/lessons/neural-networks/).
- [An Introduction to Statistical Learning](https://www.statlearning.com/), opening chapters, after you have a metric to attach the words to.
- [Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course), as a second explanation once the housing or classification crate exists.

## Intermediate — The served net

**Prerequisites.** The beginner checkpoint. You can read a traceback. CPU is enough for the API, the forecast, FrozenLake, and a small MLP. Fashion-MNIST is the CPU-friendly CNN; CIFAR-10 is the harder image option.

**Why this season.** A model that cannot be requested, differentiated, or compared with a naive forecast is still a notebook. This season builds those muscles, in an order that keeps a working system in front of you the whole time. You serve the simple model first, while it is still small enough to debug. You write backpropagation afterward, because pixels are where the linear model runs out.

**What to learn, in this order.**

1. Serialization and a local HTTP API for one beginner model. Input schema, one happy-path test, one malformed request.
2. A one-hidden-layer MLP and the backward pass, in NumPy, on MNIST or Fashion-MNIST.
3. The same net in PyTorch. One batch: your NumPy gradient and `autograd` agree to a tolerance you write down.
4. A small convolutional net on Fashion-MNIST or CIFAR-10, compared with a linear or MLP baseline on the same test images.
5. A harder text problem, AG News or IMDB, test set frozen before you change the model.
6. One real series. A naive forecast written down before any learned model. The split is a cut in time.
7. Tabular Q-learning on FrozenLake. The target is a reward you see after you move.

### Bench — Deployment, first cut

**Build.** Save one beginner model (the tabular one or the spam one) to a file your code loads. Serve it with [FastAPI](https://fastapi.tiangolo.com/tutorial/) on localhost. The README shows how to start the process. Tests cover one valid payload and one payload the schema rejects. No public host yet. Bind it to localhost, and do not put secrets in the repo.

**Done when.** The tests pass on a clean virtual environment using the README’s commands.

### Bench — Vision, gradients, then convolutions

**MLP.** Use the IDX parser from Beginner. Implement a one-hidden-layer network: forward, loss, backward, a parameter update. Train on MNIST or Fashion-MNIST. Beat your Season 1 pixel baseline on the same test slice, or write down the gap and what you tried.

**PyTorch check.** Rebuild that training step with [PyTorch](https://pytorch.org/tutorials/). On one fixed batch, a weight’s gradient matches your NumPy value inside the tolerance in the README.

**CNN.** Pick one.

- Fashion-MNIST, same files as Beginner, so you can compare the CNN with your MLP on the official test set.
- CIFAR-10, 60,000 color 32×32 images, 10 classes (airplane, automobile, bird, cat, deer, dog, frog, horse, ship, truck), 50,000 train and 10,000 test. Page: [CIFAR-10 and CIFAR-100](https://cave.cs.toronto.edu/kriz/cifar.html). Python archive: [cifar-10-python.tar.gz](https://cave.cs.toronto.edu/kriz/cifar-10-python.tar.gz). The page describes the pickle layout: `data` is a 10,000×3,072 `uint8` array, red plane then green then blue, and `labels` are integers 0–9. The page’s Python 3 snippet uses `pickle.load(..., encoding="bytes")`. Cite the tech report the page points to. Compare the CNN with a linear model on flattened pixels, same split.

**Done when.** The README has the MLP-versus-baseline number, the gradient check, and the CNN-versus-baseline number.

### Bench — NLP, a harder corpus

Pick one. Keep a bag-of-words or count model in the comparison even if you also train a small embedding. You will need that bag-of-words number in the advanced season.

**AG News.** Topic classification used by Zhang, Zhao, and LeCun, [Character-level Convolutional Networks for Text Classification](https://arxiv.org/abs/1509.01626). A CSV split of that task is in the CharCnn_Keras repo. `classes.txt` is four lines: World, Sports, Business, Sci/Tech. Each CSV row starts with a class id, then a title, then a description. Check a few rows and write down whether the id is 1-based against `classes.txt`.

- [train.csv](https://raw.githubusercontent.com/mhjabreel/CharCnn_Keras/master/data/ag_news_csv/train.csv)
- [test.csv](https://raw.githubusercontent.com/mhjabreel/CharCnn_Keras/master/data/ag_news_csv/test.csv)
- [classes.txt](https://raw.githubusercontent.com/mhjabreel/CharCnn_Keras/master/data/ag_news_csv/classes.txt)

Train on `train.csv` only. Report accuracy on `test.csv` against a majority baseline and against your bag-of-words model.

**IMDB reviews.** The Large Movie Review Dataset: 25,000 labeled training reviews and 25,000 labeled test reviews, positive and negative, from [Andrew Maas’s dataset page](https://ai.stanford.edu/~amaas/data/sentiment/). Archive: [aclImdb_v1.tar.gz](https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz). Read the README inside the archive for the folder layout, and use the labeled train and test reviews it describes. Do not fit on the test reviews.

**Done when.** The test number, the baseline, and five mistakes you actually read are in the README.

### Bench — Time series

Pick one series. Do not shuffle. Cut the last stretch of time off as the test period before you fit anything.

**Bike Sharing.** Hourly and daily counts, 2011–2012, from Fanaee-T and the UCI page. Zip entries: `Readme.txt`, `day.csv`, `hour.csv`. `hour.csv` begins `instant,dteday,season,yr,mnth,hr,holiday,weekday,workingday,weathersit,temp,atemp,hum,windspeed,casual,registered,cnt`. Predict `cnt`. Leave `casual` and `registered` out of the inputs; they sum to `cnt`.

- Page: [UCI Bike Sharing Dataset](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)
- Zip: [Bike-Sharing-Dataset.zip](https://archive.ics.uci.edu/ml/machine-learning-databases/00275/Bike-Sharing-Dataset.zip)

Naive forecasts to beat: the previous hour’s `cnt`, and the count from 24 hours earlier. Then a NumPy linear model on lag and calendar features.

**Air Quality.** A smaller, messier sensor log. Read the UCI page and the CSV header, pick one numeric column, and forecast the next step from recent history with the same naive-then-model pattern.

- Page: [UCI Air Quality](https://archive.ics.uci.edu/dataset/360/air+quality)
- Zip: [AirQualityUCI.zip](https://archive.ics.uci.edu/ml/machine-learning-databases/00360/AirQualityUCI.zip)

**Jena weather.** The climate series used by the Keras forecasting example, as a zip of `jena_climate_2009_2016.csv`.

- File: [jena_climate_2009_2016.csv.zip](https://storage.googleapis.com/tensorflow/tf-keras-datasets/jena_climate_2009_2016.csv.zip)
- A tour of the forecasting setup, to read after your naive baseline exists: [Keras timeseries weather forecasting](https://keras.io/examples/timeseries/timeseries_weather_forecasting/) and the [TensorFlow time series tutorial](https://www.tensorflow.org/tutorials/structured_data/time_series).

**Done when.** A plot or table shows the naive forecast and your model on the final time slice, with the cut date written down.

### Bench — Reinforcement learning

**FrozenLake.** Install Gymnasium (`gymnasium` on [PyPI](https://pypi.org/project/gymnasium/)). The environment id on the docs page is `FrozenLake-v1`: `gymnasium.make("FrozenLake-v1")`. Default map is 4×4. Actions are 0 left, 1 down, 2 right, 3 up. The observation is an integer cell index. The lake is slippery unless you disable it. Reaching the goal returns +1; falling in a hole returns 0 and ends the episode. Docs: [Frozen Lake](https://gymnasium.farama.org/environments/toy_text/frozen_lake/) and [basic usage](https://gymnasium.farama.org/introduction/basic_usage/).

**Build.** Tabular Q-learning, your own table and update. The official [FrozenLake Q-learning tutorial](https://gymnasium.farama.org/tutorials/training_agents/frozenlake_q_learning/) is the hint sheet after you have an agent that runs, including a bad one. Checkpoint setting: default slippery 4×4. After training, run 100 greedy episodes and 100 random episodes. Report the fraction that reach the goal.

**Done when.** The greedy fraction is higher than the random fraction, and the README says the map, the slippery flag, and the seeds.

### Milestone

One local API, one handwritten MLP checked against PyTorch, one CNN, one harder text model, one forecast, one FrozenLake agent.

### Checkpoint

You’re ready for the next level when the API tests pass from the README, the NumPy backward pass matches PyTorch on one batch, and the CNN, the text model, the forecast, and the FrozenLake agent each beat their own baseline on a fixed evaluation. You can point to one real failure in each.

### Free resources

- [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html) and the [notebooks](https://github.com/karpathy/nn-zero-to-hero), starting at micrograd.
- [PyTorch tutorials](https://pytorch.org/tutorials/).
- [CS231n notes](https://cs231n.github.io/) on backprop and convolutions.
- [Dive into Deep Learning](https://www.d2l.ai/) and its [math appendix](https://d2l.ai/chapter_mathematics-for-deep-learning/index.html).
- [Practical Deep Learning for Coders](https://course.fast.ai/), if you want a working stack beside the from-scratch net.
- [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html), to check a model you already wrote.
- [pandas getting started](https://pandas.pydata.org/docs/getting_started/index.html), once the files have real headers and missing fields.
- Sutton and Barto, *Reinforcement Learning: An Introduction*, second edition. Use the [MIT Press second-edition page](https://mitpress.mit.edu/9780262039246/reinforcement-learning/) and its **Other Open Access edition** link to the authors’ free PDF. Read the early chapters on finite Markov decision processes and tabular methods for FrozenLake.
- [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/).

**💲 Optional (paid).** The print edition of Sutton and Barto, listed on the [MIT Press edition page](https://mitpress.mit.edu/9780262039246/reinforcement-learning/). Use the publisher’s **Other Open Access edition** link for this ladder.

## Advanced — Hand it to someone

**Prerequisites.** The intermediate checkpoint. MovieLens small, CartPole, and a small MNIST VAE fit on a CPU if you keep them small. A tiny transformer on AG News is the CPU-friendly language option; a cut-down IMDB run is the heavier one.

**Why this season.** Breadth becomes something another person can run, and something you can check against a paper. You still build the artifact before you reread the theory: samples before the VAE objective feels obvious, a transformer number next to the bag-of-words number you already earned, a recommender that has to beat “predict the mean.”

**What to learn, in this order.**

1. A generative model on images you can already parse. Save a grid of samples. Then read the paper until you can say what your loss is measuring.
2. A tiny transformer on text you already scored. The intermediate bag-of-words result is the baseline on the same items.
3. MovieLens: a mean or popularity baseline the same day you unzip the file, then a similarity or factorization you implement.
4. CartPole with a learned policy. Report mean return, not a single lucky episode.
5. A container for one service, or a Hub Space under the current account rules.
6. A short reproduction note attached to the generator or the transformer.

### Bench — Computer vision, a generator

Pick a VAE or a GAN. Train it on MNIST or Fashion-MNIST, the IDX files you already parse. Implement it in PyTorch. Save a grid of samples (and, for a VAE, a few reconstructions). Write what the samples get wrong: blur, a missing class, a collapse onto one shape.

Papers and references, after your first samples exist:

- Kingma and Welling, [Auto-Encoding Variational Bayes](https://arxiv.org/abs/1312.6114).
- Goodfellow et al., [Generative Adversarial Nets](https://arxiv.org/abs/1406.2661).
- The [VAE example](https://github.com/pytorch/examples/blob/main/vae/README.md) in the PyTorch examples repo.
- The [DCGAN tutorial](https://docs.pytorch.org/tutorials/beginner/dcgan_faces_tutorial.html), for the shape of a GAN training loop. Point that loop at MNIST or Fashion-MNIST.
- The [GAN chapter](https://d2l.ai/chapter_generative-adversarial-networks/gan.html) in *Dive into Deep Learning*.

**Done when.** The README regenerates the sample grid from a saved checkpoint, and the note says what a viewer should refuse to conclude from it.

### Bench — NLP, a tiny transformer

Train a small transformer encoder, or a small decoder-only classifier, on AG News or on a documented subset of IMDB. Compare it with your intermediate bag-of-words model on the same test items. Keep the width, depth, and sequence length small enough that the README’s run finishes on a CPU or a free GPU, and write those sizes down.

Read [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) and Vaswani et al., [Attention Is All You Need](https://arxiv.org/abs/1706.03762), with your own module open beside the figures. The “Let’s build GPT” lecture on [Zero to Hero](https://karpathy.ai/zero-to-hero.html) is the from-scratch companion. The [Hugging Face LLM Course, chapter 1](https://huggingface.co/learn/llm-course/en/chapter1/1) is a second pass over the architecture. The [CS224N course page](https://web.stanford.edu/class/cs224n/) links a free public video playlist and posts slides and assignments.

**Done when.** One table shows bag-of-words versus transformer on the frozen test set, including the case where the transformer loses.

### Bench — Recommendation

**MovieLens small.** 100,836 ratings and 3,683 tag applications across 9,742 movies, from 610 users, as described in the dataset README. Files in the zip include `ratings.csv` (`userId,movieId,rating,timestamp`) and `movies.csv` (`movieId,title,genres`).

- Zip: [ml-latest-small.zip](https://files.grouplens.org/datasets/movielens/ml-latest-small.zip)
- README: [ml-latest-small-README.html](https://files.grouplens.org/datasets/movielens/ml-latest-small-README.html)

The README’s usage license is part of the crate: acknowledge GroupLens, do not imply endorsement by the University of Minnesota, and do not use the data for a commercial or revenue-bearing purpose without permission from GroupLens. The grouplens.org dataset page timed out from this environment; the files host above responded.

**Build.** Hold out ratings by time (`timestamp`) or by a seeded per-user split that you freeze before fitting. Baselines: global mean, and user-mean or movie-mean. Then one model you write: item-item cosine similarity, or biased matrix factorization in NumPy. Metric: RMSE on the held-out ratings. Say what RMSE does not tell you about a ranked list. A second, simple ranking check is welcome: for each user, does your model rank a held-out movie above movies they never rated, more often than “most popular” does?

Reading, after the baseline exists: [Machine Learning Crash Course, recommendation overview](https://developers.google.com/machine-learning/recommendation/overview).

**Done when.** The README reports baseline RMSE and your RMSE on the frozen holdout, plus the license note.

### Bench — Reinforcement learning, a learned policy

**CartPole-v1.** `gymnasium.make("CartPole-v1")`. The observation is four floats: cart position, cart velocity, pole angle, pole angular velocity. Actions are 0 (push left) and 1 (push right). The default reward is +1 per step, including the terminating step. The episode ends if the pole angle passes ±12°, the cart position passes ±2.4, or the length passes 500. The docs give a default reward threshold of 500 for v1. Page: [Cart Pole](https://gymnasium.farama.org/environments/classic_control/cart_pole/).

**Build.** A learned policy: REINFORCE with a small policy network, or a tiny DQN. The policy-gradient chapter of the [free online edition of Sutton and Barto](https://mitpress.mit.edu/9780262039246/reinforcement-learning/) is the reading (choose **Other Open Access edition**). Random search over a linear policy is a legal baseline, and it is not the learned policy you are here to write. Report mean return over 50 episodes for a random agent and for your agent, on at least two seeds.

**Done when.** Your mean return beats the random agent on those seeds. Call the environment “solved” only if you also meet the threshold stated on the Cart Pole page, and show the eval that supports it.

### Bench — Deployment, a thing someone else can start

Pick the local container. Add a Hub Space only as an extra, under the account rules below.

**Docker.** Wrap the intermediate FastAPI app in an image. The README documents `docker build` and `docker run`, and the old happy-path and bad-payload checks still pass against the container. Guide: [Docker Get started](https://docs.docker.com/get-started/) (it currently opens Docker’s learn docs).

**Hub Space, optional.** A Gradio demo of one model you trained (spam, housing, or a digit) can live in a Space. Read [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) before you assume it is free. As checked in November 2026, that page says Static Spaces are free, and that Gradio and Docker Spaces run on compute and require a paid plan to create (PRO for personal accounts, Team or Enterprise for organizations), with a narrow exception: free personal accounts in good standing can host up to two Gradio Spaces on ZeroGPU. The Gradio SDK notes are in [Spaces SDKs: Gradio](https://huggingface.co/docs/hub/spaces-sdks-gradio), and the app API is the [Gradio quickstart](https://gradio.app/guides/quickstart). Put no private data and no secrets in the Space repo. The checkpoint does not depend on a Space.

**Done when.** Another person can start the container from the README on their machine, hit the endpoint, and see the test command succeed.

### The paper note

Attach this to the VAE, the GAN, or the transformer. One or two pages:

- The paper you actually opened, with its URL.
- The claim you tried to touch, in your words.
- Your scale: data, parameter size or architecture, hardware, wall time.
- What matched, what did not, and what you refuse to claim (a leaderboard result, a full-scale reproduction, a new state of the art).

A careful negative — the transformer loses to bag-of-words, the GAN collapses — is a finished note.

### Milestone

A sample grid, a transformer-versus-bag-of-words table, a MovieLens RMSE table, a CartPole return table, a container someone else can run, and the paper note.

### Checkpoint

You’ve finished this ladder when a stranger can start your container from the README, your generator’s samples are saved and discussed, the transformer is scored against your bag-of-words baseline, MovieLens and CartPole beat their naive counterparts on the evaluations above, and the paper note states the claim you will not make.

### Free resources

The papers, docs, and dataset pages linked on the benches above are the reading list. In particular, keep [Zero to Hero](https://karpathy.ai/zero-to-hero.html), the [Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/), [Attention Is All You Need](https://arxiv.org/abs/1706.03762), the [Sutton and Barto book page](https://mitpress.mit.edu/9780262039246/reinforcement-learning/), and the [Spaces overview](https://huggingface.co/docs/hub/spaces-overview) next to the code.

**💲 Optional (paid).** On the [CS224N course page](https://web.stanford.edu/class/cs224n/), Stanford describes XCS224N, the professional-program version, as a medium fee with a certificate, and describes CS224N via Stanford Online as high cost and limited enrollment for Stanford credit. The free playlist, slides, and assignments linked from that page are the materials this ladder uses. A paid Hub plan, if you want a Gradio or Docker Space beyond the free ZeroGPU exception documented in the [Spaces overview](https://huggingface.co/docs/hub/spaces-overview), is likewise optional. The local Docker checkpoint does not need it.

## Side benches

These are real downloads, and they are not required to pass a season. Take one when you want a messier table or a first audio crate.

**Adult census income.** A mixed-type extract with unknown values, described in `adult.names` (Kohavi and Becker; the names file gives 32,561 train and 16,281 test instances, and a smaller count if rows with unknowns are dropped). Practice a careful split and a short slice note. It is a bad hiring tool.

- Page: [UCI Adult](https://archive.ics.uci.edu/dataset/2/adult)
- Data: [adult.data](https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.data)
- Names: [adult.names](https://archive.ics.uci.edu/ml/machine-learning-databases/adult/adult.names)

**Spoken digits.** The Free Spoken Digit Dataset: wav recordings at 8 kHz, file names like `{digit}_{speaker}_{index}.wav`. The README in the repo describes the current collection (6 speakers, 3,000 recordings). One file checked here, `recordings/0_george_0.wav`, is a RIFF wav. Clone the repo, parse the name for the label, and classify a held-out speaker or a held-out index range with a model you train on features you compute (a spectrogram or even a coarse waveform summary).

- Repo: [Jakobovski/free-spoken-digit-dataset](https://github.com/Jakobovski/free-spoken-digit-dataset)

## If one bench grabbed you

The five pathways are the deep cut after this ladder, or instead of it if you already know which job you want. Recommendation, time series, and reinforcement learning do not have their own pathway files. They live here.

| If the bench was | Continue in |
| --- | --- |
| Tables, metrics, and decisions | [Machine Learning Engineering](pathways/01-machine-learning-engineering.md) and [Data Science and Analytics](pathways/02-data-science-and-analytics.md). Nearby projects: [M01](pathways/01-machine-learning-engineering.md#p11--feature-engineering-and-leak-proof-pipelines), [D01](pathways/02-data-science-and-analytics.md#p21--exploratory-analysis-and-storytelling). The index is [PROJECTS.md](PROJECTS.md). |
| Pixels, text, generators, transformers | [Deep Learning / AI Engineering](pathways/03-deep-learning-ai-engineering.md). Nearby projects: [A01](pathways/03-deep-learning-ai-engineering.md#p31--neural-nets-and-pytorch) (a tiny autograd), [A04](pathways/03-deep-learning-ai-engineering.md#p32--computer-vision-cnns) (a small CNN), [A08](pathways/03-deep-learning-ai-engineering.md#p33--sequence-models-and-transformers) (a small GPT). |
| The port and the container | [MLOps and Deployment](pathways/04-mlops-and-deployment.md). Nearby projects: [M10](pathways/01-machine-learning-engineering.md#p14--shipping-a-modest-ml-service) (a model API), [O04](pathways/04-mlops-and-deployment.md#p42--serving-and-interfaces) (a containerized app). |
| The paper note | [AI Research](pathways/05-ai-research.md). Nearby projects: [R01](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction) and [R02](pathways/05-ai-research.md#p51--paper-literacy-and-first-reproduction). |

You are meant to finish this ladder, or one pathway and its capstone. Doing all five pathways on top of all seven benches is a different, much longer project than either document asks for.
