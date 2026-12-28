# Simulated data for the GP regression of the book's Chapter 17 (Figure 17.8),
# following the chapter's description: 20 observations of a function drawn from a
# GP with an RBF kernel, (length scale, signal sd, noise sd) = (1, 1, 0.1).
import sys
import numpy as np
import pandas as pd

out = sys.argv[1]
rng = np.random.default_rng(0)
x = np.sort(rng.uniform(-7.5, 7.5, 20))
K = np.exp(-0.5 * (x[:, None] - x[None, :]) ** 2) + 1e-10 * np.eye(20)
f = rng.multivariate_normal(np.zeros(20), K)
y = f + rng.normal(0, 0.1, 20)
pd.DataFrame({"x": x.round(6), "y": y.round(6)}).to_csv(out, index=False)
print(pd.read_csv(out).describe())
