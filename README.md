
<!-- README.md is generated from README.Rmd. Edit ONLY this file if you need to make a change in README.md. But, after you edit it, you run `rmarkdown::render("README.Rmd")` in order to create the new README.md, which is the thing which is actually used. -->

# Probabilistic Machine Learning Tutorials

<!-- badges: start -->

[![R build
status](https://github.com/learnr2-tutorials/murphy.probabilistic/workflows/R-CMD-check/badge.svg)](https://github.com/learnr2-tutorials/murphy.probabilistic/actions)
<!-- badges: end -->

Package website:
<https://learnr2-tutorials.github.io/murphy.probabilistic/>

## About this package

**murphy.probabilistic** is a collection of tutorials, one per chapter,
accompanying [*Probabilistic Machine Learning: An
Introduction*](https://probml.github.io/pml-book/book1.html) by Kevin P.
Murphy (MIT Press, 2022). Students work through probability, statistics,
linear models, neural networks, nonparametric models, and unsupervised
learning in Python, with **NumPy**, **pandas**, **scikit-learn**, and
**Matplotlib**, using AI to build an analysis in their own `work.qmd`
Quarto document and explaining their tables and graphics out loud. Built
with **[learnr2](https://github.com/PPBDS/learnr2)**.

All 23 chapters of the book have a tutorial.

## Installation

``` r
remotes::install_github("learnr2-tutorials/murphy.probabilistic", dependencies = TRUE)
```

The tutorials’ answers run in Python, so the machine that renders them
needs Python 3.10 or later with numpy, pandas, matplotlib, scipy,
scikit-learn, and jupyter. The tutorial for Chapter 14 (Neural Networks
for Images) also needs PyTorch, and no other tutorial does. The CPU
build is enough: on Linux or Windows, `pip install torch --index-url
https://download.pytorch.org/whl/cpu`.

## Suggested paths

The book’s
[preface](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=28)
says that advanced material, which an introductory course can skip, is
marked with a star in the section or chapter title. Three whole chapters
are starred. The tutorials follow the book’s chapters in order.

- **The whole book:** every tutorial, in order.
- **An introductory course:** every tutorial except those for the starred chapters, 12 (*Generalized Linear Models*), 17 (*Kernel Methods*), and 23 (*Graph Embeddings*).

Do the Introduction tutorial first. Its Iris flowers are the data that
Chapters 2, 9, 10, 16, and 18 return to, its overfit polynomial is the
data of Chapter 4, and the Chapter 18 tutorial refers back to the
Introduction’s decision tree. Every tutorial ships its own copy of its
data files, so none of them needs the Introduction’s files. Linear
Regression (Chapter 11) also points back to the previous tutorial’s log
scale for the penalty.

## Tutorials

``` r
learnr2::run_tutorial(name = "introduction",
                      package = "murphy.probabilistic")
```

- *Introduction* ("introduction"). [Chapter 1](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=31).
- *Probability: Univariate Models* ("probability-univariate"). [Chapter 2](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=63).
- *Probability: Multivariate Models* ("probability-multivariate"). [Chapter 3](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=107).
- *Statistics* ("statistics"). [Chapter 4](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=137).
- *Decision Theory* ("decision-theory"). [Chapter 5](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=197).
- *Information Theory* ("information-theory"). [Chapter 6](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=237).
- *Linear Algebra* ("linear-algebra"). [Chapter 7](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=259).
- *Optimization* ("optimization"). [Chapter 8](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=305).
- *Linear Discriminant Analysis* ("linear-discriminant"). [Chapter 9](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=353).
- *Logistic Regression* ("logistic-regression"). [Chapter 10](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=369).
- *Linear Regression* ("linear-regression"). [Chapter 11](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=401).
- *Generalized Linear Models* ("glms"). [Chapter 12](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=445).
- *Neural Networks for Tabular Data* ("neural-nets-tabular"). [Chapter 13](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=455).
- *Neural Networks for Images* ("neural-nets-images"). [Chapter 14](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=497).
- *Neural Networks for Sequences* ("neural-nets-sequences"). [Chapter 15](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=533).
- *Exemplar-based Methods* ("exemplar-methods"). [Chapter 16](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=577).
- *Kernel Methods* ("kernel-methods"). [Chapter 17](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=597).
- *Trees, Forests, Bagging, and Boosting* ("trees-forests-boosting"). [Chapter 18](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=633).
- *Learning with Fewer Labeled Examples* ("fewer-labels"). [Chapter 19](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=657).
- *Dimensionality Reduction* ("dimensionality-reduction"). [Chapter 20](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=687).
- *Clustering* ("clustering"). [Chapter 21](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=745).
- *Recommender Systems* ("recommender-systems"). [Chapter 22](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=771).
- *Graph Embeddings* ("graph-embeddings"). [Chapter 23](https://github.com/probml/pml-book/releases/download/2025-04-18/book1.pdf#page=783).
  2.

## License

The package is MIT. The sentences it copies from the book stay under the
book’s CC-BY-NC-ND license: they may not be used commercially or shared
in altered form. See `inst/COPYRIGHTS`.
