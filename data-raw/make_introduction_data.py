# Makes inst/tutorials/introduction/data/iris.csv and poly_regression.csv.
# Run from the package root: python data-raw/make_introduction_data.py .
import sys
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris

P = sys.argv[1]
iris = load_iris()
df = pd.DataFrame(iris.data, columns=["sepal_length", "sepal_width", "petal_length", "petal_width"])
df["species"] = np.array(iris.target_names)[iris.target]
df.to_csv(f"{P}/inst/tutorials/introduction/data/iris.csv", index=False)

# Book code: pyprobml linreg_poly_vs_degree.py, make_1dregression_data(n=21)
np.random.seed(0)
xtrain = np.linspace(0.0, 20, 21)
xtest = np.arange(0.0, 20, 0.1)
sigma2 = 4
w = np.array([-1.5, 1 / 9.0])
fun = lambda x: w[0] * x + w[1] * np.square(x)
ytrain = fun(xtrain) + np.random.normal(0, 1, xtrain.shape) * np.sqrt(sigma2)
ytest = fun(xtest) + np.random.normal(0, 1, xtest.shape) * np.sqrt(sigma2)
reg = pd.concat([
    pd.DataFrame({"set": "train", "x": xtrain, "y": ytrain}),
    pd.DataFrame({"set": "test", "x": xtest, "y": ytest}),
])
reg["x"] = reg["x"].round(1)
reg["y"] = reg["y"].round(6)
reg.to_csv(f"{P}/inst/tutorials/introduction/data/poly_regression.csv", index=False)
print(df.shape, reg.shape)
