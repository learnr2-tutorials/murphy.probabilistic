# MIT License

Copyright (c) 2026 murphy.probabilistic authors

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
“Software”), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Material from *Probabilistic Machine Learning: An Introduction*

The tutorials include sentences from [*Probabilistic Machine Learning:
An Introduction*](https://probml.github.io/pml-book/book1.html) by Kevin
P. Murphy (MIT Press, 2022). That text is not covered by the MIT license
above. It stays under the book’s Creative Commons CC-BY-NC-ND license,
as the book’s page and its PDF state it, with no version named: it may
not be used commercially, and it may not be shared in altered form. See
[`inst/COPYRIGHTS`](https://learnr2-tutorials.github.io/murphy.probabilistic/inst/COPYRIGHTS)
for details.

## Data files

Each tutorial ships its own copy of the data files it uses, in
`inst/tutorials/*/data/`. They are not all covered by the MIT license
above. The full list, with sources, is in
[`inst/COPYRIGHTS`](https://learnr2-tutorials.github.io/murphy.probabilistic/inst/COPYRIGHTS),
and each tutorial’s `data/README.txt` has the details.

| Data | Where | Source and license |
|----|----|----|
| Polynomial regression, polynomial classification, XOR, and kernel regression files; DNA motif; simulated shapes | introduction, statistics, logistic-regression, neural-nets-tabular, neural-nets-sequences, information-theory | Generated with, or typed from, [pyprobml](https://github.com/probml/pyprobml) (MIT) |
| Height and weight, prostate cancer, yeast expression | linear-algebra, linear-regression, clustering | [probml-data](https://github.com/probml/probml-data) (MIT). The README states no license for the studies the data come from |
| Iris | introduction and five other tutorials | Copied from scikit-learn (BSD-3-Clause) |
| Palmer penguins | probability-multivariate | palmerpenguins 0.1.1 (CC0 1.0) |
| Old Faithful | probability-multivariate, optimization, exemplar-methods | R’s `faithful`; the README states no license. The same data is in probml-data (MIT) |
| Anscombe’s quartet | probability-univariate | R’s `anscombe`; the README states no license |
| French motor claims (20,000-row sample) | glms | OpenML lists CC0; the original CASdatasets R package is GPL \>= 2 |
| Spambase | trees-forests-boosting | UCI Machine Learning Repository (CC BY 4.0) |
| Zachary’s karate club | graph-embeddings | Transcribed in NetworkX (BSD-3-Clause) |
| Simulated GP regression and ratings | kernel-methods, recommender-systems | Made for this package (MIT) |
