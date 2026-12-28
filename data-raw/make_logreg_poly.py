# Makes inst/tutorials/logistic-regression/data/logreg_poly.csv: the two-class,
# two-feature data of the book's Figures 10.4 and 10.6, generated with the
# book's own code (make_data() in pyprobml's logreg_poly_demo.ipynb, MIT):
# 50 training points and 1,000 test points.
import sys
import pandas as pd
from sklearn.datasets import make_classification

X, y = make_classification(
    n_samples=1050, n_features=2, n_redundant=0, n_classes=2,
    n_clusters_per_class=2, class_sep=0.1, random_state=1,
)
out = pd.DataFrame({
    "set": ["train"] * 50 + ["test"] * 1000,
    "x0": X[:, 0].round(6),
    "x1": X[:, 1].round(6),
    "y": y,
})
out.to_csv(sys.argv[1], index=False)
