# Plan: murphy.probabilistic

One tutorial per chapter of *Probabilistic Machine Learning: An
Introduction* (23 chapters, 23 tutorials), in the book’s order, so
`ordering` equals the chapter number. Read `PROJECT-GUIDE.md` first; it
says how to extract a chapter’s text, which sentences may be copied, and
how to check them.

**Chapter 1 supports a real tutorial**, so the first two tutorials are
Chapters 1 and 2, not 2 and 3. Chapter 1 has the book’s two richest
worked examples, a decision tree on the Iris data and polynomial
regression that overfits, both with data. `introduction` is the
reference tutorial.

Every chapter link is the pinned draft PDF of 2025-04-18,
`https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=<P>`,
where `<P>` is the PDF page in the table. The book has no web page per
chapter.

“Notebook” means the chapter’s figure notebook in
[pyprobml](https://github.com/probml/pyprobml) (`notebooks/book1/<NN>/`,
MIT), which names the data the chapter uses. “probml-data” is
[probml/probml-data](https://github.com/probml/probml-data) (MIT), where
the notebooks download their data from. Nothing is downloaded at render
time: every file ships in the `data/` of the first tutorial that uses
it.

Status: **done** = written, static check at zero findings, verbatim
check clean. Everything else is a plan that the tutorial’s author may
revise after reading the chapter whole, recording any change here.

| ordering | slug | title | PDF page | topic 1 | topic 2 | data or worked example, and where it comes from | status |
|----|----|----|----|----|----|----|----|
| 1 | `introduction` | Introduction | 31 | Classifying Iris flowers (1.1–1.2.1) | Polynomial regression and overfitting (1.2.2–1.2.4) | `iris.csv` (scikit-learn’s bundled copy of Fisher’s Iris data, BSD-3). `poly_regression.csv`, generated with the book’s own code for Figure 1.7 (`linreg_poly_vs_degree`, seed 0). | done |
| 2 | `probability-univariate` | Probability: Univariate Models | 63 | Summary statistics and Anscombe’s quartet (2.1–2.2) | Bayes’ rule and logistic regression (2.3–2.5) | `anscombe.csv` (R’s [`datasets::anscombe`](https://rdrr.io/r/datasets/anscombe.html), Figure 2.5). The chapter’s COVID-19 test numbers (sensitivity 0.875, specificity 0.975, prevalence 10% and 1%). A Monty Hall simulation (seed 42). `iris.csv` from `introduction` for the 1d logistic regression of Figure 2.11. | done |
| 3 | `probability-multivariate` | Probability: Multivariate Models | 107 | Covariance, correlation and Simpson’s paradox (3.1–3.2) | Mixture models (3.5, with 3.3 and 3.6 as drops) | Palmer penguins (CC0; the `simpsons_paradox` notebook loads them through **seaborn**, so ship a CSV): bill depth against bill length, negative overall and positive within each species. Old Faithful eruptions (R’s [`datasets::faithful`](https://rdrr.io/r/datasets/faithful.html), public domain; also `faithful.txt` in probml-data) for a two-component Gaussian mixture. Ship `faithful.csv` here: tutorials 8 and 16 reuse it. | planned |
| 4 | `statistics` | Statistics | 137 | Maximum likelihood and regularization (4.1–4.5) | Bayesian and frequentist uncertainty (4.6–4.7) | `poly_regression.csv` from `introduction`, refit with ridge penalties and cross-validation (`linreg_poly_ridge`, `polyfitRidgeCV`). The chapter’s beta-binomial coin example (`beta_binom_post_plot`) and a bootstrap of the Bernoulli MLE (`bootstrap_demo_bernoulli`), worked on the chapter’s numbers. | planned |
| 5 | `decision-theory` | Decision Theory | 197 | Classification decisions, ROC and PR curves (5.1) | Choosing the right model (5.2–5.5) | Breast cancer data bundled with **scikit-learn** (`load_breast_cancer`, UCI, CC BY 4.0) for scores, thresholds, a loss matrix, ROC and PR curves (the chapter’s own ROC figures use made-up scores). The chapter’s coin model-selection example (`coins_model_sel_demo`): Bayes factor for a fair against a biased coin, and a simulated p-value. | planned |
| 6 | `information-theory` | Information Theory | 237 | Entropy and KL divergence (6.1–6.2) | Mutual information (6.3) | Worked: entropy of a Bernoulli as its parameter varies (`bernoulli_entropy_fig`) and per-position entropy of the chapter’s aligned DNA motif (`seq_logo_demo`, sequences given in the notebook). KL divergence between two Gaussians on a grid. Mutual information against correlation for the chapter’s nonlinear shapes (`MIC_correlation_2d`, simulated). No real dataset. | planned |
| 7 | `linear-algebra` | Linear Algebra | 259 | Eigenvectors, covariance and whitening (7.1–7.4) | The SVD and low-rank approximation (7.5–7.8) | Heights and weights (`heightWeight.mat` in probml-data, MIT; convert to CSV) for the covariance eigenvectors and whitening of `height_weight_whiten_plot`. A photo bundled with **scikit-learn** (`load_sample_image("china.jpg")`, made grayscale) for rank-k SVD approximations (`svd_image_demo` uses another image). | planned |
| 8 | `optimization` | Optimization | 305 | Gradient descent and step sizes (8.1–8.3) | Stochastic gradient descent and EM (8.4–8.7) | Worked: steepest descent on the chapter’s quadratic with fixed and line-search step sizes (`steepestDescentDemo`). Diabetes data bundled with **scikit-learn** for SGD against full-batch gradient descent on linear regression (`sgd_comparison`). `faithful.csv` from tutorial 3 for EM on a Gaussian mixture (`mix_gauss_demo_faithful`). | planned |
| 9 | `linear-discriminant` | Linear Discriminant Analysis | 353 | Gaussian discriminant analysis (9.1–9.2) | Naive Bayes, generative against discriminative (9.3–9.4) | `iris.csv` from `introduction` for QDA and LDA boundaries on two petal features (the chapter uses simulated classes and a vowel dataset). Handwritten digits bundled with **scikit-learn** (`load_digits`, binarized) for Bernoulli naive Bayes against logistic regression as the training set grows (`naive_bayes_mnist`, `generativeVsDiscrim`, which use MNIST). | planned |
| 10 | `logistic-regression` | Logistic Regression | 369 | Binary logistic regression (10.1–10.2) | Multinomial and regularized logistic regression (10.3–10.5) | `iris.csv` from `introduction`: two petal features and Virginica against the rest, then all three species with softmax (`logreg_iris`, `logreg_multiclass_demo`). The chapter’s polynomial-feature example with L2 penalties (`logreg_poly_demo`, simulated). | planned |
| 11 | `linear-regression` | Linear Regression | 401 | Least squares and ridge regression (11.1–11.3) | Lasso and its path (11.4, with 11.5–11.7 as drops) | Prostate cancer data (`prostate.csv` in probml-data, MIT; Stamey et al. 1989, as in *The Elements of Statistical Learning*): least squares, ridge path, lasso path, and cross-validated choices (`prostate_comparison`, `ridgePathProstate`, `lassoPathProstate`). | planned |
| 12 | `glms` | Generalized Linear Models | 445 | Poisson regression (12.1–12.4) | Worked example: predicting insurance claims (12.5) | The chapter’s own example is French motor claims (`freMTPL2freq`, OpenML 41214, 678,013 rows) in `poisson_regression_insurance`. Too large to ship whole, and the style rules forbid down-sampling without agreement: **decide before writing** (see below). | blocked: data decision |
| 13 | `neural-nets-tabular` | Neural Networks for Tabular Data | 455 | XOR and the multilayer perceptron (13.1–13.3) | Training and regularizing an MLP (13.4–13.6) | Worked: the XOR problem, which no linear classifier solves and a one-hidden-layer MLP does (`xor_heaviside`, `logregXorDemo`). Digits bundled with **scikit-learn** for an MLP’s training and validation curves, weight decay, and early stopping (the chapter’s notebooks use MNIST in TensorFlow). **scikit-learn**’s MLP only. | planned |
| 14 | `neural-nets-images` | Neural Networks for Images | 497 | Convolution and pooling (14.1–14.2) | A small convolutional network (14.3) | The **scikit-learn** sample photo, convolved with edge filters by **NumPy** or **SciPy** (`conv2d`). Digits bundled with **scikit-learn** (8 by 8 images) for a LeNet-style network in **PyTorch**, a few CPU epochs (`lenet_torch`, `cnn_mnist_tf` use MNIST). Needs **PyTorch** on CI. | planned |
| 15 | `neural-nets-sequences` | Neural Networks for Sequences | 533 | Attention as kernel regression (15.1–15.4) | Transformers and positional encoding (15.5–15.7) | Worked, no real data: Nadaraya-Watson kernel regression as attention on the chapter’s simulated 1d data (`kernel_regression_attention`), with the attention weights as a heatmap. Sinusoidal positional encodings and one self-attention layer computed by **NumPy** on a toy sentence (`positional_encoding`, `attention`). The chapter’s IMDB and translation examples need GPUs and large downloads, so they stay in drops. | planned |
| 16 | `exemplar-methods` | Exemplar-based Methods | 577 | K nearest neighbors and the curse of dimensionality (16.1–16.2) | Kernel density estimation and kernel regression (16.3) | `iris.csv` from `introduction` for KNN with K chosen by cross-validation (`knn_classify_demo` uses simulated classes). Worked: the chapter’s edge length of a cube that holds a given fraction of uniform data (`curse_dimensionality_plot`). `faithful.csv` from tutorial 3 for Parzen-window density estimates and kernel regression (`parzen_window_demo2`, `kernelRegressionDemo`). | planned |
| 17 | `kernel-methods` | Kernel Methods | 597 | Mercer kernels and Gaussian processes (17.1–17.2) | Support vector machines (17.3–17.5) | Worked: GP regression on the chapter’s simulated 1d data with **scikit-learn**, and draws from GP priors with several kernels (`gp_kernel_plot`). Breast cancer data bundled with **scikit-learn** for an SVM with and without feature scaling and a grid over C and gamma (`svm_classifier_feature_scaling`, `svmCgammaDemo`). | planned |
| 18 | `trees-forests-boosting` | Trees, Forests, Bagging, and Boosting | 633 | Classification and regression trees (18.1) | Bagging, random forests and boosting (18.2–18.6) | `iris.csv` from `introduction` for how much a tree changes when one point is removed (`dtree_sensitivity`). The spam data of `spam_tree_ensemble_compare` (UCI Spambase, 4,601 emails, CC BY 4.0) for test error against number of trees for bagging, random forests, and gradient boosting, and feature importance. Keep the forests small enough to fit in seconds. | planned |
| 19 | `fewer-labels` | Learning with Fewer Labeled Examples | 657 | Semi-supervised learning (19.1–19.3) | Active learning (19.4–19.7) | Digits bundled with **scikit-learn**: label spreading with 1% to 20% of labels kept, against a classifier trained on the labeled points alone. Uncertainty sampling against random sampling with logistic regression on the same digits. The chapter’s augmentation and transfer-learning examples need pretrained networks and GPUs, so they stay in drops. | planned |
| 20 | `dimensionality-reduction` | Dimensionality Reduction | 687 | Principal components analysis (20.1–20.2) | Manifold learning and embeddings (20.3–20.5) | Digits bundled with **scikit-learn** for explained variance, reconstructions from a few components, and a 2d PCA map (`pca_digits`). The same digits, and the swiss roll of `manifold_swiss_sklearn` (`make_swiss_roll`, seeded), for Isomap and t-SNE (`manifold_digits_sklearn`). | planned |
| 21 | `clustering` | Clustering | 745 | Hierarchical agglomerative clustering (21.1–21.2) | K-means and mixture models (21.3–21.6) | The yeast gene expression data of the chapter (`yeastData310.mat` in probml-data, MIT; 310 genes measured over time, DeRisi et al. 1997; convert to CSV) for a dendrogram and cluster profiles (`hclust_yeast_demo`), then K-means with K chosen by distortion and silhouette (`kmeans_yeast_demo`, `kmeans_silhouette`). | planned |
| 22 | `recommender-systems` | Recommender Systems | 771 | Explicit feedback and matrix factorization (22.1) | Implicit feedback and exploration (22.2–22.4) | The chapter uses MovieLens (`matrix_factorization_recommender`), whose terms forbid redistribution without permission: **decide before writing** (see below). The exploration-exploitation section can be a worked bandit simulation (epsilon-greedy against Thompson sampling, seeded) with no data. | blocked: data decision |
| 23 | `graph-embeddings` | Graph Embeddings | 783 | Shallow graph embeddings (23.1–23.3) | Graph neural networks (23.4–23.6) | Zachary’s karate club (34 members, 78 friendships, 1977; ship the edge list as CSV rather than depend on **networkx**) for a spectral (Laplacian eigenmap) embedding colored by the club’s split, then one graph-convolution layer written in **NumPy** for node classification from two labeled members (`gnn_node_classification_jraph` uses another graph and **JAX**). | planned |

## Shared data

Each file ships once, in the first tutorial that uses it. Later
tutorials point their download prompt at that tutorial’s URL and copy
the file in their R `setup` chunk with
[`system.file()`](https://rdrr.io/r/base/system.file.html) (see
`probability-univariate`).

| file                  | home tutorial                  | used by          |
|-----------------------|--------------------------------|------------------|
| `iris.csv`            | `introduction` (1)             | 2, 9, 10, 16, 18 |
| `poly_regression.csv` | `introduction` (1)             | 4                |
| `faithful.csv`        | `probability-multivariate` (3) | 8, 16            |

## Decisions to make before writing

- **Tutorial 12 (`glms`).** The chapter’s worked example is 678,013
  insurance policies (OpenML 41214, from the CASdatasets R package;
  check its license). Shipping all of it adds about 30 MB; a sample
  breaks the style rules unless agreed. Options: an agreed, documented
  sample (for example one region), or a smaller public count dataset for
  topic 1 with the insurance data only in drops.
- **Tutorial 22 (`recommender-systems`).** MovieLens forbids
  redistribution without permission. Options: ask GroupLens, use an
  openly licensed ratings dataset, or simulate a low-rank ratings matrix
  (the book’s own idea of latent factors) and say so plainly.
- **PyTorch for tutorial 14** (and perhaps 15) adds a large install
  to CI. The alternative is **scikit-learn** and **NumPy** only, with a
  hand-written convolution layer.
