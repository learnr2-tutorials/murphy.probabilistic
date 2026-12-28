# Makes inst/tutorials/information-theory/data/motif.csv and shapes.csv.
# Run from the package root: python data-raw/make_information_theory_data.py .
import os
import sys
import numpy as np
import pandas as pd

P = sys.argv[1]
out = f"{P}/inst/tutorials/information-theory/data"
os.makedirs(out, exist_ok=True)

# The 10 aligned DNA sequences of the book's Figure 6.2, from pyprobml's
# notebooks/book1/06/seq_logo_demo.ipynb (MIT), in capital letters.
seqs = [
    "atagccggtacggca", "ttagctgcaaccgca", "tcagccactagagca", "ataaccgcgaccgca",
    "ttagccgctaaggta", "taagcctcgtacgta", "ttagccgttacggcc", "atatccggtacagta",
    "atagcaggtaccgaa", "acatccgtgacggaa",
]
pd.DataFrame({"id": range(1, 11), "sequence": [s.upper() for s in seqs]}).to_csv(
    f"{out}/motif.csv", index=False)

# Six relationships between x and y, 800 points each, after the shapes of the
# book's Figure 6.6 (pyprobml MIC_correlation_2d.ipynb, MIT), with NumPy's
# default generator and seed 0.
rng = np.random.default_rng(0)
n = 800
parts = []
xy = rng.multivariate_normal([0, 0], [[1, 0.8], [0.8, 1]], n)
parts.append(("linear", xy[:, 0], xy[:, 1]))
xy = rng.multivariate_normal([0, 0], [[1, 0], [0, 1]], n)
parts.append(("independent", xy[:, 0], xy[:, 1]))
x = rng.uniform(-1, 1, n)
parts.append(("parabola", x, 2 * x**2 + rng.uniform(-1, 1, n)))
x = rng.uniform(-1, 1, n)
parts.append(("w_shape", x, 4 * (x**2 - 0.5) ** 2 + rng.uniform(-1, 1, n) / 3))
x = rng.uniform(-1, 1, n)
parts.append(("x_shape", x, (x**2 + rng.uniform(0, 0.5, n)) * rng.choice([-1, 1], n)))
t = rng.uniform(-1, 1, n)
parts.append(("circle", np.sin(t * np.pi) + rng.uniform(0, 1 / 8, n),
              np.cos(t * np.pi) + rng.uniform(0, 1 / 8, n)))
shapes = pd.concat([pd.DataFrame({"shape": s, "x": a, "y": b}) for s, a, b in parts])
shapes[["x", "y"]] = shapes[["x", "y"]].round(4)
shapes.to_csv(f"{out}/shapes.csv", index=False)
print(shapes.groupby("shape").size())
