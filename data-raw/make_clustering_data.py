# Makes inst/tutorials/clustering/data/yeast.csv from probml-data's yeastData310.mat.
# Usage: python make_clustering_data.py <yeastData310.mat> <out.csv>
# The .mat file was downloaded once from
# https://github.com/probml/probml-data/raw/main/data/yeastData310.mat
import sys
import pandas as pd
import scipy.io

d = scipy.io.loadmat(sys.argv[1])
genes = [g[0][0] for g in d["genes"]]
times = d["times"].ravel()
cols = [f"{t:g}" for t in times]
df = pd.DataFrame(d["X"], columns=cols)
df.insert(0, "gene", genes)
df.to_csv(sys.argv[2], index=False)
print(df.shape)
