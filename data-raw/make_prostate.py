# Makes inst/tutorials/linear-regression/data/prostate.csv from probml-data's
# data/prostate/prostate.csv (tab-separated, MIT; Stamey et al. 1989, as in
# The Elements of Statistical Learning): drops the unnamed row-number column and
# turns the T/F train column into set = train/test. Values are unchanged.
import sys
import pandas as pd

raw = pd.read_csv(sys.argv[1], sep="\t").iloc[:, 1:]
out = raw.drop(columns="train").assign(set=raw["train"].map({"T": "train", "F": "test"}))
out.to_csv(sys.argv[2], index=False)
