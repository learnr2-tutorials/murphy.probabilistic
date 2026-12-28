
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

The first two tutorials are written. The book has 23 chapters, and the
rest will follow.

## Installation

``` r
remotes::install_github("learnr2-tutorials/murphy.probabilistic", dependencies = TRUE)
```

The tutorials’ answers run in Python, so the machine that renders them
needs Python 3.10 or later with numpy, pandas, matplotlib, scipy,
scikit-learn, and jupyter.

## Suggested paths

The book’s preface marks advanced material, which an introductory course
can skip, with a star in the chapter or section title. The tutorials
follow the book’s chapters in order.

- **The whole book:** every tutorial, in order.
- **An introductory course:** every tutorial except those for the
  starred chapters, 12 (*Generalized Linear Models*), 17 (*Kernel
  Methods*), and 23 (*Graph Embeddings*).

Do the Introduction tutorial first. Later tutorials reuse its `iris.csv`
and `poly_regression.csv`, and their download prompts point to its
copies.

## Tutorials

``` r
learnr2::run_tutorial(name = "introduction",
                      package = "murphy.probabilistic")
```

- *Introduction* (“introduction”). Chapter 1.
- *Probability: Univariate Models* (“probability-univariate”). Chapter
  2.

## License

The package is MIT. The sentences it copies from the book stay under the
book’s CC-BY-NC-ND license: they may not be used commercially or shared
in altered form. See `inst/COPYRIGHTS`.
