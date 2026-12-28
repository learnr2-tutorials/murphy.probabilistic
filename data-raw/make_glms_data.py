"""Make inst/tutorials/glms/data/claims.csv.

A seeded random sample of 20,000 of the 678,013 policies in the French motor
third-party liability claims data, freMTPL2freq (OpenML data set 41214, CC0 on
OpenML; originally from the CASdatasets R package, GPL >= 2). Every column is
kept, unchanged, and the rows are sorted by policy id.

Usage: python make_glms_data.py <freMTPL2freq.arff> <output.csv>
The ARFF file is https://openml.org/data/v1/download/20649148/freMTPL2freq.arff
"""
import sys

import pandas as pd

arff_path, out_path = sys.argv[1], sys.argv[2]
with open(arff_path, encoding="utf-8") as f:
    lines = f.read().splitlines()
names = [l.split()[1] for l in lines if l.lower().startswith("@attribute")]
start = next(i for i, l in enumerate(lines) if l.lower().startswith("@data")) + 1
df = pd.read_csv(arff_path, skiprows=start, header=None, names=names, quotechar="'")
df["IDpol"] = df["IDpol"].astype(int)
df["ClaimNb"] = df["ClaimNb"].astype(int)
for col in ["VehPower", "VehAge", "DrivAge", "BonusMalus", "Density"]:
    df[col] = df[col].astype(int)
print("full data:", df.shape)
sample = df.sample(n=20_000, random_state=12).sort_values("IDpol")
sample.to_csv(out_path, index=False)
print("sample:", sample.shape)
