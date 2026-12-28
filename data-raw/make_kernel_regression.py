# Book code: pyprobml notebooks/book1/15/kernel_regression_attention.ipynb
# (from d2l.ai), torch.manual_seed(0). Run with PyTorch (CPU).
import sys
import torch
import pandas as pd

out = sys.argv[1]
torch.manual_seed(0)
n_train = 50
x_train, _ = torch.sort(torch.rand(n_train) * 5)

def f(x):
    return 2 * torch.sin(x) + x**0.8

y_train = f(x_train) + torch.normal(0.0, 0.5, (n_train,))
x_test = torch.arange(0, 5, 0.1)
y_truth = f(x_test)
df = pd.concat([
    pd.DataFrame({"set": "train", "x": x_train.numpy(), "y": y_train.numpy()}),
    pd.DataFrame({"set": "test", "x": x_test.numpy(), "y": y_truth.numpy()}),
])
df["x"] = df["x"].round(6)
df["y"] = df["y"].round(6)
df.to_csv(out, index=False)
print(df.shape, df.groupby("set").size().to_dict())
