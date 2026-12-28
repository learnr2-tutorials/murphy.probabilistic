"""Make spam.csv for the trees-forests-boosting tutorial of murphy.probabilistic.

Inputs (downloaded once):
  spambase.data   from https://archive.ics.uci.edu/static/public/94/spambase.zip (UCI, CC BY 4.0)
  spam.traintest  from https://hastie.su.domains/ElemStatLearn/datasets/spam.traintest
                  (the train/test split of The Elements of Statistical Learning, 1 = test)
Usage: python make_spam.py <spambase.data> <spam.traintest> <out.csv>
"""
import sys
import pandas as pd

features = [
    "make", "address", "all", "3d", "our", "over", "remove", "internet", "order", "mail",
    "receive", "will", "people", "report", "addresses", "free", "business", "email", "you",
    "credit", "your", "font", "000", "money", "hp", "hpl", "george", "650", "lab", "labs",
    "telnet", "857", "data", "415", "85", "technology", "1999", "parts", "pm", "direct", "cs",
    "meeting", "original", "project", "re", "edu", "table", "conference",
    "ch;", "ch(", "ch[", "ch!", "ch$", "ch#", "CAPAVE", "CAPMAX", "CAPTOT",
]
data = pd.read_csv(sys.argv[1], header=None, names=features + ["spam"])
test = pd.read_csv(sys.argv[2], header=None).iloc[:, 0]
assert len(data) == len(test) == 4601
data["set"] = test.map({0: "train", 1: "test"})
data.to_csv(sys.argv[3], index=False, float_format="%g")
print(data.shape, data["set"].value_counts().to_dict(), data["spam"].value_counts().to_dict())
