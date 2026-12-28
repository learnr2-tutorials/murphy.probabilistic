# Makes inst/tutorials/linear-algebra/data/height_weight.csv.
# Run from the package root: python data-raw/make_linear_algebra_data.py .
import io
import os
import sys
import urllib.request
import pandas as pd
import scipy.io

P = sys.argv[1]
out = f"{P}/inst/tutorials/linear-algebra/data"
os.makedirs(out, exist_ok=True)
url = "https://github.com/probml/probml-data/raw/main/data/heightWeight/heightWeight.mat"
raw = scipy.io.loadmat(io.BytesIO(urllib.request.urlopen(url).read()))["heightWeightData"]
df = pd.DataFrame({
    "sex": pd.Series(raw[:, 0]).map({1: "male", 2: "female"}),
    "height_in": raw[:, 1].astype(int),
    "weight_lb": raw[:, 2].astype(int),
})
df.to_csv(f"{out}/height_weight.csv", index=False)
print(df.shape, df["sex"].value_counts().to_dict())
