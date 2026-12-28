"""Make inst/tutorials/neural-nets-tabular/data/xor.csv.

The chapter's noisy XOR data (Figure 13.21), made with the book's own code,
createXORdata() in pyprobml's notebooks/book1/13/logregXorDemo.ipynb (MIT):
NumPy's legacy seed 12, and 20 points from each of four Gaussian clusters
with covariance 0.5 times the identity, centered at (1, 1) and (5, 5)
(label 0) and (1, 5) and (5, 1) (label 1).

Usage: python make_nnt_data.py <output.csv>
"""
import sys

import numpy as np
import pandas as pd
from numpy.linalg import cholesky

np.random.seed(12)


def gaussSample(mu, sigma, n):
    A = cholesky(sigma)
    Z = np.random.normal(loc=0, scale=1, size=(len(mu), n))
    return np.dot(A, Z).T + mu


off1 = gaussSample([1, 1], 0.5 * np.eye(2), 20)
off2 = gaussSample([5, 5], 0.5 * np.eye(2), 20)
on1 = gaussSample([1, 5], 0.5 * np.eye(2), 20)
on2 = gaussSample([5, 1], 0.5 * np.eye(2), 20)
X = np.concatenate([off1, off2, on1, on2], axis=0)
y = np.concatenate([np.zeros(40), np.ones(40)]).astype(int)
pd.DataFrame({"x1": X[:, 0].round(6), "x2": X[:, 1].round(6), "y": y}).to_csv(sys.argv[1], index=False)
